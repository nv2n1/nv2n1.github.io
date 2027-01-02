---
title: "FFI::C::File(3)"
name: "ffi-c-file"
section: "3"
letter: "f"
url: "/docs/linux/man/3-ffi-c-file/"
description: "FFI::C::File – Perl interface to C File pointer"
---

<p>FFI::C::File – Perl interface to C File pointer</p> <h2>VERSION</h2>
<p>version 0.15</p> <h2>SYNOPSIS</h2>
<pre><code> use FFI::C::File;
 
 my $file1 = FFI::C::File-&gt;fopen("foo.txt", "w");
 my $content1 = "hello world!\n";
 $file1-&gt;fwrite(\$content1, length $content);
 $file1-&gt;fclose;
 
 my $file2 = FFI::C::File-&gt;fopen("foo.txt", "r");
 # take gets the file pointer, $file2 is no longer
 # usable.
 my $ptr = $file2-&gt;take;
 
 # reconstitute the File object using the same file
 # pointer
 my $file3 = FFI::C::File-&gt;new($ptr);
 my $content3 = "\0" x length $content;
 $file3-&gt;fread(\$content3, length $content);
 print $content3;  # "hello world!\n";</code></pre><h2>DESCRIPTION</h2>
<p>This class provides an interface to the standard C library file pointers. Normally from Perl you want to use the native Perl file interfaces, but sometimes you might be working with a C library that uses C library file pointers (anytime you see the &quot;FILE*&quot; type this is the case), and having C native interface can be useful.</p>
<p>For example, if you have a C function that takes a file pointer:</p>

<pre> void foo(FILE *fp);
</pre>
<p>You can use it from your Perl code like so:</p>

<pre> use FFI::Platypus 1.00;
 use FFI::C::File;
 
 my $ffi = FFI::Platypus-&gt;new( api =&gt; 1 );
 $ffi-&gt;attach( foo =&gt; ['object(FFI::C::File)'] );
 
 my $file = FFI::C::File-&gt;fopen(&quot;foo.txt&quot;, &quot;r&quot;);
 foo($file);
</pre>
<p>As long as this class &quot;owns&quot; the file pointer it will close it automatically when it falls out of scope. If the C API you are calling is taking ownership of the file pointer and is expected to close the file itself, then you can use the take method to take the file pointer. Once this method is called, the file object is no longer usable (though it can be later reconstituted using the &quot;new&quot; constructor).</p>

<pre> use FFI::Platypus 1.00;
 use FFI::C::File;
 
 my $ffi = FFI::Platypus-&gt;new( api =&gt; 1 );
 $ffi-&gt;attach( foo =&gt; ['opaque'] );
 
 my $file = FFI::C::File-&gt;fopen(&quot;foo.txt&quot;, &quot;r&quot;);
 my $ptr = $file-&gt;ptr;
 foo($ptr);
</pre>
<p>Likewise, if a C API returns a file pointer that you are expected to close you can create a new File object from the opaque pointer using the &quot;new&quot; constructor. C:</p>

<pre> FILE *bar();
</pre>
<p>Perl:</p>

<pre> use FFI::Platypus 1.00;
 use FFI::C::File;
 
 my $ffi = FFI::Platypus-&gt;new( api =&gt; 1 );
 $ffi-&gt;attach( bar =&gt; [] =&gt; 'opaque' );
 
 my $ptr = bar();
 my $file = FFI::C::File-&gt;new($ptr);
 # can now read/write etc to/from $file
</pre>
<p>Constructors and methods will throw an exception on errors. End-of-File (EOF) is not considered an error.</p>
<p>The subclass FFI::C::PosixFile extends this class by adding some POSIX extensions for platforms that support them.</p> <h2>CONSTRUCTOR</h2> <h3>fopen</h3>
<pre> my $file = FFI::C::File-&gt;fopen($filename, $mode);
</pre>
<p>Opens the file with the given mode. See your standard library C documentation for the exact format of $mode.</p> <h3>tmpfile</h3>
<pre> my $file = FFI::C::File-&gt;tmpfile;
</pre>
<p>Creates and opens a temporary file. The file is opened as binary file for update. On Windows this may require administrator privileges.</p> <h3>new</h3>
<pre> my $file = FFI::C::File-&gt;new($ptr);
</pre>
<p>Create a new File instance object from the opaque pointer. Note that it isn't possible to do any error checking on the type, so make sure that the pointer you are providing really is a C file pointer.</p> <h2>METHODS</h2> <h3>freopen</h3>
<pre> $file-&gt;freopen($filename, $mode);
</pre>
<p>Re-open the file stream. If $filename is &quot;undef&quot;, then the same file is reopened. This can be useful for reopening a file in a different mode. Note that the mode changes that are allowed are platform dependent.</p>
<p>On some platforms (Linux, macOS and possibly some others) you can pass &quot;undef&quot; as the $filename. This is a way to change the $mode without changing the file.</p> <h3>fread</h3>
<pre> my $bytes = $file-&gt;fread(\$buffer, $size);
</pre>
<p>Read up to $size bytes into $buffer. $buffer must be preallocated, otherwise memory corruption will happen. Returns the number of bytes actually read, which may be fewer than the number of bytes requested if the end of file is reached.</p> <h3>fwrite</h3>
<pre> my $bytes = $file-&gt;fwrite(\$buffer, $size);
</pre>
<p>Write up to $size bytes from $buffer. Returns the number of bytes actually written.</p> <h3>fseek</h3>
<pre> $file-&gt;fseek($offset, $whence);
</pre>
<p>Seek to the specified location in the file. $whence should be one of the following (either strings, or constants can be used, the constants can be imported from this module):</p>
<dl> 
<dt>'set' | SEEK_SET</dt> 
<dd>Relative to the start of the file</dd> 
<dt>'cur' | SEEK_CUR</dt> 
<dd>Relative to the current location of the file pointer.</dd> 
<dt>'end' | SEEK_END</dt> 
<dd>Relative to the end of the file.</dd>
</dl> <h3>ftell</h3>
<pre> my $offset = $file-&gt;ftell;
</pre>
<p>Returns the file position indicator for the file pointer.</p> <h3>rewind</h3>
<pre> $file-&gt;rewind;
</pre>
<p>Moves the file position indicator to the beginning of the file.</p> <h3>fflush</h3>
<pre> $file-&gt;fflush;
</pre>
<p>Flush the file stream.</p> <h3>clearerr</h3>
<pre> $file-&gt;clearerr;
</pre>
<p>Clear the error flag for the file stream.</p> <h3>feof</h3>
<pre> my $bool = $file-&gt;feof;
</pre>
<p>Returns true if the end of file has been reached. False otherwise.</p> <h3>ferror</h3>
<pre> my $error = $file-&gt;ferror;
</pre>
<p>Returns the file error code.</p> <h3>take</h3>
<pre> my $ptr = $file-&gt;take;
</pre>
<p>Takes ownership of the file from the object and returns the opaque file pointer.</p> <h3>fclose</h3>
<pre> $file-&gt;close;
</pre>
<p>Close the file.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>FFI::C</dt> 
 
<dt>FFI::C::Array</dt> 
 
<dt>FFI::C::ArrayDef</dt> 
 
<dt>FFI::C::Def</dt> 
 
<dt>FFI::C::File</dt> 
 
<dt>FFI::C::PosixFile</dt> 
 
<dt>FFI::C::Struct</dt> 
 
<dt>FFI::C::StructDef</dt> 
 
<dt>FFI::C::Union</dt> 
 
<dt>FFI::C::UnionDef</dt> 
 
<dt>FFI::C::Util</dt> 
 
<dt>FFI::Platypus::Record</dt> 

</dl> <h2>AUTHOR</h2>
<p>Graham Ollis &lt;plicease@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2020-2022 by Graham Ollis.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
