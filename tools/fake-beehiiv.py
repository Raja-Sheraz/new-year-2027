import sys,re
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
R='/Users/rsk/RSK/Iplex project/Project/beehiiv-guide/Beehiv guide/new-year-2027/'
def build(name,snippet,css,width=560,note=''):
    head="""body{margin:0;padding:0;min-width:100%!important}table.mso{width:100%;border-collapse:collapse;padding:0;table-layout:fixed}img{border:0;outline:none}
.w p{font-size:12px;line-height:15px}p{padding:12px 0;font-size:16px}
@media only screen and (max-width:667px){.aa,.w100pc{width:100%!important}.mob-stack{width:100%!important;display:block!important}.mob-w-full{width:100%!important}.bodyWrapper{padding:0 4px!important}}
@media screen and (max-width:480px){u + .a .gg{width:100vw!important}}"""
    T='<table role="none" width="100%" border="0" cellspacing="0" cellpadding="0" align="center">'
    html=f"""<!DOCTYPE html><html><head><meta http-equiv="Content-Type" content="text/html; charset=utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><style>{head}</style><style>{css}</style></head>
<body class="a" style="margin:0px auto;padding:0px;word-wrap:normal;word-spacing:normal;background-color:#FFFFFF;"><div role="article"><table role="none" width="100%" border="0" cellspacing="0" align="center" cellpadding="0" class="gg"><tr><td align="center" valign="top">
<table role="none" width="{width}" border="0" cellspacing="0" cellpadding="0" class="aa" style="width:{width}px;table-layout:fixed;"><tr><td class="bodyWrapper" align="center" valign="top" style="padding:0px;">
{T}<tr><td align="center" valign="top" class="c">{T}<tr><td style="padding:0"><div style="padding:0">{T}<tr><td height="1"></td></tr></table></div></td></tr>
<tr><td align="center">{T}<tr><td style="padding:4px 0px;">{snippet}</td></tr></table></td></tr></table></td></tr>
<tr><td align="center">{T}<tr><td class="b" align="center" style="padding:0">{T}<tr><td align="left" class="w" style="padding:24px 40px 0px;"><p>logo</p></td></tr><tr><td align="left" class="w" style="padding:0px 40px 24px;"><p>&copy; 2026 The Trvler.co Magazine</p><p><a href="#">2150 Winston Park Dr Unit 203</a>, PMB# 3074<br>Oakville , Ontario L6H 5V1, Canada</p><p><a href="#">Unsubscribe</a></p><table role="none" border="0" cellspacing="0" cellpadding="0" align="left"><tr><td align="center" style="padding:8px 16px;border:1px solid #ccc"><a href="#" style="font-size:16px"><img width="14" style="width:14px;max-width:14px"><span style="padding-left:11px">Powered by beehiiv</span></a></td></tr></table></td></tr></table></td></tr></table></td></tr></table>
</td></tr></table></td></tr></table></div></body></html>"""
    m=MIMEMultipart('alternative');m['Subject']=name;m['From']='Test <a@example.com>';m['To']='b@example.com';m['Date']='Wed, 30 Dec 2026 17:26:00 +0500'
    m.attach(MIMEText('x','plain','utf-8'));m.attach(MIMEText(html,'html','utf-8'))
    open(name+'.eml','w').write(m.as_string())
if __name__=='__main__':
    build('ny',open(R+'beehiiv-snippet.html').read(),open(R+'beehiiv-header-css.html').read())
