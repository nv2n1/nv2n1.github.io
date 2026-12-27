---
title: "FileHandle(3)"
name: "filehandle"
section: "3"
letter: "f"
url: "/docs/linux/man/3-filehandle/"
description: "FileHandle – supply object methods for filehandles"
---

<p>FileHandle – supply object methods for filehandles</p> <h2>SYNOPSIS</h2>
<pre><code>    use FileHandle;
    my $fh = FileHandle-&gt;new;
    if ($fh-&gt;open("&lt; file")) {
        print &lt;$fh&gt;;
        $fh-&gt;close;
    }
    my $fh = FileHandle-&gt;new("&gt; FOO");
    if (defined $fh) {
        print $fh "bar\n";
        $fh-&gt;close;
    }
    my $fh = FileHandle-&gt;new("file", "r");
    if (defined $fh) {
        print &lt;$fh&gt;;
        undef $fh;       # automatically closes the file
    }
    my $fh = FileHandle-&gt;new("file", O_WRONLY|O_APPEND);
    if (defined $fh) {
        print $fh "corge\n";
        undef $fh;       # automatically closes the file
    }
    my $pos = $fh-&gt;getpos;
    $fh-&gt;setpos($pos);
    $fh-&gt;setvbuf(my $buffer_var, _IOLBF, 1024);
    my ($readfh, $writefh) = FileHandle::pipe;
    autoflush STDOUT 1;</code></pre><h2>DESCRIPTION</h2>
<p>NOTE: This class is now a front-end to the IO::* classes.</p>
<p>&quot;FileHandle::new&quot; creates a &quot;FileHandle&quot;, which is a reference to a newly created symbol (see the Symbol package). If it receives any parameters, they are passed to &quot;FileHandle::open&quot;; if the open fails, the &quot;FileHandle&quot; object is destroyed. Otherwise, it is returned to the caller.</p>
<p>&quot;FileHandle::new_from_fd&quot; creates a &quot;FileHandle&quot; like &quot;new&quot; does. It requires two parameters, which are passed to &quot;FileHandle::fdopen&quot;; if the fdopen fails, the &quot;FileHandle&quot; object is destroyed. Otherwise, it is returned to the caller.</p>
<p>&quot;FileHandle::open&quot; accepts one parameter or two. With one parameter, it is just a front end for the built-in &quot;open&quot; function. With two parameters, the first parameter is a filename that may include whitespace or other special characters, and the second parameter is the open mode, optionally followed by a file permission value.</p>
<p>If &quot;FileHandle::open&quot; receives a Perl mode string (&quot;&gt;&quot;, &quot;+&lt;&quot;, etc.) or a POSIX <b>fopen()</b> mode string (&quot;w&quot;, &quot;r+&quot;, etc.), it uses the basic Perl &quot;open&quot; operator.</p>
<p>If &quot;FileHandle::open&quot; is given a numeric mode, it passes that mode and the optional permissions value to the Perl &quot;sysopen&quot; operator. For convenience, &quot;FileHandle::import&quot; tries to import the O_XXX constants from the Fcntl module. If dynamic loading is not available, this may fail, but the rest of FileHandle will still work.</p>
<p>&quot;FileHandle::fdopen&quot; is like &quot;open&quot; except that its first parameter is not a filename but rather a file handle name, a FileHandle object, or a file descriptor number.</p>
<p>If the C functions <b>fgetpos()</b> and <b>fsetpos()</b> are available, then &quot;FileHandle::getpos&quot; returns an opaque value that represents the current position of the FileHandle, and &quot;FileHandle::setpos&quot; uses that value to return to a previously visited position.</p>
<p>If the C function <b>setvbuf()</b> is available, then &quot;FileHandle::setvbuf&quot; sets the buffering policy for the FileHandle. The calling sequence for the Perl function is the same as its C counterpart, including the macros &quot;_IOFBF&quot;, &quot;_IOLBF&quot;, and &quot;_IONBF&quot;, except that the buffer parameter specifies a scalar variable to use as a buffer. WARNING: A variable used as a buffer by &quot;FileHandle::setvbuf&quot; must not be modified in any way until the FileHandle is closed or until &quot;FileHandle::setvbuf&quot; is called again, or memory corruption may result!</p>
<p>See perlfunc for complete descriptions of each of the following supported &quot;FileHandle&quot; methods, which are just front ends for the corresponding built-in functions:</p>

<pre>    close
    fileno
    getc
    gets
    eof
    clearerr
    seek
    tell
</pre>
<p>See perlvar for complete descriptions of each of the following supported &quot;FileHandle&quot; methods:</p>

<pre>    autoflush
    output_field_separator
    output_record_separator
    input_record_separator
    input_line_number
    format_page_number
    format_lines_per_page
    format_lines_left
    format_name
    format_top_name
    format_line_break_characters
    format_formfeed
</pre>
<p>Furthermore, for doing normal I/O you might need these:</p>
<dl> 
<dt>$fh-&gt;print</dt> 
<dd>See &quot;print&quot; in perlfunc.</dd> 
<dt>$fh-&gt;printf</dt> 
<dd>See &quot;printf&quot; in perlfunc.</dd> 
<dt>$fh-&gt;getline</dt> 
<dd>This works like &lt;$fh&gt; described in &quot;I/O Operators&quot; in perlop except that it's more readable and can be safely called in a list context but still returns just one line.</dd> 
<dt>$fh-&gt;getlines</dt> 
<dd>This works like &lt;$fh&gt; when called in a list context to read all the remaining lines in a file, except that it's more readable. It will also <b>croak()</b> if accidentally called in a scalar context.</dd>
</dl>
<p>There are many other functions available since FileHandle is descended from IO::File, IO::Seekable, and IO::Handle. Please see those respective pages for documentation on more functions.</p> <h2>SEE ALSO</h2>
<p>The <b>IO</b> extension, perlfunc, &quot;I/O Operators&quot; in perlop.</p>
