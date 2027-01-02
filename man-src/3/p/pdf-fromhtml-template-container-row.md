---
title: "PDF::FromHTML::Template::Container::Row(3)"
name: "pdf-fromhtml-template-container-row"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-fromhtml-template-container-row/"
description: "PDF::FromHTML::Template::Container::Row – Specify a row of text and provide typewriter-like carriage returns at the end"
---

<p>PDF::FromHTML::Template::Container::Row – Specify a row of text and provide typewriter-like carriage returns at the end</p> <h2>NODE NAME</h2>
<p>ROW</p> <h2>INHERITANCE</h2>
<p>PDF::FromHTML::Template::Container</p> <h2>ATTRIBUTES</h2>
<ul> <li>H - the height the row will consume when it is done.</li> <li>LEFT_MARGIN - If specified, the row will start rendering here. Otherwise, it will default to the PAGEDEF's LEFT_MARGIN.</li>
</ul> <h2>CHILDREN</h2>
<p>None</p> <h2>AFFECTS</h2>
<p>TEXTBOX</p> <h2>DEPENDENCIES</h2>
<p>None</p> <h2>USAGE</h2>
<pre>  &lt;row h=&quot;8&quot;&gt;
    &lt;textbox w=&quot;50%&quot; justify=&quot;right&quot; text&quot;Hello,&quot;/&gt;
    &lt;textbox w=&quot;50%&quot; justify=&quot;left&quot; text&quot;World&quot;/&gt;
  &lt;/row&gt;
</pre> <h2>AUTHOR</h2>
<p>Rob Kinyon (rkinyon@columbus.rr.com)</p> <h2>SEE ALSO</h2>
<p>PAGEDEF, TEXTBOX</p>
