---

title: "pp(1)"
name: "pp"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pp/"
description: "pp – PAR Packager"
---

<p>pp – PAR Packager</p> <h2>SYNOPSIS</h2>
<pre><code>pp [ -ABCEFILMPTSVXacdefghilmnoprsuvxz ] [ parfile | scriptfile ]...</code></pre><h2>EXAMPLES</h2>
<p>Note: When running on Microsoft Windows, the <i>a.out</i> below will be replaced by <i>a.exe</i> instead.</p>

<pre>    % pp hello.pl               # Pack 'hello.pl' into executable 'a.out'
    % pp -o hello hello.pl      # Pack 'hello.pl' into executable 'hello'
                                # (or 'hello.exe' on Win32)
    % pp -o foo foo.pl bar.pl   # Pack 'foo.pl' and 'bar.pl' into 'foo'
    % ./foo                     # Run 'foo.pl' inside 'foo'
    % mv foo bar; ./bar         # Run 'bar.pl' inside 'foo'
    % mv bar baz; ./baz         # Error: Can't open perl script &quot;baz&quot;
    % pp -p file                # Creates a PAR file, 'a.par'
    % pp -o hello a.par         # Pack 'a.par' to executable 'hello'
    % pp -S -o hello file       # Combine the two steps above
    % pp -p -o out.par file     # Creates 'out.par' from 'file'
    % pp -B -p -o out.par file  # same as above, but bundles core modules
                                # and removes any local paths from @INC
    % pp -P -o out.pl file      # Creates 'out.pl' from 'file'
    % pp -B -p -o out.pl file   # same as above, but bundles core modules
                                # and removes any local paths from @INC
                                # (-B is assumed when making executables)
    % pp -e &quot;print 123&quot;         # Pack a one-liner into 'a.out'
    % pp -p -e &quot;print 123&quot;      # Creates a PAR file 'a.par'
    % pp -P -e &quot;print 123&quot;      # Creates a perl script 'a.pl'
    % pp -c hello               # Check dependencies from &quot;perl -c hello&quot;
    % pp -x hello               # Check dependencies from &quot;perl hello&quot;
    % pp -n -x hello            # same as above, but skips static scanning
    % pp -I /foo hello          # Extra include paths
    % pp -M Foo::Bar hello      # Extra modules in the include path
    % pp -M abbrev.pl hello     # Extra libraries in the include path
    % pp -X Foo::Bar hello      # Exclude modules
    % pp -a data.txt hello      # Additional data files
    % pp -r hello               # Pack 'hello' into 'a.out', runs 'a.out'
    % pp -r hello a b c         # Pack 'hello' into 'a.out', runs 'a.out'
                                # with arguments 'a b c'
    % pp hello --log=c          # Pack 'hello' into 'a.out', logs
                                # messages into 'c'
    # Pack 'hello' into a console-less 'out.exe' (Win32 only)
    % pp --gui -o out.exe hello
    % pp @file hello.pl         # Pack 'hello.pl' but read _additional_
                                # options from file 'file'
</pre> <h2>DESCRIPTION</h2>
<p><i>pp</i> creates standalone executables from Perl programs, using the compressed packager provided by PAR, and dependency detection heuristics offered by Module::ScanDeps. Source files are compressed verbatim without compilation.</p>
<p>You may think of <i>pp</i> as &quot;<i>perlcc</i> that works without hassle&quot;. :-)</p>
<p>A GUI interface is also available as the <i>tkpp</i> command.</p>
<p>It does <b>not</b> provide the compilation-step acceleration provided by <i>perlcc</i> (however, see <b>-f</b> below for byte-compiled, source-hiding techniques), but makes up for it with better reliability, smaller executable size, and full retrieval of original source code.</p>
<p>When a single input program is specified, the resulting executable will behave identically as that program. However, when multiple programs are packaged, the produced executable will run the one that has the same basename as $0 (i.e. the filename used to invoke it). If nothing matches, it dies with the error &quot;Can't open perl script &quot;$0&quot;&quot;.</p> <h2>OPTIONS</h2>
<p>Options are available in a <i>short</i> form and a <i>long</i> form. For example, the three lines below are all equivalent:</p>

<pre>    % pp -o output.exe input.pl
    % pp --output output.exe input.pl
    % pp --output=output.exe input.pl
</pre>
<p>Since the command lines can become sufficiently long to reach the limits imposed by some shells, it is possible to have <i>pp</i> read some of its options from one or more text files. The basic usage is to just include an argument starting with an 'at' (@) sigil. This argument will be interpreted as a file to read options from. Mixing ordinary options and @file options is possible. This is implemented using the Getopt::ArgvFile module, so read its documentation for advanced usage. Note that Getopt::ArgvFile is used here with parameter &quot;resolveEnvVars=1&quot;, i.e. substrings of the form ${<i>FOO</i>&quot;}&quot; in the contents of @file are replaced with the value of environment variable <i>FOO</i>.</p>
<dl> 
<dt><b>-a</b>, <b>--addfile</b>=<i>FILE</i>|<i>DIR</i></dt> 
<dd>Add an extra file into the package. If the file is a directory, recursively add all files inside that directory, with links turned into actual files. <p>By default, files are placed under &quot;/&quot; inside the package with their original names. You may override this by appending the target filename after a &quot;;&quot;, like this:</p>  <pre>    % pp -a &quot;old_filename.txt;new_filename.txt&quot;
    % pp -a &quot;old_dirname;new_dirname&quot;
    </pre> <p>You may specify &quot;-a&quot; multiple times.</p> </dd> 
<dt><b>-A</b>, <b>--addlist</b>=<i>FILE</i></dt> 
<dd>Read a list of file/directory names from <i>FILE</i>, adding them into the package. Each line in <i>FILE</i> is taken as an argument to <b>-a</b> above. <p>You may specify &quot;-A&quot; multiple times.</p> </dd> 
<dt><b>-B</b>, <b>--bundle</b></dt> 
<dd>Bundle core modules in the resulting package. This option is enabled by default, except when &quot;-p&quot; or &quot;-P&quot; is specified. <p>Since PAR version 0.953, this also strips any local paths from the list of module search paths @INC before running the contained script.</p> </dd> 
<dt><b>-C</b>, <b>--clean</b></dt> 
<dd>Clean up temporary files extracted from the application at runtime. By default, these files are cached in the temporary directory; this allows the program to start up faster next time.</dd> 
<dt><b>-c</b>, <b>--compile</b></dt> 
<dd>Run &quot;perl -c inputfile&quot; to determine additional run-time dependencies.</dd> 
<dt><b>-cd</b>, <b>--cachedeps</b>=<i>FILE</i></dt> 
<dd>Use <i>FILE</i> to cache detected dependencies. Creates <i>FILE</i> unless present. This will speed up the scanning process on subsequent runs.</dd> 
<dt><b>-d</b>, <b>--dependent</b></dt> 
<dd>Reduce the executable size by not including a copy of perl interpreter. Executables built this way will need a separate <i>perl5x.dll</i> or <i>libperl.so</i> to function correctly. This option is only available if perl is built as a shared library.</dd> 
<dt><b>-e</b>, <b>--eval</b>=<i>STRING</i></dt> 
<dd>Package a one-liner, much the same as &quot;perl -e '...'&quot;</dd> 
<dt><b>-E</b>, <b>--evalfeature</b>=<i>STRING</i></dt> 
<dd>Behaves just like &quot;-e&quot;, except that it implicitly enables all optional features (in the main compilation unit) with Perl 5.10 and later. See feature.</dd> 
<dt><b>-x</b>, <b>--execute</b></dt> 
<dd>Run &quot;perl inputfile&quot; to determine additional run-time dependencies. <p>Using this option, <i>pp</i> may be able to detect the use of modules that can't be determined by static analysis of &quot;inputfile&quot;. Examples are stuff loaded by run-time loaders like Module::Runtime or &quot;plugin&quot; loaders like Module::Loader. Note that which modules are detected depends on which parts of your program are exercised when running &quot;inputfile&quot;. E.g. if your program immediately terminates when run as &quot;perl inputfile&quot; because it lacks mandatory arguments, then this option will probably have no effect. You may use <b>--xargs</b> to supply arguments in this case.</p> </dd> 
<dt><b>--xargs</b>=<i>STRING</i></dt> 
<dd>If <b>-x</b> is given, splits the &quot;STRING&quot; using the function &quot;shellwords&quot; from Text::ParseWords and passes the result as @ARGV when running &quot;perl inputfile&quot;.</dd> 
<dt><b>-X</b>, <b>--exclude</b>=<i>MODULE</i></dt> 
<dd>Exclude the given module from the dependency search path and from the package. If the given file is a zip or par or par executable, all the files in the given file (except MANIFEST, META.yml and script/*) will be excluded and the output file will &quot;use&quot; the given file at runtime.</dd> 
<dt><b>-f</b>, <b>--filter</b>=<i>FILTER</i></dt> 
<dd>Filter source script(s) with a PAR::Filter subclass. You may specify multiple such filters. <p>If you wish to hide the source code from casual prying, this will do:</p>  <pre>    % pp -f Bleach source.pl
    </pre> <p>If you are more serious about hiding your source code, you should have a look at Steve Hay's PAR::Filter::Crypto module. Make sure you understand the Filter::Crypto caveats!</p> <p>Note: Most filters are incompatible with &quot;__DATA__&quot; sections in your source. The packed executable typically aborts with an error message like</p>  <pre>  readline() on unopened filehandle DATA at (eval 13) line 3.
    </pre> </dd> 
<dt><b>-g</b>, <b>--gui</b></dt> 
<dd>Build an executable that does not have a console window. This option is ignored on non-MSWin32 platforms or when &quot;-p&quot; is specified.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show basic usage information.</dd> 
<dt><b>-I</b>, <b>--lib</b>=<i>DIR</i></dt> 
<dd>Add the given directory to the perl module search path. May be specified multiple times.</dd> 
<dt><b>-l</b>, <b>--link</b>=<i>FILE</i>|<i>LIBRARY</i></dt> 
<dd>Add the given shared library (a.k.a. shared object or DLL) into the packed file. Also accepts names under library paths; i.e. &quot;-l ncurses&quot; means the same thing as &quot;-l libncurses.so&quot; or &quot;-l /usr/local/lib/libncurses.so&quot; in most Unixes. May be specified multiple times.</dd> 
<dt><b>-L</b>, <b>--log</b>=<i>FILE</i></dt> 
<dd>Log the output of packaging to a file rather than to stdout.</dd> 
<dt><b>-F</b>, <b>--modfilter</b>=<i>FILTER[=REGEX]</i>,</dt> 
<dd>Filter included perl module(s) with a PAR::Filter subclass. You may specify multiple such filters. <p>By default, the <i>PodStrip</i> filter is applied. In case that causes trouble, you can turn this off by setting the environment variable &quot;PAR_VERBATIM&quot; to 1.</p> <p>Since PAR 0.958, you can use an optional regular expression (<i>REGEX</i> above) to select the files in the archive which should be filtered. The regular expression is matched against module names as they would appear as keys in %INC, e.g. &quot;Foo/Bar.pm&quot; for module &quot;Foo::Bar&quot;. Examples:</p>  <pre>  pp -o foo.exe -F 'Bleach=warnings\.pm$' foo.pl
    </pre> <p>This creates a binary executable <i>foo.exe</i> from <i>foo.pl</i> packaging all files as usual except for files ending in &quot;warnings.pm&quot; which are filtered with PAR::Filter::Bleach.</p>  <pre>  pp -o foo.exe -F 'Bleach=^(?!Win32/)' foo.pl
    </pre> <p>This &quot;bleaches&quot; all modules <b>except</b> those in the &quot;Win32::&quot; namespace.</p> <p>Note: The same restriction on &quot;__DATA__&quot; sections holds as for <b>--filter</b>.</p> </dd> 
<dt><b>-M</b>, <b>--module</b>=<i>MODULE</i></dt> 
<dd>Add the specified module into the package, along with its dependencies. <p>The following variants may be used to add whole module namespaces:</p> </dd>
</dl> <dl> 
<dt><b>-M Foo::**</b></dt> 
<dd>Add every module in the &quot;Foo&quot; namespace <b>except</b> &quot;Foo&quot; itself, i.e. add &quot;Foo::Bar&quot;, &quot;Foo::Bar::Quux&quot; etc up to any depth.</dd> 
<dt><b>-M Foo::*</b></dt> 
<dd>Add every module at level 1 in the &quot;Foo&quot; namespace, i.e. add &quot;Foo::Bar&quot;, but <b>neither</b> &quot;Foo::Bar::Quux&quot; <b>nor</b> &quot;Foo&quot;.</dd> 
<dt><b>-M Foo::</b></dt> 
<dd>Shorthand for &quot;-M Foo -M Foo:**&quot;: every module in the &quot;Foo&quot; namespace including &quot;Foo&quot; itself.</dd>
</dl> <p>Instead of a module name, <i>MODULE</i> may also be specified as a filename relative to the @INC path, i.e. &quot;-M Module/ScanDeps.pm&quot; means the same thing as &quot;-M Module::ScanDeps&quot;.</p>
<p>If <i>MODULE</i> has an extension that is not &quot;.pm&quot;/&quot;.ix&quot;/&quot;.al&quot;, it will not be scanned for dependencies, and will be placed under &quot;/&quot; instead of &quot;/lib/&quot; inside the PAR file. This use is <b>deprecated</b> -- consider using the <b>-a</b> option instead.</p>
<p>You may specify &quot;-M&quot; multiple times.</p> <dl> 
<dt><b>-m</b>, <b>--multiarch</b></dt> 
<dd>Build a multi-architecture PAR file. Implies <b>-p</b>.</dd> 
<dt><b>-n</b>, <b>--noscan</b></dt> 
<dd>Skip the default static scanning altogether, using run-time dependencies from <b>-c</b> or <b>-x</b> exclusively.</dd> 
<dt><b>-N</b>, <b>--namespace</b>=<i>NAMESPACE</i></dt> 
<dd>Add all modules in the namespace into the package, along with their dependencies. If &quot;NAMESPACE&quot; is something like &quot;Foo::Bar&quot; then this will add all modules &quot;Foo/Bar/Quux.pm&quot;, &quot;Foo/Bar/Fred/Barnie.pm&quot; etc that can be located in your module search path. It mimics the behaviour of &quot;plugin&quot; loaders like Module::Loader. <p>This is different from using &quot;-M Foo::Bar::&quot;, as the latter insists on adding &quot;Foo/Bar.pm&quot; which might not exist in the above &quot;plugin&quot; scenario.</p> <p>You may specify &quot;-N&quot; multiple times.</p> </dd> 
<dt><b>-o</b>, <b>--output</b>=<i>FILE</i></dt> 
<dd>File name for the final packaged executable.</dd> 
<dt><b>-p</b>, <b>--par</b></dt> 
<dd>Create PAR archives only; do not package to a standalone binary.</dd> 
<dt><b>-P</b>, <b>--perlscript</b></dt> 
<dd>Create stand-alone perl script; do not package to a standalone binary.</dd> 
<dt><b>-r</b>, <b>--run</b></dt> 
<dd>Run the resulting packaged script after packaging it.</dd> 
<dt><b>--reusable</b></dt> 
<dd><b>EXPERIMENTAL</b> <p>Make the packaged executable reusable for running arbitrary, external Perl scripts as if they were part of the package:</p>  <pre>  pp -o myapp --reusable someapp.pl
  ./myapp --par-options --reuse otherapp.pl
    </pre> <p>The second line will run <i>otherapp.pl</i> instead of <i>someapp.pl</i>.</p> </dd> 
<dt><b>-S</b>, <b>--save</b></dt> 
<dd>Do not delete generated PAR file after packaging.</dd> 
<dt><b>-s</b>, <b>--sign</b></dt> 
<dd>Cryptographically sign the generated PAR or binary file using Module::Signature.</dd> 
<dt><b>-T</b>, <b>--tempcache</b></dt> 
<dd>Set the program unique part of the cache directory name that is used if the program is run without -C. If not set, a hash of the executable is used. <p>When the program is run, its contents are extracted to a temporary directory. On Unix systems, this is commonly <i>/tmp/par-USER/cache-XXXXXXX</i>. <i>USER</i> is replaced by the name of the user running the program, but &quot;spelled&quot; in hex. <i>XXXXXXX</i> is either a hash of the executable or the value passed to the &quot;-T&quot; or &quot;--tempcache&quot; switch.</p> </dd> 
<dt><b>-u</b>, <b>--unicode</b></dt> 
<dd>Note: This option is ignored for Perl 5.32 and above. <p>Package Unicode support (essentially <i>utf8_heavy.pl</i> and everything below the directory <i>unicore</i> in your perl library).</p> <p>This option exists because it is impossible to detect using static analysis whether your program needs Unicode support at runtime. (Note: If your program contains &quot;use utf8&quot; this does <b>not</b> imply it needs Unicode support. It merely says that your program source is written in UTF-8.)</p> <p>If your packed program exits with an error message like</p>  <pre>  Can't locate utf8_heavy.pl in @INC (@INC contains: ...)
    </pre> <p>try to pack it with &quot;-u&quot; (or use &quot;-x&quot;).</p> </dd> 
<dt><b>-v</b>, <b>--verbose</b>[=<i>NUMBER</i>]</dt> 
<dd>Increase verbosity of output; <i>NUMBER</i> is an integer from 1 to 3, 3 being the most verbose. Defaults to 1 if specified without an argument. Alternatively, <b>-vv</b> sets verbose level to 2, and <b>-vvv</b> sets it to 3.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Display the version number and copyrights of this program.</dd> 
<dt><b>-z</b>, <b>--compress</b>=<i>NUMBER</i></dt> 
<dd>Set zip compression level; <i>NUMBER</i> is an integer from 0 to 9, 0 = no compression, 9 = max compression. Defaults to 6 if <b>-z</b> is not used.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt>PP_OPTS</dt> 
<dd>Command-line options (switches). Switches in this variable are taken as if they were on every <i>pp</i> command line.</dd>
</dl> <h2>NOTES</h2>
<p>Here are some recipes showing how to utilize <i>pp</i> to bundle <i>source.pl</i> with all its dependencies, on target machines with different expected settings:</p>
<dl> 
<dt>Stone-alone setup:</dt> 
<dd>To make a stand-alone executable, suitable for running on a machine that doesn't have perl installed:  <pre>    % pp -o packed.exe source.pl        # makes packed.exe
    # Now, deploy 'packed.exe' to target machine...
    % packed.exe                        # run it
    </pre> </dd> 
<dt>Perl interpreter only, without core modules:</dt> 
<dd>To make a packed .pl file including core modules, suitable for running on a machine that has a perl interpreter, but where you want to be sure of the versions of the core modules that your program uses:  <pre>    % pp -B -P -o packed.pl source.pl   # makes packed.pl
    # Now, deploy 'packed.pl' to target machine...
    % perl packed.pl                    # run it
    </pre> </dd> 
<dt>Perl with core modules installed:</dt> 
<dd>To make a packed .pl file without core modules, relying on the target machine's perl interpreter and its core libraries. This produces a significantly smaller file than the previous version:  <pre>    % pp -P -o packed.pl source.pl      # makes packed.pl
    # Now, deploy 'packed.pl' to target machine...
    % perl packed.pl                    # run it
    </pre> </dd> 
<dt>Perl with PAR.pm and its dependencies installed:</dt> 
<dd>Make a separate archive and executable that uses the archive. This relies upon the perl interpreter and libraries on the target machine.  <pre>    % pp -p source.pl                   # makes source.par
    % echo &quot;use PAR 'source.par';&quot; &gt; packed.pl;
    % cat source.pl &gt;&gt; packed.pl;       # makes packed.pl
    # Now, deploy 'source.par' and 'packed.pl' to target machine...
    % perl packed.pl                    # run it, perl + core modules required
    </pre> </dd>
</dl>
<p>Note that even if your perl was built with a shared library, the 'Stand-alone executable' above will <i>not</i> need a separate <i>perl5x.dll</i> or <i>libperl.so</i> to function correctly. But even in this case, the underlying system libraries such as <i>libc</i> must be compatible between the host and target machines. Use &quot;--dependent&quot; if you are willing to ship the shared library with the application, which can significantly reduce the executable size.</p> <h2>SEE ALSO</h2>
<p>tkpp, par.pl, parl, perlcc</p>
<p>PAR::Packer::Troubleshooting, App::PP::Autolink, PAR, PAR::Packer, Module::ScanDeps</p>
<p>Getopt::Long, Getopt::ArgvFile</p> <h2>ACKNOWLEDGMENTS</h2>
<p>Simon Cozens, Tom Christiansen and Edward Peschko for writing <i>perlcc</i>; this program try to mimic its interface as close as possible, and copied liberally from their code.</p>
<p>Jan Dubois for writing the <i>exetype.pl</i> utility, which has been partially adapted into the &quot;-g&quot; flag.</p>
<p>Mattia Barbon for providing the &quot;myldr&quot; binary loader code.</p>
<p>Jeff Goff for suggesting the name <i>pp</i>.</p> <h2>AUTHORS</h2>
<p>Audrey Tang &lt;cpan@audreyt.org&gt;, Steffen Mueller &lt;smueller@cpan.org&gt; Roderich Schupp &lt;roderich.schupp@gmail.com&gt;</p>
<p>You can write to the mailing list at &lt;par@perl.org&gt;, or send an empty mail to &lt;par-subscribe@perl.org&gt; to participate in the discussion. Archives of the mailing list are available at &lt;https://www.mail-archive.com/par@perl.org/&gt; or &lt;https://groups.google.com/g/perl.par&gt;.</p>
<p>Please submit bug reports to &lt;https://github.com/rschupp/PAR-Packer/issues&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2002-2009 by Audrey Tang &lt;cpan@audreyt.org&gt;.</p>
<p>Neither this program nor the associated parl program impose any licensing restrictions on files generated by their execution, in accordance with the 8th article of the Artistic License:</p>

<pre>    &quot;Aggregation of this Package with a commercial distribution is
    always permitted provided that the use of this Package is embedded;
    that is, when no overt attempt is made to make this Package's
    interfaces visible to the end user of the commercial distribution.
    Such use shall not be construed as a distribution of this Package.&quot;
</pre>
<p>Therefore, you are absolutely free to place any license on the resulting executable, as long as the packed 3rd-party libraries are also available under the Artistic License.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See <i>LICENSE</i>.</p>
