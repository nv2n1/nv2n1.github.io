---
title: "PDF::FromHTML::Template::Element(3)"
name: "pdf-fromhtml-template-element"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-fromhtml-template-element/"
description: "PDF::FromHTML::Template::Element – Provide a base class for all rendering nodes"
---

<p>PDF::FromHTML::Template::Element – Provide a base class for all rendering nodes</p> <h2>COLORS</h2>
<p>This is the class that handles colors. Colors in PDF::FromHTML::Template are specified in RGB format, comma-separated. Each number is from 0 to 255, with 0 being none and 255 being most. If a color is not specified, 0 is assumed. Thus, &quot;255,0,0&quot;, &quot;255,0&quot;, and &quot;255&quot; will all result in a red color.</p>
<p>Colors should be used for all attributes that have the word &quot;COLOR&quot; in the name. This includes (but may not be limited to):</p>
<ul> <li>COLOR</li> <li>FILLCOLOR</li>
</ul>
