---
title: "make_encmap(1)"
name: "make_encmap"
section: "1"
letter: "m"
url: "/docs/linux/man/1-make_encmap/"
description: "make_encmap – create an XML representation from an Unicode mapping file"
---

<p>make_encmap – create an XML representation from an Unicode mapping file</p> <h2>SYNOPSIS</h2>
<pre><code>    make_encmap &lt;name&gt; &lt;file&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>make_encmap</b> creates a XML encmap file with a given name from an Unicode mapping file, received e.g. from &lt;ftp://ftp.unicode.org&gt;. The result by default is output to <i>stdout</i>.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt>&lt;name&gt;</dt> 
<dd>The name to set in the XML encmap file created.</dd> 
<dt>&lt;file&gt;</dt> 
<dd>The Unicode mapping file to create the XML encmap file from.</dd>
</dl> <h2>OPTIONS</h2>
<p><i>None</i>.</p> <h2>EXAMPLES</h2>
<p>The following example shows the usage of <b>make_encmap</b> for the ISO/IEC 8859-15 table.</p>

<pre>    wget ftp://ftp.unicode.org/Public/MAPPINGS/ISO8859/8859-15.TXT
    make_encmap 8859-15 8859-15.TXT E&lt;gt&gt; 8859-15.encmap
</pre> <h2>EXIT STATUS</h2>
<pre>    0   The script exited normally.
    2   Invalid command-line arguments.
    &gt;2  An error occurred.
</pre> <h2>KNOWN BUGS</h2>
<p><i>None</i>.</p> <h2>SEE ALSO</h2>
<p><b>compile_encoding</b>(1p), <b>XML::Encoding</b>(3pm).</p> <h2>AUTHOR</h2>
<p>Clark Cooper &lt;coopercc@netheaven.com &lt;mailto:coopercc@netheaven.com&gt;&gt;.</p>
<p>Steve Hay &lt;shay@cpan.org &lt;mailto:shay@cpan.org&gt;&gt; is now maintaining XML::Encoding as of version 2.00.</p>
<p>This manual page was written by Daniel Leidert &lt;daniel.leidert@wgdd.de &lt;mailto:daniel.leidert@wgdd.de&gt;&gt; for the Debian project (but may be used by others).</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1998 Clark Cooper. All rights reserved. Copyright (C) 2008-2009, 2014 Steve Hay. All rights reserved.</p> <h2>LICENCE</h2>
<p>This script is free software; you can redistribute it and/or modify it under the same terms as Perl itself, i.e. under the terms of either the GNU General Public License or the Artistic License, as specified in the <i>LICENCE</i> file.</p> <h2>VERSION</h2>
<p>Version 2.11</p> <h2>DATE</h2>
<p>08 Dec 2020</p> <h2>HISTORY</h2>
<p>See the <i>Changes</i> file.</p>
