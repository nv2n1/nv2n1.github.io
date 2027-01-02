---
title: "FFI::CheckLib(3)"
name: "ffi-checklib"
section: "3"
letter: "f"
url: "/docs/linux/man/3-ffi-checklib/"
description: "FFI::CheckLib – Check that a library is available for FFI"
---

<p>FFI::CheckLib – Check that a library is available for FFI</p> <h2>VERSION</h2>
<p>version 0.31</p> <h2>SYNOPSIS</h2>
<pre><code> use FFI::CheckLib;
 
 check_lib_or_exit( lib =&gt; 'jpeg', symbol =&gt; 'jinit_memory_mgr' );
 check_lib_or_exit( lib =&gt; [ 'iconv', 'jpeg' ] );
 
 # or prompt for path to library and then:
 print "where to find jpeg library: ";
 my $path = &lt;STDIN&gt;;
 check_lib_or_exit( lib =&gt; 'jpeg', libpath =&gt; $path );</code></pre><h2>DESCRIPTION</h2>
<p>This module checks whether a particular dynamic library is available for FFI to use. It is modeled heavily on Devel::CheckLib, but will find dynamic libraries even when development packages are not installed. It also provides a find_lib function that will return the full path to the found dynamic library, which can be feed directly into FFI::Platypus or another FFI system.</p>
<p>Although intended mainly for FFI modules via FFI::Platypus and similar, this module does not actually use any FFI to do its detection and probing. This module does not have any non-core runtime dependencies. The test suite does depend on Test2::Suite.</p> <h2>FUNCTIONS</h2>
<p>All of these take the same named parameters and are exported by default.</p> <h3>find_lib</h3>
<pre> my(@libs) = find_lib(%args);
</pre>
<p>This will return a list of dynamic libraries, or empty list if none were found.</p>
<p>[version 0.05]</p>
<p>If called in scalar context it will return the first library found.</p>
<p>Arguments are key value pairs with these keys:</p>
<dl> 
<dt>lib</dt> 
<dd>Must be either a string with the name of a single library or a reference to an array of strings of library names. Depending on your platform, &quot;CheckLib&quot; will prepend &quot;lib&quot; or append &quot;.dll&quot; or &quot;.so&quot; when searching. <p>[version 0.11]</p> <p>As a special case, if &quot;*&quot; is specified then any libs found will match.</p> </dd> 
<dt>libpath</dt> 
<dd>A string or array of additional paths to search for libraries.</dd> 
<dt>systempath</dt> 
<dd>[version 0.11] <p>A string or array of system paths to search for instead of letting FFI::CheckLib determine the system path. You can set this to &quot;[]&quot; in order to not search <i>any</i> system paths.</p> </dd> 
<dt>symbol</dt> 
<dd>A string or a list of symbol names that must be found.</dd> 
<dt>verify</dt> 
<dd>A code reference used to verify a library really is the one that you want. It should take two arguments, which is the name of the library and the full path to the library pathname. It should return true if it is acceptable, and false otherwise. You can use this in conjunction with FFI::Platypus to determine if it is going to meet your needs. Example:  <pre> use FFI::CheckLib;
 use FFI::Platypus;
 
 my($lib) = find_lib(
   lib =&gt; 'foo',
   verify =&gt; sub {
     my($name, $libpath) = @_;
 
     my $ffi = FFI::Platypus-&gt;new;
     $ffi-&gt;lib($libpath);
 
     my $f = $ffi-&gt;function('foo_version', [] =&gt; 'int');
 
     return $f-&gt;call() &gt;= 500; # we accept version 500 or better
   },
 );
    </pre> </dd> 
<dt>recursive</dt> 
<dd>[version 0.11] <p>Recursively search for libraries in any non-system paths (those provided via &quot;libpath&quot; above).</p> </dd> 
<dt>try_linker_script</dt> 
<dd>[version 0.24] <p>Some vendors provide &quot;.so&quot; files that are linker scripts that point to the real binary shared library. These linker scripts can be used by gcc or clang, but are not directly usable by FFI::Platypus and friends. On select platforms, this options will use the linker command (&quot;ld&quot;) to attempt to resolve the real &quot;.so&quot; for non-binary files. Since there is extra overhead this is off by default.</p> <p>An example is libyaml on Red Hat based Linux distributions. On Debian these are handled with symlinks and no trickery is required.</p> </dd> 
<dt>alien</dt> 
<dd>[version 0.25] <p>If no libraries can be found, try the given aliens instead. The Alien classes specified must provide the Alien::Base interface for dynamic libraries, which is to say they should provide a method called &quot;dynamic_libs&quot; that returns a list of dynamic libraries.</p> <p>[version 0.28]</p> <p>In 0.28 and later, if the Alien is not installed then it will be ignored and this module will search in system or specified directories only. This module <i>will</i> still throw an exception, if the Alien doesn't look like a module name or if it does not provide a &quot;dynamic_libs&quot; method (which is implemented by all Alien::Base subclasses).</p> <p>[version 0.30] [breaking change]</p> <p>Starting with version 0.30, libraries provided by Aliens is preferred over the system libraries. The original thinking was that you want to prefer the system libraries because they are more likely to get patched with regular system updates. Unfortunately, the reason a module needs to install an Alien is likely because the system library is not new enough, so we now prefer the Aliens instead.</p> </dd>
</dl> <h3>assert_lib</h3>
<pre> assert_lib(%args);
</pre>
<p>This behaves exactly the same as find_lib, except that instead of returning empty list of failure it throws an exception.</p> <h3>check_lib_or_exit</h3>
<pre> check_lib_or_exit(%args);
</pre>
<p>This behaves exactly the same as assert_lib, except that instead of dying, it warns (with exactly the same error message) and exists. This is intended for use in &quot;Makefile.PL&quot; or &quot;Build.PL&quot;</p> <h3>find_lib_or_exit</h3>
<p>[version 0.05]</p>

<pre> my(@libs) = find_lib_or_exit(%args);
</pre>
<p>This behaves exactly the same as find_lib, except that if the library is not found, it will call exit with an appropriate diagnostic.</p> <h3>find_lib_or_die</h3>
<p>[version 0.06]</p>

<pre> my(@libs) = find_lib_or_die(%args);
</pre>
<p>This behaves exactly the same as find_lib, except that if the library is not found, it will die with an appropriate diagnostic.</p> <h3>check_lib</h3>
<pre> my $bool = check_lib(%args);
</pre>
<p>This behaves exactly the same as find_lib, except that it returns true (1) on finding the appropriate libraries or false (0) otherwise.</p> <h3>which</h3>
<p>[version 0.17]</p>

<pre> my $path = which($name);
</pre>
<p>Return the path to the first library that matches the given name.</p>
<p>Not exported by default.</p> <h3>where</h3>
<p>[version 0.17]</p>

<pre> my @paths = where($name);
</pre>
<p>Return the paths to all the libraries that match the given name.</p>
<p>Not exported by default.</p> <h3>has_symbols</h3>
<p>[version 0.17]</p>

<pre> my $bool = has_symbols($path, @symbol_names);
</pre>
<p>Returns true if <i>all</i> of the symbols can be found in the dynamic library located at the given path. Can be useful in conjunction with &quot;verify&quot; with &quot;find_lib&quot; above.</p>
<p>Not exported by default.</p> <h3>system_path</h3>
<p>[version 0.20]</p>

<pre> my $path = FFI::CheckLib::system_path;
</pre>
<p>Returns the system path as a list reference. On some systems, this is &quot;PATH&quot; on others it might be &quot;LD_LIBRARY_PATH&quot; on still others it could be something completely different. So although you <i>may</i> add items to this list, you should probably do some careful consideration before you do so.</p>
<p>This function is not exportable, even on request.</p> <h2>ENVIRONMENT</h2>
<p>FFI::CheckLib responds to these environment variables:</p>
<dl> 
<dt>FFI_CHECKLIB_PACKAGE</dt> 
<dd>On macOS platforms with Homebrew &lt;http://brew.sh&gt; and/or MacPorts &lt;https://www.macports.org&gt; installed, their corresponding lib paths will be automatically appended to $system_path. In case of having both managers installed, Homebrew will appear before. <p>This behaviour can be overridden using the environment variable &quot;FFI_CHECKLIB_PACKAGE&quot;.</p> <p>Allowed values are:</p> <p>- &quot;none&quot;: Won't use either Homebrew's path nor MacPorts - &quot;homebrew&quot;: Will append &quot;$(brew --prefix)/lib&quot; to the system paths - &quot;macports&quot;: Will append &quot;port&quot;'s default lib path</p> <p>A comma separated list is also valid:</p>  <pre> export FFI_CHECKLIB_PACKAGE=macports,homebrew
    </pre> <p>Order matters. So in this example, MacPorts' lib path appears before Homebrew's path.</p> </dd> 
<dt>FFI_CHECKLIB_PATH</dt> 
<dd>List of directories that will be considered by FFI::CheckLib as additional &quot;system directories&quot;. They will be searched before other system directories but after &quot;libpath&quot;. The variable is colon separated on Unix and semicolon separated on Windows. If you use this variable, &quot;FFI_CHECKLIB_PACKAGE&quot; will be ignored.</dd> 
<dt>PATH</dt> 
<dd>On Windows the &quot;PATH&quot; environment variable will be used as a search path for libraries.</dd>
</dl>
<p>On some operating systems &quot;LD_LIBRARY_PATH&quot;, &quot;DYLD_LIBRARY_PATH&quot;, &quot;DYLD_FALLBACK_LIBRARY_PATH&quot; or others <i>may</i> be used as part of the search for dynamic libraries and <i>may</i> be used (indirectly) by FFI::CheckLib as well.</p> <h2>FAQ</h2>
<dl> 
<dt>Why not just use &quot;dlopen&quot;?</dt> 
<dd>Calling &quot;dlopen&quot; on a library name and then &quot;dlclose&quot; immediately can tell you if you have the exact name of a library available on a system. It does have a number of drawbacks as well.</dd>
</dl> <dl> 
<dt>No absolute or relative path</dt> 
<dd>It only tells you that the library is <i>somewhere</i> on the system, not having the absolute or relative path makes it harder to generate useful diagnostics.</dd> 
<dt>POSIX only</dt> 
<dd>This doesn't work on non-POSIX systems like Microsoft Windows. If you are using a POSIX emulation layer on Windows that provides &quot;dlopen&quot;, like Cygwin, there are a number of gotchas there as well. Having a layer written in Perl handles this means that developers on Unix can develop FFI that will more likely work on these platforms without special casing them.</dd> 
<dt>inconsistent implementations</dt> 
<dd>Even on POSIX systems you have inconsistent implementations. OpenBSD for example don't usually include symlinks for &quot;.so&quot; files meaning you need to know the exact &quot;.so&quot; version.</dd> 
<dt>non-system directories</dt> 
<dd>By default &quot;dlopen&quot; only works for libraries in the system paths. Most platforms have a way of configuring the search for different non-system paths, but none of them are portable, and are usually discouraged anyway. Alien and friends need to do searches for dynamic libraries in non-system directories for &quot;share&quot; installs.</dd>
</dl> 
<dl> 
<dt>My 64-bit Perl is misconfigured and has 32-bit libraries in its search path. Is that a bug in FFI::CheckLib?</dt> 
<dd>Nope.</dd> 
<dt>The way FFI::CheckLib is implemented it won't work on AIX, HP-UX, OpenVMS or Plan 9.</dt> 
<dd>I know for a fact that it doesn't work on AIX <i>as currently implemented</i> because I used to develop on AIX in the early 2000s, and I am aware of some of the technical challenges. There are probably other systems that it won't work on. I would love to add support for these platforms. Realistically these platforms have a tiny market share, and absent patches from users or the companies that own these operating systems (patches welcome), or hardware / CPU time donations, these platforms are unsupportable anyway.</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>FFI::Platypus</dt> 
<dd>Call library functions dynamically without a compiler.</dd> 
<dt>Dist::Zilla::Plugin::FFI::CheckLib</dt> 
<dd>Dist::Zilla plugin for this module.</dd>
</dl> <h2>AUTHOR</h2>
<p>Author: Graham Ollis &lt;plicease@cpan.org&gt;</p>
<p>Contributors:</p>
<p>Bakkiaraj Murugesan (bakkiaraj)</p>
<p>Dan Book (grinnz, DBOOK)</p>
<p>Ilya Pavlov (Ilya, ILUX)</p>
<p>Shawn Laffan (SLAFFAN)</p>
<p>Petr Písař (ppisar)</p>
<p>Michael R. Davis (MRDVT)</p>
<p>Shawn Laffan (SLAFFAN)</p>
<p>Carlos D. Álvaro (cdalvaro)</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014-2022 by Graham Ollis.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
