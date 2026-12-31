---

title: "xrestop(1)"
name: "xrestop"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xrestop/"
description: "xrestop – monitor server resources used by X11 clients"
---

<p>xrestop – monitor server resources used by X11 clients</p> <h2>SYNOPSIS</h2>
<pre><code>xrestop --help
xrestop [ --display display ] [ --batch ] [ --delay-time seconds ] [ --max-samples count ]</code></pre><h2>DESCRIPTION</h2>
<p>Xrestop uses the X-Resource extension to provide 'top'-like statistics of each connected X11 client's server-side resource usage. It is intended as a developer tool to aid more efficient server resource usage and debug server-side resource leakage.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b>, <b>-h</b></dt> 
<dd>Show usage and exit.</dd> 
<dt><b>--version</b>, <b>-V</b></dt> 
<dd>Print version and exit.</dd> 
<dt><b>--display, -d</b> &lt;display&gt;</dt> 
<dd>Specify X11 display to monitor.</dd> 
<dt><b>--delay-time, -t</b> &lt;seconds&gt;</dt> 
<dd>Time in seconds between taking samples. Default is 2 seconds.</dd> 
<dt><b>--batch, -b</b></dt> 
<dd>Run in batch mode. Slightly more detailed information is streamed to stdout rather than the usual curses interface. This mode is intended for debugging a single client with something like <br/> xrestop -b | grep -A 15 appname</dd> 
<dt><b>--max-samples, -m</b> &lt;count&gt;</dt> 
<dd>Specify number of times to gather and display results. Default is continuous, which can be set with 0 (zero).</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-x/">X</a></b>(7), <b><a href="/docs/linux/man/1-top/">top</a></b>(1)<b>.</b></p> <h2>BUGS</h2>
<p>The X-Resource extension may not be 100% accurate.</p> <h2>AUTHOR</h2>
<p><b>xrestop</b> was written by Matthew Allum &lt;mallum@handhelds.org&gt;.</p>
