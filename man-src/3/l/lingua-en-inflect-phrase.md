---
title: "Lingua::EN::Inflect::Phrase(3)"
name: "lingua-en-inflect-phrase"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lingua-en-inflect-phrase/"
description: "Lingua::EN::Inflect::Phrase – Inflect short English Phrases"
---

<p>Lingua::EN::Inflect::Phrase – Inflect short English Phrases</p> <h2>SYNOPSIS</h2>
<pre><code>  use Lingua::EN::Inflect::Phrase;
  use Test::More tests =&gt; 2;
  my $plural   = Lingua::EN::Inflect::Phrase::to_PL('green egg and ham');
  is $plural, 'green eggs and ham';
  my $singular = Lingua::EN::Inflect::Phrase::to_S('green eggs and ham');
  is $singular, 'green egg and ham';</code></pre><h2>DESCRIPTION</h2>
<p>Attempts to pluralize or singularize short English phrases.</p>
<p>Does not throw exceptions at present, if you attempt to pluralize an already pluralized phrase, it will leave it unchanged (and vice versa.)</p>
<p>The behavior of this module is subject to change as I tweak the heuristics, as some things get fixed others might regress. The processing of natural language is a messy business.</p>
<p>If it doesn't work, please email or submit to RT the example you tried, and I'll try to fix it.</p> <h2>OPTIONS</h2>
<p>By default, this module prefers to treat words as nouns (sometimes words can be interpreted as a verb or a noun without context.) This is better for things such as database table/column names, which is what this module is primarily for.</p>
<p>This behavior can be switched with the variable $prefer_nouns. The default is 1.</p>
<p>For example:</p>

<pre>  {
    local $Lingua::EN::Inflect::Phrase::prefer_nouns = 0;
    is Lingua::EN::Inflect::Phrase::to_S('sources split'), 'source splits';
  }
  {
    local $Lingua::EN::Inflect::Phrase::prefer_nouns = 1;
    is Lingua::EN::Inflect::Phrase::to_S('source splits'), 'source split';
  }
</pre> <h2>OPTIONAL EXPORTS</h2>
<p>&quot;to_PL&quot;, &quot;to_S&quot;</p> <h2>SUBROUTINES</h2> <h3>to_PL</h3>
<p>Attempts to pluralizes a phrase unless already plural.</p> <h3>to_S</h3>
<p>Attempts to singularize a phrase unless already singular.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-lingua-en-inflect-phrase at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Lingua-EN-Inflect-Phrase&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>REPOSITORY</h2>
<pre>  git clone git://github.com/rkitover/lingua-en-inflect-phrase.git lingua-en-inflect-phrase
</pre> <h2>SEE ALSO</h2>
<p>Lingua::EN::Inflect, Lingua::EN::Inflect::Number, Lingua::EN::Tagger</p> <h2>AUTHOR</h2>
<p>rkitover: Rafael Kitover &lt;rkitover@cpan.org&gt;</p> <h2>CONTRIBUTORS</h2>
<p>zakame: Zak B. Elep &lt;zakame@zakame.net&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (c) 2018 Rafael Kitover (rkitover@cpan.org).</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
