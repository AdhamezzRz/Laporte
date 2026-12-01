"""Builds productSet inputs for the 13 À La Porte items → products.json (one input per item)."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
CDN = 'https://d8j0ntlcm91z4.cloudfront.net/user_3EaEsP05YCY3d2TwBoM3r1AcKFl/'
HD = dict(l.strip().split('\t') for l in open(os.path.join(HERE, 'photos', 'hd_urls.tsv')))

ADDON = {  # product GIDs of the add-on products
    'salmon': 'gid://shopify/Product/15495113605433', 'balloon': 'gid://shopify/Product/15495114490169',
    'mini_cake': 'gid://shopify/Product/15495117078841', 'cake': 'gid://shopify/Product/15495117537593',
    'fruit': 'gid://shopify/Product/15495117963577',
}

def p(html): return ''.join(f'<p>{x}</p>' for x in html)

ITEMS = [
 dict(n=1, title='Medium Tray', handle='medium-tray', type='Tray', size='30 × 40 cm', price=2350,
      tags=['trays', 'occasions', 'breakfast'], addons=['salmon', 'balloon', 'mini_cake'], photos=['01', '01_b'],
      alt=['Medium celebration tray with flowers, croissants, cheeses and fruit', 'Medium get-well tray with flowers, pastries and fresh fruit'],
      desc=['A wooden tray set like a little celebration: hand-cut fruit and cucumber roses, cheeses and cold cuts, warm croissants and bread rolls, honey, jam and fresh juice, finished with flowers and a ribbon.',
            'Perfect for birthdays, get-well wishes and thank-yous. Tell us the occasion and we’ll style it to match.']),
 dict(n=2, title='Large Tray', handle='large-tray', type='Tray', size='40 × 60 cm', price=2500,
      tags=['trays', 'occasions', 'breakfast'], addons=['salmon', 'cake', 'mini_cake', 'fruit', 'balloon'], photos=['02'],
      alt=['Large pink celebration tray with fruit, waffles, croissants and flowers'],
      desc=['Our most generous tray: waffles and croissants, a cheese and cold-cut board with lemon and salami roses, mango, figs and grapes, nuts, honey and jam, with fresh flowers on the side.',
            'Made for the big moments: a new baby, an anniversary, a birthday morning.']),
 dict(n=3, title='Heart-Shaped Platter', handle='heart-shaped-platter', type='Platter', size='40 × 40 cm', price=2350,
      tags=['platters', 'hearts', 'occasions'], addons=['salmon', 'mini_cake', 'balloon'], photos=['03'],
      alt=['Heart-shaped platter with salami rose, grapefruit rose, croissants, waffles and fruit'],
      desc=['A heart, filled to the edges: salami, grapefruit and lemon roses, cheeses, croissants and waffles, kiwi, figs and berries, dips, nuts and a little something sweet.',
            'Say it with a platter.']),
 dict(n=4, title='X-Large Premium Heart Platter', handle='x-large-premium-heart-platter', type='Platter', size='45 × 45 cm', price=3000,
      tags=['platters', 'hearts', 'premium', 'occasions'], addons=[], photos=['04'],
      alt=['Extra-large premium heart platter with smoked salmon, premium cheeses and Lebanese bakery'],
      desc=['Our signature heart, made premium. Includes a double portion of smoked salmon, premium cheeses and Lebanese bakery, with cold-cut roses, finger sandwiches, dips, fresh fruit and croissants.',
            'For the moments that deserve a little more.']),
 dict(n=5, title='Charcuterie Board', handle='charcuterie-board', type='Platter', size='40 cm', price=3000,
      tags=['platters', 'gatherings'], addons=[], photos=['05'],
      alt=['Round charcuterie board with salami roses, cheeses, dragon fruit, figs and toasts'],
      desc=['A round board made for sharing: salami roses and cured meats, soft and aged cheeses, dragon fruit, figs and grapes, toasts and savoury bites, olives, honey and nuts.',
            'Bring it to the table and let the evening begin.']),
 dict(n=6, title='Seafood Round Platter', handle='seafood-round-platter', type='Platter', size='40 cm', price=4200,
      tags=['platters', 'seafood', 'gatherings'], addons=[], photos=['06'],
      alt=['Round seafood platter with shrimp skewers, smoked salmon roses and finger sandwiches'],
      desc=['A ring of shrimp skewers around smoked-salmon roses, crab sticks, finger sandwiches, cherry tomatoes and fresh dill, with dips and a lemon rose at its heart.']),
 dict(n=7, title='Letter Platter', handle='letter-platter', type='Platter', size='40 cm long', price=2350,
      tags=['platters', 'letters', 'occasions'], addons=['salmon', 'mini_cake', 'balloon'], photos=['07'],
      alt=['Letter-shaped platter with salami rose, croissants, fruit and cheeses'],
      desc=['Their initial, filled with good things: salami and fruit roses, cheeses, croissants and waffles, fresh fruit, dips and nuts.',
            'Tell us the letter when you order.']),
 dict(n=8, title='Seafood Letter Platter', handle='seafood-letter-platter', type='Platter', size='40 cm long', price=4200,
      tags=['platters', 'letters', 'seafood'], addons=[], photos=['08'],
      alt=['Letter-shaped seafood platter with shrimp, smoked salmon, herb butter and sandwiches'],
      desc=['A letter, the seafood way: shrimp skewers, smoked-salmon roses, finger sandwiches, herb butter and crackers, dips, kiwi and lemon and cucumber roses.',
            'Tell us the letter when you order.']),
 dict(n=9, title='Fruit Platter', handle='fruit-platter', type='Platter', size='40 cm', price=2500,
      tags=['platters', 'fruit'], addons=[], photos=['09'], options=('Style', [('Classic', 2500), ('With pineapple', 2800)]),
      alt=['Fruit platter with carved melon, pineapple, grapes, kiwi and berries'],
      desc=['Hand-carved, hand-arranged seasonal fruit: melon baskets, grapes, kiwi, oranges, berries, stone fruit and more.',
            'Choose with pineapple for the full showpiece.']),
 dict(n=10, title='Candy Letter Platter', handle='candy-letter-platter', type='Sweets', size='30 cm long', price=600,
      tags=['sweets', 'letters', 'kids'], addons=[], photos=['10'],
      alt=['Letter-shaped platter covered in rows of colourful gummy candy'],
      desc=['Their letter in rainbow rows of gummies and sweets. A party favourite.', 'Tell us the letter when you order.']),
 dict(n=11, title='Chocolate Box', handle='chocolate-box', type='Sweets', price=3200,
      tags=['sweets', 'gifts', 'occasions'], addons=[], photos=['11_a', '11_b'], options=('Size', [('Large', 3200), ('X-Large', 3500)]),
      alt=['Chocolate gift box with balloons, chocolate bars and personal photo cards', 'Chocolate gift box in turquoise and pink with balloons and chocolate bars'],
      desc=['A towering gift box of favourite chocolates and treats, with balloons, ribbons and space for their photos and a personal message.',
            'Send us the photos and your note when you order; we’ll style the colours to the occasion.']),
 dict(n=12, title='Breakfast Basket', handle='breakfast-basket', type='Basket', price=1850,
      tags=['baskets', 'breakfast', 'gifts'], addons=[], photos=['12_medium', '12_small', '12_large'],
      options=('Size', [('Small', 1850), ('Medium', 2250), ('Large', 2700)]),
      alt=['Medium breakfast basket with sandwiches, fresh fruit, juice and treats', 'Small breakfast basket with bagel sandwich, salad, juice and snacks', 'Large breakfast basket with fruit, sandwiches, yoghurt, juice and treats'],
      desc=['A picnic basket packed for a perfect morning: fresh sandwiches and salad, fruit, juice, honey and jam, pastries and little treats, on a gingham cloth.']),
 dict(n=13, title='Fruit Basket', handle='fruit-basket', type='Basket', size='Large', price=3000,
      tags=['baskets', 'fruit', 'gifts'], addons=[], photos=['13'],
      alt=['Large wicker fruit basket with pineapple, apples, oranges, grapes and gold chocolates'],
      desc=['A large wicker basket overflowing with fresh fruit (pineapple, apples, citrus, grapes, kiwi and berries), dotted with golden chocolates.']),
]

def build(it):
    desc = p(it['desc'])
    if it.get('size'): desc += f'<p><strong>Size:</strong> {it["size"]}</p>'
    if it['addons']:
        names = {'salmon': 'smoked salmon', 'balloon': 'a balloon', 'mini_cake': 'a mini cake', 'cake': 'a cake', 'fruit': 'a fruit platter'}
        desc += '<p><strong>Make it extra:</strong> add ' + ', '.join(names[a] for a in it['addons']) + '.</p>'
    opt_name, values = it.get('options') or ('Size', [(it.get('size') or 'Standard', it['price'])])
    files = [{'originalSource': CDN + HD[k], 'alt': a, 'contentType': 'IMAGE', 'filename': f'a-la-porte-{it["handle"]}-{i+1}.png'}
             for i, (k, a) in enumerate(zip(it['photos'], it['alt']))]
    variants = []
    for i, (v, pr) in enumerate(values):
        var = {'optionValues': [{'optionName': opt_name, 'name': v}], 'price': f'{pr}.00',
               'inventoryItem': {'tracked': False, 'requiresShipping': True}, 'inventoryPolicy': 'CONTINUE', 'position': i + 1}
        if it['n'] == 12:  # each basket size shows its own photo
            var['file'] = files[i]
        variants.append(var)
    if it['n'] == 12:  # reorder so files match Small, Medium, Large
        files = [files[1], files[0], files[2]]
        for v, f in zip(variants, files): v['file'] = f
    inp = {'title': it['title'], 'handle': it['handle'], 'productType': it['type'], 'vendor': 'À La Porte', 'status': 'ACTIVE',
           'tags': it['tags'], 'descriptionHtml': desc, 'files': files,
           'productOptions': [{'name': opt_name, 'values': [{'name': v} for v, _ in values]}], 'variants': variants,
           'seo': {'title': f'{it["title"]} | À La Porte', 'description': it['desc'][0][:155]}}
    if it['addons']:
        inp['metafields'] = [{'namespace': 'custom', 'key': 'add_ons', 'type': 'list.product_reference',
                              'value': json.dumps([ADDON[a] for a in it['addons']])}]
    return inp

if __name__ == '__main__':
    out = [build(it) for it in ITEMS]
    json.dump(out, open(os.path.join(HERE, 'products.json'), 'w'), ensure_ascii=False, indent=1)
    for o in out: print(o['handle'], [v['price'] for v in o['variants']], len(o['files']), 'img')
