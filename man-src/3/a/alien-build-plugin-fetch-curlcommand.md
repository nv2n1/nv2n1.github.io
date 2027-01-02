---
title: "Alien::Build::Plugin::Fetch::CurlCommand(3)"
name: "alien-build-plugin-fetch-curlcommand"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alien-build-plugin-fetch-curlcommand/"
description: "Alien::Build::Plugin::Fetch::CurlCommand – Plugin for fetching files using curl"
---

<p>Alien::Build::Plugin::Fetch::CurlCommand – Plugin for fetching files using curl</p> <h2>VERSION</h2>
<p>version 2.84</p> <h2>SYNOPSIS</h2>
<pre><code> use alienfile;
 
 share {
   start_url 'https://www.openssl.org/source/';
   plugin 'Fetch::CurlCommand';
 };</code></pre><h2>DESCRIPTION</h2>
<p>This plugin provides a fetch based on the &quot;curl&quot; command. It works with other fetch plugins (that is, the first one which succeeds will be used). Most of the time the best plugin to use will be Alien::Build::Plugin::Download::Negotiate, but for some SSL bootstrapping it may be desirable to try &quot;curl&quot; first.</p>
<p>Protocols supported: &quot;http&quot;, &quot;https&quot;</p>
<p>&quot;https&quot; support requires that curl was built with SSL support.</p> <h2>PROPERTIES</h2> <h3>curl_command</h3>
<p>The full path to the &quot;curl&quot; command. The default is usually correct.</p> <h3>ssl</h3>
<p>Ignored by this plugin. Provided for compatibility with some other fetch plugins.</p> <h2>METHODS</h2> <h3>protocol_ok</h3>
<pre> my $bool = $plugin-&gt;protocol_ok($protocol);
 my $bool = Alien::Build::Plugin::Fetch::CurlCommand-&gt;protocol_ok($protocol);
</pre> <h2>SEE ALSO</h2>
<dl> 
<dt>alienfile</dt> 
 
<dt>Alien::Build</dt> 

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
