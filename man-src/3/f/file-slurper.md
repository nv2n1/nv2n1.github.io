---
title: "File::Slurper(3)"
name: "file-slurper"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-slurper/"
description: "File::Slurper – A simple, sane and efficient module to slurp a file"
---

<p>File::Slurper – A simple, sane and efficient module to slurp a file</p> <h2>VERSION</h2>
<p>version 0.014</p> <h2>SYNOPSIS</h2>
<pre><code> use File::Slurper 'read_text';
 my $content = read_text($filename);</code></pre><h2>DESCRIPTION</h2>
<p>This module provides functions for fast and correct slurping and spewing. All functions are optionally exported. All functions throw exceptions on errors, write functions don't return any meaningful value.</p> <h2>FUNCTIONS</h2> <h3>read_text($filename, $encoding, $crlf)</h3>
<p>Reads file $filename into a scalar and decodes it from $encoding (which defaults to UTF-8). If $crlf is true, crlf translation is performed. The default for this argument is off. The special value 'auto' will set it to a platform specific default value.</p> <h3>read_binary($filename)</h3>
<p>Reads file $filename into a scalar without any decoding or transformation.</p> <h3>read_lines($filename, $encoding, $crlf, $skip_chomp)</h3>
<p>Reads file $filename into a list/array line-by-line, after decoding from $encoding, optional crlf translation and chomping. It will always use newline as separator.</p> <h3>write_text($filename, $content, $encoding, $crlf)</h3>
<p>Writes $content to file $filename, encoding it to $encoding (which defaults to UTF-8). It can also take a &quot;crlf&quot; argument that works exactly as in read_text.</p> <h3>write_binary($filename, $content)</h3>
<p>Writes $content to file $filename as binary data.</p> <h3>read_dir($dirname)</h3>
<p>Open &quot;dirname&quot; and return all entries except &quot;.&quot; and &quot;..&quot;.</p> <h2>RATIONALE</h2>
<p>This module tries to make it as easy as possible to read and write files correctly and fast. The most correct way of doing this is not always obvious (e.g. #83126 &lt;https://rt.cpan.org/Public/Bug/Display.html?id=83126&gt;), and just as often the most obvious correct way is not the fastest correct way. This module hides away all such complications behind an easy intuitive interface.</p> <h2>DEPENDENCIES</h2>
<p>This module has an optional dependency on PerlIO::utf8_strict. Installing this will make UTF-8 encoded IO significantly faster, but should not otherwise affect the operation of this module. This may change into a dependency on the related Unicode::UTF8 in the future.</p> <h2>SEE ALSO</h2>
<ul> <li>Path::Tiny <p>A minimalistic abstraction handling not only IO but also paths.</p> </li> <li>IO::All <p>An attempt to expose as many IO related features as possible via a single API.</p> </li> <li>File::Slurp <p>This is a previous generation file slurping module. It has a number of issues, as described here &lt;http://blogs.perl.org/users/leon_timmermans/2015/08/fileslurp-is-broken-and-wrong.html&gt;.</p> </li> <li>File::Slurp::Tiny <p>This was my previous attempt at a better file slurping module. It's mostly (but not entirely) a drop-in replacement for File::Slurp, which is both a feature (easy conversion) and a bug (interface issues).</p> </li>
</ul> <h2>TODO</h2>
<ul> <li>&quot;open_text&quot;/&quot;open_binary&quot;?</li> <li>&quot;drain_handle&quot;?</li>
</ul> <h2>AUTHOR</h2>
<p>Leon Timmermans &lt;leont@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Leon Timmermans.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
