---
title: "HTML::Tidy5::Message(3)"
name: "html-tidy5-message"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-tidy5-message/"
description: "HTML::Tidy5::Message – Message object for the Tidy functionality"
---

<p>HTML::Tidy5::Message – Message object for the Tidy functionality</p> <h2>EXPORTS</h2>
<p>None. It's all object-based.</p> <h2>METHODS</h2>
<p>Almost everything is an accessor.</p> <h3>new( $file, $line, $column, $text )</h3>
<p>Create an object. It's not very exciting.</p>
<p>$file can be &quot;undef&quot; or an empty string, in which case it will not appear in messages.</p> <h3><b>as_string()</b></h3>
<p>Returns a nicely-formatted string for printing out to stdout or some similar user thing.</p> <h3><b>file()</b></h3>
<p>Returns the filename of the error, as set by the caller.</p> <h3><b>type()</b></h3>
<p>Returns the type of the error. This will either be &quot;TIDY_ERROR&quot;, or &quot;TIDY_WARNING&quot;.</p> <h3><b>line()</b></h3>
<p>Returns the line number of the error, or 0 if there isn't an applicable line number.</p> <h3><b>column()</b></h3>
<p>Returns the column number, or 0 if there isn't an applicable column number.</p> <h3><b>text()</b></h3>
<p>Returns the text of the message. This does not include a type string, like &quot;Info: &quot;.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2005-2018 Andy Lester.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the Artistic License v2.0.</p> <h2>AUTHOR</h2>
<p>Andy Lester, &quot;&lt;andy@petdance.com&gt;&quot;</p>
