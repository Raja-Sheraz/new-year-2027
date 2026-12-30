# Writes index.html (the preview page and the source of the beehiiv snippet). Run: python3 -I tools/build.py
# The whole post is pictures, so large phone text can never widen it. Every picture carries its words in alt.
import pathlib
root = pathlib.Path(__file__).resolve().parent.parent
VER = {'d': 'v2', 'm': 'v1'}  # the same in art.mjs
U = '?utm_source=newsletter&amp;utm_medium=email&amp;utm_campaign=new-year-2027'
HOME, BLOG = 'https://trvler.co/' + U, 'https://trvler.co/blog/best-places-to-celebrate-new-years-eve' + U
PREVIEW = 'Discover how 10 incredible destinations around the world welcome the New Year.'
ROWS = [  # name, link, words, file type
    ('logo', HOME, 'TRVLER.CO', 'png'),
    ('intro', BLOG, 'HAPPY NEW YEAR! Here&rsquo;s to another year of discovering the world together. As we welcome 2027, we want to thank you for being part of the TRVLER.co community. Every destination has a story, every journey creates a memory, and we&rsquo;re excited to share many more with you in the year ahead.', 'png'),
    ('photo', BLOG, 'New Year fireworks over Sydney Harbour Bridge and the Opera House', 'jpg'),
    ('places', BLOG, '10 places that ring in the New Year in style. From fireworks lighting up Sydney Harbour to Madrid&rsquo;s midnight grape tradition, Dubai&rsquo;s spectacular Burj Khalifa celebrations and Rio&rsquo;s unforgettable beach parties, the world welcomes the New Year in extraordinary ways. Where would you love to celebrate?', 'png'),
    ('button', BLOG, 'FIND YOUR COUNTDOWN &rarr;', 'png'),
    ('close', HOME, 'Wherever 2027 takes you, we&rsquo;re glad to be part of your journey. With love, Team TRVLER.co', 'png')]
def rows(k, w):
    return '\n'.join(f'<a href="{u}" target="_blank" style="display:block;text-decoration:none;"><img src="img/{k}-{n}-{VER[k]}.{t}" width="{w}" alt="{a}" style="display:block;width:100%;max-width:{w}px;height:auto;border:0;margin:0 auto;font-family:Arial,Helvetica,sans-serif;font-size:16px;line-height:24px;color:#003D6F;text-align:center;"></a>' for n, u, a, t in ROWS)
HIDE = 'display:none;max-height:0;overflow:hidden;mso-hide:all;'
(root / 'index.html').write_text(f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<meta name="x-apple-disable-message-reformatting">
<meta name="color-scheme" content="light">
<meta name="supported-color-schemes" content="light">
<title>2027 Is Calling. Where Will You Go?</title>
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
      </div>
      <!-- DESKTOP + TABLET (600px and up) -->
      <!--[if !mso]><!--><div class="dsk" style="{HIDE}">
{rows('d', 670)}
      </div><!--<![endif]-->
    </td></tr>
  </table>
</body>
</html>
''')
