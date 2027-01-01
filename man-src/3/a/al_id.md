---
title: "AL_ID(3)"
name: "al_id"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_id/"
description: "AL_ID – Converts four 8 bit values to a packed 32 bit integer ID. Allegro game programming library."
---

<p>AL_ID – Converts four 8 bit values to a packed 32 bit integer ID. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
Macro AL_ID(a,b,c,d)</code></pre><h2>DESCRIPTION</h2>
<p>This macro can be used to create a packed 32 bit integer from 8 bit characters, on both 32 and 64 bit machines. These can be used for various things, like custom datafile objects or system IDs. Example:</p>

<pre>   #define OSTYPE_LINUX       AL_ID('T','U','X',' ')</pre>
 <h2>SEE ALSO</h2>
<p><b>DAT_ID</b>(3alleg4)</p>
