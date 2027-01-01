---

title: "xmms2-launcher(1)"
name: "xmms2-launcher"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xmms2-launcher/"
description: "xmms2-launcher – XMMS2 daemon launcher"
---

<p>xmms2-launcher – XMMS2 daemon launcher</p> <h2>SYNOPSIS</h2>
<pre><code>xmms2-launcher [-l file] [-P file] [-v] [--] [XMMS2D_OPTION] ...
xmms2-launcher -h</code></pre><h2>DESCRIPTION</h2>
<p>XMMS2 is a redesign of the XMMS (http://legacy.xmms2.org) music player. It features a client-server model, allowing multiple (even simultaneous!) user interfaces, both textual and graphical. All common audio formats are supported using plugins. On top of this, there is a flexible media library to organise your music.</p>
<p><b>xmms2-launcher</b> starts <b><a href="/docs/linux/man/1-xmms2d/">xmms2d</a></b>(1) in the background. The main feature is that it does not exit until the IPC system of XMMS2 is available, meaning that as soon as the <b>xmms2-launcher</b> process has exited successfully <b><a href="/docs/linux/man/1-xmms2d/">xmms2d</a></b>(1) is ready to accept commands.</p> <h2>OPTIONS</h2>
<p>Unrecognized options and options occuring beyond pseudo-option <b>--</b> are passed to <b><a href="/docs/linux/man/1-xmms2d/">xmms2d</a></b>(1).</p>
<dl> 
<dt><b>-l </b><i>file</i><b>, --logfile=</b><i>file</i></dt> 
<dd>Write log to <i>file</i> instead of the default log file location.</dd> 
<dt><b>-P </b><i>file</i><b>, --pidfile=</b><i>file</i></dt> 
<dd>Write the pid of <b><a href="/docs/linux/man/1-xmms2d/">xmms2d</a></b>(1) to <i>file</i>.</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>Make xmms2-launcher verbose.</dd> 
<dt><b>-?, -h, --help</b></dt> 
<dd>Show short help information and exit.</dd> 
<dt><b>--</b></dt> 
<dd>Options beyond this marker are passed to <b><a href="/docs/linux/man/1-xmms2d/">xmms2d</a></b>(1).</dd> 
<dt><i>XMMS2D_OPTION</i></dt> 
<dd>See <b><a href="/docs/linux/man/1-xmms2d/">xmms2d</a></b>(1) for a list of options and their effect.</dd>
</dl> <h2>FILES</h2>
<p>Below <i>CACHEDIR</i> is <i>$XDG_CACHE_HOME/xmms2</i> on UNIX if the <b>XDG_CACHE_HOME</b>-environment variable is set. Otherwise it is <i>$HOME/.cache/xmms2</i> (UNIX except Darwin), or <i>$HOME/Library/xmms2/logs</i> (Darwin).</p>
<dl> 
<dt><i>CACHEDIR/xmms2d.log</i></dt> 
<dd>The default location for storing log output of <b><a href="/docs/linux/man/1-xmms2d/">xmms2d</a></b>(1).</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>XDG_CACHE_HOME</b></dt> 
<dd>The location where the XMMS2 logs are located by default.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-xmms2d/">xmms2d</a></b>(1), <b>http://xmms2.org/</b>.</p> <h2>HISTORY</h2>
<p>The XMMS2 Project was started by Tobias Rundström and Anders Waldenborg. It is developed by a small group of contributers from all over the world.</p> <h2>AUTHOR</h2>
<p>This manual page was written by Alexander Botero-Lowry &lt;alex@foxybanana.com&gt;. It was reformatted by Erik Massop &lt;e.massop@hccnet.nl&gt;.</p>
