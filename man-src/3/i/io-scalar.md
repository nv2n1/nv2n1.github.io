---
title: "IO::Scalar(3)"
name: "io-scalar"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-scalar/"
description: "IO::Scalar – IO:: interface for reading/writing a scalar"
---

<p>IO::Scalar – IO:: interface for reading/writing a scalar</p> <h2>SYNOPSIS</h2>
<p>Perform I/O on strings, using the basic OO interface...</p><pre><code>    use 5.005;
    use IO::Scalar;
    $data = "My message:\n";
    ### Open a handle on a string, and append to it:
    $SH = new IO::Scalar \$data;
    $SH-&gt;print("Hello");
    $SH-&gt;print(", world!\nBye now!\n");
    print "The string is now: ", $data, "\n";
    ### Open a handle on a string, read it line-by-line, then close it:
    $SH = new IO::Scalar \$data;
    while (defined($_ = $SH-&gt;getline)) {
        print "Got line: $_";
    }
    $SH-&gt;close;
    ### Open a handle on a string, and slurp in all the lines:
    $SH = new IO::Scalar \$data;
    print "All lines:\n", $SH-&gt;getlines;
    ### Get the current position (either of two ways):
    $pos = $SH-&gt;getpos;
    $offset = $SH-&gt;tell;
    ### Set the current position (either of two ways):
    $SH-&gt;setpos($pos);
    $SH-&gt;seek($offset, 0);
    ### Open an anonymous temporary scalar:
    $SH = new IO::Scalar;
    $SH-&gt;print("Hi there!");
    print "I printed: ", ${$SH-&gt;sref}, "\n";      ### get at value</code></pre><p>Don't like OO for your I/O? No problem. Thanks to the magic of an invisible tie(), the following now works out of the box, just as it does with IO::Handle:</p><pre><code>    use 5.005;
    use IO::Scalar;
    $data = "My message:\n";
    ### Open a handle on a string, and append to it:
    $SH = new IO::Scalar \$data;
    print $SH "Hello";
    print $SH ", world!\nBye now!\n";
    print "The string is now: ", $data, "\n";
    ### Open a handle on a string, read it line-by-line, then close it:
    $SH = new IO::Scalar \$data;
    while (&lt;$SH&gt;) {
        print "Got line: $_";
    }
    close $SH;
    ### Open a handle on a string, and slurp in all the lines:
    $SH = new IO::Scalar \$data;
    print "All lines:\n", &lt;$SH&gt;;
    ### Get the current position (WARNING: requires 5.6):
    $offset = tell $SH;
    ### Set the current position (WARNING: requires 5.6):
    seek $SH, $offset, 0;
    ### Open an anonymous temporary scalar:
    $SH = new IO::Scalar;
    print $SH "Hi there!";
    print "I printed: ", ${$SH-&gt;sref}, "\n";      ### get at value</code></pre><p>And for you folks with 1.x code out there: the old tie() style still works, though this is unnecessary and deprecated:</p><pre><code>    use IO::Scalar;
    ### Writing to a scalar...
    my $s;
    tie *OUT, 'IO::Scalar', \$s;
    print OUT "line 1\nline 2\n", "line 3\n";
    print "String is now: $s\n"
    ### Reading and writing an anonymous scalar...
    tie *OUT, 'IO::Scalar';
    print OUT "line 1\nline 2\n", "line 3\n";
    tied(OUT)-&gt;seek(0,0);
    while (&lt;OUT&gt;) {
        print "Got line: ", $_;
    }</code></pre><p>Stringification works, too!</p><pre><code>    my $SH = new IO::Scalar \$data;
    print $SH "Hello, ";
    print $SH "world!";
    print "I printed: $SH\n";</code></pre><h2>DESCRIPTION</h2>
<p>This class is part of the IO::Stringy distribution; see IO::Stringy for change log and general information.</p>
<p>The IO::Scalar class implements objects which behave just like IO::Handle (or FileHandle) objects, except that you may use them to write to (or read from) scalars. These handles are automatically &quot;tiehandle&quot;d (though please see &quot;WARNINGS&quot; for information relevant to your Perl version).</p>
<p>Basically, this:</p>

<pre>    my $s;
    $SH = new IO::Scalar \$s;
    $SH-&gt;print(&quot;Hel&quot;, &quot;lo, &quot;);         ### OO style
    $SH-&gt;print(&quot;world!\n&quot;);            ### ditto
</pre>
<p>Or this:</p>

<pre>    my $s;
    $SH = tie *OUT, 'IO::Scalar', \$s;
    print OUT &quot;Hel&quot;, &quot;lo, &quot;;           ### non-OO style
    print OUT &quot;world!\n&quot;;              ### ditto
</pre>
<p>Causes $s to be set to:</p>

<pre>    &quot;Hello, world!\n&quot;
</pre> <h2>PUBLIC INTERFACE</h2> <h3>Construction</h3>
<dl> 
<dt>new [ARGS...]</dt> 
<dd><i>Class method.</i> Return a new, unattached scalar handle. If any arguments are given, they're sent to <b>open()</b>.</dd> 
<dt>open [SCALARREF]</dt> 
<dd><i>Instance method.</i> Open the scalar handle on a new scalar, pointed to by SCALARREF. If no SCALARREF is given, a &quot;private&quot; scalar is created to hold the file data. <p>Returns the self object on success, undefined on error.</p> </dd> 
<dt>opened</dt> 
<dd><i>Instance method.</i> Is the scalar handle opened on something?</dd> 
<dt>close</dt> 
<dd><i>Instance method.</i> Disassociate the scalar handle from its underlying scalar. Done automatically on destroy.</dd>
</dl> <h3>Input and output</h3>
<dl> 
<dt>flush</dt> 
<dd><i>Instance method.</i> No-op, provided for OO compatibility.</dd> 
<dt>fileno</dt> 
<dd><i>Instance method.</i> No-op, returns undef</dd> 
<dt>getc</dt> 
<dd><i>Instance method.</i> Return the next character, or undef if none remain.</dd> 
<dt>getline</dt> 
<dd><i>Instance method.</i> Return the next line, or undef on end of string. Can safely be called in an array context. Currently, lines are delimited by &quot;\n&quot;.</dd> 
<dt>getlines</dt> 
<dd><i>Instance method.</i> Get all remaining lines. It will <b>croak()</b> if accidentally called in a scalar context.</dd> 
<dt>print ARGS...</dt> 
<dd><i>Instance method.</i> Print ARGS to the underlying scalar. <p><b>Warning:</b> this continues to always cause a seek to the end of the string, but if you perform <b>seek()</b>s and <b>tell()</b>s, it is still safer to explicitly seek-to-end before subsequent <b>print()</b>s.</p> </dd> 
<dt>read BUF, NBYTES, [OFFSET]</dt> 
<dd><i>Instance method.</i> Read some bytes from the scalar. Returns the number of bytes actually read, 0 on end-of-file, undef on error.</dd> 
<dt>write BUF, NBYTES, [OFFSET]</dt> 
<dd><i>Instance method.</i> Write some bytes to the scalar.</dd> 
<dt>sysread BUF, LEN, [OFFSET]</dt> 
<dd><i>Instance method.</i> Read some bytes from the scalar. Returns the number of bytes actually read, 0 on end-of-file, undef on error.</dd> 
<dt>syswrite BUF, NBYTES, [OFFSET]</dt> 
<dd><i>Instance method.</i> Write some bytes to the scalar.</dd>
</dl> <h3>Seeking/telling and other attributes</h3>
<dl> 
<dt>autoflush</dt> 
<dd><i>Instance method.</i> No-op, provided for OO compatibility.</dd> 
<dt>binmode</dt> 
<dd><i>Instance method.</i> No-op, provided for OO compatibility.</dd> 
<dt>clearerr</dt> 
<dd><i>Instance method.</i> Clear the error and EOF flags. A no-op.</dd> 
<dt>eof</dt> 
<dd><i>Instance method.</i> Are we at end of file?</dd> 
<dt>seek OFFSET, WHENCE</dt> 
<dd><i>Instance method.</i> Seek to a given position in the stream.</dd> 
<dt>sysseek OFFSET, WHENCE</dt> 
<dd><i>Instance method.</i> Identical to &quot;seek OFFSET, WHENCE&quot;, <i>q.v.</i></dd> 
<dt>tell</dt> 
<dd><i>Instance method.</i> Return the current position in the stream, as a numeric offset.</dd> 
<dt>setpos POS</dt> 
<dd><i>Instance method.</i> Set the current position, using the opaque value returned by getpos().</dd> 
<dt>getpos</dt> 
<dd><i>Instance method.</i> Return the current position in the string, as an opaque object.</dd> 
<dt>sref</dt> 
<dd><i>Instance method.</i> Return a reference to the underlying scalar.</dd>
</dl> <h2>AUTHOR</h2>
<p>Eryq (<i>eryq@zeegee.com</i>). President, ZeeGee Software Inc (<i>http://www.zeegee.com</i>).</p> <h2>CONTRIBUTORS</h2>
<p>Dianne Skoll (<i>dfs@roaringpenguin.com</i>).</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright (c) 1997 Erik (Eryq) Dorfman, ZeeGee Software, Inc. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
