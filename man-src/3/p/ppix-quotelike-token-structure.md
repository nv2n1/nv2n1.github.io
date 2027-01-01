---
title: "PPIx::QuoteLike::Token::Structure(3)"
name: "ppix-quotelike-token-structure"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppix-quotelike-token-structure/"
description: "PPIx::QuoteLike::Token::Structure – Represent the structure of the string."
---

<p>PPIx::QuoteLike::Token::Structure – Represent the structure of the string.</p> <h2>SYNOPSIS</h2>
<p>This class should not be instantiated by the user. See below for public methods.</p><h2>INHERITANCE</h2>
<p>&quot;PPIx::QuoteLike::Token::Structure&quot; is a PPIx::QuoteLike::Token.</p>
<p>&quot;PPIx::QuoteLike::Token::Structure&quot; is the parent of PPIx::QuoteLike::Token::Delimiter.</p> <h2>DESCRIPTION</h2>
<p>This Perl class represents the initial token in the string; that is, the 'q', 'qq', 'qx', or (for here documents)  '&lt;&lt;' , together with any trailing space. For strings that have no initial token (that is, those simply enclosed in quotes) this will be the empty string.</p> <h2>METHODS</h2>
<p>This class supports the following public methods:</p> <h2>SEE ALSO</h2>
<p>PPIx::QuoteLike::Token.</p> <h2>SUPPORT</h2>
<p>Support is by the author. Please file bug reports at &lt;https://github.com/trwyant/perl-PPIx-QuoteLike/issues&gt; or in electronic mail to the author.</p> <h2>AUTHOR</h2>
<p>Thomas R. Wyant, III <i>harryfmudd at comcast dot net</i></p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2016-2022, 2026 by Thomas R. Wyant, III</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl 5.10.0. For more details, see the full text of the licenses in the files <i>LICENSE-Artistic</i> and <i>LICENSE-GPL</i>.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p>
