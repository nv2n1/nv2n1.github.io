---
title: "sixel2png(1)"
name: "sixel2png"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sixel2png/"
description: "sixel2png – convert DEC SIXEL images into PNG format images"
---

<p>sixel2png – convert DEC SIXEL images into PNG format images</p>

 <h2>SYNOPSIS</h2>
<pre><code>sixel2png -i &lt;input sixel file&gt; -o &lt;output png file&gt;
img2sixel &lt; &lt;input sixel file&gt; &gt; &lt;output png file&gt;</code></pre><h2>DESCRIPTION</h2>
<p><i>img2sixel</i> convert DEC SIXEL images into PNG format images.</p>

 <h2>COMMAND-LINE OPTIONS</h2>
<p><i>img2sixel</i> has the following command-line options:</p>
<dl> 
<dt><b>-i</b></dt> 
<dd>Specify input file. If it is omitted or &quot;-&quot;, this command accepts SIXEL data from STDIN.</dd> 
<dt><b>-o</b></dt> 
<dd>Specify output file. If it is omitted or &quot;-&quot;, this command emit SIXEL data into STDOUT.   </dd>
</dl> <h2>SEE ALSO</h2>
<p>sixel(5) img2sixel(1)</p>

 <h2>AUTHORS</h2>
<p><i>sixel2png</i> is maintained by Hayaki Saito. We imported whole code of <i>stbiw-1.01</i>, written by Sean Barrett and its contributers, for writing PNG images,</p>

 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2014-2015 Hayaki Saito</p>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p>
 <h2>THANKS</h2>
<p>This software derives from the following implementation. <br/>
</p>
<dl> 
<dt><b>stbiw-0.92</b></dt> 
<dd>This software includes <i>stbiw-0.92</i> (stb_image_write.h), a public domain PNG/BMP/TGA writer. <br/> <b>http://nothings.org/stb/stb_image_write.h</b>   </dd>
</dl> <h2>CONTRIBUTORS</h2>
<pre>Masami HIRATA(@msmhrt)
Bruce Mitchener (@waywardmonkeys)</pre>

 <h2>BUGS</h2>
<dl> 
<dt>•</dt> 
<dd>Send bug-reports, fixes, enhancements to <b>saitoha@me.com</b>.  </dd>
</dl>
