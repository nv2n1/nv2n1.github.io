---
title: "Imager::IO(3)"
name: "imager-io"
section: "3"
letter: "i"
url: "/docs/linux/man/3-imager-io/"
description: "Imager::IO – Imager's io_layer object."
---

<p>Imager::IO – Imager's io_layer object.</p> <h2>SYNOPSIS</h2>
<pre><code>  # Imager supplies Imager::IO objects to various callbacks
  my $IO = ...;
  my $count = $IO-&gt;write($data);
  my $count = $IO-&gt;read($buffer, $max_count);
  my $position = $IO-&gt;seek($offset, $whence);
  my $status = $IO-&gt;close;</code></pre><h2>DESCRIPTION</h2>
<p>Imager uses an abstraction when dealing with image files to allow the same code to work with disk files, in memory data and callbacks.</p>
<p>If you're writing an Imager file handler your code will be passed an Imager::IO object to write to or read from.</p>
<p> <br/> Note that Imager::IO can only work with collections of bytes - if you need to read UTF-8 data you will need to read the bytes and decode them. If you want to write UTF-8 data you will need to encode your characters to bytes and write the bytes.</p> <h2>CONSTRUCTORS</h2>
<dl> 
<dt>new_fd($fd)</dt> 
<dd>Create a new I/O layer based on a file descriptor.  <pre>  my $io = Imager::IO-&gt;new(fileno($fh));
    </pre> </dd> 
<dt>new_buffer($data)</dt> 
<dd>Create a new I/O layer based on a memory buffer. <p>Buffer I/O layers are read only.</p> <p>$data can either a simple octet string, or a reference to an octet string. If $data contains characters with a code point above 0xFF an exception will be thrown.</p> </dd> 
<dt>new_cb($writecb, $readcb, $seekcb, $closecb)</dt> 
<dd>Create a new I/O layer based on callbacks. See &quot;I/O Callbacks&quot; in Imager::Files for details on the behavior of the callbacks.</dd> 
<dt>new_fh($fh)</dt> 
<dd>Create a new I/O layer based on a perl file handle.</dd> 
<dt><b>new_bufchain()</b></dt> 
<dd>Create a new &quot;bufchain&quot; based I/O layer. This accumulates the file data as a chain of buffers starting from an empty stream. <p>Use the &quot;<b>slurp()</b>&quot; method to retrieve the accumulated content into a perl string.</p> </dd>
</dl> <h2>BUFFERED I/O METHODS</h2>
<p>These methods use buffered I/O to improve performance unless you call <b>set_buffered()</b> to disable buffering.</p>
<p>Prior to Imager 0.86 the write and read methods performed raw I/O.</p>
<dl> 
<dt>write($data)</dt> 
<dd>Call to write to the file. Returns the number of bytes written. The data provided may contain only characters \x00 to \xFF - characters outside this range will cause this method to <b>croak()</b>. <p>If you supply a UTF-8 flagged string it will be converted to a byte string, which may have a performance impact.</p> <p>Returns -1 on error, though in most cases if the result of the write isn't the number of bytes supplied you'll want to treat it as an error anyway.</p> </dd> 
<dt>read($buffer, $size)</dt> 
<dd> <pre>  my $buffer;
  my $count = $io-&gt;read($buffer, $max_bytes);
    </pre> <p>Reads up to <i>$max_bytes</i><i></i> bytes from the current position in the file and stores them in <i></i><i>$buffer</i><i></i>. Returns the number of bytes read on success or an empty list on failure. Note that a read of zero bytes is <b>not</b> a failure, this indicates end of file.</p> </dd> 
<dt>read2($size)</dt> 
<dd> <pre>  my $buffer = $io-&gt;read2($max_bytes);
    </pre> <p>An alternative interface to read, that might be simpler to use in some cases.</p> <p>Returns the data read or an empty list. At end of file the data read will be an empty string.</p> </dd> 
<dt>seek($offset, $whence)</dt> 
<dd> <pre>  my $new_position = $io-&gt;seek($offset, $whence);
    </pre> <p>Seek to a new position in the file. Possible values for <i>$whence</i><i></i> are:</p> </dd>
</dl> <ul> <li>&quot;SEEK_SET&quot; - <i>$offset</i><i></i> is the new position in the file.</li> <li>&quot;SEEK_CUR&quot; - <i>$offset</i><i></i> is the offset from the current position in the file.</li> <li>&quot;SEEK_END&quot; - <i>$offset</i><i></i> is the offset relative to the end of the file.</li>
</ul> <p>Note that seeking past the end of the file may or may not result in an error.</p>
<p>Any buffered output will be flushed, if flushing fails, <b>seek()</b> will return -1.</p>
<p>Returns the new position in the file, or -1 on error.</p> <dl> 
<dt><b>getc()</b></dt> 
<dd>Return the next byte from the stream. <p>Returns the ordinal of the byte or -1 on error or end of file.</p>  <pre>  while ((my $c = $io-&gt;getc) != -1) {
    print chr($c);
  }
    </pre> </dd> 
<dt><b>nextc()</b></dt> 
<dd>Discard the next byte from the stream. <p>Returns nothing.</p> </dd> 
<dt><b>gets()</b></dt> 
 
<dt>gets($max_size)</dt> 
 
<dt>gets($max_size, $end_of_line)</dt> 
<dd>Returns the next line of input from the stream, as terminated by &quot;end_of_line&quot;. <p>The default &quot;max_size&quot; is 8192.</p> <p>The default &quot;end_of_line&quot; is &quot;ord &quot;\n&quot;&quot;.</p> <p>Returns nothing if the stream is in error or at end of file.</p> <p>Returns the line as a string, including the line terminator (if one was found) on success.</p>  <pre>  while (defined(my $line = $io-&gt;gets)) {
    # do something with $line
  }
    </pre> </dd> 
<dt><b>peekc()</b></dt> 
<dd>Return the buffered next character from the stream, loading the buffer if necessary. <p>For an unbuffered stream a buffer will be setup and loaded with a single character.</p> <p>Returns the ordinal of the byte or -1 on error or end of file.</p>  <pre>  my $c = $io-&gt;peekc;
    </pre> </dd> 
<dt>peekn($size)</dt> 
<dd>Returns up to the next &quot;size&quot; bytes from the file as a string. <p>Only up to the stream buffer size bytes (currently 8192) can be peeked.</p> <p>This method ignores the buffering state of the stream.</p> <p>Returns nothing on EOF.</p>  <pre>  my $s = $io-&gt;peekn(4);
  if ($s =~ /^(II|MM)\*\0/) {
    print &quot;TIFF image&quot;;
  }
    </pre> </dd> 
<dt>putc($code)</dt> 
<dd>Write a single character to the stream. <p>Returns &quot;code&quot; on success, or -1 on failure.</p> </dd> 
<dt><b>close()</b></dt> 
<dd> <pre>  my $result = $io-&gt;close;
    </pre> <p>Call when you're done with the file. If the IO object is connected to a file this won't close the file handle, but buffers may be flushed (if any).</p> <p>Returns 0 on success, -1 on failure.</p> </dd> 
<dt><b>eof()</b></dt> 
<dd> <pre>  $io-&gt;eof
    </pre> <p>Test if the stream is at end of file. No further read requests will be passed to your read callback until you <b>seek()</b>.</p> </dd> 
<dt><b>error()</b></dt> 
<dd>Test if the stream has encountered a read or write error.  <pre>  my $data = $io-&gt;read2(100);
  $io-&gt;error
     and die &quot;Failed&quot;;
    </pre> <p>When the stream has the error flag set no further read or write requests will be passed to your callbacks until you seek.</p> </dd> 
<dt><b>flush()</b></dt> 
<dd> <pre>  $io-&gt;flush
    or die &quot;Flush error&quot;;
    </pre> <p>Flush any buffered output. This will not call lower write layers when the stream has it's error flag set.</p> <p>Returns a true value on success.</p> </dd> 
<dt><b>is_buffered()</b></dt> 
<dd>Test if buffering is enabled for this stream. <p>Returns a true value if the stream is buffered.</p> </dd> 
<dt>set_buffered($enabled)</dt> 
<dd>If $enabled is a non-zero integer, enable buffering, other disable it. <p>Disabling buffering will flush any buffered output, but any buffered input will be retained and consumed by input methods.</p> <p>Returns true if any buffered output was flushed successfully, false if there was an error flushing output.</p> </dd>
</dl> <h2>RAW I/O METHODS</h2>
<p>These call the underlying I/O abstraction directly.</p>
<dl> 
<dt><b>raw_write()</b></dt> 
<dd>Call to write to the file. Returns the number of bytes written. The data provided may contain only characters \x00 to \xFF - characters outside this range will cause this method to <b>croak()</b>. <p>If you supply a UTF-8 flagged string it will be converted to a byte string, which may have a performance impact.</p> <p>Returns -1 on error, though in most cases if the result of the write isn't the number of bytes supplied you'll want to treat it as an error anyway.</p> </dd> 
<dt><b>raw_read()</b></dt> 
<dd> <pre>  my $buffer;
  my $count = $io-&gt;raw_read($buffer, $max_bytes);
    </pre> <p>Reads up to <i>$max_bytes</i><i></i> bytes from the current position in the file and stores them in <i></i><i>$buffer</i><i></i>. Returns the number of bytes read on success or an empty list on failure. Note that a read of zero bytes is <b>not</b> a failure, this indicates end of file.</p> </dd> 
<dt><b>raw_read2()</b></dt> 
<dd> <pre>  my $buffer = $io-&gt;raw_read2($max_bytes);
    </pre> <p>An alternative interface to raw_read, that might be simpler to use in some cases.</p> <p>Returns the data read or an empty list.</p> </dd> 
<dt><b>raw_seek()</b></dt> 
<dd> <pre>  my $new_position = $io-&gt;raw_seek($offset, $whence);
    </pre> <p>Seek to a new position in the file. Possible values for <i>$whence</i><i></i> are:</p> </dd>
</dl> <ul> <li>&quot;SEEK_SET&quot; - <i>$offset</i><i></i> is the new position in the file.</li> <li>&quot;SEEK_CUR&quot; - <i>$offset</i><i></i> is the offset from the current position in the file.</li> <li>&quot;SEEK_END&quot; - <i>$offset</i><i></i> is the offset relative to the end of the file.</li>
</ul> <p>Note that seeking past the end of the file may or may not result in an error.</p>
<p>Returns the new position in the file, or -1 on error.</p> <dl> 
<dt><b>raw_close()</b></dt> 
<dd> <pre>  my $result = $io-&gt;raw_close;
    </pre> <p>Call when you're done with the file. If the IO object is connected to a file this won't close the file handle.</p> <p>Returns 0 on success, -1 on failure.</p> </dd>
</dl> <h2>UTILITY METHODS</h2>
<dl> 
<dt><b>slurp()</b></dt> 
<dd>Retrieve the data accumulated from an I/O layer object created with the <b>new_bufchain()</b> method.  <pre>  my $data = $io-&gt;slurp;
    </pre> </dd> 
<dt><b>dump()</b></dt> 
<dd>Dump the internal buffering state of the I/O object to &quot;stderr&quot;.  <pre>  $io-&gt;dump();
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<p>Tony Cook &lt;tonyc@cpan.org&gt;</p> <h2>SEE ALSO</h2>
<p>Imager, Imager::Files</p>
