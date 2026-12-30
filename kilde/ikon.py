from playwright.sync_api import sync_playwright
bg='''<rect width="108" height="108" fill="#ffcf5a"/><circle cx="74" cy="33" r="9" fill="#fff3c9"/><path d="M40 108 82 46 124 108z" fill="#c23c1a"/><path d="M-6 108 46 28 98 108z" fill="#2450b8"/><path d="M46 28 98 108H58L42 66z" fill="#1b3d8c"/><path d="M46 28 32.5 49 41 45 47 51 53 44 60.500 50.500z" fill="#fff"/>'''
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport=dict(width=432,height=432))
    def s(svg,f,w,o=True):
        g.set_viewport_size(dict(width=w,height=w));g.set_content(f'<body style="margin:0;background:transparent">{svg}');g.screenshot(path=f,omit_background=o)
    S=lambda i,w,vb='0 0 108 108':f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{w}" viewBox="{vb}" style="display:block">{i}</svg>'
    s(S(bg,432),'res/mipmap-xxxhdpi/ic_b.png',432);s(S('',432),'res/mipmap-xxxhdpi/ic_f.png',432)
    s(S(f'<clipPath id="c"><circle cx="54" cy="54" r="36"/></clipPath><g clip-path="url(#c)">{bg}</g>',192,'18 18 72 72'),'res/mipmap-xxxhdpi/ic.png',192)
    s(S('<path fill-rule="evenodd" d="M1 21 9 6l4.500 8L16 10l7 11zM9 9.500 7 13l2-.8 2 1z" fill="#fff"/>',72,'0 0 24 24'),'res/drawable-xxhdpi/fjell.png',72)
    b.close()
