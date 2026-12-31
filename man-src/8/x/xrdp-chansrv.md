---
title: "xrdp-chansrv(8)"
name: "xrdp-chansrv"
section: "8"
letter: "x"
url: "/docs/linux/man/8-xrdp-chansrv/"
description: "xrdp-chansrv – xrdp channel server"
---

<p><b>xrdp-chansrv</b> - <b>xrdp</b> channel server</p>
 <h2>SYNTAX</h2>
<p><b>xrdp-chansrv</b></p>
 <h2>DESCRIPTION</h2>
<p><b>xrdp-chansrv</b> is the <b><a href="/docs/linux/man/8-xrdp/">xrdp</a></b>(8) channel server, which manages the Remote Desktop Protocol (RDP) sub-channels.</p>
<p>This program is only forked internally by <b><a href="/docs/linux/man/8-xrdp-sesman/">xrdp-sesman</a></b>(8).</p>
<p>Currently <b>xrdp-chansrv</b> knows about the following channels:</p> <dl> 
<dt><b>cliprdr</b></dt> 
<dd>Clipboard Redirection</dd> 
<dt><b>rdpsnd</b></dt> 
<dd>Remote Desktop Protocol Sound</dd> 
<dt><b>rdpdr</b></dt> 
<dd>Remote Desktop Protocol Device Redirection</dd> 
<dt><b>rail</b></dt> 
<dd>Remote Applications Integrated Locally</dd> 
<dt><b>drdynvc</b></dt> 
<dd>Dynamic Virtual Channel</dd>
</dl>  <h2>ENVIRONMENT</h2>
<dl> 
<dt><i>CHANSRV_LOG_PATH</i></dt> 
<dd>Path to the location where the log file is stored. If not specified, $<b>XDG_DATA_HOME/xrdp</b> or <b>$HOME/.local/share/xrdp</b> is used instead.</dd> 
<dt><i>DISPLAY</i></dt> 
<dd>X11 display number. Must be specified.  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/etc/xrdp/sesman.ini</i></dt> 
<dd>Contains some settings for this program.</dd> 
<dt><i>/run/xrdp/sockdir/xrdp_chansrv_socket_*</i></dt> 
<dd>UNIX socket used by external programs to implement channels.</dd> 
<dt><i>/run/xrdp/sockdir/xrdp_api_*</i></dt> 
<dd>UNIX socket used by <b>xrdp-chansrv</b> to communicate with <b>xrdp-sesman</b>.</dd> 
<dt><i>xrdp-chansrv.%s.log</i></dt> 
<dd>Log file used by <b><a href="/docs/linux/man/8-xrdp-chansrv/">xrdp-chansrv</a></b>(8). <b>%s</b> is display number. See the description of <b>CHANSRV_LOG_PATH</b> above for the file's location.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-xrdp-sesman/">xrdp-sesman</a></b>(8), <b><a href="/docs/linux/man/5-sesman-ini/">sesman.ini</a></b>(5).</p>
<p>For more info on <b>xrdp</b> see <a href="http://www.xrdp.org/">http://www.xrdp.org/</a></p>
