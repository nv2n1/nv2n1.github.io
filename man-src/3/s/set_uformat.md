---
title: "set_uformat(3)"
name: "set_uformat"
section: "3"
letter: "s"
url: "/docs/linux/man/3-set_uformat/"
description: "set_uformat – Set the global current text encoding format. Allegro game programming library."
---

<p>set_uformat – Set the global current text encoding format. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void set_uformat(int type);</code></pre><h2>DESCRIPTION</h2>
<p>Sets the current text encoding format. This will affect all parts of Allegro, wherever you see a function that returns a char *, or takes a char * as a parameter. `type' should be one of these values:</p>

<pre>   U_ASCII     - fixed size, 8-bit ASCII characters
   U_ASCII_CP  - alternative 8-bit codepage (see set_ucodepage())
   U_UNICODE   - fixed size, 16-bit Unicode characters
   U_UTF8      - variable size, UTF-8 format Unicode characters
   </pre><p>Although you can change the text format on the fly, this is not a good idea. Many strings, for example the names of your hardware drivers and any language translations, are loaded when you call allegro_init(), so if you change the encoding format after this, they will be in the wrong format, and things will not work properly. Generally you should only call set_uformat() once, before allegro_init(), and then leave it on the same setting for the duration of your program.</p> <h2>SEE ALSO</h2>
<p><b>get_uformat</b>(3alleg4), <b>register_uformat</b>(3alleg4), <b>set_ucodepage</b>(3alleg4), <b>set_uformat</b>(3alleg4), <b>uconvert</b>(3alleg4), <b>ustrsize</b>(3alleg4), <b>ugetc</b>(3alleg4), <b>ugetx</b>(3alleg4), <b>usetc</b>(3alleg4), <b>uwidth</b>(3alleg4), <b>ucwidth</b>(3alleg4), <b>uisok</b>(3alleg4), <b>uoffset</b>(3alleg4), <b>ugetat</b>(3alleg4), <b>usetat</b>(3alleg4), <b>uinsert</b>(3alleg4), <b>uremove</b>(3alleg4), <b>allegro_init</b>(3alleg4), <b>exunicod</b>(3alleg4)</p>
