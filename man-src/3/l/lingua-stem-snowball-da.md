---
title: "Lingua::Stem::Snowball::Da(3)"
name: "lingua-stem-snowball-da"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lingua-stem-snowball-da/"
description: "Lingua::Stem::Snowball::Da – Porters stemming algorithm for Denmark"
---

<p>Lingua::Stem::Snowball::Da – Porters stemming algorithm for Denmark</p> <h2>SYNOPSIS</h2>
<pre><code>  use Lingua::Stem::Snowball::Da
  my $stemmer = new Lingua::Stem::Snowball::Da (use_cache =&gt; 1);
  foreach my $word (@words) {
        my $stemmed = $stemmer-&gt;stem($word);
        print $stemmed, "\n";
  }</code></pre><h2>DESCRIPTION</h2>
<p>The stem function takes a scalar as a parameter and stems the word according to Martin Porters Danish stemming algorithm, which can be found at the Snowball website: &lt;http://snowball.tartarus.org/&gt;.</p>
<p>It also supports caching if you pass the use_cache option when constructing a new L:S:S:D object.</p> <h3>EXPORT</h3>
<p>Lingua::Stem::Snowball::Da has nothing to export.</p> <h2>AUTHOR</h2>
<p>Dennis Haney &lt;davh@davh.dk&gt;</p>
<p>Ask Solem Hoel, &lt;ask@unixmonks.net&gt; (Swedish version)</p> <h2>SEE ALSO</h2>
<p>perl. Lingua::Stem::Snowball. Lingua::Stem. &lt;http://snowball.tartarus.org&gt;.</p>
