---
title: "xgetaline(3)"
name: "xgetaline"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xgetaline/"
description: "xgetaline, xfseek, xfopen, xfclose, getaline, fassert – file manipulation utilities"
---

<p>xgetaline, xfseek, xfopen, xfclose, getaline, fassert – file manipulation utilities</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;files.h&gt;
FILE *xfopen(const char *filename, const char *mode);
void xfclose(FILE *fp);
void xfseek(FILE *fp, long offset, int origin);
char *getaline(FILE *fp);
char *xgetaline(FILE *fp);
void fassert(FILE *fp);</code></pre><h2>DESCRIPTION</h2>
<p>These functions are useful for file manipulation. The functions that begin with <i>x</i> work like the functions without the letter, except if there is an error, they print an error message and kill the program.</p>
<p><i>getaline</i> reads a line from the given file. It allocates the memory for the line with <i><a href="/docs/linux/man/3-malloc/">malloc</a>(3)</i>, and returns a pointer to the beginning of the line. If there is an error, it returns NULL. If the returned value is not NULL, the caller is responsible for freeing the memory. The newline is removed from the end of the line.</p>
<p><i>fassert</i> checks that the argument is not NULL, and that (for a non-NULL argument) the file does not have its error indicator flag set. If either condition is true, it prints an error message and termiantes the program. If neither condition is true, it does nothing. This can be used to add checks that the I/O in a program is going well; however, it is mostly useful only for small programs, because more serious programs need to handle the errors more gracefully.</p> <h2>SEE ALSO</h2>
<p>publib(3)</p> <h2>AUTHOR</h2>
<p>Lars Wirzenius (lars.wirzenius@helsinki.fi)</p>
