---
title: "Lingua::EN::FindNumber(3)"
name: "lingua-en-findnumber"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lingua-en-findnumber/"
description: "Lingua::EN::FindNumber – Locate (written) numbers in English text"
---

<p>Lingua::EN::FindNumber – Locate (written) numbers in English text</p> <h2>SYNOPSIS</h2>
<pre><code>  use Lingua::EN::FindNumber;
  my $text = "Fourscore and seven years ago, our four fathers...";
  numify($text); # "87 years ago, our 4 fathers..."
  @numbers = extract_numbers($text); # "Fourscore and seven", "four"
  while ($text =~ /$number_re/g) { # Build your own iterator</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a regular expression for finding numbers in English text. It also provides functions for extracting and manipulating such numbers.</p> <h2>EXPORTED METHODS</h2> <h3>extract_numbers / numify / $number_re</h3>
<pre>  numify($text); # &quot;87 years ago, our 4 fathers...&quot;
  @numbers = extract_numbers($text); # &quot;Fourscore and seven&quot;, &quot;four&quot;
  while ($text =~ /$number_re/g) { # Build your own iterator
</pre> <h2>SEE ALSO</h2>
<p>This module was written for the Natural Languages chapter of the second edition of Advanced Perl Programming.</p>
<p>This module works rather well in conjunction with Lingua::EN::Words2Nums, which is a very cool module anyway. (And Simon stole some of this module's code from it. Thanks, Joey!) It may also be involved with Lingua::EN::NamedEntity in the future, so check that one out too.</p> <h2>REPOSITORY</h2>
<p>&lt;https://github.com/neilb/Lingua-EN-FindNumber&gt;</p> <h2>AUTHOR</h2>
<p>This module was originally written by Simon Cozens. It was then maintained from 2004 to 2005 by Tony Bowden. Since 2014 it has been maintained by Neil Bowers.</p> <h2>BUGS and QUERIES</h2>
<p>Please direct all correspondence regarding this module to: <br/> bug-Lingua-EN-Number@rt.cpan.org</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2003-2005 by Simon Cozens</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
