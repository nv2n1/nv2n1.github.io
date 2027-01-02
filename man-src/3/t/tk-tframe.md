---
title: "Tk::TFrame(3)"
name: "tk-tframe"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-tframe/"
description: "Tk::TFrame – A Titled Frame widget"
---

<p>Tk::TFrame – A Titled Frame widget</p> <h2>SYNOPSIS</h2>
<pre><code>    use Tk::TFrame;
    
    $frame1 = $parent-&gt;TFrame(
        -label =&gt; [ -text =&gt; 'Title' ],
        -borderwidth =&gt; 2,
        -relief =&gt; 'groove',
    );
    # or simply
    $frame2 = $parent-&gt;TFrame(
       -label =&gt; 'Title'
    );
    $frame1-&gt;pack;
    $frame2-&gt;pack;</code></pre><h2>DESCRIPTION</h2>
<p><b>Tk::TFrame</b> provides a frame but with a title which overlaps the border by half of it's height.</p> <h2>SEE ALSO</h2>
<p>Tk::LabFrame</p> <h2>AUTHOR</h2>
<p>Graham Barr &lt;<i>gbarr@pobox.com</i>&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1997-1998 Graham Barr. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
