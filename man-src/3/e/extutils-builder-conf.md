---
title: "ExtUtils::Builder::Conf(3)"
name: "extutils-builder-conf"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-builder-conf/"
description: "ExtUtils::Builder::Conf – Configure-time utilities for using C headers, libraries, or OS features"
---

<p>ExtUtils::Builder::Conf – Configure-time utilities for using C headers, libraries, or OS features</p> <h2>VERSION</h2>
<p>version 0.037</p> <h2>SYNOPSIS</h2>
<pre><code> load_extension("ExtUtils::Builder::Conf");
 assert_compile_run(diag =&gt; 'no PF_MOONLASER', source =&gt; &lt;&lt;'EOF');
 #include &lt;stdio.h&gt;
 #include &lt;sys/socket.h&gt;
 int main(int argc, char *argv[]) {
   printf("PF_MOONLASER is %d\n", PF_MOONLASER);
   return 0;
 }
 EOF</code></pre><h2>DESCRIPTION</h2>
<p>Often Perl modules are written to wrap functionality found in existing C headers, libraries, or to use OS-specific features. It is useful to check for the existance of these requirements before attempting to actually build the module.</p>
<p>Objects in this class provide an extension around ExtUtils::Builder::Compiler to simplify the creation of a <i>.c</i> file, compiling, linking and running it, to test if a certain feature is present.</p>
<p>It may also be necessary to search for the correct library to link against, or for the right include directories to find header files in. This class also provides assistance here.</p> <h2>DELEGATES</h2> <h3>try_compile_run</h3>
<pre> $success = try_compile_run(%args);
</pre>
<p>Try to compile, link, and execute a C program whose source is given. Returns true if the program compiled and linked, and exited successfully. Returns false if any of these steps fail.</p>
<p>Takes the following named arguments:</p>
<dl> 
<dt>source =&gt; STRING</dt> 
<dd>The source code of the C program to try compiling, building, and running.</dd> 
<dt>defines =&gt; HASH</dt> 
<dd>Optional. A set of defines to be passed to the compiler.</dd> 
<dt>extra_compiler_flags =&gt; ARRAY</dt> 
<dd>Optional. If specified, pass extra flags to the compiler.</dd> 
<dt>extra_linker_flags =&gt; ARRAY</dt> 
<dd>Optional. If specified, pass extra flags to the linker.</dd> 
<dt>include_dirs =&gt; ARRAY</dt> 
<dd>Optional. If specified, pass extra include dirs to the compiler.</dd> 
<dt>libraries =&gt; ARRAY</dt> 
<dd>Optional. If specified, pass extra libaries to the linker.</dd> 
<dt>library_dirs =&gt; ARRAY</dt> 
<dd>Optional. If specified, pass extra libary directories to the linker.</dd> 
<dt>quiet =&gt; BOOL</dt> 
<dd>This makes &quot;try_compile_run&quot; run quietly.</dd> 
<dt>define =&gt; STRING</dt> 
<dd>Optional. If specified, then the named symbol will be defined if the program ran successfully. This will either on the C compiler commandline (by passing an option &quot;-D<i>SYMBOL</i>&quot;), in the &quot;defines&quot; method, or via the &quot;write_defines&quot; method.</dd> 
<dt>push_args =&gt; BOOL</dt> 
<dd>If true, any of &quot;extra_compiler_flags&quot;, &quot;extra_linker_flags&quot;, &quot;include_dirs&quot;, &quot;libraries&quot;, &quot;library_dirs&quot; or &quot;defines&quot; will have its value pushed on success (e.g. &quot;push_include_dirs&quot; for the &quot;include_dirs&quot; argument).</dd>
</dl> <h3>assert_compile_run</h3>
<pre> assert_compile_run(%args);
</pre>
<p>Calls &quot;try_compile_run&quot;. If it fails, die with an &quot;OS unsupported&quot; message. Useful to call from <i>Build.PL</i> or <i>Makefile.PL</i>.</p>
<p>Takes one extra optional argument:</p>
<dl> 
<dt>diag =&gt; STRING</dt> 
<dd>If present, this string will be appended to the failure message if one is generated. It may provide more useful information to the user on why the OS is unsupported.</dd>
</dl> <h3>try_find_compiler_flags_for</h3>
<pre> $success = try_find_compiler_flags_for(%args);
</pre>
<p>Try to compile, link and execute the given source, using extra compiler flags.</p>
<p>When a usable combination is found, the flags are stored in the object for use in further compile operations, or returned by &quot;extra_compiler_flags&quot;. The method then returns true.</p>
<p>If no usable combination is found, it returns false.</p>
<p>Takes the following extra arguments:</p>
<dl> 
<dt>source =&gt; STRING</dt> 
<dd>Source code to compile</dd> 
<dt>cflags =&gt; ARRAY of ARRAYs</dt> 
<dd>Gives a list of sets of flags. Each set of flags should be strings in its own array reference.</dd> 
<dt>define =&gt; STRING</dt> 
<dd>Optional. If specified, then the named symbol will be defined if the program ran successfully. This will either on the C compiler commandline (by passing an option &quot;-D<i>SYMBOL</i>&quot;), in the &quot;defines&quot; method, or via the &quot;write_defines&quot; method.</dd>
</dl> <h3>try_find_include_dirs_for</h3>
<pre> $success = try_find_include_dirs_for(%args);
</pre>
<p>Try to compile, link and execute the given source, using extra include directories.</p>
<p>When a usable combination is found, the directories required are stored in the object for use in further compile operations, or returned by &quot;include_dirs&quot;. The method then returns true.</p>
<p>If no a usable combination is found, it returns false.</p>
<p>Takes the following arguments:</p>
<dl> 
<dt>source =&gt; STRING</dt> 
<dd>Source code to compile</dd> 
<dt>dirs =&gt; ARRAY of ARRAYs</dt> 
<dd>Gives a list of sets of dirs. Each set of dirs should be strings in its own array reference.</dd> 
<dt>define =&gt; STRING</dt> 
<dd>Optional. If specified, then the named symbol will be defined if the program ran successfully. This will either on the C compiler commandline (by passing an option &quot;-D<i>SYMBOL</i>&quot;), in the &quot;defines&quot; method, or via the &quot;write_defines&quot; method.</dd>
</dl> <h3>try_find_libraries_for</h3>
<pre> $success = try_find_libraries_for(%args);
</pre>
<p>Try to compile, link and execute the given source, when linked against a given set of extra libraries.</p>
<p>When a usable combination is found, the libraries required are stored in the object for use in further link operations, or returned by &quot;libraries&quot;. The method then returns true.</p>
<p>If no usable combination is found, it returns false.</p>
<p>Takes the following arguments:</p>
<dl> 
<dt>source =&gt; STRING</dt> 
<dd>Source code to compile</dd> 
<dt>libs =&gt; ARRAY of STRINGs</dt> 
<dd>Gives a list of sets of libraries. Each set of libraries should be space-separated.</dd> 
<dt>define =&gt; STRING</dt> 
<dd>Optional. If specified, then the named symbol will be defined if the program ran successfully. This will either on the C compiler commandline (by passing an option &quot;-D<i>SYMBOL</i>&quot;), in the &quot;defines&quot; method, or via the &quot;write_defines&quot; method.</dd>
</dl> <h3>try_find_library_dirs_for</h3>
<pre> $success = try_find_library_dirs_for(%args);
</pre>
<p>Try to compile, link and execute the given source, using extra library directories.</p>
<p>When a usable combination is found, the directories required are stored in the object for use in further compile operations, or returned by &quot;library_dirs&quot;. The method then returns true.</p>
<p>If no a usable combination is found, it returns false.</p>
<p>Takes the following arguments:</p>
<dl> 
<dt>source =&gt; STRING</dt> 
<dd>Source code to compile</dd> 
<dt>dirs =&gt; ARRAY of ARRAYs</dt> 
<dd>Gives a list of sets of dirs. Each set of dirs should be strings in its own array reference.</dd> 
<dt>define =&gt; STRING</dt> 
<dd>Optional. If specified, then the named symbol will be defined if the program ran successfully. This will either on the C compiler commandline (by passing an option &quot;-D<i>SYMBOL</i>&quot;), in the &quot;defines&quot; method, or via the &quot;write_defines&quot; method.</dd>
</dl> <h3>try_find_standard_for</h3>
<pre> $success = try_find_standard_for(%args)
</pre>
<p>Try to compile, link and execute the given source, using a given standard.</p>
<p>When a usable standard is found, the standard is stored in the object for use in further compile operations, or returned by &quot;standard&quot;. The method then returns true.</p>
<p>If no a usable standard is found, it returns false.</p>
<p>Takes the following arguments:</p>
<dl> 
<dt>source =&gt; STRING</dt> 
<dd>Source code to compile</dd> 
<dt>standards =&gt; ARRAY of STRINGs</dt> 
<dd>Gives a list of standards. &quot;undef&quot; is treated as no explicit standard.</dd> 
<dt>define =&gt; STRING</dt> 
<dd>Optional. If specified, then the named symbol will be defined if the program ran successfully. This will either on the C compiler commandline (by passing an option &quot;-D<i>SYMBOL</i>&quot;), in the &quot;defines&quot; method, or via the &quot;write_defines&quot; method.</dd>
</dl> <h3>find_compiler_flags_for</h3>
<pre> find_compiler_flags_for(%args);
</pre> <h3>find_include_dirs_for</h3>
<pre> find_include_dirs_for(%args);
</pre> <h3>find_libraries_for</h3>
<pre> find_libraries_for(%args);
</pre> <h3>find_library_dirs_for</h3>
<pre> find_library_dirs_for(%args);
</pre> <h3>find_standard_for</h3>
<pre> find_standard_for(%args)
</pre>
<p>Calls &quot;try_find_compiler_flags_for&quot;, &quot;try_find_include_dirs_for&quot;, &quot;try_find_libraries_for&quot;, &quot;try_find_library_dirs_for&quot; or &quot;try_find_standard_for&quot; respectively. If it fails, die with an &quot;OS unsupported&quot; message.</p>
<p>Each method takes one extra optional argument:</p>
<dl> 
<dt>diag =&gt; STRING</dt> 
<dd>If present, this string will be appended to the failure message if one is generated. It may provide more useful information to the user on why the OS is unsupported.</dd>
</dl> <h3>include_dirs</h3>
<pre> $dirs = include_dirs;
</pre>
<p>Returns the currently-configured include directories as an array.</p> <h3>library_dirs</h3>
<pre> $dirs = library_dirs;
</pre>
<p>Returns the currently-configured library directories as an array.</p> <h3>libraries</h3>
<pre> $libs = libraries;
</pre>
<p>Returns the currently-configured libraries as an array.</p> <h3>extra_compiler_flags</h3>
<pre> $flags = extra_compiler_flags;
</pre>
<p>Returns the currently-configured extra compiler flags as an array.</p> <h3>extra_linker_flags</h3>
<pre> $flags = extra_linker_flags;
</pre>
<p>Returns the currently-configured extra linker flags as an array.</p> <h3>push_include_dirs</h3>
<pre> push_include_dirs(@dirs);
</pre>
<p>Adds more include directories</p> <h3>push_library_dirs</h3>
<pre> push_library_dirs(@dirs);
</pre>
<p>Adds more library directories</p> <h3>push_libraries</h3>
<pre> push_libraries(@libs);
</pre>
<p>Adds more libraries</p> <h3>push_extra_compiler_flags</h3>
<pre> push_extra_compiler_flags(@flags);
</pre>
<p>Adds more compiler flags</p> <h3>push_extra_linker_flags</h3>
<pre> push_extra_linker_flags(@flags);
</pre>
<p>Adds more linker flags</p> <h3>define</h3>
<pre> define($symbol);
</pre>
<p>Adds a new defined symbol directly; either by appending to the compiler flags or writing it into the defines file.</p> <h2>EXAMPLES</h2> <h3>Socket Libraries</h3>
<p>Some operating systems provide the BSD sockets API in their primary <i>libc</i>. Others keep it in a separate library which should be linked against. The following example demonstrates how this would be handled.</p>

<pre> find_libraries_for(
   diag =&gt; 'no socket()',
   libs =&gt; [ [], ['socket', 'nsl' ]],
   source =&gt; q[
 #include &lt;sys/socket.h&gt;
 int main(int argc, char *argv) {
  int fd = socket(PF_INET, SOCK_STREAM, 0);
  if (fd &lt; 0)
    return 1;
  return 0;
 }
 ]);
</pre> <h3>Testing For Optional Features</h3>
<p>Sometimes a function or ability may be optionally provided by the OS, or you may wish your module to be useable when only partial support is provided, without requiring it all to be present. In these cases it is traditional to detect the presence of this optional feature in the <i>Build.PL</i> script, and define a symbol to declare this fact if it is found. The XS code can then use this symbol to select between differing implementations. For example, the <i>Build.PL</i>:</p>

<pre> try_compile_run(
   define =&gt; 'HAVE_MANGO',
   source =&gt; &lt;&lt;'EOF');
 #include &lt;mango.h&gt;
 #include &lt;unistd.h&gt;
 int main(void) {
  if (mango() != 0)
    exit(1);
  exit(0);
 }
 EOF
</pre>
<p>If the C code compiles and runs successfully, and exits with a true status, the symbol &quot;HAVE_MANGO&quot; will be defined on the compiler commandline. This allows the XS code to detect it, for example</p>

<pre>   int
   mango()
     CODE:
   #ifdef HAVE_MANGO
       RETVAL = mango();
   #else
       croak(&quot;mango() not implemented&quot;);
   #endif
     OUTPUT:
       RETVAL
</pre>
<p>This module will then still compile even if the operating system lacks this particular function. Trying to invoke the function at runtime will simply throw an exception.</p> <h3>Linux Kernel Headers</h3>
<p>Operating systems built on top of the <i>Linux</i> kernel often share a looser association with their kernel version than most other operating systems. It may be the case that the running kernel is newer, containing more features, than the distribution's <i>libc</i> headers would believe. In such circumstances it can be difficult to make use of new socket options, ioctl()s, etc.. without having the constants that define them and their parameter structures, because the relevant header files are not visible to the compiler. In this case, there may be little choice but to pull in some of the kernel header files, which will provide the required constants and structures.</p>
<p>The Linux kernel headers can be found using the <i>/lib/modules</i> directory. A fragment in <i>Build.PL</i> like the following, may be appropriate.</p>

<pre>   chomp(my $uname_r = `uname -r);
   my @dirs = (
      [],
      [ &quot;/lib/modules/$uname_r/source/include&quot; ],
   );
   find_include_dirs_for(
      diag =&gt; &quot;no PF_MOONLASER&quot;,
      dirs =&gt; \@dirs,
      source =&gt; &lt;&lt;'EOF');
   #include &lt;sys/socket.h&gt;
   #include &lt;moon/laser.h&gt;
   int family = PF_MOONLASER;
   struct laserwl lwl;
   int main(int argc, char *argv[]) {
     return 0;
   }
   EOF
</pre>
<p>This fragment will first try to compile the program as it stands, hoping that the <i>libc</i> headers will be sufficient. If it fails, it will then try including the kernel headers, which should make the constant and structure visible, allowing the program to compile.</p> <h2>AUTHOR</h2>
<p>Leon Timmermans &lt;fawaka@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by Leon Timmermans.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
