"""Stamp a score PDF as a perusal copy.
python3 perusal_watermark.py score.pdf "Requested by" [out.pdf]
Pages are flattened to images, so the watermark can't be lifted off."""
import sys, os, math, pymupdf as fz
def main(src, who, out=None, dpi=130):
    out = out or os.path.splitext(src)[0] + ' - Perusal.pdf'
    d, o = fz.open(src), fz.open(); font = fz.Font('hebo')
    for p in d:
        W, H = p.rect.width, p.rect.height
        t = fz.open(); q = t.new_page(width=W, height=H); q.show_pdf_page(q.rect, d, p.number)
        def diag(txt, dy, frac, op):
            L = math.hypot(W, H) * frac; fs = L / font.text_length(txt, 1); c = fz.Point(W/2, H/2)
            tw = fz.TextWriter(q.rect); tw.append((W/2 - L/2, H/2 + dy + fs*.35), txt, font, fs)
            tw.write_text(q, color=(.45,.1,.1), opacity=op, morph=(c, fz.Matrix(math.degrees(math.atan2(H, W)))))
        diag('PERUSAL SCORE', 0, .78, .24)
        diag('NOT FOR PERFORMANCE', min(W, H)*.12, .5, .24)
        foot = f'Perusal copy for {who}. Not for performance, copying or distribution. Kyle Daniel Gordon, kylegordonmusic@gmail.com'
        fs = min(9, (W-40)/font.text_length(foot, 1)); y = H-8
        q.draw_rect(fz.Rect(0, y-fs-3, W, H), color=None, fill=(1,1,1), fill_opacity=.85)
        q.insert_text(((W-font.text_length(foot, fs))/2, y-1), foot, fontname='hebo', fontsize=fs, color=(.45,.1,.1))
        n = o.new_page(width=W, height=H); n.insert_image(n.rect, stream=q.get_pixmap(dpi=dpi).tobytes('jpeg', jpg_quality=80))
    o.set_metadata({'title': 'Perusal score', 'author': 'Kyle Daniel Gordon'}); o.save(out, deflate=True, garbage=3); print(out, len(o), 'pages')
if __name__ == '__main__': main(*sys.argv[1:4])
