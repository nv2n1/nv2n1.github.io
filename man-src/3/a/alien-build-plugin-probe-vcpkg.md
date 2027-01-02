---
title: "Alien::Build::Plugin::Probe::Vcpkg(3)"
name: "alien-build-plugin-probe-vcpkg"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alien-build-plugin-probe-vcpkg/"
description: "Alien::Build::Plugin::Probe::Vcpkg – Probe for system libraries using Vcpkg"
---

<p>Alien::Build::Plugin::Probe::Vcpkg – Probe for system libraries using Vcpkg</p> <h2>VERSION</h2>
<p>version 2.84</p> <h2>SYNOPSIS</h2>
<pre><code> use alienfile;
 
 plugin 'Probe::Vcpkg' =&gt; 'libffi';</code></pre><h2>DESCRIPTION</h2>
<p>This plugin probe can be used to find &quot;system&quot; packages using Microsoft's &quot;Vcpkg&quot; package manager for Visual C++ builds of Perl. &quot;Vcpkg&quot; is a package manager for Visual C++ that includes a number of open source packages. Although &quot;Vcpkg&quot; does also support Linux and macOS, this plugin does not support finding &quot;Vcpkg&quot; packages on those platforms. For more details on &quot;Vcpkg&quot;, see the project github page here:</p>
<p>&lt;https://github.com/microsoft/vcpkg&gt;</p>
<p>Here is the quick start guide for getting Alien::Build to work with &quot;Vpkg&quot;:</p>

<pre> # install Vcpkg
 C:\&gt; git clone https://github.com/Microsoft/vcpkg.git
 C:\&gt; cd vcpkg
 C:\vcpkg&gt; .\bootstrap-vcpkg.bat
 C:\vcpkg&gt; .\vcpkg integrate install
 
 # update PATH to include the bin directory
 # so that .DLL files can be found by Perl
 C:\vcpkg&gt; path c:\vcpkg\installed\x64-windows\bin;%PATH%
 
 # install the packages that you want
 C:\vcpkg&gt; .\vcpkg install libffi
 
 # install the alien that uses it
 C:\vcpkg&gt; cpanm Alien::FFI
</pre>
<p>If you are using 32 bit build of Perl, then substitute &quot;x86-windows&quot; for &quot;x64-windows&quot;. If you do not want to add the &quot;bin&quot; directory to the &quot;PATH&quot;, then you can use &quot;x64-windows-static&quot; instead, which will provide static libraries. (As of this writing static libraries for 32 bit Windows are not available). The main downside to using &quot;x64-windows-static&quot; is that Aliens that require dynamic libraries for FFI will not be installable.</p>
<p>If you do not want to install &quot;Vcpkg&quot; user wide (the &quot;integrate install&quot; command above), then you can use the &quot;PERL_WIN32_VCPKG_ROOT&quot; environment variable instead:</p>

<pre> # install Vcpkg
 C:\&gt; git clone https://github.com/Microsoft/vcpkg.git
 C:\&gt; cd vcpkg
 C:\vcpkg&gt; .\bootstrap-vcpkg.bat
 C:\vcpkg&gt; set PERL_WIN32_VCPKG_ROOT=c:\vcpkg
</pre> <h2>PROPERTIES</h2> <h3>name</h3>
<p>Specifies the name of the Vcpkg. This should not be used with the &quot;lib&quot; property below, choose only one.</p>
<p>This is the default property, so these two are equivalent:</p>

<pre> plugin 'Probe::Vcpkg' =&gt; (name =&gt; 'foo');
</pre>
<p>and</p>

<pre> plugin 'Probe::Vcpkg' =&gt; 'foo';
</pre> <h3>lib</h3>
<p>Specifies the list of libraries that make up the Vcpkg. This should not be used with the &quot;name&quot; property above, choose only one. Note that using this detection method, the version number of the package will not be automatically determined (since multiple packages could potentially make up the list of libraries), so you need to determine the version number another way if you need it.</p>
<p>This must be an array reference. Do not include the &quot;.lib&quot; extension.</p>

<pre> plugin 'Probe::Vcpkg' =&gt; (lib =&gt; ['foo','bar']);
</pre> <h3>ffi_name</h3>
<p>Specifies an alternate ffi_name for finding dynamic libraries.</p> <h2>SEE ALSO</h2>
<p>Alien::Build, alienfile, Alien::Build::MM, Alien</p> <h2>AUTHOR</h2>
<p>Author: Graham Ollis &lt;plicease@cpan.org&gt;</p>
<p>Contributors:</p>
<p>Diab Jerius (DJERIUS)</p>
<p>Roy Storey (KIWIROY)</p>
<p>Ilya Pavlov</p>
<p>David Mertens (run4flat)</p>
<p>Mark Nunberg (mordy, mnunberg)</p>
<p>Christian Walde (Mithaldu)</p>
<p>Brian Wightman (MidLifeXis)</p>
<p>Zaki Mughal (zmughal)</p>
<p>mohawk (mohawk2, ETJ)</p>
<p>Vikas N Kumar (vikasnkumar)</p>
<p>Flavio Poletti (polettix)</p>
<p>Salvador Fandiño (salva)</p>
<p>Gianni Ceccarelli (dakkar)</p>
<p>Pavel Shaydo (zwon, trinitum)</p>
<p>Kang-min Liu (劉康民, gugod)</p>
<p>Nicholas Shipp (nshp)</p>
<p>Juan Julián Merelo Guervós (JJ)</p>
<p>Joel Berger (JBERGER)</p>
<p>Petr Písař (ppisar)</p>
<p>Lance Wicks (LANCEW)</p>
<p>Ahmad Fatoum (a3f, ATHREEF)</p>
<p>José Joaquín Atria (JJATRIA)</p>
<p>Duke Leto (LETO)</p>
<p>Shoichi Kaji (SKAJI)</p>
<p>Shawn Laffan (SLAFFAN)</p>
<p>Paul Evans (leonerd, PEVANS)</p>
<p>Håkon Hægland (hakonhagland, HAKONH)</p>
<p>nick nauwelaerts (INPHOBIA)</p>
<p>Florian Weimer</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011-2022 by Graham Ollis.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
