---
title: "Boxer(3)"
name: "boxer"
section: "3"
letter: "b"
url: "/docs/linux/man/3-boxer/"
description: "Boxer – system deployment ninja tricks"
---

<p>Boxer – system deployment ninja tricks</p> <h2>VERSION</h2>
<p>Version v1.4.3</p> <h2>SYNOPSIS</h2>
<pre><code>    use Boxer;
    my $domain = Boxer-&gt;get_world('Reclass')-&gt;new( suite =&gt; 'stretch', data =&gt; 'examples' );
    say $domain-&gt;list_parts();
    my $goal = $domain-&gt;get_part('lxp5');
    my $plan = $domain-&gt;map( $goal, 1 );
    $plan-&gt;as_file( Boxer::File::WithSkeleton-&gt;new( basename =&gt; 'preseed.cfg' ) );
    my $serializer = Boxer::File::WithSkeleton-&gt;new( skeleton =&gt; 'script.sh.in' );
    $plan-&gt;as_file( $serializer-&gt;file( 'script.sh', 1 ) );
    my $anothergoal = $domain-&gt;get_part('parl-greens');
    my $anotherplan = $domain-&gt;map($anothergoal);
    $anotherplan-&gt;as_file( $serializer-&gt;file( 'parl-greens.sh', 1 ) );
    my $newdomain = Boxer-&gt;get_world()-&gt;new( suite =&gt; 'buster', data =&gt; 'examples' );
    my $plan_a    = $newdomain-&gt;map($goal);
    $plan_a-&gt;as_file( Boxer::File::WithSkeleton-&gt;new( basename =&gt; 'preseed_pure.cfg' ) );</code></pre><h2>DESCRIPTION</h2>
<p>Framework for system deployment ninja tricks.</p>
<p>See boxer for further information.</p> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/Dist/Display.html?Queue=Boxer&gt;.</p> <h2>SEE ALSO</h2>
<p>Debian Installer &lt;https://www.debian.org/devel/debian-installer/&gt;, tasksel &lt;https://www.debian.org/doc/manuals/debian-faq/ch-pkgtools.en.html#s-tasksel&gt;, debconf preseeding &lt;https://wiki.debian.org/DebianInstaller/Preseed&gt;, Hands-off &lt;http://hands.com/d-i/&gt;</p>
<p>Debian Pure Blends &lt;https://wiki.debian.org/DebianPureBlends&gt;</p>
<p>Footprintless</p>
<p>FAI class system &lt;https://fai-project.org/fai-guide/#defining%20classes&gt;</p>
<p>Elbe commands &lt;https://elbe-rfs.org/docs/sphinx/elbe.html&gt;</p>
<p>isar &lt;https://github.com/ilbers/isar&gt;</p>
<p>Debathena config-package-dev &lt;https://debathena.mit.edu/config-packages/&gt;</p>
<p>germinate &lt;https://wiki.ubuntu.com/Germinate&gt;</p>
<p>&lt;https://freedombox.org/&gt;, &lt;https://solidbox.org/&gt;, &lt;https://wiki.debian.org/Design&gt;, &lt;https://wiki.debian.org/DebianParl&gt;, &lt;http://box.redpill.dk/&gt;</p> <h2>AUTHOR</h2>
<p>Jonas Smedegaard &quot;&lt;dr@jones.dk&gt;&quot;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>Copyright © 2013-2016 Jonas Smedegaard</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
