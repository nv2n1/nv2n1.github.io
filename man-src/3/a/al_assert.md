---

title: "al_assert(3)"
name: "al_assert"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_assert/"
description: "al_assert – Asserts at the specified file and line number. Allegro game programming library."
---

<p>al_assert – Asserts at the specified file and line number. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void al_assert(const char *file, int line);</code></pre><h2>DESCRIPTION</h2>
<p>Raises an assert for an error at the specified file and line number. The file parameter is always given in ASCII format. By default, this will call the system driver's assert handler. If there is none, the error will be sent to stderr and the program will abort. However, if the environment variable ALLEGRO_ASSERT is set, this function writes a message into the file specified by the environment variable and program execution will continue. If none of this behaviours is wanted, you can override them with a custom assert handler.</p>
<p>You will usually want to use the ASSERT() macro instead of calling this function directly.</p>
 <h2>SEE ALSO</h2>
<p><b>ASSERT</b>(3alleg4), <b>al_trace</b>(3alleg4), <b>register_assert_handler</b>(3alleg4)</p>
