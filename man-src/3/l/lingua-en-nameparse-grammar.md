---
title: "Lingua::EN::NameParse::Grammar(3)"
name: "lingua-en-nameparse-grammar"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lingua-en-nameparse-grammar/"
description: "Lingua::EN::NameGrammar – grammar tree for Lingua::EN::NameParse"
---

<p>Lingua::EN::NameGrammar – grammar tree for Lingua::EN::NameParse</p> <h2>SYNOPSIS</h2>
<pre><code>Internal functions called from NameParse.pm module</code></pre><h2>DESCRIPTION</h2>
<p>Grammar tree of personal name syntax for &lt;Lingua::EN::NameParse&gt; module.</p>
<p>The grammar defined here is for use with the Parse::RecDescent module. Note that parsing is done depth first, meaning match the shortest string first. To avoid premature matches, when one rule is a sub set of another longer rule, it must appear after the longer rule. See the Parse::RecDescent documentation for more details.</p> <h2>AUTHOR</h2>
<p>NameParse::Grammar was written by Kim Ryan &lt;kimryan at cpan dot org&gt;.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2018 Kim Ryan. All rights reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
