---
title: "HTML::Tidy::Message(3)"
name: "html-tidy-message"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-tidy-message/"
description: "HTML::Tidy::Message – Message object for the Tidy functionality"
---

<p>HTML::Tidy::Message – Message object for the Tidy functionality</p> <h2>SYNOPSIS</h2>
<pre><code>See HTML::Tidy for all the gory details.</code></pre><h2>EXPORTS</h2>
<p>None. It's all object-based.</p> <h2>METHODS</h2>
<p>Almost everything is an accessor.</p> <h3>new( $file, $line, $column, $text )</h3>
<p>Create an object. It's not very exciting.</p> <h3><b>where()</b></h3>
<p>Returns a formatted string that describes where in the file the error has occurred.</p>
<p>For example,</p>

<pre>    (14:23)
</pre>
<p>for line 14, column 23.</p>
<p>The terrible thing about this function is that it's both a plain ol' formatting function as in</p>

<pre>    my $str = where( 14, 23 );
</pre>
<p>AND it's an object method, as in:</p>

<pre>    my $str = $error-&gt;where();
</pre>
<p>I don't know what I was thinking when I set it up this way, but it's bad practice.</p> <h3><b>as_string()</b></h3>
<p>Returns a nicely-formatted string for printing out to stdout or some similar user thing.</p> <h3><b>file()</b></h3>
<p>Returns the filename of the error, as set by the caller.</p> <h3><b>type()</b></h3>
<p>Returns the type of the error. This will either be &quot;TIDY_ERROR&quot;, or &quot;TIDY_WARNING&quot;.</p> <h3><b>line()</b></h3>
<p>Returns the line number of the error, or 0 if there isn't an applicable line number.</p> <h3><b>column()</b></h3>
<p>Returns the column number, or 0 if there isn't an applicable column number.</p> <h3><b>text()</b></h3>
<p>Returns the text of the message. This does not include a type string, like &quot;Info: &quot;.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2005-2017 Andy Lester.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the Artistic License v2.0.</p> <h2>AUTHOR</h2>
<p>Andy Lester, &quot;&lt;andy@petdance.com&gt;&quot;</p>
