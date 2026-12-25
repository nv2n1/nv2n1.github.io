---
title: "IO::ScalarArray(3)"
name: "io-scalararray"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-scalararray/"
description: "IO::ScalarArray – IO:: interface for reading/writing an array of scalars"
---

<p>IO::ScalarArray – IO:: interface for reading/writing an array of scalars</p> <h2>SYNOPSIS</h2>
<p>Perform I/O on strings, using the basic OO interface...</p><pre><code>    use IO::ScalarArray;
    @data = ("My mes", "sage:\n");
    ### Open a handle on an array, and append to it:
    $AH = new IO::ScalarArray \@data;
    $AH-&gt;print("Hello");
    $AH-&gt;print(", world!\nBye now!\n");
    print "The array is now: ", @data, "\n";
    ### Open a handle on an array, read it line-by-line, then close it:
    $AH = new IO::ScalarArray \@data;
    while (defined($_ = $AH-&gt;getline)) {
        print "Got line: $_";
    }
    $AH-&gt;close;
    ### Open a handle on an array, and slurp in all the lines:
    $AH = new IO::ScalarArray \@data;
    print "All lines:\n", $AH-&gt;getlines;
    ### Get the current position (either of two ways):
    $pos = $AH-&gt;getpos;
    $offset = $AH-&gt;tell;
    ### Set the current position (either of two ways):
    $AH-&gt;setpos($pos);
    $AH-&gt;seek($offset, 0);
    ### Open an anonymous temporary array:
    $AH = new IO::ScalarArray;
    $AH-&gt;print("Hi there!");
    print "I printed: ", @{$AH-&gt;aref}, "\n";      ### get at value</code></pre><p>Don't like OO for your I/O? No problem. Thanks to the magic of an invisible tie(), the following now works out of the box, just as it does with IO::Handle:</p><pre><code>    use IO::ScalarArray;
    @data = ("My mes", "sage:\n");
    ### Open a handle on an array, and append to it:
    $AH = new IO::ScalarArray \@data;
    print $AH "Hello";
    print $AH ", world!\nBye now!\n";
    print "The array is now: ", @data, "\n";
    ### Open a handle on a string, read it line-by-line, then close it:
    $AH = new IO::ScalarArray \@data;
    while (&lt;$AH&gt;) {
        print "Got line: $_";
    }
    close $AH;
    ### Open a handle on a string, and slurp in all the lines:
    $AH = new IO::ScalarArray \@data;
    print "All lines:\n", &lt;$AH&gt;;
    ### Get the current position (WARNING: requires 5.6):
    $offset = tell $AH;
    ### Set the current position (WARNING: requires 5.6):
    seek $AH, $offset, 0;
    ### Open an anonymous temporary scalar:
    $AH = new IO::ScalarArray;
    print $AH "Hi there!";
    print "I printed: ", @{$AH-&gt;aref}, "\n";      ### get at value</code></pre><p>And for you folks with 1.x code out there: the old tie() style still works, though this is unnecessary and deprecated:</p><pre><code>    use IO::ScalarArray;
    ### Writing to a scalar...
    my @a;
    tie *OUT, 'IO::ScalarArray', \@a;
    print OUT "line 1\nline 2\n", "line 3\n";
    print "Array is now: ", @a, "\n"
    ### Reading and writing an anonymous scalar...
    tie *OUT, 'IO::ScalarArray';
    print OUT "line 1\nline 2\n", "line 3\n";
    tied(OUT)-&gt;seek(0,0);
    while (&lt;OUT&gt;) {
        print "Got line: ", $_;
    }</code></pre><h2>DESCRIPTION</h2>
<p>This class is part of the IO::Stringy distribution; see IO::Stringy for change log and general information.</p>
<p>The IO::ScalarArray class implements objects which behave just like IO::Handle (or FileHandle) objects, except that you may use them to write to (or read from) arrays of scalars. Logically, an array of scalars defines an in-core &quot;file&quot; whose contents are the concatenation of the scalars in the array. The handles created by this class are automatically &quot;tiehandle&quot;d (though please see &quot;WARNINGS&quot; for information relevant to your Perl version).</p>
<p>For writing large amounts of data with individual <b>print()</b> statements, this class is likely to be more efficient than IO::Scalar.</p>
<p>Basically, this:</p>

<pre>    my @a;
    $AH = new IO::ScalarArray \@a;
    $AH-&gt;print(&quot;Hel&quot;, &quot;lo, &quot;);         ### OO style
    $AH-&gt;print(&quot;world!\n&quot;);            ### ditto
</pre>
<p>Or this:</p>

<pre>    my @a;
    $AH = new IO::ScalarArray \@a;
    print $AH &quot;Hel&quot;, &quot;lo, &quot;;           ### non-OO style
    print $AH &quot;world!\n&quot;;              ### ditto
</pre>
<p>Causes @a to be set to the following array of 3 strings:</p>

<pre>    ( &quot;Hel&quot; ,
      &quot;lo, &quot; ,
      &quot;world!\n&quot; )
</pre>
<p>See IO::Scalar and compare with this class.</p> <h2>PUBLIC INTERFACE</h2> <h3>Construction</h3>
<dl> 
<dt>new [ARGS...]</dt> 
<dd><i>Class method.</i> Return a new, unattached array handle. If any arguments are given, they're sent to <b>open()</b>.</dd> 
<dt>open [ARRAYREF]</dt> 
<dd><i>Instance method.</i> Open the array handle on a new array, pointed to by ARRAYREF. If no ARRAYREF is given, a &quot;private&quot; array is created to hold the file data. <p>Returns the self object on success, undefined on error.</p> </dd> 
<dt>opened</dt> 
<dd><i>Instance method.</i> Is the array handle opened on something?</dd> 
<dt>close</dt> 
<dd><i>Instance method.</i> Disassociate the array handle from its underlying array. Done automatically on destroy.</dd>
</dl> <h3>Input and output</h3>
<dl> 
<dt>flush</dt> 
<dd><i>Instance method.</i> No-op, provided for OO compatibility.</dd> 
<dt>fileno</dt> 
<dd><i>Instance method.</i> No-op, returns undef</dd> 
<dt>getc</dt> 
<dd><i>Instance method.</i> Return the next character, or undef if none remain. This does a <b><a href="/docs/linux/man/1-read/">read</a></b>(1), which is somewhat costly.</dd> 
<dt>getline</dt> 
<dd><i>Instance method.</i> Return the next line, or undef on end of data. Can safely be called in an array context. Currently, lines are delimited by &quot;\n&quot;.</dd> 
<dt>getlines</dt> 
<dd><i>Instance method.</i> Get all remaining lines. It will <b>croak()</b> if accidentally called in a scalar context.</dd> 
<dt>print ARGS...</dt> 
<dd><i>Instance method.</i> Print ARGS to the underlying array. <p>Currently, this always causes a &quot;seek to the end of the array&quot; and generates a new array entry. This may change in the future.</p> </dd> 
<dt>read BUF, NBYTES, [OFFSET];</dt> 
<dd><i>Instance method.</i> Read some bytes from the array. Returns the number of bytes actually read, 0 on end-of-file, undef on error.</dd> 
<dt>write BUF, NBYTES, [OFFSET];</dt> 
<dd><i>Instance method.</i> Write some bytes into the array.</dd>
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
<dt>seek POS,WHENCE</dt> 
<dd><i>Instance method.</i> Seek to a given position in the stream. Only a WHENCE of 0 (SEEK_SET) is supported.</dd> 
<dt>tell</dt> 
<dd><i>Instance method.</i> Return the current position in the stream, as a numeric offset.</dd> 
<dt>setpos POS</dt> 
<dd><i>Instance method.</i> Seek to a given position in the array, using the opaque <b>getpos()</b> value. Don't expect this to be a number.</dd> 
<dt>getpos</dt> 
<dd><i>Instance method.</i> Return the current position in the array, as an opaque value. Don't expect this to be a number.</dd> 
<dt>aref</dt> 
<dd><i>Instance method.</i> Return a reference to the underlying array.</dd>
</dl> <h2>AUTHOR</h2>
<p>Eryq (<i>eryq@zeegee.com</i>). President, ZeeGee Software Inc (<i>http://www.zeegee.com</i>).</p> <h2>CONTRIBUTORS</h2>
<p>Dianne Skoll (<i>dfs@roaringpenguin.com</i>).</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright (c) 1997 Erik (Eryq) Dorfman, ZeeGee Software, Inc. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
