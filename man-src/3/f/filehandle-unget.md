---
title: "FileHandle::Unget(3)"
name: "filehandle-unget"
section: "3"
letter: "f"
url: "/docs/linux/man/3-filehandle-unget/"
description: "FileHandle::Unget – FileHandle which supports multi-byte unget"
---

<p>FileHandle::Unget – FileHandle which supports multi-byte unget</p> <h2>SYNOPSIS</h2>
<pre><code>  use FileHandle::Unget;
  
  # open file handle
  my $fh = FileHandle::Unget-&gt;new("file")
    or die "cannot open filehandle: $!";
  
  my $buffer;
  read($fh,$buffer,100);
  print $buffer;
  print &lt;$fh&gt;;
  
  $fh-&gt;close;</code></pre><h2>DESCRIPTION</h2>
<p>FileHandle::Unget operates exactly the same as FileHandle, except that it provides a version of ungetc that allows you to unget more than one character. It also provides ungets to unget a string.</p>
<p>This module is useful if the filehandle refers to a stream for which you can't just &quot;seek()&quot; backwards. Some operating systems support multi-byte &quot;ungetc()&quot;, but this is not guaranteed. Use this module if you want a portable solution. In addition, on some operating systems, <b>eof()</b> will not be reset if you ungetc after having read to the end of the file.</p>
<p>NOTE: Using &quot;sysread()&quot; with &quot;ungetc()&quot; and other buffering functions is still a bad idea.</p> <h2>METHODS</h2>
<p>The methods for this package are the same as those of the FileHandle package, with the following exceptions.</p>
<dl> 
<dt>new ( ARGS )</dt> 
<dd>The constructor is exactly the same as that of FileHandle, except that you can also call it with an existing IO::Handle object to &quot;attach&quot; unget semantics to a pre-existing handle.</dd> 
<dt>$fh-&gt;ungetc ( ORD )</dt> 
<dd>Pushes a character with the given ordinal value back onto the given handle's input stream. This method can be called more than once in a row to put multiple values back on the stream. Memory usage is equal to the total number of bytes pushed back.</dd> 
<dt>$fh-&gt;ungets ( BUF )</dt> 
<dd>Pushes a buffer back onto the given handle's input stream. This method can be called more than once in a row to put multiple buffers of characters back on the stream. Memory usage is equal to the total number of bytes pushed back. <p>The buffer is not processed in any way--managing end-of-line characters and whatnot is your responsibility.</p> </dd> 
<dt>$fh-&gt;buffer ( [BUF] )</dt> 
<dd>Get or set the pushback buffer directly.</dd> 
<dt>$fh-&gt;input_record_separator ( STRING )</dt> 
<dd>Get or set the per-filehandle input record separator. If an argument is specified, the input record separator for the filehandle is made independent of the global $/. Until this method is called (and after clear_input_record_separator is called) the global $/ is used. <p>Note that a return value of &quot;undef&quot; is ambiguous. It can either mean that this method has never been called with an argument, or it can mean that it was called with an argument of &quot;undef&quot;.</p> </dd> 
<dt>$fh-&gt;clear_input_record_separator ()</dt> 
<dd>Clear the per-filehandle input record separator. This removes the per-filehandle input record separator semantics, reverting the filehandle to the normal global $/ semantics.</dd> 
<dt>tell ( $fh )</dt> 
<dd>&quot;tell&quot; returns the actual file position minus the length of the unget buffer. If you read three bytes, then unget three bytes, &quot;tell&quot; will report a file position of 0. <p>Everything works as expected if you are careful to unget the exact same bytes which you read. However, things get tricky if you unget different bytes. First, the next bytes you read won't be the actual bytes on the filehandle at the position indicated by &quot;tell&quot;. Second, &quot;tell&quot; will return a negative number if you unget more bytes than you read. (This can be problematic since this function returns -1 on error.)</p> </dd> 
<dt>seek ( $fh, [POSITION], [WHENCE] )</dt> 
<dd>&quot;seek&quot; defaults to the standard seek if possible, clearing the unget buffer if it succeeds. If the standard seek fails, then &quot;seek&quot; will attempt to seek within the unget buffer. Note that in this case, you will not be able to seek backward--FileHandle::Unget will only save a buffer for the next bytes to be read. <p>For example, let's say you read 10 bytes from a pipe, then unget the 10 bytes. If you seek 5 bytes forward, you won't be able to read the first five bytes. (Otherwise this module would have to keep around a lot of probably useless data!)</p> </dd>
</dl> <h2>COMPATIBILITY</h2>
<p>To test that this module is indeed a drop-in replacement for FileHandle, the following modules were modified to use FileHandle::Unget, and tested using &quot;make test&quot;. They have all passed.</p> <h2>BUGS</h2>
<p>There is a bug in Perl on Windows that is exposed if you open a stream, then check for eof, then call binmode. For example:</p>

<pre>  # First line
  # Second line
  open FH, &quot;$^X -e \&quot;open F, '$0';binmode STDOUT;print &lt;F&gt;\&quot; |&quot;;
  eof(FH);
  binmode(FH);
  print &quot;First line:&quot;, scalar &lt;FH&gt;, &quot;\n&quot;;
  print &quot;Second line:&quot;, scalar &lt;FH&gt;, &quot;\n&quot;;
  close FH;
</pre>
<p>One solution is to make sure that you only call binmode immediately after opening the filehandle. I'm not aware of any workaround for this bug that FileHandle::Unget could implement. However, the module does detect this situation and prints a warning.</p>
<p>Contact david@coppit.org for bug reports and suggestions.</p> <h2>AUTHOR</h2>
<p>David Coppit &lt;david@coppit.org&gt;.</p> <h2>LICENSE</h2>
<p>This code is distributed under the GNU General Public License (GPL) Version 2. See the file LICENSE in the distribution for details.</p> <h2>SEE ALSO</h2>
<p>Mail::Mbox::MessageParser for an example of how to use this package.</p>
