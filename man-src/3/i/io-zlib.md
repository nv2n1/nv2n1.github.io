---
title: "IO::Zlib(3)"
name: "io-zlib"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-zlib/"
description: "IO::Zlib – IO:: style interface to Compress::Zlib"
---

<p>IO::Zlib – IO:: style interface to Compress::Zlib</p> <h2>SYNOPSIS</h2>
<p>With any version of Perl 5 you can use the basic OO interface:</p><pre><code>    use IO::Zlib;
    $fh = new IO::Zlib;
    if ($fh-&gt;open("file.gz", "rb")) {
        print &lt;$fh&gt;;
        $fh-&gt;close;
    }
    $fh = IO::Zlib-&gt;new("file.gz", "wb9");
    if (defined $fh) {
        print $fh "bar\n";
        $fh-&gt;close;
    }
    $fh = IO::Zlib-&gt;new("file.gz", "rb");
    if (defined $fh) {
        print &lt;$fh&gt;;
        undef $fh;       # automatically closes the file
    }</code></pre><p>With Perl 5.004 you can also use the TIEHANDLE interface to access compressed files just like ordinary files:</p><pre><code>    use IO::Zlib;
    tie *FILE, 'IO::Zlib', "file.gz", "wb";
    print FILE "line 1\nline2\n";
    tie *FILE, 'IO::Zlib', "file.gz", "rb";
    while (&lt;FILE&gt;) { print "LINE: ", $_ };</code></pre><h2>DESCRIPTION</h2>
<p>&quot;IO::Zlib&quot; provides an IO:: style interface to Compress::Zlib and hence to gzip/zlib compressed files. It provides many of the same methods as the IO::Handle interface.</p>
<p>Starting from IO::Zlib version 1.02, IO::Zlib can also use an external <i>gzip</i> command. The default behaviour is to try to use an external <i>gzip</i> if no &quot;Compress::Zlib&quot; can be loaded, unless explicitly disabled by</p>

<pre>    use IO::Zlib qw(:gzip_external 0);
</pre>
<p>If explicitly enabled by</p>

<pre>    use IO::Zlib qw(:gzip_external 1);
</pre>
<p>then the external <i>gzip</i> is used <b>instead</b> of &quot;Compress::Zlib&quot;.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>new ( [ARGS] )</dt> 
<dd>Creates an &quot;IO::Zlib&quot; object. If it receives any parameters, they are passed to the method &quot;open&quot;; if the open fails, the object is destroyed. Otherwise, it is returned to the caller.</dd>
</dl> <h2>OBJECT METHODS</h2>
<dl> 
<dt>open ( FILENAME, MODE )</dt> 
<dd>&quot;open&quot; takes two arguments. The first is the name of the file to open and the second is the open mode. The mode can be anything acceptable to Compress::Zlib and by extension anything acceptable to <i>zlib</i> (that basically means POSIX <b>fopen()</b> style mode strings plus an optional number to indicate the compression level).</dd> 
<dt>opened</dt> 
<dd>Returns true if the object currently refers to a opened file.</dd> 
<dt>close</dt> 
<dd>Close the file associated with the object and disassociate the file from the handle. Done automatically on destroy.</dd> 
<dt>getc</dt> 
<dd>Return the next character from the file, or undef if none remain.</dd> 
<dt>getline</dt> 
<dd>Return the next line from the file, or undef on end of string. Can safely be called in an array context. Currently ignores $/ ($INPUT_RECORD_SEPARATOR or $RS when English is in use) and treats lines as delimited by &quot;\n&quot;.</dd> 
<dt>getlines</dt> 
<dd>Get all remaining lines from the file. It will <b>croak()</b> if accidentally called in a scalar context.</dd> 
<dt>print ( ARGS... )</dt> 
<dd>Print ARGS to the file.</dd> 
<dt>read ( BUF, NBYTES, [OFFSET] )</dt> 
<dd>Read some bytes from the file. Returns the number of bytes actually read, 0 on end-of-file, undef on error.</dd> 
<dt>eof</dt> 
<dd>Returns true if the handle is currently positioned at end of file?</dd> 
<dt>seek ( OFFSET, WHENCE )</dt> 
<dd>Seek to a given position in the stream. Not yet supported.</dd> 
<dt>tell</dt> 
<dd>Return the current position in the stream, as a numeric offset. Not yet supported.</dd> 
<dt>setpos ( POS )</dt> 
<dd>Set the current position, using the opaque value returned by getpos(). Not yet supported.</dd> 
<dt>getpos ( POS )</dt> 
<dd>Return the current position in the string, as an opaque object. Not yet supported.</dd>
</dl> <h2>USING THE EXTERNAL GZIP</h2>
<p>If the external <i>gzip</i> is used, the following &quot;open&quot;s are used:</p>

<pre>    open(FH, &quot;gzip -dc $filename |&quot;)  # for read opens
    open(FH, &quot; | gzip &gt; $filename&quot;)   # for write opens
</pre>
<p>You can modify the 'commands' for example to hardwire an absolute path by e.g.</p>

<pre>    use IO::Zlib ':gzip_read_open'  =&gt; '/some/where/gunzip -c %s |';
    use IO::Zlib ':gzip_write_open' =&gt; '| /some/where/gzip.exe &gt; %s';
</pre>
<p>The %s is expanded to be the filename (&quot;sprintf&quot; is used, so be careful to escape any other &quot;%&quot; signs). The 'commands' are checked for sanity - they must contain the %s, and the read open must end with the pipe sign, and the write open must begin with the pipe sign.</p> <h2>CLASS METHODS</h2>
<dl> 
<dt>has_Compress_Zlib</dt> 
<dd>Returns true if &quot;Compress::Zlib&quot; is available. Note that this does not mean that &quot;Compress::Zlib&quot; is being used: see &quot;gzip_external&quot; and gzip_used.</dd> 
<dt>gzip_external</dt> 
<dd>Undef if an external <i>gzip</i> <b>can</b> be used if &quot;Compress::Zlib&quot; is not available (see &quot;has_Compress_Zlib&quot;), true if an external <i>gzip</i> is explicitly used, false if an external <i>gzip</i> must not be used. See &quot;gzip_used&quot;.</dd> 
<dt>gzip_used</dt> 
<dd>True if an external <i>gzip</i> is being used, false if not.</dd> 
<dt>gzip_read_open</dt> 
<dd>Return the 'command' being used for opening a file for reading using an external <i>gzip</i>.</dd> 
<dt>gzip_write_open</dt> 
<dd>Return the 'command' being used for opening a file for writing using an external <i>gzip</i>.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>IO::Zlib::getlines: must be called in list context</dt> 
<dd>If you want read lines, you must read in list context.</dd> 
<dt>IO::Zlib::gzopen_external: mode '...' is illegal</dt> 
<dd>Use only modes 'rb' or 'wb' or /wb[1-9]/.</dd> 
<dt>IO::Zlib::import: '...' is illegal</dt> 
<dd>The known import symbols are the &quot;:gzip_external&quot;, &quot;:gzip_read_open&quot;, and &quot;:gzip_write_open&quot;. Anything else is not recognized.</dd> 
<dt>IO::Zlib::import: ':gzip_external' requires an argument</dt> 
<dd>The &quot;:gzip_external&quot; requires one boolean argument.</dd> 
<dt>IO::Zlib::import: 'gzip_read_open' requires an argument</dt> 
<dd>The &quot;:gzip_external&quot; requires one string argument.</dd> 
<dt>IO::Zlib::import: 'gzip_read' '...' is illegal</dt> 
<dd>The &quot;:gzip_read_open&quot; argument must end with the pipe sign (|) and have the %s for the filename. See &quot;USING THE EXTERNAL GZIP&quot;.</dd> 
<dt>IO::Zlib::import: 'gzip_write_open' requires an argument</dt> 
<dd>The &quot;:gzip_external&quot; requires one string argument.</dd> 
<dt>IO::Zlib::import: 'gzip_write_open' '...' is illegal</dt> 
<dd>The &quot;:gzip_write_open&quot; argument must begin with the pipe sign (|) and have the %s for the filename. An output redirect (&gt;) is also often a good idea, depending on your operating system shell syntax. See &quot;USING THE EXTERNAL GZIP&quot;.</dd> 
<dt>IO::Zlib::import: no Compress::Zlib and no external gzip</dt> 
<dd>Given that we failed to load &quot;Compress::Zlib&quot; and that the use of <br/> an external <i>gzip</i> was disabled, IO::Zlib has not much chance of working.</dd> 
<dt>IO::Zlib::open: needs a filename</dt> 
<dd>No filename, no open.</dd> 
<dt>IO::Zlib::READ: NBYTES must be specified</dt> 
<dd>We must know how much to read.</dd> 
<dt>IO::Zlib::WRITE: too long LENGTH</dt> 
<dd>The LENGTH must be less than or equal to the buffer size.</dd>
</dl> <h2>SEE ALSO</h2>
<p>perlfunc, &quot;I/O Operators&quot; in perlop, IO::Handle, Compress::Zlib</p> <h2>HISTORY</h2>
<p>Created by Tom Hughes &lt;<i>tom@compton.nu</i>&gt;.</p>
<p>Support for external gzip added by Jarkko Hietaniemi &lt;<i>jhi@iki.fi</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1998-2004 Tom Hughes &lt;<i>tom@compton.nu</i>&gt;. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
