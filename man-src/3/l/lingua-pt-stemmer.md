---
title: "Lingua::PT::Stemmer(3)"
name: "lingua-pt-stemmer"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lingua-pt-stemmer/"
description: "Lingua::PT::Stemmer – Portuguese language stemming"
---

<p>Lingua::PT::Stemmer – Portuguese language stemming</p> <h2>SYNOPSIS</h2>
<pre><code>  use Lingua::PT::Stemmer;
  Lingua::PT::Stemmer::stem(\@words);
  # or
  Lingua::PT::Stemmer::stem(@words);</code></pre><h2>DESCRIPTION</h2>
<p>This module implements a Portuguese stemming algorithm proposed in the paper <b>A Stemming Algorithm for the Portuguese Language</b> by <b>Moreira, V.</b> and <b>Huyck, C.</b></p>
<p>The eight steps of stemming algorithm are listed as follows:</p>
<ul> <li>Plural Reduction</li> <li>Feminine Reduction</li> <li>Adverb Reduction</li> <li>Augmentative/Diminutive Reduction</li> <li>Noun Suffix Reduction</li> <li>Verb Suffix Reduction</li> <li>Vowel Reduction</li> <li>Accents Removal</li>
</ul> <h2>SEE ALSO</h2>
<p>Lingua::GL::Stemmer</p> <h2>COPYRIGHT</h2>
<p>xern &lt;xern@cpan.org&gt;</p>
<p>This module is free software; you can redistribute it or modify it under the same terms as Perl itself.</p>
