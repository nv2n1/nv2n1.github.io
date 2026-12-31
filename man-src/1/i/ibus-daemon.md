---

title: "ibus-daemon(1)"
name: "ibus-daemon"
section: "1"
letter: "i"
url: "/docs/linux/man/1-ibus-daemon/"
description: "ibus-daemon – daemon program for ibus"
---

<p><b>ibus-daemon</b> - daemon program for ibus</p>
 <h2>SYNOPSIS</h2>
<pre><code>ibus-daemon [OPTION]...</code></pre><h2>DESCRIPTION</h2>
<p>IBus is an Intelligent Input Bus. It is a new input framework for Linux OS. It provides full featured and user friendly input method user interface. It also may help developers to develop input method easily.</p>

<p><b>ibus-daemon</b> is a daemon program for ibus and it is also a start up program for users to activate ibus daemon, engines and panel.</p>
 <h3>Help Options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show help options  </dd>
</dl> <h3>Application Options:</h3>
<dl> 
<dt><b>-d</b>, <b>--daemonize</b></dt> 
<dd>run ibus as background process.</dd> 
<dt><b>-s</b>, <b>--single</b></dt> 
<dd>do not execute panel and config module.</dd> 
<dt><b>-x</b>, <b>--xim</b></dt> 
<dd>execute ibus XIM server.</dd> 
<dt><b>-n</b>, <b>--desktop</b>=<i>name</i></dt> 
<dd>specify the name of desktop session. [default=gnome]</dd> 
<dt><b>-p</b>, <b>--panel</b>=<i>cmdline</i></dt> 
<dd>specify the cmdline of panel program.</dd> 
<dt><b>-c</b>, <b>--config</b>=<i>cmdline</i></dt> 
<dd>specify the cmdline of config program.</dd> 
<dt><b>-a</b>, <b>--address</b>=<i>address</i></dt> 
<dd>specify the address of ibus daemon.</dd> 
<dt><b>-r</b>, <b>--replace</b></dt> 
<dd>if there is an old ibus-daemon is running, it will be replaced.</dd> 
<dt><b>-t</b>, <b>--cache</b>=<i>mode</i> [default is auto]</dt> 
<dd>force to re-scan components, and re-create registry cache. auto, refresh, none is available.</dd> 
<dt><b>-o</b>, <b>--timeout</b>=<i>timeout</i> [default is 2000]</dt> 
<dd>dbus reply timeout in milliseconds.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>verbose.  </dd>
</dl> <h2>BUGS</h2>
<p>If you find a bug, please report it at https://github.com/ibus/ibus/issues</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ibus/">ibus</a></b>(1)</p>
