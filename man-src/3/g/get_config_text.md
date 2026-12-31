---

title: "get_config_text(3)"
name: "get_config_text"
section: "3"
letter: "g"
url: "/docs/linux/man/3-get_config_text/"
description: "get_config_text – Returns a string translated to the current language. Allegro game programming library."
---

<p>get_config_text – Returns a string translated to the current language. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
const char *get_config_text(const char *msg);</code></pre><h2>DESCRIPTION</h2>
<p>This function is primarily intended for use by internal library code, but it may perhaps be helpful to application programmers as well. It uses the `language.dat' or `XXtext.cfg' files (where XX is a language code) to look up a translated version of the parameter in the currently selected language.</p>
<p>This is basically the same thing as calling get_config_string() with `[language]' as the section, `msg' as the variable name, and `msg' as the default value, but it contains some special code to handle Unicode format conversions. The `msg' parameter is always given in ASCII format, but the returned string will be converted into the current text encoding, with memory being allocated as required, so you can assume that this pointer will persist without having to manually allocate storage space for each string.</p>
<p>Note that if you are planning on distributing your game on the Unix platform there is a special issue with how to deal with the `language.dat' file. Read section &quot;Files shared by Allegro&quot; of the chapter &quot;Unix specifics&quot; to learn more about this.</p> <h2>RETURN VALUE</h2>
<p>Returns a suitable translation if one can be found or a copy of the parameter if nothing else is available.</p>
 <h2>SEE ALSO</h2>
<p><b>get_config_string</b>(3alleg4), <b>reload_config_texts</b>(3alleg4)</p>
