---
title: "Pegex::Grammar::Atoms(3)"
name: "pegex-grammar-atoms"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pegex-grammar-atoms/"
description: "Pegex::Grammar::Atoms – Pegex Regex Atoms"
---

<p>Pegex::Grammar::Atoms – Pegex Regex Atoms</p> <h2>SYNOPSIS</h2>
<pre><code>    use Pegex::Grammar::Atoms;</code></pre><h2>DESCRIPTION</h2>
<p>Atoms are special Pegex rules that represent the small pieces of text that you can use to build up regular expressions. Usually they are one or two characters.</p>
<p>It may seem like a waste of time to specify &quot;COLON&quot; in a regex, instead of a simple &quot;:&quot;. There are three reasons this is encouraged. First is that you are defining a grammar for a new language, and it is worth the time to be clear and verbose. Second, using an abstraction like this can help with portability to languages with different regex engines. Finally, it makes the grammar for Pegex so much simpler, because a &quot;/&quot; is always a part of the Pegex syntax, and a &quot;SLASH&quot; is part of your grammar.</p> <h2>AUTHOR</h2>
<p>Ingy döt Net &lt;ingy@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2010-2020. Ingy döt Net.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://www.perl.com/perl/misc/Artistic.html&gt;</p>
