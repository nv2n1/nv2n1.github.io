---
title: "Alien::Build::Version::Basic(3)"
name: "alien-build-version-basic"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alien-build-version-basic/"
description: "Alien::Build::Version::Basic – Very basic version object for Alien::Build"
---

<p>Alien::Build::Version::Basic – Very basic version object for Alien::Build</p> <h2>VERSION</h2>
<p>version 2.84</p> <h2>SYNOPSIS</h2>
<p>OO interface:</p><pre><code> use Alien::Build::Version::Basic;
 
 my $version = Alien::Build::Version::Basic-&gt;new('1.2.3');
 if($version &gt; '1.2.2')  # true
 {
   ...
 }</code></pre><p>Function interface:</p><pre><code> use Alien::Build::Version::Basic qw( version );
 
 if(version('1.2.3') &gt; version('1.2.2')) # true
 {
   ...
 }
 
 my @sorted = sort map { version($_) } qw( 2.1 1.2.3 1.2.2 );
 # will come out in the order 1.2.2, 1.2.3, 2.1</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a very basic class for comparing versions. This is already a crowded space on CPAN. Parts of Alien::Build already use Sort::Versions, which is fine for sorting versions. Sometimes you need to compare to see if versions match exact <i>values</i>, and the best candidates (such as Sort::Versions on CPAN compare 1.2.3.0 and 1.2.3 as being different. This class compares those two as the same.</p>
<p>This class is also quite limited, in that it only works with version schemes using a doted version numbers or real numbers with a fixed number of digits. Versions with: dashes, letters, hex digits, or anything else are not supported.</p>
<p>This class overloads both &quot;&lt;=&gt;&quot; and &quot;cmp&quot; to compare the version in the way that you would expect for version numbers. This way you can compare versions like numbers, or sort them using sort.</p>

<pre> if(version($v1) &gt; version($v2))
 {
   ...
 }
 
 my @sorted = sort map { version($_) } @unsorted;
</pre>
<p>it also overloads &quot;&quot; to stringify as whatever string value you passed to the constructor.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre> my $version = Alien::Build::Version::Basic-&gt;new($value);
</pre>
<p>This is the long form of the constructor, if you don't want to import anything into your namespace.</p> <h3>version</h3>
<pre> my $version = version($value);
</pre>
<p>This is the short form of the constructor, if you are sane. It is NOT exported by default so you will have to explicitly import it.</p> <h2>METHODS</h2> <h3>as_string</h3>
<pre> my $string = $version-&gt;as_string;
 my $string = &quot;$version&quot;;
</pre>
<p>Returns the string representation of the version object.</p> <h3>cmp</h3>
<pre> my $bool = $version-&gt;cmp($other);
 my $bool = $version &lt;=&gt; $other;
 my $bool = $version cmp $other;
</pre>
<p>Returns -1, 0 or 1 just like the regular &quot;&lt;=&gt;&quot; and &quot;cmp&quot; operators. Although $version must be a version object, $other may be either a version object, or a string that could be used to create a valid version object.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>Sort::Versions</dt> 
<dd>Good, especially if you have to support rpm style versions (like &quot;1.2.3-2-b&quot;) or don't care if trailing zeros (1.2.3 vs 1.2.3.0) are treated as different values.</dd> 
<dt>version</dt> 
<dd>Problematic for historical reasons.</dd>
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
