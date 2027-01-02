---
title: "URI::Escape::XS(3)"
name: "uri-escape-xs"
section: "3"
letter: "u"
url: "/docs/linux/man/3-uri-escape-xs/"
description: "URI::Escape::XS – Drop-In replacement for URI::Escape"
---

<p>URI::Escape::XS – Drop-In replacement for URI::Escape</p> <h2>VERSION</h2>
<p>$Id: XS.pm,v 0.14 2016/06/09 11:09:14 dankogai Exp $</p> <h2>SYNOPSIS</h2>
<pre><code>  # use it instead of URI::Escape
  use URI::Escape::XS qw/uri_escape uri_unescape/;
  $safe = uri_escape("10% is enough\n");
  $verysafe = uri_escape("foo", "\0-\377");
  $str  = uri_unescape($safe);
  # or use encodeURIComponent and decodeURIComponent
  use URI::Escape::XS;
  $safe = encodeURIComponent("10% is enough\n");
  $str  = decodeURIComponent("10%25%20is%20enough%0A");
  # if you have CNet::IDN::Encode installed
  $safe = encodeURIComponentIDN("http://ドメイン名例.jp/dan/");
  $str  = decodeURIComponentIDN("http:%2F%2Fxn--eckwd4c7cu47r2wf.jp%2Fdan%2F");</code></pre><h2>EXPORT</h2> <h3>by default</h3>
<p>&quot;encodeURIComponent&quot; and &quot;decodeURIComponent&quot;</p>
<p>&quot;encodeURIComponentIDN&quot; and &quot;decodeURIComponentIDN&quot; if either Net::LibIDN or Net::IDN::Encode is available</p> <h3>on demand</h3>
<p>&quot;uri_escape&quot; and &quot;uri_unescape&quot;</p> <h2>FUNCTIONS</h2> <h3>encodeURIComponent</h3>
<p>Does what JavaScript's encodeURIComponent does.</p>

<pre>  $uri = encodeURIComponent(&quot;http://www.example.com/&quot;);
  # http%3A%2F%2Fwww.example.com%2F
</pre>
<p>Note you cannot customize characters to escape. If you need to do so, use &quot;uri_escape&quot;.</p> <h3>decodeURIComponent</h3>
<p>Does what JavaScript's decodeURIComponent does.</p>

<pre>  $str = decodeURIComponent(&quot;http%3A%2F%2Fwww.example.com%2F&quot;);
  # http://www.example.com/
</pre>
<p>It decode not only %HH sequences but also %uHHHH sequences, with surrogate pairs correctly decoded.</p>

<pre>  $str = decodeURIComponent(&quot;%uD869%uDEB2%u5F3E%u0061&quot;);
  # \x{2A6B2}\x{5F3E}a
</pre>
<p>This function UNCONDITIONALLY returns the decoded string with utf8 flag off. To get utf8-decoded string, use Encode and</p>

<pre>  decode_utf8(decodeURIComponent($uri));
</pre>
<p>This is the correct behavior because you cannot tell if the decoded string actually contains UTF-8 decoded string, like ISO-8859-1 and Shift_JIS.</p> <h3>encodeURIComponentIDN</h3>
<p>Same as &quot;encodeURIComponent&quot; except that the host part is encoded in punycode. Either Net::LibIDN or Net::IDN::Encode is required to use this function.</p>
<p>URIs with Internationalizing Domain Names require two encodings: Punycode for host part and URI escape for the rest.</p>
<p>Currently only FULL URIs with &quot;http:&quot; or &quot;https:&quot; are supported.</p> <h3>decodeURIComponentIDN</h3>
<p>Same as &quot;decodeURIComponent&quot; except that the host part is encoded in punycode. Either Net::LibIDN or Net::IDN::Encode is required to use this function.</p> <h3>uri_escape</h3>
<p>Does exactly the same as URI::Escape::<b>uri_escape()</b> <b>except</b> when utf8-flagged string is fed.</p>
<p>URI::Escape::<b>uri_escape()</b> croak and urge you to uri_escape_utf8() but it is pointless because URI itself has no such things as utf8 flag. The function in this module ALWAYS TREATS the string as byte sequence. That way you can safely use this function without worrying about utf8 flags.</p>
<p>Note this function is NOT EXPORTED by default. That way you can use URI::Escape and URI::Escape::XS simultaneously.</p> <h3>uri_unescape</h3>
<p>Does exactly the same as URI::Escape::<b>uri_escape()</b> <b>except</b> when %uHHHH is fed.</p>
<p>URI::Escape::<b>uri_unescape()</b> simply ignores %uHHHH sequences while the function in this module does decode it into the corresponding UTF-8 <b>byte sequence</b>.</p>
<p>Like uri_escape, this function is NOT EXPORTED by default.</p> <h3>Note on the %uHHHH sequence</h3>
<p>With this module the resulting strings never have the utf8 flag on. So if you want to decode it to perl utf8, You have to explicitly decode via Encode. Remember. URIs have always been a byte sequence, not UTF-8 characters.</p>
<p>If the %uHHHH sequence became standard, you could have safely told if a given URI is in Unicode. But more fortunately than unfortunately, the RFC proposal was rejected so you cannot tell which encoding is used just by looking at the URI.</p>
<p>&lt;http://en.wikipedia.org/wiki/Percent-encoding#Non-standard_implementations&gt;</p>
<p>I said fortunately because %uHHHH can be nasty for non-BMP characters. Since each %uHHHH can hold one 16-bit value, you need a <i>surrogate</i> <i>pair</i> to represent it if it is U+10000 and above.</p>
<p>In spite of that, there are a significant number of URIs with %uHHHH escapes. Therefore this module supports decoding only.</p> <h2>SPEED</h2>
<p>Since this module uses XS, it is really fast except for uri_escape(&quot;noop&quot;).</p>
<p>Regexp which is used in URI::Escape is really fast for non-matching but slows down significantly when it has to replace string.</p> <h3>BENCHMARK</h3>
<p>On Macbook Pro 2GHz, Perl 5.8.8.</p>

<pre> http://www.google.co.jp/search?q=%E5%B0%8F%E9%A3%BC%E5%BC%BE
 ============================================================
 Unescape it
 -----------
 U::E      58526/s       --     -88%
 U::E::XS 486968/s     732%       --
 --------------
 Escape it back
 --------------
 U::E      30046/s       --     -78%
 U::E::XS 136992/s     356%       --
 www.example.com
 ===============
 Unescape it
 -----------
               Rate     U::E U::E::XS
  U::E     821972/s       --      -4%
  U::E::XS 854732/s       4%       --
 --------------
 Escape it back
 -------------
 U::E::XS 522969/s       --      -7%
 U::E     565112/s       8%       --
</pre> <h2>AUTHOR</h2>
<p>Dan Kogai, &quot;&lt;dankogai+cpan at gmail.com&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-uri-escape-xs at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=URI-Escape-XS&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc URI::Escape::XS
</pre>
<p>You can also look for information at:</p>
<ul> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/URI-Escape-XS&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/URI-Escape-XS&gt;</p> </li> <li>RT: CPAN's request tracker <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=URI-Escape-XS&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/URI-Escape-XS&gt;</p> </li>
</ul> <h2>ACKNOWLEDGEMENTS</h2>
<p>Gisle Aas for URI::Escape</p>
<p>Koichi Taniguchi for URI::Escape::JavaScript</p>
<p>Thomas Jacob for Net::LibIDN</p>
<p>Claus Färber for Net::IDN::Encode</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2007-2014 Dan Kogai, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
