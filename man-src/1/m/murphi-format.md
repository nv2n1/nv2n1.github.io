---
title: "murphi-format(1)"
name: "murphi-format"
section: "1"
letter: "m"
url: "/docs/linux/man/1-murphi-format/"
description: "murphi-format – reformat Murphi models"
---

<p>murphi-format – reformat Murphi models</p> <h2>SYNOPSIS</h2>
<pre><code>murphi-format options [FILE]</code></pre><h2>DESCRIPTION</h2>
<p><b>murphi-format</b> is a utility bundled with the Rumur model checker. It can be used to reflow the text of a Murphi model into a consistent indentation style.</p>
<p><b>murphi-format</b> intentionally has very few options. It aims to settle style debates by simply mandating a universally disliked format.</p>
<p>No line length limit is applied. The content within comments is not reflowed. If your input contains long expressions, these will appear as long lines in the output. The intention behind this choice is to encourage users to outline long expressions into functions.</p>
<p>See <b>rumur(1)</b> for more information about Rumur or Murphi.</p> <h2>OPTIONS</h2>
<p><b>--debug</b> or <b>-d</b></p>
<p>Enable debug mode. This produces some extra output intended for developers who are debugging <b>murphi-format</b> itself.</p>
<p><b>--help</b> or 0fR</p>
<p>Show this documentation.</p>
<p><b>--in-place</b> or <b>-i</b></p>
<p>Write the output of reformatting back into the same path as the source. This is only valid when one or more paths are given; it cannot be used when reformatting <b>stdin</b>.</p>
<p><b>--output=</b><i>FILE</i> or <b>-o</b> <i>FILE</i></p>
<p>Write output to the given path. By default, output is written to <b>stdout</b>.</p>
<p><b>--tab=</b><i>STRING</i> or <b>-t</b> <i>STRING</i></p>
<p>Text to use as one tab worth of indentation. By default, this is two spaces.</p>
<p><b>--version</b></p>
<p>Print <b>murphi-format</b> version and then exit.</p> <h2>NOTES</h2>
<p>To disable formatting for a specific section of code, special comments are recognised:</p>
 <pre>rule begin
	x := y;
	y := z;
	-- murphi-format: off
	z := w; w := x;
	-- murphi-format: on
end;</pre> <p>Code between the <b>murphi-format: off</b> and <b>murphi-format: on</b> comments will be preserved as-is. Note that these must be line comments, not multi‐line comments. Additionally they must have the exact spacing shown, not arbitrary white space between e.g. the <b>:</b> and <b>off</b>.</p> <h2>SEE ALSO</h2>
<p>rumur(1)</p> <h2>AUTHOR</h2>
<p>All comments, questions and complaints should be directed to Matthew Fernandez &lt;matthew.fernandez@gmail.com&gt;.</p> <h2>LICENSE</h2>
<p>This is free and unencumbered software released into the public domain.</p>
<p>Anyone is free to copy, modify, publish, use, compile, sell, or distribute this software, either in source code form or as a compiled binary, for any purpose, commercial or non-commercial, and by any means.</p>
<p>In jurisdictions that recognize copyright laws, the author or authors of this software dedicate any and all copyright interest in the software to the public domain. We make this dedication for the benefit of the public at large and to the detriment of our heirs and successors. We intend this dedication to be an overt act of relinquishment in perpetuity of all present and future rights to this software under copyright law.</p>
<p>THE SOFTWARE IS PROVIDED “AS IS”, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p>
<p>For more information, please refer to &lt;http://unlicense.org&gt;</p>
