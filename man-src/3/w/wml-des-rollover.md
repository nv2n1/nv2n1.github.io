---
title: "wml::des::rollover(3)"
name: "wml-des-rollover"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wml-des-rollover/"
description: "wml::des::rollover – RollOver-Style Image-Button"
---

<p>wml::des::rollover – RollOver-Style Image-Button</p> <h2>SYNOPSIS</h2>
<pre><code> #use wml::des::rollover
 &lt;rollover [attributes]&gt;</code></pre><h2>DESCRIPTION</h2>
<p>One of the most interesting trick to make a webpage more interactive is the so-called <i>rollover effect</i> commonly known from window system GUIs. The idea is simply to change the underlaying image when the mouse <i>rolls over</i> it. Additionally when a mouse click occurs over the image it acts like a button and jumps to a new URL.</p>
<p>Although there are more then one way to achieve this optical effect, to use the client-side scripting-language <i>JavaScript</i> currently is the best solution. But here only those variants can be used which provide the &quot;image&quot; object. Netscape version 3 and 4 and Internet Explorer 4 support this. But the generated code of this &quot;&lt;rollover&gt;&quot; tag is backward-compatible with all types of browsers.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt>name</dt> 
<dd>The name of the image. Just for internal usage to bind the correct image objects to the image tag.</dd> 
<dt>src</dt> 
<dd>The normal image which is displayed when the mouse <i>is not</i> over the image.</dd> 
<dt>oversrc</dt> 
<dd>The image which is displayed when the mouse <i>is</i> over the image.</dd> 
<dt>href</dt> 
<dd>The URL for the hyperlink which gets activated when the mouse clicks into the image.</dd> 
<dt>alt</dt> 
<dd>This string is displayed in text-only browsers or browsers which have images disabled at the place where the image stays. Additionally it is displayed in the browsers status line when the mouse is over the image.</dd> 
<dt>target</dt> 
<dd>This sets the &quot;target&quot; attribute for the surrounding anchor (&quot;&lt;a&gt;&quot;) tag. Use this for redirecting the hyperlink to different target area, i.e. usually when using frames or multiple windows.</dd> 
<dt>:a:<i>ATTR</i>=<i>STR</i> :img:<i>ATTR</i>=<i>STR</i></dt> 
<dd>The ``<i>ATTR</i>=<i>STR</i>'' pairs are passed along to the &quot;&lt;a&gt;&quot; and &quot;&lt;img&gt;&quot; HTML tags.</dd>
</dl> <h2>AUTHOR</h2>
<pre> Ralf S. Engelschall
 rse@engelschall.com
 www.engelschall.com
</pre> <h2>REQUIRES</h2>
<pre> Internal: P1, P2
 External: JavaScript (BROWSER)
</pre> <h2>SEE ALSO</h2>
<p>HTML 3.2 &quot;&lt;img&gt;&quot; and &quot;&lt;a&gt;&quot; tags, JavaScript: http://home.netscape.com/eng/mozilla/3.0/handbook/javascript/</p>
