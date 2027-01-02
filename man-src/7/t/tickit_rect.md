---
title: "tickit_rect(7)"
name: "tickit_rect"
section: "7"
letter: "t"
url: "/docs/linux/man/7-tickit_rect/"
description: "TickitRect – utility structure representing a rectangular region"
---

<p>TickitRect – utility structure representing a rectangular region</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
typedef struct {
  int top;
  int left;
  int lines;
  int cols;
} TickitRect;</code></pre><h2>DESCRIPTION</h2>
<p>A <b>TickitRect</b> structure represents a single non-empty rectangular region of the screen. It stores the position of the top left corner of the region, and its size in lines and columns.</p> <h2>FUNCTIONS</h2>
<p>A new <b>TickitRect</b> structure can be initialised using the <b>tickit_rect_init_sized</b>(3) and <b>tickit_rect_init_bounded</b>(3) functions. Its bottom right corner can be obtained using <b>tickit_rect_bottom</b>(3) and <b>tickit_rect_right</b>(3). Interactions between rectangles can be tested using the predicate functions <b>tickit_rect_contains</b>(3) and <b>tickit_rect_intersects</b>(3). New rectangles can be created from existing ones using <b>tickit_rect_intersect</b>(3) to form the intersection, <b>tickit_rect_add</b>(3) to form the union sum, and <b>tickit_rect_subtract</b>(3).</p>
