---

title: "dzen2-gcpubar(1)"
name: "dzen2-gcpubar"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dzen2-gcpubar/"
description: "dzen2-gcpubar – graphical CPU usage meter"
---

<p>dzen2-gcpubar – graphical CPU usage meter</p> <h2>SYNOPSIS</h2>
<pre><code>dzen2-gcpubar [-i interval] [-c count] [-fg color] [-bg color] [-w pixel] [-h pixel] [-nonl]</code></pre><h2>DESCRIPTION</h2>
<p><b>gcpubar</b> is a CPU utilization meter for Linux. It relies on the existence of the /proc/stat file and generates fully graphical meters viewable with dzen.</p> <h2>OPTIONS</h2>
<p>A summary of options is included below.</p>
<dl> 
<dt><b>-i</b></dt> 
<dd>Update interval in seconds (default 1). You can use positive values less than 1 for intervals shorter than 1 second.</dd> 
<dt><b>-c</b></dt> 
<dd>Terminate after displaying argument to this option (default infinite).</dd> 
<dt><b>-fg</b></dt> 
<dd>Foreground color</dd> 
<dt><b>-bg</b></dt> 
<dd>Background color</dd> 
<dt><b>-w</b></dt> 
<dd>Width in piwels</dd> 
<dt><b>-h</b></dt> 
<dd>Height in pixels</dd> 
<dt><b>-nonl</b></dt> 
<dd>No new line, don't put '\n' at the end of the bar (default: do print '\n')</dd>
</dl> <h2>AUTHOR</h2>
<p><b>gcpubar</b> was written by Robert Manea.</p>
<p>This manual page was written by bertagaz &lt;bertagaz@ptitcanardnoir.org&gt;, for the Debian project (but may be used by others).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dzen2/">dzen2</a></b>(1), <b><a href="/docs/linux/man/1-dzen2-dbar/">dzen2-dbar</a></b>(1), <b><a href="/docs/linux/man/1-dzen2-gdbar/">dzen2-gdbar</a></b>(1), and <b><a href="/docs/linux/man/1-dzen2-textwidth/">dzen2-textwidth</a></b>(1).</p>
