---
title: "pod2thread(1)"
name: "pod2thread"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pod2thread/"
description: "pod2thread – Convert POD data to the HTML macro language thread."
---

<p>pod2thread – Convert POD data to the HTML macro language thread.</p> <h2>SYNOPSIS</h2>
<pre><code>pod2thread [-chn] [-s style] [-t title]
[input [output]]</code></pre><h2>DESCRIPTION</h2>
<p><b>pod2thread</b> is a front-end for Pod::Thread. It uses that module to generate thread source from POD source.</p>
<p><i>input</i> is the file to read for POD source (the POD can be embedded in code). If <i>input</i> isn't given, it defaults to STDIN. <i>output</i>, if given, is the file to which to write the thread output. If <i>output</i> isn't given, the output is written to STDOUT.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b>, <b>--contents</b></dt> 
<dd>Generate a table of contents as the first section of the resulting thread file, with links to each top-level heading.</dd> 
<dt><b>-n</b>, <b>--navbar</b></dt> 
<dd>Generate a navigation bar at the top of the resulting thread file, with links to each top-level heading.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print out usage information and exit.</dd> 
<dt><b>-s</b> <i>style</i>, <b>--style</b>=<i>style</i></dt> 
<dd>In the generated thread source, include a reference to the style sheet <i>style</i>. If this option is not given, no style sheet reference will be included.</dd> 
<dt><b>-t</b> <i>title</i>, <b>--title</b>=<i>title</i></dt> 
<dd>Use <i>title</i> as the title of the page rather than looking for a NAME section in the POD document.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>If <b>pod2thread</b> fails with errors, see Pod::Thread and Pod::Simple for information about what those errors might mean. Internally, it can also produce the following diagnostic:</p>
<dl> 
<dt>Unknown option: %s</dt> 
<dd>(F) An unknown command line option was given.</dd>
</dl>
<p>In addition, other Getopt::Long error messages may result from invalid command-line options.</p> <h2>AUTHOR</h2>
<p>Russ Allbery &lt;rra@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2002, 2013, 2021 Russ Allbery &lt;rra@cpan.org&gt;</p>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p> <h2>SEE ALSO</h2>
<p>Pod::Simple, Pod::Thread</p>
<p>This program is part of the Pod-Thread distribution. The current version of Pod-Thread is available from CPAN, or directly from its web site at &lt;https://www.eyrie.org/~eagle/software/pod-thread/&gt;.</p>
