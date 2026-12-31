---
title: "xrdp-sesman(8)"
name: "xrdp-sesman"
section: "8"
letter: "x"
url: "/docs/linux/man/8-xrdp-sesman/"
description: "xrdp-sesman – xrdp(8) session manager"
---

<p>xrdp-sesman – <b><a href="/docs/linux/man/8-xrdp/">xrdp</a></b>(8) session manager</p>
 <h2>SYNTAX</h2>
<p><b>xrdp-sesman</b> --kill <br/> <b>xrdp-sesman</b> --reload <br/> <b>xrdp-sesman</b> --help <br/> <b>xrdp-sesman</b> --version <br/> <b>xrdp-sesman</b> [--nodaemon] [--dump-config] [--config /path/to/sesman.ini]</p>
 <h2>DESCRIPTION</h2>
<p><b>xrdp-sesman</b> is <b><a href="/docs/linux/man/8-xrdp/">xrdp</a></b>(8) session manager. <br/> It manages user sessions by authenticating the user and starting the appropriate Xserver.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-k</b>, <b>--kill</b></dt> 
<dd>Kills running <b>xrdp-sesman</b> daemon.</dd> 
<dt><b>-r</b>, <b>--reload</b></dt> 
<dd>Reloads running <b>xrdp-sesman</b> daemon.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Output help information and exit.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Output version information and exit.</dd> 
<dt><b>-n</b>, <b>--nodaemon</b></dt> 
<dd>Starts <b>xrdp-sesman</b> in foreground instead of starting it as a daemon.</dd> 
<dt><b>--dump-config</b></dt> 
<dd>Print the configuration on stdout before starting the daemon. The default is not to do this.</dd> 
<dt><b>-c</b>, <b>--config</b></dt> 
<dd>Specify a path to a different <i>sesman.ini</i> file. This option is intended to be used primarily for testing or for unusual configurations.</dd>
</dl>

<p>If you use this option, be aware that you will have to have a <b>/etc/xrdp/sesman.ini</b> in place too, as a few elements of the system (notably <b><a href="/docs/linux/man/8-xrdp/">xrdp</a>(8)</b> and <b><a href="/docs/linux/man/8-xrdp-chansrv/">xrdp-chansrv</a>(8)</b>) will want to read it.</p> <h2>SIGNALS</h2>
<dl> 
<dt><b>SIGHUP</b></dt> 
<dd>Causes <b>xrdp-sesman</b> to reload its configuration. Needed if you're not running <b>xrdp-sesman</b> as a daemon.</dd>
</dl> <h2>FILES</h2>
<p>/usr/sbin/xrdp-sesman <br/> /usr/bin/xrdp-sesrun <br/> /etc/sysconfsubdir@/sesman.ini <br/> /var/log/xrdp-sesman.log <br/> /var/run/xrdp-sesman.pid <br/> /run/xrdp/sockdir/sesman.socket</p>
 <h2>AUTHORS</h2>
<p>Jay Sorg &lt;jsorg71@users.sourceforge.net&gt; <br/> Simone Fedele &lt;ilsimo@users.sourceforge.net&gt;</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-sesman-ini/">sesman.ini</a></b>(5), <b><a href="/docs/linux/man/8-xrdp-sesrun/">xrdp-sesrun</a></b>(8), <b><a href="/docs/linux/man/8-xrdp/">xrdp</a></b>(8), <b><a href="/docs/linux/man/5-xrdp-ini/">xrdp.ini</a></b>(5)</p>
<p>for more info on <b>xrdp</b> see <a href="http://www.xrdp.org/">http://www.xrdp.org/</a></p>
