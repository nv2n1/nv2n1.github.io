---
title: "Pegex::Bootstrap(3)"
name: "pegex-bootstrap"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pegex-bootstrap/"
description: "Pegex::Bootstrap – Bootstrapping Compiler for a Pegex Grammar"
---

<p>Pegex::Bootstrap – Bootstrapping Compiler for a Pegex Grammar</p> <h2>SYNOPSIS</h2>
<pre><code>    use Pegex::Bootstrap;
    my $grammar_text = '... grammar text ...';
    my $pegex_compiler = Pegex::Bootstrap-&gt;new();
    my $grammar_tree = $pegex_compiler-&gt;compile($grammar_text)-&gt;tree;</code></pre><h2>DESCRIPTION</h2>
<p>The Pegex language is defined in Pegex. In order to do that, it was necessary to make a bootstrap compiler that did the same thing. This way we could slowly build up the grammar, and make sure that the 2 compilers do the same thing. Parsing the Pegex language itself is not terribly hard, so this module just does it by hand.</p>
<p>Unless you are working on Pegex itself, you can ignore this module.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>Pegex::Compiler</dd>
</dl> <h2>AUTHOR</h2>
<p>Ingy döt Net &lt;ingy@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2010-2020. Ingy döt Net.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://www.perl.com/perl/misc/Artistic.html&gt;</p>
