---
title: "Lingua::Stem::Snowball::No(3)"
name: "lingua-stem-snowball-no"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lingua-stem-snowball-no/"
description: "Lingua::Stem::Snowball::No – Porters stemming algorithm for Norwegian"
---

<p>Lingua::Stem::Snowball::No – Porters stemming algorithm for Norwegian</p> <h2>VERSION</h2>
<p>This document describes version 1.1.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Lingua::Stem::Snowball::No
  my $stemmer = new Lingua::Stem::Snowball::No (use_cache =&gt; 1);
  foreach my $word (@words) {
        my $stemmed = $stemmer-&gt;stem($word);
        print $stemmed, "\n";
  }</code></pre><h2>DESCRIPTION</h2>
<p>The stem function takes a scalar as a parameter and stems the word according to Martin Porters Norwegian stemming algorithm, which can be found at the Snowball website: &lt;http://snowball.tartarus.org/&gt;.</p>
<p>It also supports caching if you pass the use_cache option when constructing a new L:S:S:N object.</p> <h3>EXPORT</h3>
<p>Lingua::Stem::Snowball::No has nothing to export.</p> <h2>AUTHOR</h2>
<p>Ask Solem Hoel, &lt;ask@0x61736b.net&gt;</p> <h2>SEE ALSO</h2>
<p>perl. Lingua::Stem::Snowball. Lingua::Stem. &lt;http://snowball.tartarus.org&gt;. Lingua::Stem::Snowball Lingua::Stem::Snowball::Se Lingua::Stem::Snowball::Da</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (c), 2007 Ask Solem &quot;ask@0x61736b.net&quot;.</p>
<p>All rights reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.6 or, at your option, any later version of Perl 5 you may have available.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENCE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>
