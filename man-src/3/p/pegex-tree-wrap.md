---
title: "Pegex::Tree::Wrap(3)"
name: "pegex-tree-wrap"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pegex-tree-wrap/"
description: "Pegex::Tree::Wrap – Pegex Wrapper Parse Tree Receiver"
---

<p>Pegex::Tree::Wrap – Pegex Wrapper Parse Tree Receiver</p> <h2>SYNOPSIS</h2>
<pre><code>    use Pegex;
    $tree = pegex($grammar, 'Pegex::Tree::Wrap')-&gt;parse($input);</code></pre><h2>DESCRIPTION</h2>
<p>Pegex::Tree::Wrap is receiver class that will shape the captured data from a Pegex parse operation into a tree made out of hashes. The keys of the hashes are the rule names that matched, and the values are arrays of captured data.</p>
<p>This module is not often used as a receiver base class, but it is the default receiver for a Pegex parse. That's because the tree is very readable with all the rule keys in it.</p> <h2>SEE ALSO</h2>
<ul> <li>Pegex::Receiver</li> <li>Pegex::Tree</li>
</ul> <h2>AUTHOR</h2>
<p>Ingy döt Net &lt;ingy@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2010-2020. Ingy döt Net.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://www.perl.com/perl/misc/Artistic.html&gt;</p>
