---
title: "Alien::wxWidgets(3)"
name: "alien-wxwidgets"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alien-wxwidgets/"
description: "Alien::wxWidgets – building, finding and using wxWidgets binaries"
---

<p>Alien::wxWidgets – building, finding and using wxWidgets binaries</p> <h2>SYNOPSIS</h2>
<pre><code>    use Alien::wxWidgets &lt;options&gt;;
    my $version = Alien::wxWidgets-&gt;version;
    my $config = Alien::wxWidgets-&gt;config;
    my $compiler = Alien::wxWidgets-&gt;compiler;
    my $linker = Alien::wxWidgets-&gt;linker;
    my $include_path = Alien::wxWidgets-&gt;include_path;
    my $defines = Alien::wxWidgets-&gt;defines;
    my $cflags = Alien::wxWidgets-&gt;c_flags;
    my $linkflags = Alien::wxWidgets-&gt;link_flags;
    my $libraries = Alien::wxWidgets-&gt;libraries( qw(gl adv core base) );
    my @libraries = Alien::wxWidgets-&gt;link_libraries( qw(gl adv core base) );
    my @implib = Alien::wxWidgets-&gt;import_libraries( qw(gl adv core base) );
    my @shrlib = Alien::wxWidgets-&gt;shared_libraries( qw(gl adv core base) );
    my @keys = Alien::wxWidgets-&gt;library_keys; # 'gl', 'adv', ...
    my $library_path = Alien::wxWidgets-&gt;shared_library_path;
    my $key = Alien::wxWidgets-&gt;key;
    my $prefix = Alien::wxWidgets-&gt;prefix;</code></pre><h2>DESCRIPTION</h2>
<p>Please see Alien for the manifesto of the Alien namespace.</p>
<p>In short &quot;Alien::wxWidgets&quot; can be used to detect and get configuration settings from an installed wxWidgets.</p> <h2>METHODS</h2> <h3>load/import</h3>
<pre>    use Alien::wxWidgets version          =&gt; 2.004 | [ 2.004, 2.005 ],
                         compiler_kind    =&gt; 'gcc' | 'cl', # Windows only
                         compiler_version =&gt; '3.3', # only GCC for now
                         toolkit          =&gt; 'gtk2',
                         debug            =&gt; 0 | 1,
                         unicode          =&gt; 0 | 1,
                         mslu             =&gt; 0 | 1,
                         key              =&gt; $key,
                         ;
    Alien::wxWidgets-&gt;load( &lt;same as the above&gt; );
</pre>
<p>Using &quot;Alien::wxWidgets&quot; without parameters will load a default configuration (for most people this will be the only installed confiuration). Additional parameters allow one to be more selective.</p>
<p>If there is no matching configuration the method will die().</p>
<p>In case no arguments are passed in the &quot;use&quot;, &quot;Alien::wxWidgets&quot; will try to find a reasonable default configuration.</p>
<p>Please note that when the version is pecified as &quot;version =&quot; 2.004&gt; it means &quot;any version &gt;= 2.004&quot; while when specified as &quot;version =&quot; [ 2.004, 2.005 ]&gt; it means &quot;any version =&gt; 2.004 and &lt; 2.005&quot;.</p> <h3>key</h3>
<pre>    my $key = Alien::wxWidgets key;
</pre>
<p>Returns an unique key that can be used to reload the currently-loaded configuration.</p> <h3>version</h3>
<pre>    my $version = Alien::wxWidgets-&gt;version;
</pre>
<p>Returns the wxWidgets version for this &quot;Alien::wxWidgets&quot; installation in the form MAJOR + MINOR / 1_000 + RELEASE / 1_000_000 e.g. 2.008012 for wxWidgets 2.8.12 and 2.009 for wxWidgets 2.9.0.</p> <h3>config</h3>
<pre>    my $config = Alien::wxWidgets-&gt;config;
</pre>
<p>Returns some miscellaneous configuration information for wxWidgets in the form</p>

<pre>    { toolkit   =&gt; 'msw' | 'gtk' | 'motif' | 'x11' | 'cocoa' | 'mac',
      debug     =&gt; 1 | 0,
      unicode   =&gt; 1 | 0,
      mslu      =&gt; 1 | 0,
      }
</pre> <h3>include_path</h3>
<pre>    my $include_path = Alien::wxWidgets-&gt;include_path;
</pre>
<p>Returns the include paths to be used in a format suitable for the compiler (usually something like &quot;-I/usr/local/include -I/opt/wx/include&quot;).</p> <h3>defines</h3>
<pre>    my $defines = Alien::wxWidgets-&gt;defines;
</pre>
<p>Returns the compiler defines to be used in a format suitable for the compiler (usually something like &quot;-D__WXDEBUG__ -DFOO=bar&quot;).</p> <h3>c_flags</h3>
<pre>    my $cflags = Alien::wxWidgets-&gt;c_flags;
</pre>
<p>Returns additional compiler flags to be used.</p> <h3>compiler</h3>
<pre>    my $compiler = Alien::wxWidgets-&gt;compiler;
</pre>
<p>Returns the (C++) compiler used for compiling wxWidgets.</p> <h3>linker</h3>
<pre>    my $linker = Alien::wxWidgets-&gt;linker;
</pre>
<p>Returns a linker suitable for linking C++ binaries.</p> <h3>link_flags</h3>
<pre>    my $linkflags = Alien::wxWidgets-&gt;link_flags;
</pre>
<p>Returns additional link flags.</p> <h3>libraries</h3>
<pre>    my $libraries = Alien::wxWidgets-&gt;libraries( qw(gl adv core base) );
</pre>
<p>Returns link flags for linking the libraries passed as arguments. This usually includes some search path specification in addition to the libraries themselves. The caller is responsible for the correct order of the libraries.</p> <h3>link_libraries</h3>
<pre>    my @libraries = Alien::wxWidgets-&gt;link_libraries( qw(gl adv core base) );
</pre>
<p>Returns a list of linker flags that can be used to link the libraries passed as arguments.</p> <h3>import_libraries</h3>
<pre>    my @implib = Alien::wxWidgets-&gt;import_libraries( qw(gl adv core base) );
</pre>
<p>Windows specific. Returns a list of import libraries corresponding to the libraries passed as arguments.</p> <h3>shared_libraries</h3>
<pre>    my @shrlib = Alien::wxWidgets-&gt;shared_libraries( qw(gl adv core base) );
</pre>
<p>Returns a list of shared libraries corresponding to the libraries passed as arguments.</p> <h3>library_keys</h3>
<pre>    my @keys = Alien::wxWidgets-&gt;library_keys;
</pre>
<p>Returns a list of keys that can be passed to &quot;shared_libraries&quot;, &quot;import_libraries&quot; and &quot;link_libraries&quot;.</p> <h3>library_path</h3>
<pre>    my $library_path = Alien::wxWidgets-&gt;shared_library_path;
</pre>
<p>Windows specific. Returns the path at which the private copy of wxWidgets libraries has been installed.</p> <h3>prefix</h3>
<pre>    my $prefix = Alien::wxWidgets-&gt;prefix;
</pre>
<p>Returns the install prefix for wxWidgets.</p> <h3>dump_configurations</h3>
<pre>    Alien::wxWidgets-&gt;dump_configurations( %filters );
</pre>
<p>Prints a list of available configurations (mainly useful for interactive use/debugging).</p> <h3>show_configurations</h3>
<pre>    Alien::wxWidgets-&gt;show_configurations( %filters );
</pre>
<p>Prints a human-readable list of available configurations (mainly useful for interactive use/debugging).</p> <h3>get_configurations</h3>
<pre>   my $configs = Alien::wxWidgets-&gt;get_configurations( %filters );
</pre>
<p>Returns a list of configurations matching the given filters.</p> <h2>AUTHOR</h2>
<p>Mattia Barbon &lt;mbarbon@cpan.org&gt;</p> <h2>LICENSE</h2>
<dl> 
<dt>Alien::wxWidgets</dt> 
<dd>Copyright (c) 2005-2012 Mattia Barbon &lt;mbarbon@cpan.org&gt; <p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself</p> </dd> 
<dt>inc/bin/patch</dt> 
<dd>was taken from the Perl Power Tools distributions <p>Copyright (c) 1999 Moogle Stuffy Software &lt;tgy@chocobo.org&gt;</p> <p>You may play with this software in accordance with the Perl Artistic License.</p> <p>You may use this documentation under the auspices of the GNU General Public License.</p> </dd> 
<dt>inc/bin/patch.exe</dt> 
<dd>was downloaded from http://gnuwin32.sourceforge.net/packages/patch.htm ad is copyrighted by its authors, sources are included inside the inc/src directory. <p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p> <p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p> <p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 59 Temple Place, Suite 330, Boston, MA 02111-1307 USA</p> </dd> 
<dt>bundled files from CPAN</dt> 
<dd> <pre>    inc/File/Fetch/Item.pm
    inc/File/Fetch.pm
    inc/File/Spec/Unix.pm
    inc/IPC/Cmd.pm
    inc/Locale/Maketext/Simple.pm
    inc/Module/Load/Conditional.pm
    inc/Module/Load.pm
    inc/Params/Check.pm
    inc/Archive/Extract.pm
    </pre> <p>Are copyright their respective authors an can be used according to the license specified in their CPAN distributions.</p> </dd>
</dl>
