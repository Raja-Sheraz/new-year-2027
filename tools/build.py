# Writes index.html (the preview page and the source of the beehiiv snippet). Run: python3 -I tools/build.py
# The whole post is pictures, so large phone text can never widen it. Every picture carries its words in alt.
import pathlib
root = pathlib.Path(__file__).resolve().parent.parent
VER = {'d': 'v3', 'm': 'v3'}  # the same in art.mjs
U = '?utm_source=newsletter&amp;utm_medium=email&amp;utm_campaign=new-year-2027'
HOME, BLOG = 'https://trvler.co/' + U, 'https://trvler.co/blog/best-places-to-celebrate-new-years-eve' + U
PREVIEW = 'May 2027 bring you beautiful journeys, unforgettable memories, new discoveries and countless reasons to explore.'
ROWS = [  # name, link, words, file type
    ('logo', HOME, 'TRVLER.CO', 'png'),
    ('intro', BLOG, 'HAPPY NEW YEAR! We&rsquo;re just getting started, and we&rsquo;re glad you&rsquo;re here. We only just took off, and having you with us from day one means the world. Here&rsquo;s to a year of new places, new stories and fresh starts for both of us.', 'png'),
    ('photo', BLOG, 'New Year fireworks over Sydney Harbour Bridge and the Opera House', 'jpg'),
    ('places', BLOG, '10 places that ring in the New Year in style. From fireworks lighting up Sydney Harbour to Madrid&rsquo;s midnight grape tradition, Dubai&rsquo;s spectacular Burj Khalifa celebrations and Rio&rsquo;s unforgettable beach parties, the world welcomes the New Year in extraordinary ways. Where would you love to celebrate?', 'png'),
    ('button', BLOG, 'FIND YOUR COUNTDOWN &rarr;', 'png'),
    ('close', HOME, 'Wherever 2027 takes you, we&rsquo;re glad to be part of your journey. With love, Team TRVLER.co', 'png')]
def rows(k, w):
    return '\n'.join(f'<a href="{u}" target="_blank" style="display:block;text-decoration:none;"><img src="img/{k}-{n}-{VER[k]}.{t}" width="{w}" alt="{a}" style="display:block;width:100%;max-width:{w}px;height:auto;border:0;margin:0 auto;font-family:Arial,Helvetica,sans-serif;font-size:16px;line-height:24px;color:#003D6F;text-align:center;"></a>' for n, u, a, t in ROWS)
HIDE = 'display:none;max-height:0;overflow:hidden;mso-hide:all;'
# Disclaimer + policy links: word for word the welcome email's (Sir, 30 Dec). Phone = picture from tools/legal.mjs
ABOUT = 'The {} Magazine is a newly launched, independent Canadian travel-media publication aspiring to inspire travellers to discover extraordinary destinations, experience different cultures and see more of the world through original stories, videos and travel ideas.'
WHY = 'You&rsquo;re receiving this email because you subscribed to The Trvler.co Magazine or requested updates from {}. Travel information may change, so please confirm important details with the relevant official provider before making plans.'
LEGAL = (ABOUT + ' ' + WHY).replace('{}', 'Trvler.co')
SITE = f'<a href="{HOME}" target="_blank" style="color:#6B7280!important;text-decoration:underline!important;font-style:normal!important;">Trvler.co</a>'
LINKS = (('privacy', 96, 'Privacy Policy', '/privacy-policy'), ('terms', 90, 'Terms of Use', '/terms-and-conditions'), ('contact', 76, 'Contact Us', '/contact'))
ALT = 'font-family:Arial,Helvetica,sans-serif;font-size:15px;line-height:22px;color:#003D6F;'
F = 'font-family:Arial,Helvetica,sans-serif;font-size:14px;line-height:22px;text-align:center;'
legal_m = (f'<div style="padding:22px 8px 24px;"><a href="{HOME}" target="_blank" style="display:block;text-decoration:none;"><img src="img/m-legal-v2.png" width="400" alt="{LEGAL}" style="display:block;width:100%;max-width:400px;height:auto;border:0;margin:0 auto 8px;{ALT}"></a><div style="font-size:0;line-height:0;text-align:center;">'
    + ''.join(f'<a href="https://trvler.co{p}{U}" target="_blank" style="display:inline-block;padding:0 6px;text-decoration:none;"><img src="img/m-link-{k}-v1.png" width="{w}" alt="{t}" style="display:block;width:{w}px;height:auto;border:0;{ALT}"></a>' for k, w, t, p in LINKS) + '</div></div>')
legal_d = (f'<div style="max-width:620px;margin:0 auto;padding:26px 8px 28px;"><div style="margin:0;{F}color:#6B7280;">{ABOUT.replace("{}", SITE)}</div><div style="margin:0;padding:14px 0 0;{F}color:#6B7280;">{WHY.replace("{}", SITE)}</div><div style="margin:0;padding:16px 0 0;{F}">'
    + '&nbsp;&nbsp;&bull;&nbsp; '.join(f'<a href="https://trvler.co{p}{U}" target="_blank" style="color:#003D6F!important;text-decoration:underline!important;font-style:normal!important;">{t.replace(" ", "&nbsp;")}</a>' for k, w, t, p in LINKS) + '</div></div>')
(root / 'index.html').write_text(f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<meta name="x-apple-disable-message-reformatting">
<meta name="color-scheme" content="light">
<meta name="supported-color-schemes" content="light">
<title>Happy New Year 2027! Wishing You a Year Full of Adventures ✨</title>
<style>
  img{{-ms-interpolation-mode:bicubic}}
  /* The phone block is the default. The desktop block shows from 600px. */
  @media only screen and (min-width:600px){{
    .dsk{{display:block!important;max-height:none!important;overflow:visible!important}}
    .mob{{display:none!important;max-height:0!important;overflow:hidden!important}}
  }}
</style>
</head>
<body style="margin:0 auto;padding:0;max-width:670px;background:#FFFFFF;">
  <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="width:100%;border-collapse:collapse;background:#FFFFFF;">
    <tr><td align="center" style="padding:0;">
      <!-- PHONE (default) -->
      <div class="mob" style="max-width:540px;margin:0 auto;">
{rows('m', 540)}
{legal_m}
      </div>
      <!-- DESKTOP + TABLET (600px and up) -->
      <!--[if !mso]><!--><div class="dsk" style="{HIDE}">
{rows('d', 670)}
{legal_d}
      </div><!--<![endif]-->
    </td></tr>
  </table>
</body>
</html>
''')
