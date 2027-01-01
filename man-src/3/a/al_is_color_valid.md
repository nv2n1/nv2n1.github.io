---
title: "al_is_color_valid(3)"
name: "al_is_color_valid"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_is_color_valid/"
description: "al_is_color_valid – Allegro 5 API"
---

<p>al_is_color_valid – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_color.h&gt;
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Checks if all components of the color are between 0 and 1. Some of the color conversions in this addon support color spaces with more colors than can be represented in sRGB and when converted to RGB will result in invalid color components outside the 0..1 range.</p> <h2>SINCE</h2>
<p>5.2.3</p>
