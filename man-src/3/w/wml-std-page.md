---
title: "wml::std::page(3)"
name: "wml-std-page"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wml-std-page/"
description: "wml::std::page – Standard HTML Page Header and Footer"
---

<p>wml::std::page – Standard HTML Page Header and Footer</p> <h2>SYNOPSIS</h2>
<pre><code> #use wml::std::page
 &lt;page [attributes]&gt;
 [&lt;page_end&gt;]
 &lt;head&gt;...&lt;/head&gt;
 &lt;title&gt;...&lt;/title&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This include file provides the new &quot;&lt;page&gt;&quot; tag which is a advanced combination of the HTML &quot;&lt;body&gt;&quot; and &quot;&lt;head&gt;&quot; container tags. The idea is to provide complete header and footer tags via one single tag while providing new features like page indentation, easy title specification and setup of default values for the page colors.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt>&quot;title&quot;</dt> 
<dd>This is a shorthand for the container tag &quot;&lt;title&gt;&quot;. The value of this attribute is placed in the &quot;&lt;head&gt;&quot; section of the page, surrounded with the &quot;&lt;title&gt;&quot; tag.</dd> 
<dt>&quot;indent&quot;</dt> 
<dd>This sets the indentation level of the page in units of &quot;&lt;blockquote&gt;&quot;'s. Default is no indentation. Setting &quot;indent&quot; to a value of N means the page is surrounded by N &quot;&lt;blockquote&quot;&gt;&gt; tags. The attribute &quot;indent=1&quot; or &quot;indent=2&quot; usually provides the best readable layout.</dd> 
<dt>&quot;background&quot;</dt> 
<dd>This just corresponds to the same attribute of the &quot;&lt;body&gt;&quot; tag and sets the background image. This is per default not used.</dd> 
<dt>&quot;bgcolor&quot;</dt> 
<dd>This just corresponds to the same attribute of the &quot;&lt;body&gt;&quot; tag and sets the background color. Default is &quot;bgcolor=&quot;#ffffff&quot;&quot; (white).</dd> 
<dt>&quot;text&quot;</dt> 
<dd>This just corresponds to the same attribute of the &quot;&lt;body&gt;&quot; tag and sets the text color. Default is &quot;text=&quot;#000000&quot;&quot; (black).</dd> 
<dt>&quot;link&quot;</dt> 
<dd>This just corresponds to the same attribute of the &quot;&lt;body&gt;&quot; tag and sets the normal hyperlink color. Default is &quot;text=&quot;#333399&quot;&quot; (medium blue).</dd> 
<dt>&quot;alink&quot;</dt> 
<dd>This just corresponds to the same attribute of the &quot;&lt;body&gt;&quot; tag and sets the color for activated hyperlinks. Default is &quot;text=&quot;#9999ff&quot;&quot; (light blue).</dd> 
<dt>&quot;vlink&quot;</dt> 
<dd>This just corresponds to the same attribute of the &quot;&lt;body&gt;&quot; tag and sets the color for already visited hyperlinks. Default is &quot;text=&quot;#000066&quot;&quot; (dark blue).</dd> 
<dt>&quot;color&quot;</dt> 
<dd>When setting &quot;color=&quot;none&quot;&quot;, the five previous attributes are not put into the &quot;&lt;body&gt;&quot; tag.</dd> 
<dt>&quot;onload&quot;</dt> 
<dd>This just corresponds to the same attribute of the &quot;&lt;body&gt;&quot; tag and sets a JavaScript even handler which is activated after page was loaded. This is per default not used.</dd> 
<dt>&quot;info&quot;</dt> 
<dd>This automatically puts a &quot;&lt;info style=meta&gt;&quot; tag into the &quot;&lt;head&gt;&quot; section of the page. See <b>wml::std::info</b>(3) for more details.</dd> 
<dt>&quot;slices&quot;</dt> 
<dd>This enables the creating of three slices: &quot;WML_STDPAGE_HEAD&quot;, &quot;WML_STDPAGE_BODY&quot; and &quot;WML_STDPAGE_FOOT&quot;. These can be used later in Pass 9 (Slice) for cutting out parts of the page.</dd> 
<dt>:html:<i>ATTR</i>=<i>STR</i> :body:<i>ATTR</i>=<i>STR</i></dt> 
<dd>The ``<i>ATTR</i>=<i>STR</i>'' pairs are passed along to the &quot;&lt;html&gt;&quot; and &quot;&lt;body&gt;&quot; HTML tags.</dd>
</dl> <h2>OTHER COMMANDS</h2>
<p>This module implements two new macros, called &quot;&lt;title&gt;&quot;...&quot;&lt;/title&gt;&quot; and &quot;&lt;head&gt;&quot;...&quot;&lt;/head&gt;&quot;. The first one defines the title of the page, and the second appends its body into the HEAD section of the HTML documents. Its main purpose is to add meta-tags, either directly or with the help of <b>wml::std::info</b>(3).</p> <h2>AUTHOR</h2>
<pre> Ralf S. Engelschall
 rse@engelschall.com
 www.engelschall.com
</pre> <h2>REQUIRES</h2>
<pre> Internal: P1, P2, P5
 External: --
</pre> <h2>SEE ALSO</h2>
<p>HTML &quot;&lt;head&gt;&quot;, &quot;&lt;body&gt;&quot; and &quot;&lt;title&gt;&quot; tags; <b>wml::std::info</b>(3)</p>
