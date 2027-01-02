---
title: "ppkg-config(1)"
name: "ppkg-config"
section: "1"
letter: "p"
url: "/docs/linux/man/1-ppkg-config/"
description: "PkgConfig – Pure-Perl Core-Only replacement for pkg-config"
---

<p>PkgConfig – Pure-Perl Core-Only replacement for pkg-config</p> <h2>SYNOPSIS</h2>
<h3>As a replacement for &quot;pkg-config&quot;</h3><pre><code>    $ ppkg-config --libs --cflags --static gio-2.0
    #outputs (lines artificially broken up for readability):
    # -I/usr/include/glib-2.0 -I/usr/lib/glib-2.0/include
    # -pthread -lgio-2.0 -lz -lresolv -lgobject-2.0
    # -lgmodule-2.0 -ldl -lgthread-2.0 -pthread -lrt -lglib-2.0</code></pre><p>"pkg-config.pl" can be used as an alias for "ppkg-config" on platforms that support it. It can also be installed as "pkg-config" though this is not recommended if your system has a native "pkg-config".</p><p>Compare to: $ pkg-config --libs --cflags --static gio-2.0</p><pre><code>    #outputs ( "" ):
    # -pthread -I/usr/include/glib-2.0 -I/usr/lib/glib-2.0/include
    # -pthread -lgio-2.0 -lz -lresolv -lgobject-2.0 -lgmodule-2.0
    # -ldl -lgthread-2.0 -lrt -lglib-2.0</code></pre><h3>From another Perl module</h3><pre><code>    use PkgConfig;
    my $o = PkgConfig-&gt;find('gio');
    if($o-&gt;errmsg) {
        #handle error
    } else {
        my $prefix = $o-&gt;get_var('prefix');
        my @cflags = $o-&gt;get_cflags;
        my @ldflags = $o-&gt;get_ldflags;
    }</code></pre><h2>DESCRIPTION</h2>
<p>&quot;PkgConfig&quot; provides a pure-perl, core-only replacement for the &quot;pkg-config&quot; utility.</p>
<p>This is not a description of the uses of &quot;pkg-config&quot; but rather a description of the differences between the C version and the Perl one.</p>
<p>While &quot;pkg-config&quot; is a compiled binary linked with glib, the pure-perl version has no such requirement, and will run wherever Perl ( &gt;= 5.6 ) does.</p>
<p>The main supported options are the common &quot;--libs&quot;, &quot;--cflags&quot;, &quot;--static&quot;, &quot;--exists&quot; and &quot;--modversion&quot;.</p> <h3>SCRIPT OPTIONS</h3>
<p><i>USAGE</i></p>

<pre>    &lt;packagename1 pkgname2..&gt; [ --options ]
</pre>
<p><i>ARGUMENTS</i></p>
<p>By default, a library name must be supplied unless one of --version, or --real-version is specified.</p>
<p>The output should normally be suitable for passing to your favorite compiler.</p>
<p>--libs</p>
<p>(Also) print linker flags. Dependencies are traverse in order. Top-level dependencies will appear earlier in the command line than bottom-level dependencies.</p>
<p>--libs-only-L</p>
<p>Prints -L/-R part of &quot;--libs&quot;. It defines library search path but without libraries to link with.</p>
<p>--libs-only-l</p>
<p>Prints the -l part of &quot;--libs&quot;.</p>
<p>--libs-only-other</p>
<p>Prints the part of &quot;--libs&quot; not covered by &quot;--libs-only-L&quot; and &quot;--libs-only-l&quot;, such as &quot;--pthread&quot;.</p>
<p>--list-all</p>
<p>List all know packages.</p>
<p>--cflags</p>
<p>(Also) print compiler and C preprocessor flags.</p>
<p>--cflags-only-I</p>
<p>Prints the -I part of &quot;--cflags&quot;</p>
<p>--cflags-only-other</p>
<p>Prints the parts of &quot;--cflags&quot; not covered by &quot;--cflags-only-I&quot;.</p>
<p>--modversion</p>
<p>Print the version of a given package.</p>
<p>--static</p>
<p>Use extra dependencies and libraries if linking against a static version of the requested library</p>
<p>--exists</p>
<p>Return success (0) if the package exists in the search path.</p>
<p>--with-path=PATH</p>
<p>Prepend &quot;PATH&quot; to the list of search paths containing &quot;.pc&quot; files.</p>
<p>This option can be specified multiple times with different paths, and they will all be added.</p>
<p>--env-only</p>
<p>Using this option, <b>only</b> paths specified in &quot;PKG_CONFIG_PATH&quot; are recognized and any hard-coded defaults are ignored.</p>
<p>--guess-paths</p>
<p>Invoke &quot;gcc&quot; and &quot;ld&quot; to determine default linker and include paths. Default paths will be excluded from explicit -L and -I flags.</p>
<p>--define-variable=VARIABLE=VALUE</p>
<p>Define a variable, overriding any such variable definition in the .pc file, and allowing your value to interpolate with subsequent uses.</p>
<p>--variable=VARIABLE</p>
<p>This returns the value of a variable defined in a package's .pc file.</p>
<p>--print-variables</p>
<p>Print all defined variables found in the .pc files.</p>
<p>--version</p>
<p>The target version of &quot;pkg-config&quot; emulated by this script</p>
<p>--real-version</p>
<p>The actual version of this script</p>
<p>--debug</p>
<p>Print debugging information</p>
<p>--silence-errors</p>
<p>Turn off errors. This is the default for non-libs/cflag/modversion arguments</p>
<p>--print-errors</p>
<p>Print errors to STDERR and takes precedence over &quot;--silence-errors&quot;</p>
<p>--short-errors</p>
<p>Ignored, but recognized for compatibility.</p>
<p>--errors-to-stdout</p>
<p>Print errors to STDOUT and takes precedence over &quot;--print-errors&quot;</p>
<p><i>ENVIRONMENT</i></p>
<p>the &quot;PKG_CONFIG_PATH&quot; and &quot;PKG_CONFIG_LIBDIR&quot; variables are honored and used as a colon-delimited (semicolon-delimited on Windows) list of directories with contain &quot;.pc&quot; files.</p>
<p>Other environment variables recongized by both &quot;pkg-config&quot; and PkgConfig include:</p>
<dl> 
<dt>PKG_CONFIG_ALLOW_SYSTEM_CFLAGS</dt> 
 
<dt>PKG_CONFIG_ALLOW_SYSTEM_LIBS</dt> 

</dl>
<p>If Win32API::Registry is installed, on Windows (but not Cygwin) PkgConfig will also consult these registry keys. The names are ignored, but the values are paths containing &quot;.pc&quot; files.</p>
<dl> 
<dt>HKEY_CURRENT_USER\Software\pkgconfig\PKG_CONFIG_PATH</dt> 
 
<dt>HKEY_LOCAL_MACHINE\Software\pkgconfig\PKG_CONFIG_PATH</dt> 

</dl>
<p>Registry support should be considered somewhat experimental, subject to change in the future, though not without good reason. The rationale for this caveat is that this feature is documented in several places, but I have yet to find a working version that implements this feature.</p> <h3>MODULE OPTIONS</h3>
<p><i>PkgConfig-&gt;find</i></p>

<pre>    my $result = PkgConfig-&gt;find($library, %options);
</pre>
<p>Find a library and return a result object. $library can be either a single name of a library, or a reference to an array of library names</p>
<p>The options are in the form of hash keys and values, and the following are recognized:</p>
<dl> 
<dt>&quot;search_path&quot;</dt> 
 
<dt>&quot;search_path_override&quot;</dt> 
<dd>Prepend search paths in addition to the paths specified in $ENV{PKG_CONFIG_PATH} The value is an array reference. <p>the &quot;_override&quot; variant ignores defaults (like &quot;PKG_CONFIG_PATH&quot;).</p> </dd> 
<dt>&quot;file_path&quot;</dt> 
<dd>Specifies the full path of the of the .pc file that you wish to load. It does not need to be in the search path (although any dependencies will need to be). Useful if you know the full path of the exact .pc file that you want.</dd> 
<dt>&quot;exclude_cflags&quot;</dt> 
 
<dt>&quot;exclude_ldflags&quot;</dt> 
 
<dt>&quot;exclude_cflags_override&quot;</dt> 
 
<dt>&quot;exclude_ldflags_override&quot;</dt> 
<dd>Some &quot;.pc&quot; files specify default compiler and linker search paths, e.g. &quot;-I/usr/include -L/usr/lib&quot;. Specifying them on the command line can be problematic as it drastically changes the search order. <p>The above options will either append or replace the options which are excluded and filtered.</p> <p>The default excluded linker and compiler options can be obtained via @PkgConfig::DEFAULT_EXCLUDE_LFLAGS and @PkgConfig::DEFAULT_EXCLUDE_CFLAGS, respectively.</p> </dd> 
<dt>&quot;static&quot;</dt> 
<dd>Also specify static libraries.</dd> 
<dt>&quot;no_recurse&quot;</dt> 
<dd>Do not recurse dependencies. This is useful for just doing version checks.</dd> 
<dt>&quot;VARS&quot;</dt> 
<dd>Define a hashref of variables to override any variable definitions within the .pc files. This is equivalent to the &quot;--define-variable&quot; command-line option.</dd>
</dl>
<p>A &quot;PkgConfig&quot; object is returned and may be queried about the results:</p>
<p><i>$o</i><i>-&gt;errmsg</i></p>
<p>An error message, if any. This is a string and indicates an error.</p>
<p><i>$o</i><i>-&gt;pkg_exists</i></p>
<p>Boolean value, true if the package exists.</p>
<p><i>$o</i><i>-&gt;pkg_version</i></p>
<p>The version of the package</p>
<p><i>$o</i><i>-&gt;get_cflags</i></p>
<p><i>$o</i><i>-&gt;get_ldflags</i></p>
<p>Returns compiler and linker flags, respectively.</p>
<p>In list context, these methods return a list with each argument split on unescaped spaces.</p>
<p>In list context returns a list of compiler and linker flags, respectively.</p>
<p>In scalar context returns a string of compiler and linker flags with spaces and quotes escaped correctly.</p>
<p><i>$o</i><i>-&gt;get_var($name)</i></p>
<p>Get the variable with the given name.</p>
<p><i>PkgConfig-&gt;Guess</i></p>
<p>This is a class method, and will replace the hard-coded default linker and include paths with those discovered by invoking <b><a href="/docs/linux/man/1-ld/">ld</a></b>(1) and <b><a href="/docs/linux/man/1-cpp/">cpp</a></b>(1).</p>
<p>Currently this only works with GCC-supplied &quot;ld&quot; and GNU &quot;ld&quot;.</p> <h3>INSTALL</h3>
<p>The &quot;Makefile.PL&quot; that comes with &quot;PkgConfig&quot; can take one or more &quot;--script&quot; options to change of the name of the script or scripts that are installed.</p>
<dl> 
<dt>--script ppkg-config</dt> 
<dd>This is the default and works on all platforms</dd> 
<dt>--script pkg-config.pl</dt> 
<dd>This is installed by default on all platforms except for Windows, where the .pl may confuse the shell and cause the script to be opened in a text editor.</dd> 
<dt>--script pkg-config</dt> 
<dd>This is the default name of the real &quot;pkg-config&quot; and so you have to specifically enable it if you want it.</dd> 
<dt>--script none</dt> 
<dd>Don't install any scripts.</dd>
</dl>
<p>Example, install all script names:</p>

<pre> % perl Makefile.PL --script ppkg-config --script pkg-config.pl --script pkg-config
</pre>
<p>Example, don't install any scripts:</p>

<pre> % perl Makefile.PL --script none
</pre>
<p>You can also set the environment variable PERL_PKG_CONFIG_SCRIPTS to the desired --script value (separating each script name with a comma &quot;,&quot;) to ensure that upgrades of PkgConfig do the same.</p> <h3>CAVEATS</h3>
<p>On Strawberry Perl &quot;ppkg-config&quot; acts like Strawberry is the system. This means that</p>
<ul> <li>The .pc files that are bundled with Strawberry are searched by default.</li> <li>The Strawberry include and lib directories are used to compute the exclusion lists.</li>
</ul>
<p>As of Strawberry 5.20.0.1 PkgConfig is bundled with Strawberry and &quot;pkg-config&quot; is installed by default (in addition to &quot;ppkg-config&quot;, though the &quot;ppkg-config&quot; alias is NOT bundled with Strawberry itself).</p>
<p>For details on how to patch the .pc files bundled with older Strawberries, see the &quot;README.win32&quot; that comes with this Distribution.</p> <h3>BUGS</h3>
<p>The order of the flags is not exactly matching to that of &quot;pkg-config&quot;. From my own observation, it seems this module does a better job, but I might be wrong.</p>
<p>Unlike &quot;pkg-config&quot;, the scripts &quot;--exists&quot; function will return nonzero if a package <b>or</b> any of its dependencies are missing. This differs from the behavior of &quot;pkg-config&quot; which will just check for the definition of the package itself (without dependencies).</p> <h2>SEE ALSO</h2>
<dl> 
<dt>pkg-config &lt;http://www.freedesktop.org/wiki/Software/pkg-config&gt;</dt> 
<dd>The original C implementation</dd> 
<dt>pkgconf &lt;https://github.com/pkgconf/pkgconf&gt;</dt> 
<dd>An alternative C implementation</dd> 
<dt>PkgConfig::LibPkgConf</dt> 
<dd>Perl bindings for &quot;libpkgconf&quot;, the same library that &quot;pkgconf&quot; is built on.</dd> 
<dt>ExtUtils::PkgConfig</dt> 
<dd>A wrapper around the &quot;pkg-config&quot; binary that can be used in your &quot;Makefile.PL&quot; or &quot;Build.PL&quot;.</dd> 
<dt>&lt;http://www.openbsd.org/cgi-bin/cvsweb/src/usr.bin/pkg-config/&gt;</dt> 
<dd>Another perl implementation of pkg-config</dd> 
<dt>pkg-config &lt;https://github.com/ruby-gnome2/pkg-config&gt;</dt> 
<dd>Pure Ruby implementation.</dd> 
<dt>pykg-config &lt;https://pypi.python.org/pypi/pykg-config/1.2.0&gt;</dt> 
<dd>A Python implementation.</dd>
</dl> <h2>AUTHOR</h2>
<dl> 
<dt>Original Author: M. Nunberg</dt> 
 
<dt>Current maintainer: Graham Ollis &lt;plicease@cpan.org&gt;</dt> 

</dl>
<p>Other contributors include:</p>
<dl> 
<dt>Vladimir Timofeev (vovkasm)</dt> 
 
<dt>kmx</dt> 
 
<dt>Sanel Zukan</dt> 
 
<dt>Breno G. de Oliveira (garu)</dt> 
 
<dt>Gregor Herrmann</dt> 
 
<dt>Ilya Pavlov (ILUX, Ilya33)</dt> 
 
<dt>Shawn Laffan (SLAFFAN, shawnlaffan)</dt> 
 
<dt>Ari Jolma (AJOLMA)</dt> 

</dl> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2012 M. Nunberg</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
