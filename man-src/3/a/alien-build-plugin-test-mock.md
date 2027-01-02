---
title: "Alien::Build::Plugin::Test::Mock(3)"
name: "alien-build-plugin-test-mock"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alien-build-plugin-test-mock/"
description: "Alien::Build::Plugin::Test::Mock – Mock plugin for testing"
---

<p>Alien::Build::Plugin::Test::Mock – Mock plugin for testing</p> <h2>VERSION</h2>
<p>version 2.84</p> <h2>SYNOPSIS</h2>
<pre><code> use alienfile;
 plugin 'Test::Mock' =&gt; (
   probe    =&gt; 'share',
   download =&gt; 1,
   extract  =&gt; 1,
   build    =&gt; 1,
   gather   =&gt; 1,
 );</code></pre><h2>DESCRIPTION</h2>
<p>This plugin is used for testing Alien::Build plugins. Usually you only want to test one or two phases in an alienfile for your plugin, but you still have to have a fully formed alienfile that contains all required phases. This plugin lets you fill in the other phases with the appropriate hooks. This is usually better than using real plugins which may pull in additional dynamic requirements that you do not want to rely on at test time.</p> <h2>PROPERTIES</h2> <h3>probe</h3>
<pre> plugin 'Test::Mock' =&gt; (
   probe =&gt; $probe,
 );
</pre>
<p>Override the probe behavior by one of the following:</p>
<dl> 
<dt>share</dt> 
<dd>For a &quot;share&quot; build.</dd> 
<dt>system</dt> 
<dd>For a &quot;system&quot; build.</dd> 
<dt>die</dt> 
<dd>To throw an exception in the probe hook. This will usually cause Alien::Build to try the next probe hook, if available, or to assume a &quot;share&quot; install.</dd>
</dl> <h3>download</h3>
<pre> plugin 'Test::Mock' =&gt; (
   download =&gt; \%fs_spec,
 );
 
 plugin 'Test::Mock' =&gt; (
   download =&gt; 1,
 );
</pre>
<p>Mock out a download. The %fs_spec is a hash where the hash values are directories and the string values are files. This a spec like this:</p>

<pre> plugin 'Test::Mock' =&gt; (
   download =&gt; {
     'foo-1.00' =&gt; {
       'README.txt' =&gt; &quot;something to read&quot;,
       'foo.c' =&gt; &quot;#include &lt;stdio.h&gt;\n&quot;,
                  &quot;int main() {\n&quot;,
                  &quot;  printf(\&quot;hello world\\n\&quot;);\n&quot;,
                  &quot;}\n&quot;,
     }
   },
 );
</pre>
<p>Would generate two files in the directory 'foo-1.00', a &quot;README.txt&quot; and a C file named &quot;foo.c&quot;. The default, if you provide a true non-hash value is to generate a single tarball with the name &quot;foo-1.00.tar.gz&quot;.</p> <h3>extract</h3>
<pre> plugin 'Test::Mock' =&gt; (
   extract =&gt; \%fs_spec,
 );
 
 plugin 'Test::Mock' =&gt; (
   extract =&gt; 1,
 );
</pre>
<p>Similar to &quot;download&quot; above, but for the &quot;extract&quot; phase.</p> <h3>build</h3>
<pre> plugin 'Test::Mock' =&gt; (
   build =&gt; [ \%fs_spec_build, \%fs_spec_install ],
 );
 
 plugin 'Test::Mock' =&gt; (
   build =&gt; 1,
 );
</pre> <h3>gather</h3>
<pre> plugin 'Test::Mock' =&gt; (
   gather =&gt; \%runtime_prop,
 );
 
 plugin 'Test::Mock' =&gt; (
   gather =&gt; 1,
 );
</pre>
<p>This adds a gather hook (for both &quot;share&quot; and &quot;system&quot;) that adds the given runtime properties, or if a true non-hash value is provided, some reasonable runtime properties for testing.</p> <h3>check_digest</h3>
<pre> plugin 'Test::Mock' =&gt; (
   check_digest =&gt; 1,  # the default
 );
</pre>
<p>This adds a check_digest hook that uses fake algorithm FAKE that hashes everything to &quot;deadbeaf&quot;. The mock download above will set the digest for download_details so that this will pass the signature check.</p>

<pre> plugin 'Test::Mock' =&gt; (
   check_digest =&gt; sub {
     my($build, $file, $algo, $digest) = @_;
     ...
   },
 );
</pre>
<p>If you give it a code reference then you can write your own faux digest. See the check_digest hook in Alien::Build::Manual::PluginAuthor for details.</p> <h2>AUTHOR</h2>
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
