---
title: "compile_encoding(1)"
name: "compile_encoding"
section: "1"
letter: "c"
url: "/docs/linux/man/1-compile_encoding/"
description: "compile_encoding – compile XML encmap into a binary encoded file for XML::Parser"
---

<p>compile_encoding – compile XML encmap into a binary encoded file for XML::Parser</p> <h2>SYNOPSIS</h2>
<pre><code>    compile_encoding [-h] [-o &lt;output_file&gt;] &lt;input_file&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>compile_encoding</b> compiles an input XML encmap file into a binary encoded file usable by XML::Parser.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt>&lt;input_file&gt;</dt> 
<dd>The XML encmap file to compile.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-o &lt;output_file&gt;</b></dt> 
<dd>Put compiled binary into given output file. By default, a file that has the same basename as the input file, but with an extension of <i>.enc</i> is output.</dd> 
<dt><b>-h</b></dt> 
<dd>Print usage information.</dd>
</dl> <h2>EXIT STATUS</h2>
<pre>    0   The script exited normally.
    1   The script exited after printing the help.
    2   Invalid command-line arguments.
    &gt;2  An error occurred.
</pre> <h2>KNOWN BUGS</h2>
<p><i>None</i>.</p> <h2>SEE ALSO</h2>
<p><b>make_encmap</b>(1p), <b>XML::Encoding</b>(3pm), <b>XML::Parser</b>(3pm).</p> <h2>AUTHOR</h2>
<p>Clark Cooper &lt;coopercc@netheaven.com &lt;mailto:coopercc@netheaven.com&gt;&gt;.</p>
<p>Steve Hay &lt;shay@cpan.org &lt;mailto:shay@cpan.org&gt;&gt; is now maintaining XML::Encoding as of version 2.00.</p>
<p>This manual page was written by Daniel Leidert &lt;daniel.leidert@wgdd.de &lt;mailto:daniel.leidert@wgdd.de&gt;&gt; for the Debian project (but may be used by others).</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1998 Clark Cooper. All rights reserved. Copyright (C) 2007-2008, 2014 Steve Hay. All rights reserved.</p> <h2>LICENCE</h2>
<p>This script is free software; you can redistribute it and/or modify it under the same terms as Perl itself, i.e. under the terms of either the GNU General Public License or the Artistic License, as specified in the <i>LICENCE</i> file.</p> <h2>VERSION</h2>
<p>Version 2.11</p> <h2>DATE</h2>
<p>08 Dec 2020</p> <h2>HISTORY</h2>
<p>See the <i>Changes</i> file.</p>
