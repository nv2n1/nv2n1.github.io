---
title: "FFI::C::PosixFile(3)"
name: "ffi-c-posixfile"
section: "3"
letter: "f"
url: "/docs/linux/man/3-ffi-c-posixfile/"
description: "FFI::C::PosixFile – Perl interface to C File pointer with POSIX extensions"
---

<p>FFI::C::PosixFile – Perl interface to C File pointer with POSIX extensions</p> <h2>VERSION</h2>
<p>version 0.15</p> <h2>SYNOPSIS</h2>
<pre><code> use FFI::C::PosixFile;
 
 my $stdout = FFI::C::PosixFile-&gt;fdopen(1, "w");
 say $stdout-&gt;fileno;  # prints 1</code></pre><h2>DESCRIPTION</h2>
<p>This is a subclass of FFI::C::File which adds a couple of useful POSIX extensions that may not be available on non-POSIX systems. Trying to create an instance of this class will fail on platforms that do not support the extensions.</p> <h2>CONSTRUCTOR</h2> <h3>fopen</h3>
<pre> my $file = FFI::C::PosixFile-&gt;fopen($filename, $mode);
</pre>
<p>Opens the file with the given mode. See your standard library C documentation for the exact format of $mode.</p> <h3>new</h3>
<pre> my $file = FFI::C::PosixFile-&gt;new($ptr);
</pre>
<p>Create a new File instance object from the opaque pointer. Note that it isn't possible to do any error checking on the type, so make sure that the pointer you are providing really is a C file pointer.</p> <h3>fdopen</h3>
<pre> my $file = FFI::C::PosixFile-&gt;fdopen($fd, $mode);
</pre>
<p>Create a new File instance from a POSIX file descriptor.</p> <h2>METHODS</h2> <h3>fileno</h3>
<pre> my $fd = $file-&gt;fileno;
</pre>
<p>Returns the POSIX file descriptor for the file pointer.</p> <h2>SEE ALSO</h2>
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
