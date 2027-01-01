---
title: "Lingua::EN::Syllable(3)"
name: "lingua-en-syllable"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lingua-en-syllable/"
description: "Lingua::EN::Syllable – count the number of syllables in English words"
---

<p>Lingua::EN::Syllable – count the number of syllables in English words</p> <h2>SYNOPSIS</h2>
<pre><code>  use Lingua::EN::Syllable;
  $count = syllable('supercalifragilisticexpialidocious'); # 14</code></pre><h2>DESCRIPTION</h2>
<p><b>Lingua::EN::Syllable::syllable()</b> estimates the number of syllables in the word passed to it.</p>
<p>Note that it isn't entirely accurate... it fails (by one syllable) for about 10-15% of my /usr/dict/words. The only way to get a 100% accurate count is to do a dictionary lookup, so this is a small and fast alternative where more-or-less accurate results will suffice, such as estimating the reading level of a document.</p>
<p>I welcome pointers to more accurate algorithms, since this one is pretty quick-and-dirty. This was designed for English (well, American at least) words, but sometimes guesses well for other languages.</p> <h2>KNOWN LIMITATIONS</h2>
<p>Accuracy for words with non-alpha characters is somewhat undefined. In general, punctuation characters, et al, should be trimmed off before handing the word to <b>syllable()</b>, and hyphenated compounds should be broken into their separate parts.</p>
<p>Syllables for all-digit words (eg, &quot;1998&quot;; some call them &quot;numbers&quot;) are often counted as the number of digits. A cooler solution would be converting &quot;1998&quot; to &quot;nineteen eighty eight&quot; (or &quot;one thousand nine hundred eighty eight&quot;, or...), but that is left as an exercise for the reader.</p>
<p>Contractions are not well supported.</p>
<p>Compound words (like &quot;lifeboat&quot;), where the first word ends in a silent 'e' are counted with an extra syllable.</p> <h2>SEE ALSO</h2>
<p>Lingua::Phonology - a framework of classes that provide &quot;an object model for lingistic phonology and sound change&quot;. That includes syllables, and it looks like you can use it to get syllables for words, but from a quick skim of the doc I can't see exactly how.</p>
<p>Text::Info - a new module (as of late 2015) that provides information about text in Germanic languages, including syllable count.</p> <h2>REPOSITORY</h2>
<p>&lt;https://github.com/neilb/Lingua-EN-Syllable&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 1999 by Greg Fast &lt;gdf@imsa.edu&gt;</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>AUTHOR</h2>
<p>Greg Fast (gdf@imsa.edu)</p>
