
import urllib.parse
import random

def create_product_html(id, name, price, original_price, sales, image, tag, tag_color, tag_bg, unit="默认规格"):
    encoded_image = urllib.parse.quote(image, safe='')
    detail_url = f"pages/client/products/detail.html?id={id}&name={urllib.parse.quote(name)}&price={price}&originalPrice={original_price}&sales={sales}&image={encoded_image}&unit={urllib.parse.quote(unit)}"
    
    return f'''
    <a href="{detail_url}" class="product-card block bg-white rounded-lg overflow-hidden shadow-md">
        <div class="relative">
            <img src="{image}" alt="{name}" class="w-full h-40 object-cover">
            <div class="absolute top-2 left-2 {tag_bg} {tag_color} text-xs px-1.5 py-0.5 rounded">
                {tag}
            </div>
        </div>
        <div class="p-3">
            <h3 class="text-sm font-medium line-clamp-2 h-10">{name}</h3>
            <div class="flex items-center justify-between mt-2">
                <div class="flex items-baseline">
                    <span class="text-secondary font-bold">¥{price}</span>
                    <span class="text-neutral-400 text-xs line-through ml-1">¥{original_price}</span>
                </div>
                <div class="flex items-center text-xs text-neutral-500">
                    <i class="fa fa-shopping-cart mr-1"></i>
                    {sales}
                </div>
            </div>
        </div>
    </a>'''

# Common images
img_veggie = "https://p3-doubao-search-sign.byteimg.com/labis/a44443d55d69000b6e435063bb5d2fc2~tplv-be4g95zd3a-image.jpeg?rk3s=542c0f93&x-expires=1780829280&x-signature=4ZsXeWaNca9bduNRxpN1C1qg36M%3D"
img_fruit = "https://p11-doubao-search-sign.byteimg.com/labis/3569d7a02fcf6c43b21f0769b91aeaac~tplv-be4g95zd3a-image.jpeg?rk3s=542c0f93&x-expires=1780829280&x-signature=ApnbFce33Ra1FGV8Beu6XzZhv5M%3D"
img_egg = "https://p11-doubao-search-sign.byteimg.com/labis/2e6ecbc2bb5a11d734a90a7d9f736049~tplv-be4g95zd3a-image.jpeg?rk3s=542c0f93&x-expires=1780829280&x-signature=CG%2BZTZSmsQcBhYEohzKRIcSSSf0%3D"
img_rice = "https://p3-doubao-search-sign.byteimg.com/ecom-shop-material/jpeg_m_0cb7dc7f7665a1b5b74e6bdacc79fb0d_sx_81340_www800-800~tplv-be4g95zd3a-image.jpeg?rk3s=542c0f93&x-expires=1780829281&x-signature=hCZWgOYHdmleZbOTs4YfcfCl6w0%3D"
img_milk = "https://p3-doubao-search-sign.byteimg.com/pgc-image/4cf5af75be0149f4a288654297db363b~tplv-be4g95zd3a-image.jpeg?rk3s=542c0f93&x-expires=1780821261&x-signature=GeAYch%2B%2BrH3SHaHx8j7jx5jfFPQ%3D"

# Tab 0: Guess You Like (10 items)
tab0_items = []
products_0 = [
    ("有机西兰花 新鲜蔬菜 产地直发", 12.9, 19.9, 234, img_veggie, "有机", "text-white", "bg-primary", "500g"),
    ("新鲜草莓 红颜草莓 甜嫩多汁", 29.9, 39.9, 567, img_fruit, "热卖", "text-white", "bg-secondary", "500g"),
    ("农家土鸡蛋 新鲜散养 无抗生素", 25.9, 32.9, 342, img_egg, "土鸡蛋", "text-white", "bg-primary", "30枚"),
    ("有机大米 东北大米 5kg装", 49.9, 59.9, 128, img_rice, "粮油", "text-white", "bg-primary", "5kg"),
    ("山东红富士苹果 脆甜多汁 5斤", 19.9, 29.9, 450, img_fruit, "时令", "text-white", "bg-green-500", "5斤"),
    ("新鲜菠菜 绿色蔬菜 500g", 5.9, 8.9, 120, img_veggie, "新鲜", "text-white", "bg-primary", "500g"),
    ("农家散养跑山鸡 1只装", 59.9, 79.9, 89, img_egg, "肉禽", "text-white", "bg-orange-500", "1只"),
    ("五常稻花香米 2.5kg", 39.9, 49.9, 200, img_rice, "精选", "text-white", "bg-primary", "2.5kg"),
    ("云南冰糖橙 甜润爽口 5斤", 29.9, 39.9, 300, img_fruit, "产地", "text-white", "bg-green-500", "5斤"),
    ("新鲜胡萝卜 营养丰富 3斤", 9.9, 15.9, 150, img_veggie, "健康", "text-white", "bg-primary", "3斤")
]
for i, p in enumerate(products_0):
    tab0_items.append(create_product_html(100+i, *p))

# Tab 1: Low Price (10 items)
tab1_items = []
products_1 = [
    ("每日特价蔬菜包 随机搭配 3斤装", 9.9, 29.9, 999, img_veggie, "清仓", "text-white", "bg-red-500", "3斤"),
    ("进口牛奶 1L装 临期特卖", 6.9, 18.9, 500, img_milk, "临期", "text-white", "bg-red-500", "1L"),
    ("破损水果处理 苹果/梨 5斤", 9.9, 29.9, 300, img_fruit, "特价", "text-white", "bg-red-500", "5斤"),
    ("临期饼干零食大礼包 500g", 12.9, 39.9, 400, img_rice, "清仓", "text-white", "bg-red-500", "500g"),
    ("特价鸡蛋 破损包赔 30枚", 19.9, 29.9, 600, img_egg, "特惠", "text-white", "bg-red-500", "30枚"),
    ("昨日烘焙面包 随机口味 3个", 5.9, 15.9, 200, img_rice, "特价", "text-white", "bg-red-500", "3个"),
    ("临期酸奶 100g*8杯", 9.9, 24.9, 350, img_milk, "临期", "text-white", "bg-red-500", "8杯"),
    ("库存尾货 调味品组合", 15.9, 49.9, 150, img_rice, "清仓", "text-white", "bg-red-500", "1组"),
    ("特价红薯 农家种植 5斤", 8.9, 19.9, 400, img_veggie, "特惠", "text-white", "bg-red-500", "5斤"),
    ("临期果汁饮料 1L*2瓶", 9.9, 29.9, 250, img_milk, "临期", "text-white", "bg-red-500", "2瓶")
]
for i, p in enumerate(products_1):
    tab1_items.append(create_product_html(200+i, *p))

# Tab 2: Good Price (10 items)
tab2_items = []
products_2 = [
    ("智利进口车厘子 JJ级 2kg礼盒装", 199, 299, 490, img_fruit, "甄选", "text-white", "bg-yellow-500", "2kg"),
    ("正宗五常大米 稻花香2号 10kg", 128, 168, 888, img_rice, "优选", "text-white", "bg-yellow-500", "10kg"),
    ("阳澄湖大闸蟹 礼券 4公4母", 298, 498, 300, img_egg, "礼盒", "text-white", "bg-yellow-500", "8只"),
    ("进口牛排套餐 10片装 送刀叉", 158, 258, 600, img_egg, "高档", "text-white", "bg-yellow-500", "10片"),
    ("野生黑枸杞 礼盒装 250g", 88, 128, 200, img_fruit, "养生", "text-white", "bg-yellow-500", "250g"),
    ("有机山茶油 5L 物理压榨", 198, 268, 150, img_rice, "健康", "text-white", "bg-yellow-500", "5L"),
    ("精选松茸干货 礼盒装 100g", 288, 388, 100, img_veggie, "珍稀", "text-white", "bg-yellow-500", "100g"),
    ("澳洲进口红酒 双支礼盒装", 168, 298, 400, img_milk, "进口", "text-white", "bg-yellow-500", "2支"),
    ("伊比利亚黑猪肉 礼盒 2kg", 188, 288, 180, img_egg, "高端", "text-white", "bg-yellow-500", "2kg"),
    ("新西兰麦卢卡蜂蜜 500g", 228, 328, 120, img_milk, "进口", "text-white", "bg-yellow-500", "500g")
]
for i, p in enumerate(products_2):
    tab2_items.append(create_product_html(300+i, *p))

# Read the file
with open('/Users/elvis/Workspace/farm_fresh/index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Replace Tab 0 Content
import re
# Regex to find content inside tab-content-0
# We look for <div id="tab-content-0" ...> ... </div>
# Since the content is nested, simple regex might fail if not careful.
# But here the structure is flat grid items.
# Let's use a simpler marker approach or careful regex.
# The div starts with <div id="tab-content-0" class="grid grid-cols-2 gap-3 transition-opacity duration-300">
# And ends before <div id="tab-content-1"
# Let's find the start and end indices.

def replace_tab_content(full_content, tab_id, new_items_html):
    start_marker = f'id="{tab_id}"'
    start_pos = full_content.find(start_marker)
    if start_pos == -1:
        print(f"Could not find {tab_id}")
        return full_content
    
    # Find the opening tag end
    tag_end = full_content.find('>', start_pos) + 1
    
    # Find the closing div for this tab.
    # Since we know the next sibling is tab-content-X or closing section,
    # let's look for the next id="tab-content-" or class="container" closing?
    # Actually, the grid div contains many <a> tags.
    # We can just search for the next `id="tab-content-` or `<!--` comment if reliable.
    
    # Better: use the structure we know.
    # tab-content-0 ends before tab-content-1
    # tab-content-1 ends before tab-content-2
    # tab-content-2 ends before </div>\n</section> (or just </div> close of container)
    
    if tab_id == "tab-content-0":
        next_marker = 'id="tab-content-1"'
        end_pos = full_content.find(next_marker)
        # We need to backtrack to the closing </div> of the previous tab
        # The previous tab content ends right before the comment <!-- 低价捡漏 (Tab 1) -->
        # Let's find the comment
        comment_marker = '<!-- 低价捡漏 (Tab 1) -->'
        end_pos = full_content.find(comment_marker)
        # Now backtrack to find the last </div> before this comment
        real_end_pos = full_content.rfind('</div>', 0, end_pos)
        
    elif tab_id == "tab-content-1":
        comment_marker = '<!-- 好价尖货 (Tab 2) -->'
        end_pos = full_content.find(comment_marker)
        real_end_pos = full_content.rfind('</div>', 0, end_pos)
        
    elif tab_id == "tab-content-2":
        # Ends before closing container div
        # Look for next section or </section>
        # The container closes with </div> then </section>
        # Let's look for the closing div of the grid.
        # It's the last div before </section> inside the container div.
        # This is tricky with simple string search.
        # Let's try to match the known indentation or context.
        # We can look for `</div>\n            </div>\n        </section>`
        section_end = full_content.find('</section>', start_pos)
        # The grid div closing is the second to last div before section end?
        # Structure: <section><div container><div grid>...</div></div></section>
        # So we want the first </div> before the last </div> before </section>
        last_div = full_content.rfind('</div>', 0, section_end) # container close
        real_end_pos = full_content.rfind('</div>', 0, last_div) # grid close
        
    if real_end_pos == -1:
        print(f"Could not find end for {tab_id}")
        return full_content
        
    # Construct new content
    return full_content[:tag_end] + "\n" + "\n".join(new_items_html) + "\n                " + full_content[real_end_pos:]

new_content = content
new_content = replace_tab_content(new_content, "tab-content-0", tab0_items)
new_content = replace_tab_content(new_content, "tab-content-1", tab1_items)
new_content = replace_tab_content(new_content, "tab-content-2", tab2_items)

# Update initial indicator style
# Find the indicator div
indicator_marker = 'id="segment-indicator"'
ind_start = new_content.find(indicator_marker)
# We want to add style="left: calc(16.666% - 10px); width: 20px;"
# Currently it has style="width: 20px;"
# Let's regex replace the style attribute for this specific element
# Or just replace the whole line since we know what it looks like from previous tool output
old_line = '<div class="absolute left-0 bottom-0 h-0.5 bg-primary transition-all duration-300 ease-out" id="segment-indicator" style="width: 20px;"></div>'
new_line = '<div class="absolute left-0 bottom-0 h-0.5 bg-primary transition-all duration-300 ease-out" id="segment-indicator" style="width: 20px; left: calc(16.666% - 10px);"></div>'
new_content = new_content.replace(old_line, new_line)

with open('/Users/elvis/Workspace/farm_fresh/index.html', 'w', encoding='utf-8') as f:
    f.write(new_content)

print("Updated products and indicator style.")
