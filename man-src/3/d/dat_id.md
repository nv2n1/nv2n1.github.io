---
title: "dat_id(3)"
name: "dat_id"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dat_id/"
description: "DAT_ID – Makes an ID value from four letters. Allegro game programming library."
---

<p>DAT_ID – Makes an ID value from four letters. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
Macro DAT_ID(a, b, c, d);</code></pre><h2>DESCRIPTION</h2>
<p>Every object or property in a datafile is identified by a 4 letter ID, which can be created with this macro. For example, to access the NAME property of a datafile object, you could use:</p>

<pre>   get_datafile_property(datob, DAT_ID('N','A','M','E'));
   </pre>

 <h2>SEE ALSO</h2>
<p><b>register_datafile_object</b>(3alleg4), <b>get_datafile_property</b>(3alleg4)</p>
