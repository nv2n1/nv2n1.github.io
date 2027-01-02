---
title: "HTML::Entities::Numbered(3)"
name: "html-entities-numbered"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-entities-numbered/"
description: "HTML::Entities::Numbered – Conversion of numbered HTML entities"
---

<p>HTML::Entities::Numbered – Conversion of numbered HTML entities</p> <h2>SYNOPSIS</h2>
<pre><code> use HTML::Entities::Numbered;
 
 $html    = 'Hi Honey&lt;b&gt;&amp;hearts;&lt;/b&gt;';
 
 # convert named HTML entities to numbered (decimal)
 $decimal = name2decimal($html);    # Hi Honey&lt;b&gt;&amp;#9829;&lt;/b&gt;
 
 # to numbered (hexadecimal)
 $hex     = name2hex($html);        # Hi Honey&lt;b&gt;&amp;#x2665;&lt;/b&gt;
 
 $content = 'Copyright &amp;#169; Larry Wall';
 
 # convert numbered HTML entities (decimal) to named
 $name1   = decimal2name($content); # Copyright &amp;copy; Larry Wall
 
 $content = 'Copyright &amp;#xA9; Larry Wall';
 # convert numbered HTML entitites (hexadecimal) to named
 $name2   = hex2name($content);     # Copyright &amp;copy; Larry Wall
 
 $xml     = '&amp;quot;Give me &amp;yen;10,000&amp;quot; &amp;gt; cherie&amp;spades;';
 
 # convert named HTML entities to numbered
 # except valid XML entities (decimal)
 $decimal = name2decimal_xml($xml); # &amp;quot;Give me &amp;#165;10,000&amp;quot;
                                    # &amp;gt; cherie&amp;#9824;
 
 # to numbered except valid XML entities (hexdecimal)
 $hex     = name2hex_xml($xml);     # &amp;quot;Give me &amp;#xA5;10,000&amp;quot;
                                    # &amp;gt; cherie&amp;#x2660;</code></pre><h2>DESCRIPTION</h2>
<p>HTML::Entities::Numbered is a content conversion filter for named HTML entities (symbols, mathmetical symbols, Greek letters, Latin letters, etc.). When an argument of &quot;name2decimal()&quot; or &quot;name2hex()&quot; contains some <b>nameable</b> HTML entities, they will be replaced to numbered HTML entities. And when an argument of &quot;name2decimal_xml()&quot; or &quot;name2hex_xml()&quot; contains some <b>nameable</b> numbered HTML entities, they will be replaced to numbered HTML entities <b>except valid XML</b> <b>entities</b> (the excepted &quot;valid XML entities&quot; are the following five entities: &quot;&amp;lt;&quot;, &quot;&amp;gt;&quot;, &quot;&amp;amp;&quot;, &quot;&amp;quot;&quot;, &quot;&amp;apos;&quot;). By the same token, when an argument of &quot;decimal2name()&quot; or &quot;hex2name()&quot; contains some <b>nameable</b> numbered HTML entities, they will be replaced to named HTML entities.</p>
<p>(the exception &quot;valid XML entities&quot; means the following five entities: &quot;&amp;lt;&quot;, &quot;&amp;gt;&quot;, &quot;&amp;amp;&quot;, &quot;&amp;quot;&quot;, &quot;&amp;apos;&quot;)</p>
<p>On version 0.03, the entities hash table is imported from HTML::Entities (with obsolete class &quot;HTML::Entities::Numbered::Extra&quot; for older releases of Perl). At the moment, 0.04 (or later) is included HTML::Entities::Numbered::Table to import HTML entities table, and thereby we do not need to have HTML::Entities (included in HTML::Parser distribution).</p>
<p>This may be also useful for making valid XML (corrects the undefined entity references, and enhanced by addition of functions conform to the XML).</p> <h2>FUNCTIONS</h2>
<p>Following all functions are exported by default.</p>
<ul> <li>name2decimal <p>Some included named HTML entities in argument of &quot;name2decimal()&quot; will be replaced to decimal numbered HTML entities.</p> </li> <li>name2hex <p>Some included named HTML entities in argument of &quot;name2hex()&quot; will be replaced to hexadecimal numbered HTML entities.</p> </li> <li>decimal2name <p>Some include decimal numbered HTML entities in argument of &quot;decimal2name()&quot; will be replaced to named HTML entities (If they're nameable).</p> </li> <li>hex2name <p>Some include hexadecimal numbered HTML entities in argument of &quot;hex2name()&quot; will be replaced to named HTML entities (If they're nameable).</p> </li> <li>name2decimal_xml <p>Some included named HTML entities in argument of &quot;name2decimal_xml()&quot; will be replaced to decimal numbered HTML entities <b>except valid XML</b> <b>entities</b>.</p> </li> <li>name2hex_xml <p>Some included named HTML entities in argument of &quot;name2hex_xml()&quot; will be replaced to hexadecimal numbered HTML entities <b>except valid</b> <b>XML entities</b>.</p> </li>
</ul>
<p>If you'd prefer not to import them functions into the caller's namespace, you can call them as below:</p>

<pre> use HTML::Entities::Numbered ();
 
 $decimal = HTML::Entities::Numbered::name2decimal($str);
 $hex     = HTML::Entities::Numbered::name2hex($str);
 $named1  = HTML::Entities::Numbered::decimal2name($str);
 $named2  = HTML::Entities::Numbered::hex2name($str);
 $decimal = HTML::Entities::Numbered::name2decimal_xml($str);
 $hex     = HTML::Entities::Numbered::name2hex_xml($str);
</pre> <h2>AUTHOR</h2>
<p>Koichi Taniguchi &lt;taniguchi@livedoor.jp&gt;</p>
<p>Develop triggered by IKEBE Tomohiro &lt;ikebe@cpan.org&gt;</p>
<p>Many thanks to Tatsuhiko Miyagawa &lt;miyagawa@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 Koichi Taniguchi. Japan. All rights reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>HTML::Entities, &lt;http://www.w3.org/TR/REC-html40/sgml/entities.html&gt;</p>
