---
title: "IO::File(3)"
name: "io-file"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-file/"
description: "IO::File – supply object methods for filehandles"
---

<p>IO::File – supply object methods for filehandles</p> <h2>SYNOPSIS</h2>
<pre><code>    use IO::File;
    my $fh = IO::File-&gt;new();
    if ($fh-&gt;open("&lt; file")) {
        print &lt;$fh&gt;;
        $fh-&gt;close;
    }
    my $fh = IO::File-&gt;new("&gt; file");
    if (defined $fh) {
        print $fh "bar\n";
        $fh-&gt;close;
    }
    my $fh = IO::File-&gt;new("file", "r");
    if (defined $fh) {
        print &lt;$fh&gt;;
        undef $fh;       # automatically closes the file
    }
    my $fh = IO::File-&gt;new("file", O_WRONLY|O_APPEND);
    if (defined $fh) {
        print $fh "corge\n";
        my $pos = $fh-&gt;getpos;
        $fh-&gt;setpos($pos);
        undef $fh;       # automatically closes the file
    }
    autoflush STDOUT 1;</code></pre><h2>DESCRIPTION</h2>
<p>&quot;IO::File&quot; inherits from &quot;IO::Handle&quot; and &quot;IO::Seekable&quot;. It extends these classes with methods that are specific to file handles.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>new ( FILENAME [,MODE [,PERMS]] )</dt> 
<dd>Creates an &quot;IO::File&quot;. If it receives any parameters, they are passed to the method &quot;open&quot;; if the open fails, the object is destroyed. Otherwise, it is returned to the caller.</dd> 
<dt>new_tmpfile</dt> 
<dd>Creates an &quot;IO::File&quot; opened for read/write on a newly created temporary file. On systems where this is possible, the temporary file is anonymous (i.e. it is unlinked after creation, but held open). If the temporary file cannot be created or opened, the &quot;IO::File&quot; object is destroyed. Otherwise, it is returned to the caller.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>open( FILENAME [,MODE [,PERMS]] )</dt> 
 
<dt>open( FILENAME, IOLAYERS )</dt> 
<dd>&quot;open&quot; accepts one, two or three parameters. With one parameter, it is just a front end for the built-in &quot;open&quot; function. With two or three parameters, the first parameter is a filename that may include whitespace or other special characters, and the second parameter is the open mode, optionally followed by a file permission value. <p>If &quot;IO::File::open&quot; receives a Perl mode string (&quot;&gt;&quot;, &quot;+&lt;&quot;, etc.) or an ANSI C <b>fopen()</b> mode string (&quot;w&quot;, &quot;r+&quot;, etc.), it uses the basic Perl &quot;open&quot; operator (but protects any special characters).</p> <p>If &quot;IO::File::open&quot; is given a numeric mode, it passes that mode and the optional permissions value to the Perl &quot;sysopen&quot; operator. The permissions default to 0666.</p> <p>If &quot;IO::File::open&quot; is given a mode that includes the &quot;:&quot; character, it passes all the three arguments to the three-argument &quot;open&quot; operator.</p> <p>For convenience, &quot;IO::File&quot; exports the O_XXX constants from the Fcntl module, if this module is available.</p> </dd>
</dl> <h2>NOTE</h2>
<p>Some operating systems may perform IO::File::new() or IO::File::open() on a directory without errors. This behavior is not portable and not suggested for use. Using opendir() and readdir() or &quot;IO::Dir&quot; are suggested instead.</p> <h2>SEE ALSO</h2>
<p>perlfunc, &quot;I/O Operators&quot; in perlop, IO::Handle, IO::Seekable, IO::Dir</p> <h2>HISTORY</h2>
<p>Derived from FileHandle.pm by Graham Barr &lt;<i>gbarr@pobox.com</i>&gt;.</p>
