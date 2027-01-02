---
title: "Tk::Cloth(3)"
name: "tk-cloth"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-cloth/"
description: "Tk::Cloth – An OO Tk Canvas"
---

<p>Tk::Cloth – An OO Tk Canvas</p> <h2>SYNOPSIS</h2>
<pre><code>    use Tk::Cloth;
    
    $cloth = $parent-&gt;Cloth;
    $cloth-&gt;pack(-fill =&gt; 'both', -expand =&gt; 1);
    
    $rect = $cloth-&gt;Rectangle(
        -coords =&gt; [ 0,0,100,100],
        -fill =&gt; 'red'
    );
    
    $tag = $cloth-&gt;tag;
    $tag-&gt;Line(
        -coords =&gt; [10,10,100,100],
        -foreground =&gt; 'black'
    );
    $tag-&gt;Line(
        -coords =&gt; [50,50,100,100],
        -foreground =&gt; 'black'
    );
    $tag-&gt;move(30,30);
    
    $tag-&gt;bind("&lt;1&gt;", [ &amp;button1 ]);</code></pre><h2>DESCRIPTION</h2>
<p><b>Tk::Cloth</b> provides an object-orientated approach to a canvas and canvas items.</p> <h2>SEE ALSO</h2>
<p>Tk::Canvas</p> <h2>AUTHOR</h2>
<p>Graham Barr &lt;<i>gbarr@pobox.com</i>&gt;</p>
<p>Current maintainer is Slaven Rezic &lt;<i>slaven@rezic.de</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1997-1998 Graham Barr. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
