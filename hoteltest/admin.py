from django.contrib import admin

from django.utils.html import format_html

from hoteltest.models import Account, Room, Entertain, Product, Employ, Regist, Case, Bill, OrderRoom, BuyProduct, \
    ViewProduct, ViewRecord, ViewRoom, ViewRoomDetail, AuditLog

from django.db import connection

class Account_Admin(admin.ModelAdmin):
    list_display = ['tele_num', 'id_num', 'pass_word', 'a_name']
    actions = ['find_record_order_action','view_room_orders']

    def find_record_order_action(self, request, queryset):
        if queryset.count() != 1:
            self.message_user(request, "请选择一个用户", level='ERROR')
            return

        user = queryset.first()
        try:
            with connection.cursor() as cursor:
                cursor.callproc('find_record_order', [user.tele_num])

                # 获取第一个结果集（标题）
                title_result = cursor.fetchone()
                cursor.nextset()  # 移动到下一个结果集

                # 获取购买记录数据
                records = cursor.fetchall()
                columns = [col[0] for col in cursor.description]  # 获取列名

                # 格式化结果
                result = f"{title_result[0]}\n\n"  # 标题
                result += "\t".join(columns) + "\n"
                result += "-" * 40 + "\n"  # 分隔线

                # 添加记录行
                for row in records:
                    result += "\t".join(map(str, row)) + "\n"

                # 在Admin中显示结果
                self.message_user(request,format_html(f'<textarea style="width:100%; height:300px; font-family: monospace;">{result}</textarea>'),
                  extra_tags="safe")

        except Exception as e:
            self.message_user(request, f"执行失败: {str(e)}", level='ERROR')

    find_record_order_action.short_description = "查询购买记录"

    def view_room_orders(self, request, queryset):

        if queryset.count() != 1:
            self.message_user(request, "请选择单个用户", level='ERROR')
            return

        user = queryset.first()
        try:
            with connection.cursor() as cursor:
                cursor.callproc('find_room_order', [user.tele_num])

                # 获取标题结果集
                title_result = cursor.fetchone()[0] if cursor.description else "订房记录"
                cursor.nextset()  # 移动到数据结果集

                # 获取数据
                records = cursor.fetchall()
                columns = [col[0] for col in cursor.description]  # 自动获取列名

                # 构建纯文本结果
                result = f"{title_result}\n\n"
                result += "\t".join(columns) + "\n"
                result += "-" * 40 + "\n"

                for row in records:
                    result += "\t".join(str(value) for value in row) + "\n"

                self.message_user(request, format_html(f'<textarea style="width:100%; height:300px; font-family: monospace;">{result}</textarea>'),
                                  extra_tags='safe')

        except Exception as e:
            self.message_user(request, f"执行失败: {str(e)}", level='ERROR')

    view_room_orders.short_description = "查看订房记录"


class Room_Admin(admin.ModelAdmin):
    list_display = ['r_id', 'r_type', 'r_price', 'r_in', 'r_clean']
    actions = ['show_room_details']

    def show_room_details(self, request, queryset):
        try:
            with connection.cursor() as cursor:
                # 调用存储过程
                cursor.callproc('find_roomdetail')

                sections = [
                    ('已入住房间如下：'),
                    ('未入住房间如下：'),
                    ('需打扫房间如下：')
                ]

                result_text = ""  # 初始化结果文本

                # 遍历所有结果集
                for i, section_title in enumerate(sections):
                    # 获取状态标题
                    title_result = cursor.fetchone()
                    cursor.nextset()  # 移动到数据结果集

                    # 获取数据
                    records = cursor.fetchall()
                    columns = [col[0] for col in cursor.description]  # 列名

                    # 构建结果文本
                    result_text += f"{section_title}\n\n"  # 加入状态标题
                    result_text += "\t".join(columns) + "\n"  # 添加列标题

                    # 添加分隔线（长度基于列标题）
                    separator_length = sum(len(col) for col in columns) + (len(columns) - 1) * 1
                    result_text += "-" * separator_length + "\n"

                    # 添加数据行
                    for row in records:
                        result_text += "\t".join(str(value) for value in row) + "\n"

                    result_text += "\n"  # 每个部分之间加空行

                    cursor.nextset()  # 准备下一个结果集

                # 使用文本区域显示结果
                self.message_user(request,
                                  format_html(f'<textarea style="width:100%; height:300px; font-family: monospace;">{result_text}</textarea>'),
                                  extra_tags='safe')

        except Exception as e:
            self.message_user(request, f"执行失败: {str(e)}", level=admin.WARNING)

    show_room_details.short_description = "查看房间状态详情"


class Entertain_Admin(admin.ModelAdmin):
    list_display = ['e_id', 'e_name', 'e_place', 'e_price', 'e_time']


class Product_Admin(admin.ModelAdmin):
    list_display = ['p_id', 'p_name', 'p_price', 'p_num']


class Employ_Admin(admin.ModelAdmin):
    list_display = ['e_id', 'e_duty', 'e_salary', 'e_root']


class Regist_Admin(admin.ModelAdmin):
    list_display = ['r_id', 'u', 'r_time', 'r_state']


class Case_Admin(admin.ModelAdmin):
    list_display = ['c_id', 'c_place', 'c_state']


class Bill_Admin(admin.ModelAdmin):
    list_display = ['b_id', 'b_date', 'b_detail', 'b_price']


class OrderRoom_Admin(admin.ModelAdmin):
    list_display = ['o_id', 'o_r_id', 'o_u_id', 'o_intime', 'o_outtime']


class BuyProduct_Admin(admin.ModelAdmin):
    list_display = ['b_id', 'b_u_id', 'b_info', 'b_price', 'b_state']
    actions = ['find_product_order']

    def find_product_order(self, request, queryset):
        if queryset.count() != 1:
            self.message_user(request, "请选择一个用户", level='ERROR')
            return

        user = queryset.first()
        try:
            with connection.cursor() as cursor:
                cursor.callproc('find_product_order', [user.b_u_id])

                delivering_title = cursor.fetchone()[0]
                cursor.nextset()

                delivering_orders = cursor.fetchall()
                delivering_columns = [col[0] for col in cursor.description]

                cursor.nextset()
                delivered_title = cursor.fetchone()[0]
                cursor.nextset()

                delivered_orders = cursor.fetchall()
                delivered_columns = [col[0] for col in cursor.description]

                result = f"{delivering_title}\n"
                result += "\n".join(["\t".join(map(str, row)) for row in delivering_orders]) + "\n\n"
                result += f"{delivered_title}\n"
                result += "\n".join(["\t".join(map(str, row)) for row in delivered_orders])

                self.message_user(request, result)

        except Exception as e:
            self.message_user(request, f"执行失败: {str(e)}", level='ERROR')

    find_product_order.short_description = "查询用户订单"


class ViewProduct_Admin(admin.ModelAdmin):
    list_display = ['现货商品名称', '价格', '余量']
    def has_add_permission(self, request):
        return False
    def has_change_permission(self, request, obj=None):
        return False
    def has_delete_permission(self, request, obj=None):
        return False

class ViewRecord_Admin(admin.ModelAdmin):
    list_display = ['用户', '商品', '商品价格', '房间类型', '房间价格']
    def has_add_permission(self, request):
        return False
    def has_change_permission(self, request, obj=None):
        return False
    def has_delete_permission(self, request, obj=None):
        return False

class ViewRoom_Admin(admin.ModelAdmin):
    list_display = ['房间类型', '房间余量','房间价格']
    def has_add_permission(self, request):
        return False
    def has_change_permission(self, request, obj=None):
        return False
    def has_delete_permission(self, request, obj=None):
        return False

class ViewRoomDetail_Admin(admin.ModelAdmin):
    list_display = ['房间号', '房间类型', '入住时间', '离店时间', '入住用户']
    def has_add_permission(self, request):
        return False
    def has_change_permission(self, request, obj=None):
        return False
    def has_delete_permission(self, request, obj=None):
        return False

class AuditLog_Admin(admin.ModelAdmin):
    list_display = ['log_id', 'user_name', 'operation', 'operation_time', 'details']
    def has_add_permission(self, request):
        return False
    def has_change_permission(self, request, obj=None):
        return False
    def has_delete_permission(self, request, obj=None):
        return False

admin.site.register(Account, Account_Admin)
admin.site.register(Room, Room_Admin)
admin.site.register(Entertain, Entertain_Admin)
admin.site.register(Product, Product_Admin)
admin.site.register(Employ, Employ_Admin)
admin.site.register(Regist, Regist_Admin)
admin.site.register(Case, Case_Admin)
admin.site.register(Bill, Bill_Admin)
admin.site.register(OrderRoom, OrderRoom_Admin)
admin.site.register(BuyProduct, BuyProduct_Admin)
admin.site.register(ViewProduct,ViewProduct_Admin)
admin.site.register(ViewRecord,ViewRecord_Admin)
admin.site.register(ViewRoom,ViewRoom_Admin)
admin.site.register(ViewRoomDetail,ViewRoomDetail_Admin)
admin.site.register(AuditLog,AuditLog_Admin)