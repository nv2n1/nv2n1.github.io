---
title: "Alien::Build::Plugin::Prefer::GoodVersion(3)"
name: "alien-build-plugin-prefer-goodversion"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alien-build-plugin-prefer-goodversion/"
description: "Alien::Build::Plugin::Prefer::GoodVersion – Plugin to filter known good versions"
---

<p>Alien::Build::Plugin::Prefer::GoodVersion – Plugin to filter known good versions</p> <h2>VERSION</h2>
<p>version 2.84</p> <h2>SYNOPSIS</h2>
<pre><code> use alienfile;
 plugin 'Prefer::GoodVersion' =&gt; '1.2.3';</code></pre><h2>DESCRIPTION</h2>
<p>This plugin allows you to specify one or more good versions of a library. This doesn't affect a system install at all. This plugin does the opposite of the &quot;Prefer::BadVersion&quot; plugin. You need need a Prefer plugin that filters and sorts files first. You may specify the filter in one of three ways:</p>
<dl> 
<dt>as a string</dt> 
<dd>Filter any files that match the given version.  <pre> use alienfile;
 plugin 'Prefer::GoodVersion' =&gt; '1.2.3';
    </pre> </dd> 
<dt>as an array</dt> 
<dd>Filter all files that match any of the given versions.  <pre> use alienfile;
 plugin 'Prefer::GoodVersion' =&gt; [ '1.2.3', '1.2.4' ];
    </pre> </dd> 
<dt>as a code reference</dt> 
<dd>Filter any files return a true value.  <pre> use alienfile;
 plugin 'Prefer::GoodVersion' =&gt; sub {
   my($file) = @_;
   $file-&gt;{version} eq '1.2.3'; # same as the string version above
 };
    </pre> </dd>
</dl>
<p>This plugin can also be used to filter known good versions of a library on just one platform. For example, if you know that version 1.2.3 if good on windows, but the default logic is fine on other platforms:</p>

<pre> use alienfile;
 plugin 'Prefer::GoodVersion' =&gt; '1.2.3' if $^O eq 'MSWin32';
</pre> <h2>PROPERTIES</h2> <h3>filter</h3>
<p>Filter entries that match the filter.</p> <h2>CAVEATS</h2>
<p>If you are using the string or array mode, then you need an existing Prefer plugin that sets the version number for each file candidate, such as Alien::Build::Plugin::Prefer::SortVersions.</p>
<p>Unless you want to exclude the latest version from a share install, this plugin isn't really that useful. It has no effect on system installs, which may not be obvious at first.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>alienfile</dt> 
 
<dt>Alien::Build</dt> 
 
<dt>Alien::Build::Plugin::Prefer::SortVersions</dt> 

</dl> <h2>AUTHOR</h2>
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
