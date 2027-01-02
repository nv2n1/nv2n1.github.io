---
title: "PDF::FromHTML::Template::Element::Line(3)"
name: "pdf-fromhtml-template-element-line"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-fromhtml-template-element-line/"
description: "PDF::FromHTML::Template::Element::Line – To draw lines"
---

<p>PDF::FromHTML::Template::Element::Line – To draw lines</p> <h2>NODE NAME</h2>
<p>LINE</p> <h2>INHERITANCE</h2>
<p>PDF::FromHTML::Template::Element</p> <h2>ATTRIBUTES</h2>
<ul> <li>X1 / X2 / Y1 / Y2 The line is drawn from (X1,Y1) to (X2,Y2). <p>If neither X1 nor X2 are set, X1 is set to the lefthand margin and X2 is set to X1 + W. If only one is set, the other is set to the first +/- W.</p> <p>If either of the Y values is not set, it is set to the current Y value.</p> </li> <li>W This is the width of the line to be drawn. Used only in calculating X1/X2/Y1/Y2 and only if needed. (q.v. above) Defaults to the distance between the left and right margins. (q.v. PAGEDEF for more information on these parameters.)</li> <li>WIDTH This is the thickness of the line to be drawn. Defaults to 1 pixel.</li> <li>COLOR This is the color to draw the line in. Defaults to black.</li>
</ul> <h2>CHILDREN</h2>
<p>PDF::FromHTML::Template::Element::HorizontalRule</p> <h2>AFFECTS</h2>
<p>Nothing</p> <h2>DEPENDENCIES</h2>
<p>None</p> <h2>USAGE</h2>
<pre>  &lt;line X1=&quot;1i&quot; Y1=&quot;1i&quot; X2=&quot;3i&quot; Y2=&quot;2i&quot; WIDTH=&quot;3&quot; COLOR=&quot;0,0,255&quot;/&gt;
</pre>
<p>This will draw a blue line 3 pixels thick from the spot 1&quot; in from the left and top to the spot 3&quot; from the left and 2&quot; from the top.</p> <h2>AUTHOR</h2>
<p>Rob Kinyon (rkinyon@columbus.rr.com)</p> <h2>SEE ALSO</h2>
<p>PAGEDEF, HR</p>
