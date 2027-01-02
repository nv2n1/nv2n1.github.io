---
title: "Pegex::Tree(3)"
name: "pegex-tree"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pegex-tree/"
description: "Pegex::Tree – Pegex Parse Tree Receiver"
---

<p>Pegex::Tree – Pegex Parse Tree Receiver</p> <h2>SYNOPSIS</h2>
<pre><code>    use Pegex;
    $tree = pegex($grammar, 'Pegex::Tree')-&gt;parse($input);</code></pre><h2>DESCRIPTION</h2>
<p>Pegex::Tree is receiver class that will shape the captured data from a Pegex parse operation into a tree made out of arrays.</p>
<p>This module is a very (probably the most) common base class for writing your own receiver class.</p> <h2>AUTHOR</h2>
<p>Ingy döt Net &lt;ingy@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2010-2020. Ingy döt Net.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://www.perl.com/perl/misc/Artistic.html&gt;</p>
