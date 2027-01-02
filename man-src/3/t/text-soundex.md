---
title: "Text::Soundex(3)"
name: "text-soundex"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-soundex/"
description: "Text::Soundex – Implementation of the soundex algorithm."
---

<p>Text::Soundex – Implementation of the soundex algorithm.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Text::Soundex;
  # Original algorithm.
  $code = soundex($name);    # Get the soundex code for a name.
  @codes = soundex(@names);  # Get the list of codes for a list of names.
  # American Soundex variant (NARA) - Used for US census data.
  $code = soundex_nara($name);    # Get the soundex code for a name.
  @codes = soundex_nara(@names);  # Get the list of codes for a list of names.
  # Redefine the value that soundex() will return if the input string
  # contains no identifiable sounds within it.
  $Text::Soundex::nocode = 'Z000';</code></pre><h2>DESCRIPTION</h2>
<p>Soundex is a phonetic algorithm for indexing names by sound, as pronounced in English. The goal is for names with the same pronunciation to be encoded to the same representation so that they can be matched despite minor differences in spelling. Soundex is the most widely known of all phonetic algorithms and is often used (incorrectly) as a synonym for &quot;phonetic algorithm&quot;. Improvements to Soundex are the basis for many modern phonetic algorithms. (Wikipedia, 2007)</p>
<p>This module implements the original soundex algorithm developed by Robert Russell and Margaret Odell, patented in 1918 and 1922, as well as a variation called &quot;American Soundex&quot; used for US census data, and current maintained by the National Archives and Records Administration (NARA).</p>
<p>The soundex algorithm may be recognized from Donald Knuth's <b>The Art of Computer Programming</b>. The algorithm described by Knuth is the NARA algorithm.</p>
<p>The value returned for strings which have no soundex encoding is defined using $Text::Soundex::nocode. The default value is &quot;undef&quot;, however values such as 'Z000' are commonly used alternatives.</p>
<p>For backward compatibility with older versions of this module the $Text::Soundex::nocode is exported into the caller's namespace as $soundex_nocode.</p>
<p>In scalar context, soundex() returns the soundex code of its first argument. In list context, a list is returned in which each element is the soundex code for the corresponding argument passed to soundex(). For example, the following code assigns @codes the value &quot;('M200', 'S320')&quot;:</p>

<pre>   @codes = soundex qw(Mike Stok);
</pre>
<p>To use &quot;Text::Soundex&quot; to generate codes that can be used to search one of the publically available US Censuses, a variant of the soundex algorithm must be used:</p>

<pre>    use Text::Soundex;
    $code = soundex_nara($name);
</pre>
<p>An example of where these algorithm differ follows:</p>

<pre>    use Text::Soundex;
    print soundex(&quot;Ashcraft&quot;), &quot;\n&quot;;       # prints: A226
    print soundex_nara(&quot;Ashcraft&quot;), &quot;\n&quot;;  # prints: A261
</pre> <h2>EXAMPLES</h2>
<p>Donald Knuth's examples of names and the soundex codes they map to are listed below:</p>

<pre>  Euler, Ellery -&gt; E460
  Gauss, Ghosh -&gt; G200
  Hilbert, Heilbronn -&gt; H416
  Knuth, Kant -&gt; K530
  Lloyd, Ladd -&gt; L300
  Lukasiewicz, Lissajous -&gt; L222
</pre>
<p>so:</p>

<pre>  $code = soundex 'Knuth';         # $code contains 'K530'
  @list = soundex qw(Lloyd Gauss); # @list contains 'L300', 'G200'
</pre> <h2>LIMITATIONS</h2>
<p>As the soundex algorithm was originally used a <b>long</b> time ago in the US it considers only the English alphabet and pronunciation. In particular, non-ASCII characters will be ignored. The recommended method of dealing with characters that have accents, or other unicode characters, is to use the Text::Unidecode module available from CPAN. Either use the module explicitly:</p>

<pre>    use Text::Soundex;
    use Text::Unidecode;
    print soundex(unidecode(&quot;Fran\xE7ais&quot;)), &quot;\n&quot;; # Prints &quot;F652\n&quot;
</pre>
<p>Or use the convenient wrapper routine:</p>

<pre>    use Text::Soundex 'soundex_unicode';
    print soundex_unicode(&quot;Fran\xE7ais&quot;), &quot;\n&quot;;    # Prints &quot;F652\n&quot;
</pre>
<p>Since the soundex algorithm maps a large space (strings of arbitrary length) onto a small space (single letter plus 3 digits) no inference can be made about the similarity of two strings which end up with the same soundex code. For example, both &quot;Hilbert&quot; and &quot;Heilbronn&quot; end up with a soundex code of &quot;H416&quot;.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 1998-2003 by Mark Mielke.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>MAINTAINER</h2>
<p>This module is currently maintain by Mark Mielke (&quot;mark@mielke.cc&quot;).</p> <h2>HISTORY</h2>
<p>Version 3 is a significant update to provide support for versions of Perl later than Perl 5.004. Specifically, the XS version of the <b>soundex()</b> subroutine understands strings that are encoded using UTF-8 (unicode strings).</p>
<p>Version 2 of this module was a re-write by Mark Mielke (&quot;mark@mielke.cc&quot;) to improve the speed of the subroutines. The XS version of the <b>soundex()</b> subroutine was introduced in 2.00.</p>
<p>Version 1 of this module was written by Mike Stok (&quot;mike@stok.co.uk&quot;) and was included into the Perl core library set.</p>
<p>Dave Carlsen (&quot;dcarlsen@csranet.com&quot;) made the request for the NARA algorithm to be included. The NARA soundex page can be viewed at: &quot;http://www.archives.gov/research/census/soundex.html&quot;</p>
<p>Ian Phillips (&quot;ian@pipex.net&quot;) and Rich Pinder (&quot;rpinder@hsc.usc.edu&quot;) supplied ideas and spotted mistakes for v1.x.</p>
