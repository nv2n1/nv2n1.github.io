---

title: "typefortune(1)"
name: "typefortune"
section: "1"
letter: "t"
url: "/docs/linux/man/1-typefortune/"
description: "typefortune – generate a .typ file and call gtypist to run this file"
---

<p>typefortune – generate a .typ file and call gtypist to run this file</p> <h2>SYNOPSIS</h2>
<pre><code>typefortune [ Options... ]</code></pre><h2>DESCRIPTION</h2>
<p><b>typefortune</b> creates a <b>gtypist</b> lesson-file from <b>fortune</b> and runs <b>gtypist</b> on it.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b></dt> 
<dd>use D: (drill) instead of S: (speed)</dd> 
<dt><b>-s</b></dt> 
<dd>run <b>fortune</b> <b>-s</b></dd> 
<dt><b>-l</b></dt> 
<dd>run <b>fortune</b> <b>-l</b></dd> 
<dt><b>-n &lt;</b><i>count</i><b>&gt;</b></dt> 
<dd>practice <i>&lt;count&gt;</i> fortunes (default=1)</dd> 
<dt><b>-o &lt;</b><i>gtypist_options</i><b>&gt;</b></dt> 
<dd>pass options to <b>gtypist</b></dd>
</dl> <h2>EXAMPLE</h2>
<p>To practice 3 fortunes and run gtypist as --silent -e 5 --word-processor:</p>
<dl> 
 
<dd><b>typefortune -n 3 -o 'silent e,5 word-processor'</b></dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>If <b>typefortune</b> quits with the following message</p>
<dl> 
 
<dd>No fortunes found</dd>
</dl>
<p>then you are missing fortune cookies.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gtypist/">gtypist</a></b>(1), <b>fortune</b>(6)</p>
<p>The full documentation for <b>gtypist (and typefortune)</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>gtypist</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info gtypist</b></dd>
</dl>
<p>(section &quot;Using typefortune&quot;) should give you access to the complete manual.</p>
