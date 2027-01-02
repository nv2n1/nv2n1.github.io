---
title: "ansi2html(1)"
name: "ansi2html"
section: "1"
letter: "a"
url: "/docs/linux/man/1-ansi2html/"
description: "ansi2html – ansi to HTML converter"
---

<p>ansi2html – ansi to HTML converter</p> <h2>SYNOPSIS</h2>
<pre><code>ansi2html [-nwctl] &lt;log &gt;outfile</code></pre><h2>DESCRIPTION</h2>
<p><b>ansi2html</b> will convert the ANSI log into an HTML page, converting ANSI color codes into appropriate tags. All common colors and attributes are supported.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-n</b>, <b>--no-header</b></dt> 
<dd>Don't produce an HTML header. This allows including the log into a web page you make some other way. You are responsible for setting background color appropriately — to black or something dark in the default on-black mode, or to white/light when <b>-w</b> is used. Fancy-schmancy background images are fine as long as they are dark (or light) enough.</dd> 
<dt><b>-w</b>, <b>--white</b></dt> 
<dd>Make the background white. This is contrary to most terminals but matches most webpages. Text requested to be bolded (normally bright white) will be turned bold black, but explicit bright white <i>will not</i> be changed, becoming invisible (just like explicit black is invisible in the normal on-black mode), same as on real terminals (see <b>-c</b>).</dd> 
<dt><b>-c</b>, <b>--contrast</b></dt> 
<dd>Forbid invisible text. Whenever foreground color is same as background, it'll be turned halfway across the color space (so white and black become gray). This is inaccurate wrt real terminals, and most web users already know how to mouse-highlight &quot;spoiler&quot; text, but can be useful if you process logs that assume different white-vs-black background than you.</dd> 
<dt><b>-t</b>, <b>--title</b> <i>text</i></dt> 
<dd>Set the page title to the next argument. Mutually exclusive with <b>-n</b>.</dd> 
<dt><b>-l</b>, <b>--no-wrap</b></dt> 
<dd>Disable word-wrapping. Like text terminals, ansi2html wraps text by default, which is contrary to the usual browser default for plain text.</dd> 
<dt><b>--style</b> <i>text</i></dt> 
<dd>Injects some text into the stylesheet, obviously doesn't make any sense with <b>-n</b>. Example: <i>--style 'pre {font-family: Consolas}'</i></dd>
</dl> <h2>CAVEATS</h2>
<p>Most ANSI codes other than color codes are ignored; possibly causing misformatted output. In general, anything unfit for a hardcopy terminal won't work.</p> <h2>SEE ALSO</h2>
<p><b>ansi2txt</b>(1), <b>ttyrec2ansi</b>(1), <b>pipetty</b>(1).</p>
