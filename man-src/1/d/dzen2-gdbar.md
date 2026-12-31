---

title: "dzen2-gdbar(1)"
name: "dzen2-gdbar"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dzen2-gdbar/"
description: "dzen2-gdbar – generates fully graphical progress meters"
---

<p>dzen2-gdbar – generates fully graphical progress meters</p> <h2>SYNOPSIS</h2>
<pre><code>dzen2-gdbar [-w characters] [-s symbol] [-fg color] [-bg color] [-min minvalue] [-max maxvalue] [-l string] [-nonl] [-o]</code></pre><h2>DESCRIPTION</h2>
<p><b>gdbar</b> application that generates fully graphical progress meters, from some values you supply to it.</p>
<p>It has the same input semantics as dbar (see <b>dbar (1)</b> . In contrast to dbar, gdbar draws fully graphical meters which are only useful in combination with dzen.</p>
<p>See the usage examples for a description of the expected input format.</p> <h2>OPTIONS</h2>
<p>A summary of options is included below.</p>
<dl> 
<dt><b>-max</b></dt> 
<dd>Value to be considered 100% (default: 100)</dd> 
<dt><b>-min</b></dt> 
<dd>Value to be considered 0% (default: 0)</dd> 
<dt><b>-fg</b></dt> 
<dd>Foreground color. (default white)</dd> 
<dt><b>-bg</b></dt> 
<dd>Bacground color (default darkgrey)</dd> 
<dt><b>-w</b></dt> 
<dd>Size in pixels to be considered 100% in the bar (default: 80 )</dd> 
<dt><b>-h</b></dt> 
<dd>Bar height.</dd> 
<dt><b>-l</b></dt> 
<dd>label to be prepended to the bar (default: '' )</dd> 
<dt><b>-o</b></dt> 
<dd>Draw conky style meters.</dd> 
<dt><b>-nonl</b></dt> 
<dd>no new line, don't put '0 at the end of the bar (default: do print '0)  </dd>
</dl> <h2>AUTHOR</h2>
<p><b>Dbar</b> was written by Robert Manea.</p>
<p>This manual page was written by bertagaz &lt;bertagaz@ptitcanardnoir.org&gt;, for the Debian project (but may be used by others).</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dzen2/">dzen2</a></b>(1), <b><a href="/docs/linux/man/1-dzen2-dbar/">dzen2-dbar</a></b>(1), <b><a href="/docs/linux/man/1-dzen2-gcpubar/">dzen2-gcpubar</a></b>(1), and <b><a href="/docs/linux/man/1-dzen2-textwidth/">dzen2-textwidth</a></b>(1).</p>
