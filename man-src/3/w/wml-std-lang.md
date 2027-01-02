---
title: "wml::std::lang(3)"
name: "wml-std-lang"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wml-std-lang/"
description: "wml::std::lang – Multi-Lingual Support"
---

<p>wml::std::lang – Multi-Lingual Support</p> <h2>SYNOPSIS</h2>
<pre><code> #use wml::std::lang
 &lt;lang:new id=xx [short]&gt;
 &lt;lang:area&gt;
 (xx) ... (yy) ...
 &lt;/lang:area&gt;
 &lt;lang:set-wildcard ...&gt;
 &lt;lang:star: ...*..&gt;
 &lt;lang:star:href: index.*.html|index.html&gt;
 &lt;lang:star:slice: index.*.html&gt;
 &lt;lang:xx&gt;...&lt;/lang:xx&gt;
 &lt;lang:xx: ...&gt;
 &lt;xx&gt;...&lt;/xx&gt;
 &lt;xx: ...&gt;
 &lt;lang:current&gt;
 &lt;lang:list&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This include file provides high-level multi-lingual support via Slices. Its purpose is to define the slices ``&quot;LANG_XX&quot;'' according to the multi-lingual selection tags.</p>
<p>The general intend of this slice-based approach is to use the defined slices in Pass 9 (Slice) via WMLs <b>-o</b> option. A typical shebang-line example for the use with a webserver's content negotiation feature is:</p>

<pre>  #!wml -o (ALL-LANG_*)+LANG_EN:index.html.en \
        -o (ALL-LANG_*)+LANG_DE:index.html.de
</pre>
<p>Since WML 1.7.0, the &quot;&lt;lang:star:slice:&gt;&quot; tag is an alternative to this shebang-line.</p>
<p>Before you can use a language, you have to define the corresponding tags via &quot;&lt;lang:new&gt;&quot;. For instance when you want to use the languages english and german, use:</p>

<pre> &lt;lang:new id=en&gt;
 &lt;lang:new id=de&gt;
</pre>
<p>Then the following tags are defined:</p>

<pre> &lt;lang:en&gt;...&lt;/lang:en&gt;
 &lt;lang:de&gt;...&lt;/lang:de&gt;
 &lt;lang:en: ...&gt;
 &lt;lang:de: ...&gt;
</pre>
<p>i.e. for both languages a container tag and a simple tag is defined. The container tag is more readable while the simple tag is nicer for short variants. When the names &quot;lang:xx&quot; are still to large for you, you can use the &quot;short&quot; attribute to &quot;&lt;lang:new&gt;&quot;</p>

<pre> &lt;lang:new id=en short&gt;
 &lt;lang:new id=de short&gt;
</pre>
<p>when then leads to the definition of the shortcut variants:</p>

<pre> &lt;en&gt;...&lt;/en&gt;
 &lt;de&gt;...&lt;/de&gt;
 &lt;en: ...&gt;
 &lt;de: ...&gt;
</pre>
<p>Additionally you always have the &quot;&lt;lang:area&gt;&quot;...&quot;&lt;/lang:area&gt;&quot; container tag available which provides an alternative way of selecting the language in its body. It automatically surrounds the data between `&quot;(xx)&quot;' start tags with the corresponding &quot;LANG_XX&quot; slice.</p>
<p>The following are equal:</p>

<pre> &lt;lang:xx: Foo&gt;&lt;lang:yy Bar&gt;
 &lt;lang:xx&gt;Foo&lt;/lang:xx&gt;&lt;lang:yy&gt;Bar&lt;/lang:yy&gt;
 &lt;lang:area&gt;(xx)Foo(yy)Bar&lt;/lang:area&gt;
</pre>
<p>Because these three lines internally get expanded to</p>

<pre> [LANG_XX:Foo:][LANG_YY:Bar:]
 [LANG_XX:Foo:][LANG_YY:Bar:]
 [LANG_XX:Foo:][LANG_YY:Bar:]
</pre>
<p>There is one additional special tag: &quot;&lt;lang:star:&gt;&quot;. This tag expands its attribute line like the &quot;&lt;lang:xx:&gt;&quot; tags but multiple times. Actually as much as defined languages exists (&quot;&lt;lang:new&gt;&quot;!). And in each expansion the asterisks (=stars) in the data gets replaced by the language identifier.</p>
<p>Is is sometimes convenient to use another wildcard, e.g. when defining navigation bars. The &quot;&lt;lang:set-wildcard&gt;&quot; tag does the job. The attribute becomes the wildcard used in future substitutions. Without attribute, the default value is restored. You may specify any regular expression, and do not forget to escape special characters (the astersisk is in fact ``\\*'').</p>

<pre>  &lt;lang:set-wildcard &quot;%&quot;&gt;
  &lt;lang:star: index.%.html&gt;
  &lt;lang:set-wildcard&gt;
</pre>
<p>There is a more specialized variant named &quot;&lt;lang:star:href:&gt;&quot; which is similar to &quot;&lt;lang:star:&gt;&quot; but treats its attribute value as a URL part and tries to check if it already exists. If it doesn't exist the tag expands the value without the star or an alternative value which can be appended with ``|alt-value''.</p>
<p>The &quot;&lt;lang:star:slice:&gt;&quot; is another variant to help writing multi-lingual files quickly. It must come after all occurrences of &quot;&lt;lang:new&gt;&quot; tags.</p>

<pre>  &lt;lang:star:slice: index.html.*&gt;
</pre>
<p>The `%BASE' form is recognized (see <b>wml</b>(1)) and an empty argument is equivalent to the string `&quot;%BASE.*.html&quot;'. But note that the use of this tag instead of the WML shebang line prevents WMk from doing its job, because WMk can not guess output filenames in this case.</p>
<p>For complex multi-lingual documents, you may want to know in which language text is currently processed. This is achieved with</p>

<pre>  &lt;lang:current&gt;
</pre>
<p>which always returns current language (as defined in &quot;&lt;lang:new&gt;&quot; or an empty string when outside of any language portion. The macro</p>

<pre>  &lt;lang:list&gt;
</pre>
<p>prints the newline separated list of defined languages.</p> <h2>EXAMPLE</h2>
<p>The following is an example of a webpage &quot;index.wml&quot; with a multi-lingual header and hyperlink:</p>

<pre> #use wml::std::lang
 #use wml::std::href
 &lt;lang:new id=en short&gt;
 &lt;lang:new id=de short&gt;
 &lt;lang:star:slice: index.html.*&gt;
 &lt;h1&gt;&lt;en: Welcome&gt;&lt;de: Willkommen&gt;&lt;/h1&gt;
 &lt;href name=&quot;The Hyperlink&quot; url=&quot;&lt;lang:star: index.*.html&gt;&quot;&gt;
 &lt;href name=&quot;The Hyperlink&quot; url=&quot;&lt;lang:star:href: index2.*.html|index2.html&gt;&quot;&gt;
</pre>
<p>When processed via</p>

<pre>  $ wml index.wml
</pre>
<p>The following two output files are generated (assuming that <i>index2.html</i> and only <i>index2.de.html</i> exists):</p>
<p>index.html.en:</p>

<pre>  &lt;h1&gt;Welcome&lt;/h1&gt;
  &lt;a href=&quot;index.en.html&quot;&gt;The Hyperlink&lt;/a&gt;
  &lt;a href=&quot;index2.html&quot;&gt;The Hyperlink&lt;/a&gt;
</pre>
<p>index.html.de:</p>

<pre>  &lt;h1&gt;Willkommen&lt;/h1&gt;
  &lt;a href=&quot;index.de.html&quot;&gt;The Hyperlink&lt;/a&gt;
  &lt;a href=&quot;index2.de.html&quot;&gt;The Hyperlink&lt;/a&gt;
</pre> <h2>AUTHOR</h2>
<pre> Ralf S. Engelschall
 rse@engelschall.com
 www.engelschall.com
 Denis Barbier
 barbier@engelschall.com
</pre> <h2>REQUIRES</h2>
<pre> Internal: P1, P2, P6, P9
 External: --
</pre> <h2>SEE ALSO</h2>
<p><b>slice</b>(1)</p>
