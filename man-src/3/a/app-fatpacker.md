---
title: "App::FatPacker(3)"
name: "app-fatpacker"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-fatpacker/"
description: "App::FatPacker – pack your dependencies onto your script file"
---

<p>App::FatPacker – pack your dependencies onto your script file</p> <h2>SYNOPSIS</h2>
<pre><code>  $ fatpack pack myscript.pl &gt;myscript.packed.pl</code></pre><p>Or, with more step-by-step control:</p><pre><code>  $ fatpack trace myscript.pl
  $ fatpack packlists-for `cat fatpacker.trace` &gt;packlists
  $ fatpack tree `cat packlists`
  $ fatpack file myscript.pl &gt;myscript.packed.pl</code></pre><p>Each command is designed to be simple and self-contained so that you can modify the input/output of each step as needed. See the documentation for the fatpack script itself for more information.</p><p>The programmatic API for this code is not yet fully decided, hence the 0.x release version. Expect that to be cleaned up for 1.0.</p><h2>CAVEATS</h2>
<p>As dependency module code is copied into the resulting file as text, only pure-perl dependencies can be packed, not compiled XS code.</p>
<p>The currently-installed dependencies to pack are found via <i>.packlist</i> files, which are generally only included in non-core distributions that were installed by a CPAN installer. This is a feature; see &quot;packlists-for&quot; in fatpack for details. (a notable exception to this is FreeBSD, which, since its packaging system is designed to work equivalently to a source install, does preserve the packlist files)</p> <h2>SEE ALSO</h2>
<p>article for Perl Advent 2012 &lt;http://www.perladvent.org/2012/2012-12-14.html&gt;</p>
<p>pp - PAR Packager, a much more complex architecture-dependent packer that can pack compiled code and even a Perl interpreter</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=App-FatPacker&gt; (or bug-App-FatPacker@rt.cpan.org &lt;mailto:bug-App-FatPacker@rt.cpan.org&gt;).</p>
<p>You can normally also obtain assistance on irc, in #toolchain on irc.perl.org.</p> <h2>AUTHOR</h2>
<p>Matt S. Trout (mst) &lt;mst@shadowcat.co.uk&gt;</p> <h3>CONTRIBUTORS</h3>
<p>miyagawa - Tatsuhiko Miyagawa (cpan:MIYAGAWA) &lt;miyagawa@bulknews.net&gt;</p>
<p>tokuhirom - MATSUNO★Tokuhiro (cpan:TOKUHIROM) &lt;tokuhirom@gmail.com&gt;</p>
<p>dg - David Leadbeater (cpan:DGL) &lt;dgl@dgl.cx&gt;</p>
<p>gugod - 劉康民 (cpan:GUGOD) &lt;gugod@cpan.org&gt;</p>
<p>t0m - Tomas Doran (cpan:BOBTFISH) &lt;bobtfish@bobtfish.net&gt;</p>
<p>sawyer - Sawyer X (cpan:XSAWYERX) &lt;xsawyerx@cpan.org&gt;</p>
<p>ether - Karen Etheridge (cpan:ETHER) &lt;ether@cpan.org&gt;</p>
<p>Mithaldu - Christian Walde (cpan:MITHALDU) &lt;walde.christian@googlemail.com&gt;</p>
<p>dolmen - Olivier Mengué (cpan:DOLMEN) &lt;dolmen@cpan.org&gt;</p>
<p>djerius - Diab Jerius (cpan:DJERIUS) &lt;djerius@cpan.org&gt;</p>
<p>haarg - Graham Knop (cpan:HAARG) &lt;haarg@haarg.org&gt;</p>
<p>grinnz - Dan Book (cpan:DBOOK) &lt;dbook@cpan.org&gt;</p>
<p>Many more people are probably owed thanks for ideas. Yet another doc nit to fix.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2010 the App::FatPacker &quot;AUTHOR&quot; and &quot;CONTRIBUTORS&quot; as listed above.</p> <h2>LICENSE</h2>
<p>This library is free software and may be distributed under the same terms as perl itself.</p>
