---
title: "alienfile(3)"
name: "alienfile"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alienfile/"
description: "alienfile – Specification for defining an external dependency for CPAN"
---

<p>alienfile – Specification for defining an external dependency for CPAN</p> <h2>VERSION</h2>
<p>version 2.84</p> <h2>SYNOPSIS</h2>
<p>Do-it-yourself approach:</p><pre><code> use alienfile;
 
 probe [ 'pkg-config --exists libarchive' ];
 
 share {
 
   start_url 'http://libarchive.org/downloads/libarchive-3.2.2.tar.gz';
 
   # the first one which succeeds will be used
   download [ 'wget %{.meta.start_url}' ];
   download [ 'curl -o %{.meta.start_url}' ];
 
   extract [ 'tar xf %{.install.download}' ];
 
   build [
     # Note: will not work on Windows, better to use Build::Autoconf plugin
     # if you need windows support
     './configure --prefix=%{.install.prefix} --disable-shared',
     '%{make}',
     '%{make} install',
   ];
 }
 
 gather [
   [ 'pkg-config', '--modversion', 'libarchive', \'%{.runtime.version}' ],
   [ 'pkg-config', '--cflags',     'libarchive', \'%{.runtime.cflags}'  ],
   [ 'pkg-config', '--libs',       'libarchive', \'%{.runtime.libs}'    ],
 ];</code></pre><p>With plugins (better):</p><pre><code> use alienfile;
 
 plugin 'PkgConfig' =&gt; 'libarchive';
 
 share {
   start_url 'http://libarchive.org/downloads/';
   plugin Download =&gt; (
     filter =&gt; qr/^libarchive-.*\.tar\.gz$/,
     version =&gt; qr/([0-9\.]+)/,
   );
   plugin Extract =&gt; 'tar.gz';
   plugin 'Build::Autoconf';
   plugin 'Gather::IsolateDynamic';
   build [
     '%{configure}',
     '%{make}',
     '%{make} install',
   ];
 };</code></pre><h2>DESCRIPTION</h2>
<p>An alienfile is a recipe used by Alien::Build to, probe for system libraries or download from the internet, and build source for those libraries. This document acts as reference for the alienfile system, but if you are starting out writing your own Alien you should read Alien::Build::Manual::AlienAuthor, which will teach you how to write your own complete Alien using alienfile + Alien::Build + ExtUtils::MakeMaker. Special attention should be taken to the section &quot;a note about dynamic vs. static libraries&quot;.</p> <h2>DIRECTIVES</h2> <h3>requires</h3>
<p>&quot;any&quot; requirement (either share or system):</p>

<pre> requires $module;
 requires $module =&gt; $version;
</pre>
<p>configure time requirement:</p>

<pre> configure {
   requires $module;
   requires $module =&gt; $version;
 };
</pre>
<p>system requirement:</p>

<pre> sys {
   requires $module;
   requires $module =&gt; $version;
 };
</pre>
<p>share requirement:</p>

<pre> share {
   requires $module;
   requires $module =&gt; $version;
 };
</pre>
<p>specifies a requirement. Alien::Build takes advantage of dynamic requirements, so only modules that are needed for the specific type of install need to be loaded. Here are the different types of requirements:</p>
<dl> 
<dt>configure</dt> 
<dd>Configure requirements should already be installed before the alienfile is loaded.</dd> 
<dt>any</dt> 
<dd>&quot;Any&quot; requirements are those that are needed either for the probe stage, or in either the system or share installs.</dd> 
<dt>share</dt> 
<dd>Share requirements are those modules needed when downloading and building from source.</dd> 
<dt>system</dt> 
<dd>System requirements are those modules needed when the system provides the library or tool.</dd>
</dl> <h3>plugin</h3>
<pre> plugin $name =&gt; (%args);
 plugin $name =&gt; $arg;
</pre>
<p>Load the given plugin. If you prefix the plugin name with an &quot;=&quot; sign, then it will be assumed to be a fully qualified path name. Otherwise the plugin will be assumed to live in the &quot;Alien::Build::Plugin&quot; namespace. If there is an appropriate negotiate plugin, that one will be loaded. Examples:</p>

<pre> # Loads Alien::Build::Plugin::Fetch::Negotiate
 # which will pick the best Alien::Build::Plugin::Fetch
 # plugin based on the URL, and system configuration
 plugin 'Fetch' =&gt; 'http://ftp.gnu.org/gnu/gcc';
 
 # loads the plugin with the badly named class!
 plugin '=Badly::Named::Plugin::Not::In::Alien::Build::Namespace';
 
 # explicitly loads Alien::Build::Plugin::Prefer::SortVersions
 plugin 'Prefer::SortVersions' =&gt; (
   filter =&gt; qr/^gcc-.*\.tar\.gz$/,
   version =&gt; qr/([0-9\.]+)/,
 );
</pre> <h3>probe</h3>
<pre> probe \&amp;code;
 probe \@commandlist;
</pre>
<p>Instructions for the probe stage. May be either a code reference, or a command list. Multiple probes and probe plugins can be given. These will be used in sequence, stopping at the first that detects a system installation. Alien::Build will use a share install if no system installation is detected by the probes.</p> <h3>configure</h3>
<pre> configure {
   ...
 };
</pre>
<p>Configure block. The only directive allowed in a configure block is requires.</p> <h3>sys</h3>
<pre> sys {
   ...
 };
</pre>
<p>System block. Allowed directives are: requires and gather.</p> <h3>share</h3>
<pre> share {
   ...
 };
</pre>
<p>System block. Allowed directives are: download, fetch, decode, prefer, extract, build, gather.</p> <h3>start_url</h3>
<pre> share {
   start_url $url;
 };
</pre>
<p>Set the start URL for download. This should be the URL to an index page, or the actual tarball of the source.</p> <h3>digest</h3>
<p>[experimental]</p>

<pre> share {
   digest $algorithm, $digest;
 };
</pre>
<p>Check fetched and downloaded files against the given algorithm and digest. Typically you will want to use SHA256 as the algorithm.</p> <h3>download</h3>
<pre> share {
   download \&amp;code;
   download \@commandlist;
 };
</pre>
<p>Instructions for the download stage. May be either a code reference, or a command list.</p> <h3>fetch</h3>
<pre> share {
   fetch \&amp;code;
   fetch \@commandlist;
 };
</pre>
<p>Instructions for the fetch stage. May be either a code reference, or a command list.</p> <h3>decode</h3>
<pre> share {
   decode \&amp;code;
   decode \@commandlist;
 };
</pre>
<p>Instructions for the decode stage. May be either a code reference, or a command list.</p> <h3>prefer</h3>
<pre> share {
   prefer \&amp;code;
   prefer \@commandlist;
 };
</pre>
<p>Instructions for the prefer stage. May be either a code reference, or a command list.</p> <h3>extract</h3>
<pre> share {
   extract \&amp;code;
   extract \@commandlist;
 };
</pre>
<p>Instructions for the extract stage. May be either a code reference, or a command list.</p> <h3>patch</h3>
<pre> share {
   patch \&amp;code;
   patch \@commandlist;
 };
</pre>
<p>Instructions for the patch stage. May be either a code reference, or a command list.</p> <h3>patch_ffi</h3>
<pre> share {
   patch_ffi \&amp;code;
   patch_ffi \@commandlist;
 };
</pre>
<p>[DEPRECATED]</p>
<p>Instructions for the patch_ffi stage. May be either a code reference, or a command list.</p> <h3>build</h3>
<pre> share {
   build \&amp;code;
   build \@commandlist;
 };
</pre>
<p>Instructions for the build stage. May be either a code reference, or a command list.</p> <h3>build_ffi</h3>
<pre> share {
   build \&amp;code;
   build \@commandlist;
 };
</pre>
<p>[DEPRECATED]</p>
<p>Instructions for the build FFI stage. Builds shared libraries instead of static. This is optional, and is only necessary if a fresh and separate build needs to be done for FFI.</p> <h3>gather</h3>
<pre> gather \&amp;code;
 gather \@commandlist;
 
 share {
   gather \&amp;code;
   gather \@commandlist;
 };
 
 sys {
   gather \&amp;code;
   gather \@commandlist;
 };
</pre>
<p>Instructions for the gather stage. May be either a code reference, or a command list. In the root block of the alienfile it will trigger in both share and system build. In the share or sys block it will only trigger in the corresponding build.</p> <h3>gather_ffi</h3>
<pre> share {
   gather_ffi \&amp;code;
   gather_ffi \@commandlist;
 }
</pre>
<p>[DEPRECATED]</p>
<p>Gather specific to &quot;build_ffi&quot;. Not usually necessary.</p> <h3>ffi</h3>
<pre> share {
   ffi {
     patch \&amp;code;
     patch \@commandlist;
     build \&amp;code;
     build \@commandlist;
     gather \&amp;code;
     gather \@commandlist;
   }
 }
</pre>
<p>Specify patch, build or gather stages related to FFI.</p> <h3>meta_prop</h3>
<pre> my $hash = meta_prop;
</pre>
<p>Get the meta_prop hash reference.</p> <h3>meta</h3>
<pre> my $meta = meta;
</pre>
<p>Returns the meta object for your alienfile. For methods that can be used on the meta object, see &quot;META METHODS&quot; in Alien::Build.</p> <h3>log</h3>
<pre> log($message);
</pre>
<p>Prints the given log to stdout.</p> <h3>test</h3>
<pre> share {
   test \&amp;code;
   test \@commandlist;
 };
 sys {
   test \&amp;code;
   test \@commandlist;
 };
</pre>
<p>Run the tests</p> <h3>before</h3>
<pre> before $stage =&gt; \&amp;code;
</pre>
<p>Execute the given code before the given stage. Stage should be one of &quot;probe&quot;, &quot;download&quot;, &quot;fetch&quot;, &quot;decode&quot;, &quot;prefer&quot;, &quot;extract&quot;, &quot;patch&quot;, &quot;build&quot;, &quot;test&quot;, and &quot;gather&quot;.</p>
<p>The before directive is only legal in the same blocks as the stage would normally be legal in. For example, you can't do this:</p>

<pre> use alienfile;
 
 sys {
   before 'build' =&gt; sub {
     ...
   };
 };
</pre>
<p>Because a &quot;build&quot; wouldn't be legal inside a &quot;sys&quot; block.</p> <h3>after</h3>
<pre> after $stage =&gt; \&amp;code;
</pre>
<p>Execute the given code after the given stage. Stage should be one of &quot;probe&quot;, &quot;download&quot;, &quot;fetch&quot;, &quot;decode&quot;, &quot;prefer&quot;, &quot;extract&quot;, &quot;patch&quot;, &quot;build&quot;, &quot;test&quot;, and &quot;gather&quot;.</p>
<p>The after directive is only legal in the same blocks as the stage would normally be legal in. For example, you can't do this:</p>

<pre> use alienfile;
 
 sys {
   after 'build' =&gt; sub {
     ...
   };
 };
</pre>
<p>Because a &quot;build&quot; wouldn't be legal inside a &quot;sys&quot; block.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>Alien</dt> 
 
<dt>Alien::Build</dt> 
 
<dt>Alien::Build::MM</dt> 
 
<dt>Alien::Base</dt> 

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
