---

title: "dzen2-dbar(1)"
name: "dzen2-dbar"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dzen2-dbar/"
description: "dzen2-dbar – simple gadget that you can use in combination with dzen to display a progressbar."
---

<p>dzen2-dbar – simple gadget that you can use in combination with dzen to display a progressbar.</p> <h2>SYNOPSIS</h2>
<pre><code>dzen2-dbar [-w characters] [-s symbol] [-min minvalue] [-max maxvalue] [-l string] [-nonl]</code></pre><h2>DESCRIPTION</h2>
<p><b>dbar</b> is an application that generates semi graphical progress meters, from some values you supply to it.</p>
<p>See the usage examples for a description of the expected input format.</p> <h2>OPTIONS</h2>
<p>A summary of options is included below.</p>
<dl> 
<dt><b>-max</b></dt> 
<dd>Value to be considered 100% (default: 100)</dd> 
<dt><b>-min</b></dt> 
<dd>Value to be considered 0% (default: 0)</dd> 
<dt><b>-w</b></dt> 
<dd>Number of charcaters to be considered 100% in the bar (default: 25 )</dd> 
<dt><b>-s</b></dt> 
<dd>Symbol represeting the percentage value in the bar (default: = )</dd> 
<dt><b>-l</b></dt> 
<dd>label to be prepended to the bar (default: '' )</dd> 
<dt><b>-nonl</b></dt> 
<dd>no new line, don't put '0 at the end of the bar (default: do print '0)</dd>
</dl> <h2>USAGE EXAMPLES</h2>
<dl> 
<dt><b>Static 0% and 100% mark or single value input:</b></dt> 

<dd>Command: echo 25 | dzen2-dbar -m 100 -l Sometext <br/> Output: Sometext 25% [====== ]</dd></dl>
<dl> 
<dt><b>If your 100% mark changes dynamically or 2-values input:</b></dt> 

<dd>Command: echo &quot;50 150&quot; | dzen2-dbar <br/> Output: 33% [======== ]</dd></dl>
<dl> 
<dt><b>If your value range is not between [0, maxval] or 3-values input:</b></dt> 

<dd>Command: echo &quot;50 -25 150&quot; | dzen2-dbar <br/> Output: 43% [=========== ]</dd></dl> <h2>AUTHOR</h2>
<p><b>Dbar</b> was written by Robert Manea.</p>
<p>This manual page was written by bertagaz &lt;bertagaz@ptitcanardnoir.org&gt;, for the Debian project (but may be used by others).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dzen2/">dzen2</a></b>(1), <b><a href="/docs/linux/man/1-dzen2-gcpubar/">dzen2-gcpubar</a></b>(1), <b><a href="/docs/linux/man/1-dzen2-gdbar/">dzen2-gdbar</a></b>(1), and <b><a href="/docs/linux/man/1-dzen2-textwidth/">dzen2-textwidth</a></b>(1).</p>
