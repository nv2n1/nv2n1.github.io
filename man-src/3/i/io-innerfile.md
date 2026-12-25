---
title: "IO::InnerFile(3)"
name: "io-innerfile"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-innerfile/"
description: "IO::InnerFile – define a file inside another file"
---

<p>IO::InnerFile – define a file inside another file</p> <h2>SYNOPSIS</h2>
<pre><code>    use strict;
    use warnings;
    use IO::InnerFile;
    # Read a subset of a file:
    my $fh = _some_file_handle;
    my $start = 10;
    my $length = 50;
    my $inner = IO::InnerFile-&gt;new($fh, $start, $length);
    while (my $line = &lt;$inner&gt;) {
        # ...
    }</code></pre><h2>DESCRIPTION</h2>
<p>If you have a file handle that can &quot;seek&quot; and &quot;tell&quot;, then you can open an IO::InnerFile on a range of the underlying file.</p> <h2>CONSTRUCTORS</h2>
<p>IO::InnerFile implements the following constructors.</p> <h3>new</h3>
<pre>    my $inner = IO::InnerFile-&gt;new($fh);
    $inner = IO::InnerFile-&gt;new($fh, 10);
    $inner = IO::InnerFile-&gt;new($fh, 10, 50);
</pre>
<p>Create a new IO::InnerFile opened on the given file handle. The file handle supplied <b>MUST</b> be able to both &quot;seek&quot; and &quot;tell&quot;.</p>
<p>The second and third parameters are start and length. Both are defaulted to zero (0). Negative values are silently coerced to zero.</p> <h2>METHODS</h2>
<p>IO::InnerFile implements the following methods.</p> <h3>add_length</h3>
<pre>    $inner-&gt;add_length(30);
</pre>
<p>Add to the virtual length of the inner file by the number given in bytes.</p> <h3>add_start</h3>
<pre>    $inner-&gt;add_start(30);
</pre>
<p>Add to the virtual position of the inner file by the number given in bytes.</p> <h3>binmode</h3>
<pre>    $inner-&gt;binmode();
</pre>
<p>This is a NOOP method just to satisfy the normal IO::File interface.</p> <h3>close</h3> <h3>fileno</h3>
<pre>    $inner-&gt;fileno();
</pre>
<p>This is a NOOP method just to satisfy the normal IO::File interface.</p> <h3>flush</h3>
<pre>    $inner-&gt;flush();
</pre>
<p>This is a NOOP method just to satisfy the normal IO::File interface.</p> <h3>get_end</h3>
<pre>    my $num_bytes = $inner-&gt;get_end();
</pre>
<p>Get the virtual end position of the inner file in bytes.</p> <h3>get_length</h3>
<pre>    my $num_bytes = $inner-&gt;get_length();
</pre>
<p>Get the virtual length of the inner file in bytes.</p> <h3>get_start</h3>
<pre>    my $num_bytes = $inner-&gt;get_start();
</pre>
<p>Get the virtual position of the inner file in bytes.</p> <h3>getc</h3> <h3>getline</h3> <h3>print LIST</h3> <h3>printf</h3> <h3>read</h3> <h3>readline</h3> <h3>seek</h3> <h3>set_end</h3>
<pre>    $inner-&gt;set_end(30);
</pre>
<p>Set the virtual end of the inner file in bytes (this basically just alters the length).</p> <h3>set_length</h3>
<pre>    $inner-&gt;set_length(30);
</pre>
<p>Set the virtual length of the inner file in bytes.</p> <h3>set_start</h3>
<pre>    $inner-&gt;set_start(30);
</pre>
<p>Set the virtual start position of the inner file in bytes.</p> <h3>tell</h3> <h3>write</h3> <h2>AUTHOR</h2>
<p>Eryq (<i>eryq@zeegee.com</i>). President, ZeeGee Software Inc (<i>http://www.zeegee.com</i>).</p> <h2>CONTRIBUTORS</h2>
<p>Dianne Skoll (<i>dfs@roaringpenguin.com</i>).</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright (c) 1997 Erik (Eryq) Dorfman, ZeeGee Software, Inc. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
