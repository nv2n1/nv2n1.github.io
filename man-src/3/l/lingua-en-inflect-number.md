---
title: "Lingua::EN::Inflect::Number(3)"
name: "lingua-en-inflect-number"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lingua-en-inflect-number/"
description: "Lingua::EN::Inflect::Number – Force number of words to singular or plural"
---

<p>Lingua::EN::Inflect::Number – Force number of words to singular or plural</p> <h2>SYNOPSIS</h2>
<pre><code>  use Lingua::EN::Inflect::Number qw(
    number to_S to_PL # Or anything you want from Lingua::EN::Inflect
  );
  print number("goat");  # "s" - there's only one goat
  print number("goats"); # "p" - there's several goats
  print number("sheep"); # "ambig" - there could be one or many sheep
  print to_S("goats");   # "goat"
  print to_PL("goats");  # "goats" - it already is
  print to_S("goat");    # "goat" - it already is
  print to_S("sheep");   # "sheep"</code></pre><h2>DESCRIPTION</h2>
<p>This module extends the functionality of Lingua::EN::Inflect with three new functions available for export:</p> <h3>number</h3>
<p>This takes a word, and determines its number. It returns &quot;s&quot; for singular, &quot;p&quot; for plural, and &quot;ambig&quot; for words that can be either singular or plural.</p>
<p>Based on that:</p> <h3>to_S / to_PL</h3>
<p>These take a word and convert it forcefully either to singular or to plural. &quot;Lingua::EN::Inflect&quot; does funny things if you try to pluralise an already-plural word, but this module does the right thing.</p> <h2>DISCLAIMER</h2>
<p>The whole concept is based on several undocumented features and idiosyncracies in the way Lingua::EN::Inflect works. Because of this, the module only works reliably on nouns. It's also possible that these idiosyncracies will be fixed at some point in the future and this module will need to be rethought. But it works at the moment. Additionally, any disclaimers on Lingua::EN::Inflect apply double here.</p> <h2>SEE ALSO</h2>
<p>Lingua::EN::Inflect</p> <h2>REPOSITORY</h2>
<p>&lt;https://github.com/neilbowers/Lingua-EN-Inflect-Number&gt;</p> <h2>AUTHOR</h2>
<p>Simon Cozens, &quot;simon@cpan.org&quot;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2004 by Simon Cozens &quot;simon@cpan.org&quot;</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
