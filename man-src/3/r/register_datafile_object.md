---
title: "register_datafile_object(3)"
name: "register_datafile_object"
section: "3"
letter: "r"
url: "/docs/linux/man/3-register_datafile_object/"
description: "register_datafile_object – Registers load/destroy functions for custom object types. Allegro game programming library."
---

<p>register_datafile_object – Registers load/destroy functions for custom object types. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void register_datafile_object(int id, void *(*load)(PACKFILE *f, long size), void (*destroy)(void *data));</code></pre><h2>DESCRIPTION</h2>
<p>Used to add custom object types, specifying functions to load and destroy objects of this type.</p>
 <h2>SEE ALSO</h2>
<p><b>load_datafile</b>(3alleg4), <b>load_datafile_object</b>(3alleg4), <b>DAT_ID</b>(3alleg4)</p>
