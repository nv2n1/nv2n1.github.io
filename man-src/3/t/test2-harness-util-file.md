---
title: "Test2::Harness::Util::File(3)"
name: "test2-harness-util-file"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-harness-util-file/"
description: "Test2::Harness::Util::File – Utility class for manipulating a file."
---

<p>Test2::Harness::Util::File – Utility class for manipulating a file.</p> <h2>DESCRIPTION</h2>
<p>This is a utility class for file operations. This also serves as a base class for several file helpers.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test2::Harness::Util::File;
    my $f = Test2::Harness::Util::File-&gt;new(name =&gt; '/path/to/file');
    $f-&gt;write($content);
    my $fh = $f-&gt;open_file('&lt;');
    # Read, throw exception if it cannot read
    my $content = $f-&gt;read();
    # Try to read, but do not throw an exception if it cannot be read.
    my $content_or_undef = $f-&gt;maybe_read();
    my $line1 = $f-&gt;read_line();
    my $line2 = $f-&gt;read_line();
    ...</code></pre><h2>ATTRIBUTES</h2>
<dl> 
<dt>$filename = $f-&gt;name;</dt> 
<dd>Get the filename. Must also be provided during construction.</dd> 
<dt>$bool = $f-&gt;done;</dt> 
<dd>True if <b>read_line()</b> has read every line.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>$decoded = $f-&gt;decode($encoded)</dt> 
<dd>This is a no-op, it returns the argument unchanged. This is called by &quot;read&quot; and &quot;read_line&quot;. Subclasses can override this if the file contains encoded data.</dd> 
<dt>$encoded = $f-&gt;encode($decoded)</dt> 
<dd>This is a no-op, it returns the argument unchanged. This is called by &quot;write&quot;. Subclasses can override this if the file contains encoded data.</dd> 
<dt>$bool = $f-&gt;<b>exists()</b></dt> 
<dd>Check if the file exists</dd> 
<dt>$content = $f-&gt;<b>maybe_read()</b></dt> 
<dd>This will read the file if it can and return the content (all lines joined together as a single string). If the file cannot be read, or does not exist this will return undef.</dd> 
<dt>$fh = $f-&gt;<b>open_file()</b></dt> 
 
<dt>$fh = $f-&gt;open_file($mode)</dt> 
<dd>Open a handle to the file. If no $mode is provided '&lt;' is used.</dd> 
<dt>$content = $f-&gt;<b>read()</b></dt> 
<dd>This will read the file if it can and return the content (all lines joined together as a single string). If the file cannot be read, or does not exist this will throw an exception.</dd> 
<dt>$line = $f-&gt;<b>read_line()</b></dt> 
<dd>Read a single line from the file, subsequent calls will read the next line and so on until the end of the file is reached. Reset with the reset() method.</dd> 
<dt>$f-&gt;<b>reset()</b></dt> 
<dd>Reset the internal line iterator used by read_line().</dd> 
<dt>$f-&gt;write($content)</dt> 
<dd>This is an atomic-write. First $content will be written to a temporary file using '&gt;' mode. Then the temporary file will be renamed to the desired file name. Under the hood this uses write_file_atomic() from Test2::Harness::Util.</dd>
</dl> <h2>SOURCE</h2>
<p>The source code repository for Test2-Harness can be found at <i>http://github.com/Test-More/Test2-Harness/</i>.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright 2020 Chad Granum &lt;exodist7@gmail.com&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See <i>http://dev.perl.org/licenses/</i></p>
