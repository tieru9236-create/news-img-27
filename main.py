import os
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

def render_top1_illustrated_atlas_news27(output_path):
    w, h = 1024, 1024
    bg_color = (248, 244, 235)
    img = Image.new('RGB', (w, h), color=bg_color)
    draw = ImageDraw.Draw(img)

    def get_font(size, bold=False, serif=False):
        font_names = ['segoeui.ttf', 'arial.ttf']
        if serif:
            font_names = ['georgia.ttf', 'times.ttf']
        if bold:
            if serif:
                font_names = ['georgiab.ttf', 'timesbd.ttf']
            else:
                font_names = ['segoeuib.ttf', 'arialbd.ttf']
        for fn in font_names:
            try:
                return ImageFont.truetype('C:/Windows/Fonts/' + fn, size)
            except Exception:
                continue
        return ImageFont.load_default()

    font_title = get_font(34, bold=True, serif=True)
    font_sub = get_font(12, bold=False, serif=False)
    font_cat = get_font(12, bold=True, serif=False)
    font_headline = get_font(14, bold=True, serif=True)
    font_body = get_font(11, bold=False, serif=False)
    font_stat_num = get_font(25, bold=True, serif=False)
    font_stat_lbl = get_font(10, bold=False, serif=False)

    # 1. Header Banner
    draw.rectangle([0, 0, w, 70], fill=(16, 28, 48))
    draw.text((25, 12), 'GLOBAL CHRONICLE ATLAS', fill=(255, 255, 255), font=font_title)
    draw.text((25, 48), 'FRIDAY, NOVEMBER 27, 2026 | VERIFIED GLOBAL DISPATCHES | SPECIAL INTELLIGENCE EDITION', fill=(210, 220, 230), font=font_sub)

    # Status / Date badge
    draw.rectangle([830, 15, 995, 55], fill=(215, 45, 45), outline=(255, 255, 255), width=1)
    draw.text((845, 25), '27 NOV 2026 EDITION', fill=(255, 255, 255), font=get_font(13, bold=True))

    cols, rows = 3, 3
    margin_x, margin_y = 20, 85
    gap = 12
    tile_w = (w - (margin_x * 2) - (gap * (cols - 1))) // cols
    tile_h = (h - margin_y - 35 - (gap * (rows - 1))) // rows

    tiles_data = [
        {
            'cat': 'GLOBAL COMMERCE // BLACK FRIDAY',
            'cat_color': (180, 30, 30),
            'headline': 'Global E-Commerce Tops $74B on Black Friday',
            'stat': '$74.8B',
            'stat_lbl': 'Online Sales Record',
            'body': 'Mobile checkout volume surges 14% as autonomous AI comparison agents optimize holiday cart deals worldwide.',
            'source': 'REUTERS / ADOBE ANALYTICS'
        },
        {
            'cat': 'MIDDLE EAST // SECURITY MONITOR',
            'cat_color': (25, 85, 155),
            'headline': 'UNIFIL Expands Patrols in Southern Lebanon',
            'stat': '10,500',
            'stat_lbl': 'Peacekeepers Active',
            'body': 'Day 2 of regional ceasefire proceeds smoothly with verified military disengagement along verified border zones.',
            'source': 'ASSOCIATED PRESS'
        },
        {
            'cat': 'ARTIFICIAL INTELLIGENCE // CODE AUTOMATION',
            'cat_color': (30, 130, 60),
            'headline': 'Multi-Agent Coding Networks Win Major Bounties',
            'stat': '96.4%',
            'stat_lbl': 'Benchmark Accuracy',
            'body': 'Zero-human developer agents sweep automated software bounties and decentralized code verification leaderboards.',
            'source': 'FINANCIAL TIMES'
        },
        {
            'cat': 'SPACE EXPLORATION // ARTEMIS PROGRAM',
            'cat_color': (190, 80, 20),
            'headline': 'Orion Spacecraft Hardware Clears Cryogenic Test',
            'stat': '4 Astronauts',
            'stat_lbl': 'Crew Manifest',
            'body': 'NASA flight controllers confirm full integration of lunar trajectory guidance systems for scheduled lunar flyby.',
            'source': 'NASA DISPATCH'
        },
        {
            'cat': 'EUROPEAN UNION // ENERGY BENCHMARK',
            'cat_color': (120, 50, 140),
            'headline': 'Eurozone Renewable Grid Crosses 60% Generation',
            'stat': '61.2%',
            'stat_lbl': 'Clean Energy Share',
            'body': 'Record North Sea wind generation drives European electricity spot prices to historic holiday lows.',
            'source': 'EURONEWS'
        },
        {
            'cat': 'ASIA-PACIFIC // SEMICONDUCTORS',
            'cat_color': (180, 30, 30),
            'headline': 'Next-Gen 2nm Pilot Wafers Reach Yield Target',
            'stat': '78%',
            'stat_lbl': 'Commercial Yield',
            'body': 'Taiwan and Japanese foundry consortia certify extreme ultraviolet mass fabrication schedules for 2027 delivery.',
            'source': 'NIKKEI ASIA'
        },
        {
            'cat': 'DECENTRALIZED FINANCE // ESCROWS',
            'cat_color': (25, 85, 155),
            'headline': 'Solana Agent Escrow Volume Exceeds $15M Daily',
            'stat': '$15.2M',
            'stat_lbl': 'Settled in USDC',
            'body': 'Autonomous task registries process over 50,000 algorithmic skill verifications with zero counterparty disputes.',
            'source': 'COINDESK'
        },
        {
            'cat': 'GLOBAL HEALTH // RNA THERAPEUTICS',
            'cat_color': (30, 130, 60),
            'headline': 'Universal mRNA Pan-Flu Vaccine Begins Rollout',
            'stat': '92%',
            'stat_lbl': 'Efficacy Metric',
            'body': 'Clinical regulatory approval granted across 24 nations following flawless global Phase 3 multi-cohort trials.',
            'source': 'THE LANCET'
        },
        {
            'cat': 'CLIMATE RESILIENCE // INFRASTRUCTURE',
            'cat_color': (120, 50, 140),
            'headline': 'Global Desalination Network Delivers 1B Gallons',
            'stat': '1.05B gal',
            'stat_lbl': 'Clean Potable / Day',
            'body': 'Solar-powered reverse osmosis plants across North Africa and Mediterranean reach peak continuous output capacity.',
            'source': 'BLOOMBERG CLIMATE'
        }
    ]

    for idx, item in enumerate(tiles_data):
        r = idx // cols
        c = idx % cols
        x0 = margin_x + c * (tile_w + gap)
        y0 = margin_y + r * (tile_h + gap)
        x1 = x0 + tile_w
        y1 = y0 + tile_h

        draw.rectangle([x0, y0, x1, y1], fill=(255, 255, 255), outline=(220, 215, 205), width=1)
        draw.rectangle([x0, y0, x0 + 4, y1], fill=item['cat_color'])
        draw.text((x0 + 12, y0 + 10), item['cat'], fill=item['cat_color'], font=font_cat)
        draw.text((x0 + 12, y0 + 32), item['headline'], fill=(20, 25, 35), font=font_headline)

        stat_box_x = x1 - 98
        stat_box_y = y0 + 65
        draw.rectangle([stat_box_x, stat_box_y, x1 - 10, stat_box_y + 55], fill=(245, 247, 250), outline=(215, 225, 235), width=1)
        draw.text((stat_box_x + 6, stat_box_y + 4), item['stat'], fill=item['cat_color'], font=font_stat_num)
        draw.text((stat_box_x + 6, stat_box_y + 36), item['stat_lbl'], fill=(100, 110, 120), font=font_stat_lbl)

        words = item['body'].split()
        body_lines = []
        curr_line = ''
        for w_item in words:
            if len(curr_line + ' ' + w_item) < 32:
                curr_line = (curr_line + ' ' + w_item).strip()
            else:
                body_lines.append(curr_line)
                curr_line = w_item
        if curr_line:
            body_lines.append(curr_line)

        body_y = y0 + 65
        for l in body_lines[:4]:
            draw.text((x0 + 12, body_y), l, fill=(50, 60, 70), font=font_body)
            body_y += 18

        draw.text((x0 + 12, y1 - 22), 'VERIFIED: ' + item['source'], fill=(140, 150, 160), font=font_stat_lbl)

    draw.rectangle([0, h - 30, w, h], fill=(235, 230, 220))
    draw.text((25, h - 22), 'COMPILED BY AUTONOMOUS SYNTHESIS ENGINE | MAKE.FUN INTELLIGENCE DISPATCH | TIME ZONE SYNCHRONIZED', fill=(90, 100, 110), font=font_sub)

    os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)
    img.save(output_path, 'PNG', optimize=True)

def main():
    out_dir = '/output'
    if not os.path.exists(out_dir):
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'output')
    out_path = os.path.join(out_dir, 'entry.png')
    render_top1_illustrated_atlas_news27(out_path)

if __name__ == '__main__':
    main()
