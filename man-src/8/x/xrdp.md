---
title: "xrdp(8)"
name: "xrdp"
section: "8"
letter: "x"
url: "/docs/linux/man/8-xrdp/"
description: "xrdp – a Remote Desktop Protocol (RDP) server"
---

<p><b>xrdp</b> - a Remote Desktop Protocol (RDP) server</p>
 <h2>SYNTAX</h2>
<p><b>xrdp</b> --kill <br/> <b>xrdp</b> --help <br/> <b>xrdp</b> --version <br/> <b>xrdp</b> [--nodaemon] [--port port] [--fork] [--dump-config] [--config /path/to/xrdp.ini]</p>
 <h2>DESCRIPTION</h2>
<p><b>xrdp</b> is a Remote Desktop Protocol (RDP) Server. <br/> Unlike Windows NT/2000/2003 server, <b>xrdp</b> will not display a Windows desktop but an X window desktop to the user.</p>
<p>It can also be used as a VNC-&gt;RDP bridge.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-k</b>, <b>--kill</b></dt> 
<dd>Kill running <b>xrdp</b> daemon.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Output help information and exit.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Output version information and exit.</dd> 
<dt><b>-n</b>, <b>--nodaemon</b></dt> 
<dd>Start <b>xrdp</b> in foreground instead of starting it as a daemon.</dd> 
<dt><b>-p</b>, <b>--port</b></dt> 
<dd>Specify TCP port to listen to. This overrides <i>port</i> setting in <i>xrdp.ini</i> file.</dd> 
<dt><b>-f</b>, <b>--fork</b></dt> 
<dd>Fork a new process on a new connection. If not enabled, use a new thread for every connection. This overrides <i>fork</i> setting in <i>xrdp.ini</i> file.</dd> 
<dt><b>--dump-config</b></dt> 
<dd>Print the configuration on stdout before starting the daemon. The default is not to do this.</dd> 
<dt><b>-c</b>, <b>--config</b></dt> 
<dd>Specify a path to a different <i>xrdp.ini</i> file. This option is intended to be used primarily for testing or for unusual configurations.   </dd>
</dl> <h2>FILES</h2>
<p>/usr/sbin/xrdp <br/> /etc/xrdp/xrdp.ini <br/> /var/log/xrdp.log <br/> /var/run/xrdp.pid</p>
 <h2>AUTHORS</h2>
<p>Jay Sorg &lt;jsorg71@users.sourceforge.net&gt; <br/> Simone Fedele &lt;ilsimo@users.sourceforge.net&gt;</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-xrdp-ini/">xrdp.ini</a></b>(5), <b><a href="/docs/linux/man/8-xrdp-sesman/">xrdp-sesman</a></b>(8), <b><a href="/docs/linux/man/5-sesman-ini/">sesman.ini</a></b>(5), <b><a href="/docs/linux/man/8-xrdp-sesrun/">xrdp-sesrun</a></b>(8)</p>
<p>for more info on <b>xrdp</b> see <a href="http://www.xrdp.org/">http://www.xrdp.org/</a></p>
