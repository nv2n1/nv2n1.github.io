---
title: "PDF::FromHTML::Template::Element::TextBox(3)"
name: "pdf-fromhtml-template-element-textbox"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-fromhtml-template-element-textbox/"
description: "PDF::FromHTML::Template::Element::TextBox – To write text in a specified spot"
---

<p>PDF::FromHTML::Template::Element::TextBox – To write text in a specified spot</p> <h2>NODE NAME</h2>
<p>TEXTBOX</p> <h2>INHERITANCE</h2>
<p>PDF::FromHTML::Template::Element</p> <h2>ATTRIBUTES</h2>
<ul> <li>TEXT This is the text for this textbox. Can be either as a parameter or as character children of this node. Defaults to '' (the empty string).</li> <li>ALIGN / JUSTIFY This is the orientation of the text in the textbox. Legal values are:</li>
</ul> <ul> <li>Left (default)</li> <li>Center</li> <li>Right</li> <li>Full (NOT IMPLEMENTED)</li>
</ul> <p>JUSTIFY is provided for backwards compatibility, and is deprecated.</p> <ul> <li>COLOR This is the color of the text</li> <li>BGCOLOR This is the color of background</li> <li>BORDER This is a boolean specifying if a border should be drawn. Currently, the border is drawn in the same color as the text.</li> <li>LMARGIN / RMARGIN These are the paddings within the textbox for the text. This is useful if you are listing columns of numbers and don't want them to run into one another.</li> <li>H Normally, one would not set H, as it should be set by either the FONT or ROW ancestor. However, it can be useful to do the following:  <pre>  &lt;font h=&quot;8&quot; face=&quot;Times-Roman&quot;&gt;
    &lt;row&gt;
      &lt;textbox w=&quot;100%&quot; h=&quot;*4&quot;&gt;Some text here&lt;/textbox&gt;
    &lt;/row&gt;
  &lt;/font&gt;
    </pre> <p>That will create textbox which will occupy four rows of text at whatever size the font is set to.</p> </li> <li>TRUNCATE_TEXT Normally, at textbox will use as many rows it needs to write the text given to it. (It will always respect its width requirement, even to the point of splitting words, though it tries hard to preserve words.) However, sometimes this behavior is undesirable. <p>Set this to a true value and the height value will be a requirement, not an option.</p> </li>
</ul> <h2>CHILDREN</h2>
<p>None</p> <h2>AFFECTS</h2>
<p>Nothing</p> <h2>DEPENDENCIES</h2>
<p>ROW</p> <h2>USAGE</h2>
<pre>  &lt;row h=&quot;8&quot;&gt;
    &lt;textbox w=&quot;40%&quot; text=&quot;Some text here&quot;/&gt;
    &lt;textbox w=&quot;60%&quot;&gt;&lt;var name=&quot;Param1&quot;/&gt; and stuff&lt;/textbox&gt;
  &lt;/row&gt;
</pre>
<p>This will put two textboxes on the page at the current Y-position. The first will occupy 40% of the write-able space and contain the text &quot;Some text here&quot;. The second will occupy the rest and contain the text from Param1, then the text &quot; and stuff&quot;. (This is the only way to mix parameters and static text in the same textbox.)</p> <h2>AUTHOR</h2>
<p>Rob Kinyon (rkinyon@columbus.rr.com)</p> <h2>SEE ALSO</h2>
<p>ROW</p>
