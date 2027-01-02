---
title: "PDF::FromHTML::Template::Element::Circle(3)"
name: "pdf-fromhtml-template-element-circle"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-fromhtml-template-element-circle/"
description: "PDF::FromHTML::Template::Element::Circle – To draw a circle"
---

<p>PDF::FromHTML::Template::Element::Circle – To draw a circle</p> <h2>NODE NAME</h2>
<p>CIRCLE</p> <h2>INHERITANCE</h2>
<p>PDF::FromHTML::Template::Element</p> <h2>ATTRIBUTES</h2>
<ul> <li>R This is the radius of the circle to be drawn</li> <li>COLOR This is the color the circle should be drawn in. Defaults to black.</li> <li>FILLCOLOR This is the color the circle should be filled in with. Defaults to none.</li> <li>WIDTH This is the width of the line used to draw the circle. Defaults to 1 pixel.</li>
</ul> <h2>CHILDREN</h2>
<p>None</p> <h2>AFFECTS</h2>
<p>Nothing</p> <h2>DEPENDENCIES</h2>
<p>None</p> <h2>USAGE</h2>
<pre>  &lt;circle R=&quot;1i&quot; color=&quot;255,0,0&quot;/&gt;
</pre>
<p>This will cause a 1-inch radius circle to be drawn at the current position in red.</p> <h2>AUTHOR</h2>
<p>Rob Kinyon (rkinyon@columbus.rr.com)</p>
