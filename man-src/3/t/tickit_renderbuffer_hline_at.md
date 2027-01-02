---
title: "tickit_renderbuffer_hline_at(3)"
name: "tickit_renderbuffer_hline_at"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_renderbuffer_hline_at/"
description: "tickit_renderbuffer_hline_at, tickit_renderbuffer_vline_at – create line regions"
---

<p>tickit_renderbuffer_hline_at, tickit_renderbuffer_vline_at – create line regions</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
void tickit_renderbuffer_hline_at(TickitRenderBuffer *rb,
        int line, int startcol, int endcol,
        TickitLineStyle style, TickitLineCaps caps);
void tickit_renderbuffer_vline_at(TickitRenderBuffer *rb,
        int startline, int endline, int col,
        TickitLineStyle style, TickitLineCaps caps);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_renderbuffer_hline_at</b>() creates a horizontal line segment on the given line between the given columns; both inclusive. <b>tickit_renderbuffer_vline_at</b>() creates a vertical line segment on the given column between the given lines; both inclusive.</p>
<p>The <i>style</i> argument should be one of the following <b>TickitLineStyle</b> constants:</p>
<dl> 
<dt><b>TICKIT_LINE_SINGLE</b></dt> 
<dd>A single thin line</dd> 
<dt><b>TICKIT_LINE_DOUBLE</b></dt> 
<dd>A pair of double thin lines</dd> 
<dt><b>TICKIT_LINE_THICK</b></dt> 
<dd>A single thick line</dd>
</dl>
<p>Note that as line drawing is performed using the Unicode line-drawing characters, not every possible combination of line segments of differing styles meeting in a cell is supported by Unicode. The following sets of styles may be relied upon:</p>
<ul> <li>Any possible combination of only <b>SINGLE</b> segments, <b>THICK</b> segments, or both.</li> <li>Any combination of only <b>DOUBLE</b> segments, except cells that only have one of the four borders occupied.</li> <li>Any combination of <b>SINGLE</b> and <b>DOUBLE</b> segments except where the style changes between <b>SINGLE</b> to <b>DOUBLE</b> on a vertical or horizontal run.</li>
</ul>
<p>Other combinations are not directly supported (i.e. any combination of <b>DOUBLE</b> and <b>THICK</b> in the same cell, or any attempt to change from <b>SINGLE</b> to <b>DOUBLE</b> in either the vertical or horizontal direction). To handle these cases, a cell may be rendered with a substitution character which replaces a <b>DOUBLE</b> or <b>THICK</b> segment with a <b>SINGLE</b> one within that cell. The effect will be the overall shape of the line is retained, but close to the edge or corner it will have the wrong segment type.</p>
<p>Conceptually, every cell involved in line drawing has a potential line segment type at each of its four borders to its neighbours. Horizontal lines are drawn though the vertical centre of each cell, and vertical lines are drawn through the horizontal centre.</p>
<p>There is a choice of how to handle the ends of line segments, as to whether the segment should go to the centre of each cell, or should continue through the entire body of the cell and stop at the boundary. By default line segments will start and end at the centre of the cells, so that horizontal and vertical lines meeting in a cell will form a neat corner. When drawing isolated lines such as horizontal or vertical rules, it is preferable that the line go right through the cells at the start and end. To control this behaviour, the <i>caps</i> bitmask argument should be one of the following <b>TickitLineCaps</b> constants:</p>
<dl> 
<dt><b>CAP_START</b></dt> 
<dd>indicates that the line should consume the entire start cell</dd> 
<dt><b>CAP_END</b></dt> 
<dd>indicates that the line should consume the entire end cell</dd> 
<dt><b>CAP_BOTH</b></dt> 
<dd>is a convenient shortcut specifying both behaviours</dd>
</dl> <h2>RETURN VALUE</h2>
<p>This function returns no value.</p> <h2>SEE ALSO</h2>
<p><b>tickit_renderbuffer_new</b>(3), <b>tickit_renderbuffer_blit</b>(3), <b>tickit_renderbuffer_flush_to_term</b>(3), <b>tickit_renderbuffer</b>(7), <b>tickit</b>(7)</p>
