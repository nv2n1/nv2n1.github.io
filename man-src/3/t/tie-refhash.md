---
title: "Tie::RefHash(3)"
name: "tie-refhash"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tie-refhash/"
description: "Tie::RefHash – Use references as hash keys"
---

<p>Tie::RefHash – Use references as hash keys</p> <h2>VERSION</h2>
<p>version 1.41</p> <h2>SYNOPSIS</h2>
<pre><code>    require 5.004;
    use Tie::RefHash;
    tie HASHVARIABLE, 'Tie::RefHash', LIST;
    tie HASHVARIABLE, 'Tie::RefHash::Nestable', LIST;
    untie HASHVARIABLE;</code></pre><h2>DESCRIPTION</h2>
<p>This module provides the ability to use references as hash keys if you first &quot;tie&quot; the hash variable to this module. Normally, only the keys of the tied hash itself are preserved as references; to use references as keys in hashes-of-hashes, use Tie::RefHash::Nestable, included as part of Tie::RefHash.</p>
<p>It is implemented using the standard perl TIEHASH interface. Please see the &quot;tie&quot; entry in <b><a href="/docs/linux/man/1-perlfunc/">perlfunc</a></b>(1) and <b><a href="/docs/linux/man/1-perltie/">perltie</a></b>(1) for more information.</p>
<p>The Nestable version works by looking for hash references being stored and converting them to tied hashes so that they too can have references as keys. This will happen without warning whenever you store a reference to one of your own hashes in the tied hash.</p> <h2>EXAMPLE</h2>
<pre>    use Tie::RefHash;
    tie %h, 'Tie::RefHash';
    $a = [];
    $b = {};
    $c = \*main;
    $d = \&quot;gunk&quot;;
    $e = sub { 'foo' };
    %h = ($a =&gt; 1, $b =&gt; 2, $c =&gt; 3, $d =&gt; 4, $e =&gt; 5);
    $a-&gt;[0] = 'foo';
    $b-&gt;{foo} = 'bar';
    for (keys %h) {
       print ref($_), &quot;\n&quot;;
    }
    tie %h, 'Tie::RefHash::Nestable';
    $h{$a}-&gt;{$b} = 1;
    for (keys %h, keys %{$h{$a}}) {
       print ref($_), &quot;\n&quot;;
    }
</pre> <h2>THREAD SUPPORT</h2>
<p>Tie::RefHash fully supports threading using the &quot;CLONE&quot; method.</p> <h2>STORABLE SUPPORT</h2>
<p>Storable hooks are provided for semantically correct serialization and cloning of tied refhashes.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b><a href="/docs/linux/man/1-perlfunc/">perlfunc</a></b>(1), <b><a href="/docs/linux/man/1-perltie/">perltie</a></b>(1)</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Tie-RefHash&gt; (or bug-Tie-RefHash@rt.cpan.org &lt;mailto:bug-Tie-RefHash@rt.cpan.org&gt;).</p> <h2>AUTHORS</h2>
<p>Gurusamy Sarathy &lt;gsar@activestate.com&gt;</p>
<p>Tie::RefHash::Nestable by Ed Avis &lt;ed@membled.com&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Lukas Mai &lt;lukasmai.403@gmail.com&gt;</li> <li>Jerry D. Hedden &lt;jdhedden@cpan.org&gt;</li> <li>tusooa &lt;tusooa@kazv.moe&gt;</li>
</ul> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2006 by יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
