---
title: "rd2(1)"
name: "rd2"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rd2/"
description: "rd2 – converter from RD to other mark-up language."
---

<p>rd2 – converter from RD to other mark-up language.</p> <h2>SYNOPSIS</h2>
<pre><code>    rd2 [-r &lt;visitor&gt;] [options] &lt;file&gt;</code></pre><h2>DESCRIPTION</h2>
<p>rd2 inputs from &lt;file&gt; and outputs into <b>STDOUT</b>. you can choose &lt;visitor&gt; to select output format. For example, use &quot;rd/rd2html-lib.rb&quot; to translate it into HTML, and &quot;rd/rd2man-lib.rb&quot; to tranlate it into roff with man macros.</p> <h2>OPTIONS</h2>
<p>please read output of</p>
<pre>    % rd2 --help</pre>
<p>and</p>
<pre>    % rd2 -r rd/rd2html-lib.rb --help</pre> <h2>FILES</h2>
<dl> 
 
<dd><b>•</b> ~/.rd2rc - User configration file.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-ruby/">ruby</a>(1)</p>
