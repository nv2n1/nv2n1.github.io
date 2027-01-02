---
title: "Color::Library::Dictionary(3)"
name: "color-library-dictionary"
section: "3"
letter: "c"
url: "/docs/linux/man/3-color-library-dictionary/"
description: "Color::Library::Dictionary – Color dictionary for Color::Library"
---

<p>Color::Library::Dictionary – Color dictionary for Color::Library</p> <h2>METHODS</h2>
<dl> 
<dt>@colors = $dictionary-&gt;colors</dt> 
<dd>Returns the list of Color::Library::Color objects contained by $dictionary <p>Will return a list in list context, and a list reference in scalar context</p> </dd> 
<dt>@names = $dictionary-&gt;names</dt> 
 
<dt>@names = $dictionary-&gt;color_names</dt> 
<dd>Returns the list of color names contained by $dictionary <p>Will return a list in list context, and a list reference in scalar context</p> </dd> 
<dt>$color = $dictionary-&gt;color( &lt;query&gt; )</dt> 
<dd>Returns a Color::Library::Color object of $dictionary found via &lt;query&gt; <p>A query can be any of the following:</p> </dd>
</dl> <dl> 
<dt>color name</dt> 
<dd>A color name is like &quot;blue&quot; or &quot;bleached-almond&quot;</dd> 
<dt>color title</dt> 
<dd>A color title is like &quot;Dark Green-Teal&quot;</dd> 
<dt>color id</dt> 
<dd>A color id is in the form of &lt;dictionary_id&gt;:&lt;color_name&gt;, for example: &quot;x11:azure1&quot;</dd>
</dl> 
<dl> 
<dt>$id = $dictionary-&gt;id</dt> 
 
<dt>$name = $dictionary-&gt;name</dt> 
<dd>Returns the id (name) of $dictionary, e.g.  <pre>    svg
    x11
    vaccc
    nbs-iscc-f
    </pre> </dd> 
<dt>$title = $dictionary-&gt;title</dt> 
<dd>Returns the title of $dictionary, e.g.  <pre>    SVG
    X11
    VACCC
    NBS/ISCC F
    </pre> </dd> 
<dt>$subtitle = $dictionary-&gt;subtitle</dt> 
<dd>Returns the subtitle of $dictionary, if any</dd> 
<dt>$description = $dictionary-&gt;description</dt> 
<dd>Returns the description of $dictionary, if any</dd>
</dl>
