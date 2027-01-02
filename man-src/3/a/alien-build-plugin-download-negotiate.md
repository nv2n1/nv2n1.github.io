---
title: "Alien::Build::Plugin::Download::Negotiate(3)"
name: "alien-build-plugin-download-negotiate"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alien-build-plugin-download-negotiate/"
description: "Alien::Build::Plugin::Download::Negotiate – Download negotiation plugin"
---

<p>Alien::Build::Plugin::Download::Negotiate – Download negotiation plugin</p> <h2>VERSION</h2>
<p>version 2.84</p> <h2>SYNOPSIS</h2>
<pre><code> use alienfile;
 share {
   start_url 'http://ftp.gnu.org/gnu/make';
   plugin 'Download' =&gt; (
     filter =&gt; qr/^make-.*\.tar\.gz$/,
     version =&gt; qr/([0-9\.]+)/,
   );
 };</code></pre><h2>DESCRIPTION</h2>
<p>This is a negotiator plugin for downloading packages from the internet. This plugin picks the best Fetch, Decode and Prefer plugins to do the actual work. Which plugins are picked depend on the properties you specify, your platform and environment. It is usually preferable to use a negotiator plugin rather than the Fetch, Decode and Prefer plugins directly from your alienfile.</p> <h2>PROPERTIES</h2> <h3>url</h3>
<p>[DEPRECATED] use &quot;start_url&quot; instead.</p>
<p>The Initial URL for your package. This may be a directory listing (either in HTML or ftp listing format) or the final tarball intended to be downloaded.</p> <h3>filter</h3>
<p>This is a regular expression that lets you filter out files that you do not want to consider downloading. For example, if the directory listing contained tarballs and readme files like this:</p>

<pre> foo-1.0.0.tar.gz
 foo-1.0.0.readme
</pre>
<p>You could specify a filter of &quot;qr/\.tar\.gz$/&quot; to make sure only tarballs are considered for download.</p> <h3>version</h3>
<p>Regular expression to parse out the version from a filename. The regular expression should store the result in $1.</p>
<p>Note: if you provide a &quot;version&quot; property, this plugin will assume that you will be downloading an initial index to select package downloads from. Depending on the protocol (and typically this is the case for http and HTML) that may bring in additional dependencies. If start_url points to a tarball or other archive directly (without needing to do through an index selection process), it is recommended that you not specify this property.</p> <h3>ssl</h3>
<p>If your initial URL does not need SSL, but you know ahead of time that a subsequent request will need it (for example, if your directory listing is on &quot;http&quot;, but includes links to &quot;https&quot; URLs), then you can set this property to true, and the appropriate Perl SSL modules will be loaded.</p> <h3>passive</h3>
<p>If using FTP, attempt a passive mode transfer first, before trying an active mode transfer.</p> <h3>bootstrap_ssl</h3>
<p>If set to true, then the download negotiator will avoid using plugins that have a dependency on Net::SSLeay, or other Perl SSL modules. The intent for this option is to allow OpenSSL to be alienized and be a useful optional dependency for Net::SSLeay.</p>
<p>The implementation may improve over time, but as of this writing, this option relies on you having a working &quot;curl&quot; or &quot;wget&quot; with SSL support in your &quot;PATH&quot;.</p> <h3>prefer</h3>
<p>How to sort candidates for selection. This should be one of three types of values:</p>
<dl> 
<dt>code reference</dt> 
<dd>This will be used as the prefer hook.</dd> 
<dt>true value</dt> 
<dd>Use Alien::Build::Plugin::Prefer::SortVersions.</dd> 
<dt>false value</dt> 
<dd>Don't set any preference at all. A hook must be installed, or another prefer plugin specified.</dd>
</dl> <h3>decoder</h3>
<p>Override the detected decoder.</p> <h2>METHODS</h2> <h3>pick</h3>
<pre> my($fetch, @decoders) = $plugin-&gt;pick;
</pre>
<p>Returns the fetch plugin and any optional decoders that should be used.</p> <h2>SEE ALSO</h2>
<p>Alien::Build::Plugin::Prefer::BadVersion, Alien::Build::Plugin::Prefer::GoodVersion</p>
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
