---
title: "FFI::Build::File::Base(3)"
name: "ffi-build-file-base"
section: "3"
letter: "f"
url: "/docs/linux/man/3-ffi-build-file-base/"
description: "FFI::Build::File::Base – Base class for File::Build files"
---

<p>FFI::Build::File::Base – Base class for File::Build files</p> <h2>VERSION</h2>
<p>version 2.11</p> <h2>SYNOPSIS</h2>
<p>Create your own file class</p><pre><code> package FFI::Build::File::Foo;
 use parent qw( FFI::Build::File::Base );
 use constant default_suffix =&gt; '.foo';
 use constant default_encoding =&gt; ':utf8';</code></pre><p>Use it:</p><pre><code> # use an existing file in the filesystem
 my $file = FFI::Build::File::Foo-&gt;new('src/myfile.foo');
 
 # generate a temp file with provided content
 # file will be deletd when $file falls out of scope.
 my $file = FFI::Build::File::Foo-&gt;new(\'content for a temp foo');</code></pre><h2>DESCRIPTION</h2>
<p>This class is the base class for other &quot;FFI::Build::File::*&quot; classes.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre> my $file = FFI::Build::File::Base-&gt;new(\$content, %options);
 my $file = FFI::Build::File::Base-&gt;new($filename, %options);
</pre>
<p>Create a new instance of the file class. You may provide either the content of the file as a scalar reference, or the path to an existing filename. Options:</p>
<dl> 
<dt>base</dt> 
<dd>The base name for any temporary file &quot;ffi_build_&quot; by default.</dd> 
<dt>build</dt> 
<dd>The FFI::Build instance to use.</dd> 
<dt>dir</dt> 
<dd>The directory to store any temporary file.</dd> 
<dt>platform</dt> 
<dd>The FFI::Build::Platform instance to use.</dd>
</dl> <h2>METHODS</h2> <h3>default_suffix</h3>
<pre> my $suffix = $file-&gt;default_suffix;
</pre>
<p><b>MUST</b> be overridden in the subclass. This is the standard extension for the file type. &quot;.c&quot; for a C file, &quot;.o&quot; or &quot;.obj&quot; for an object file depending on platform. etc.</p> <h3>default_encoding</h3>
<pre> my $encoding = $file-&gt;default_encoding;
</pre>
<p><b>MUST</b> be overridden in the subclass. This is the passed to &quot;binmode&quot; when the file is opened for reading or writing.</p> <h3>accept_suffix</h3>
<pre> my @suffix_list = $file-&gt;accept_suffix;
</pre>
<p>Returns a list of regexes that recognize the file type.</p> <h3>path</h3>
<pre> my $path = $file-&gt;path;
</pre>
<p>The full or relative path to the file.</p> <h3>basename</h3>
<pre> my $basename = $file-&gt;basename;
</pre>
<p>The base filename part of the path.</p> <h3>dirname</h3>
<pre> my $dir = $file-&gt;dirname;
</pre>
<p>The directory part of the path.</p> <h3>is_temp</h3>
<pre> my $bool = $file-&gt;is_temp;
</pre>
<p>Returns true if the file is temporary, that is, it will be deleted when the file object falls out of scope. You can call &quot;keep&quot;, to keep the file.</p> <h3>platform</h3>
<pre> my $platform = $file-&gt;platform;
</pre>
<p>The FFI::Build::Platform instance used for this file object.</p> <h3>build</h3>
<pre> my $build = $file-&gt;build;
</pre>
<p>The FFI::Build instance used for this file object, if any.</p> <h3>native</h3>
<pre> my $path = $file-&gt;native;
</pre>
<p>Returns the operating system native version of the filename path. On Windows, this means that forward slash &quot;\&quot; is used instead of backslash &quot;/&quot;.</p> <h3>slurp</h3>
<pre> my $content = $file-&gt;slurp;
</pre>
<p>Returns the content of the file.</p> <h3>keep</h3>
<pre> $file-&gt;keep;
</pre>
<p>Turns off the temporary flag on the file object, meaning it will not automatically be deleted when the file object is deallocated or falls out of scope.</p> <h3>build_item</h3>
<pre> $file-&gt;build_item;
</pre>
<p>Builds the file into its natural output type, usually an object file. It returns a new file instance, or if the file is an object file then it returns empty list.</p> <h3>build_all</h3>
<pre> $file-&gt;build_all;
</pre>
<p>If implemented the file in question can directly create a shared or dynamic library without needing a link step. This is useful for languages that have their own build systems.</p> <h3>needs_rebuild</h3>
<pre> my $bool = $file-&gt;needs_rebuild
</pre> <h3>ld</h3> <h2>AUTHOR</h2>
<p>Author: Graham Ollis &lt;plicease@cpan.org&gt;</p>
<p>Contributors:</p>
<p>Bakkiaraj Murugesan (bakkiaraj)</p>
<p>Dylan Cali (calid)</p>
<p>pipcet</p>
<p>Zaki Mughal (zmughal)</p>
<p>Fitz Elliott (felliott)</p>
<p>Vickenty Fesunov (vyf)</p>
<p>Gregor Herrmann (gregoa)</p>
<p>Shlomi Fish (shlomif)</p>
<p>Damyan Ivanov</p>
<p>Ilya Pavlov (Ilya33)</p>
<p>Petr Písař (ppisar)</p>
<p>Mohammad S Anwar (MANWAR)</p>
<p>Håkon Hægland (hakonhagland, HAKONH)</p>
<p>Meredith (merrilymeredith, MHOWARD)</p>
<p>Diab Jerius (DJERIUS)</p>
<p>Eric Brine (IKEGAMI)</p>
<p>szTheory</p>
<p>José Joaquín Atria (JJATRIA)</p>
<p>Pete Houston (openstrike, HOUSTON)</p>
<p>Lukas Mai (MAUKE)</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015-2022 by Graham Ollis.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
