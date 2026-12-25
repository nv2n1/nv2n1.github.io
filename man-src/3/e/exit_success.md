---
title: "EXIT_SUCCESS(3)"
name: "exit_success"
section: "3"
letter: "e"
url: "/docs/linux/man/3-exit_success/"
description: "EXIT_SUCCESS, EXIT_FAILURE – termination status constants"
---

<p>EXIT_SUCCESS, EXIT_FAILURE – termination status constants</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdlib.h&gt;
#define EXIT_SUCCESS  0
#define EXIT_FAILURE  /* nonzero */</code></pre><h2>DESCRIPTION</h2>
<p><b>EXIT_SUCCESS</b> and <b>EXIT_FAILURE</b> represent a successful and unsuccessful exit status respectively, and can be used as arguments to the <b><a href="/docs/linux/man/3-exit/">exit</a></b>(3) function.</p> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2024.</p> <h2>HISTORY</h2>
<dl> 
<dt><b>EXIT_SUCCESS</b></dt> 
<dd>C89, POSIX.1-1988.</dd> 
<dt><b>EXIT_FAILURE</b></dt> 
<dd>C89, POSIX.1-1990.</dd>
</dl> <h2>EXAMPLES</h2>
<pre>#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
int
main(int argc, char *argv[])
{
    FILE *fp;
    if (argc != 2) {
        fprintf(stderr, &quot;Usage: %s &lt;file&gt;\n&quot;, argv[0]);
        exit(EXIT_FAILURE);
    }
    fp = fopen(argv[1], &quot;r&quot;);
    if (fp == NULL) {
        perror(argv[1]);
        exit(EXIT_FAILURE);
    }
    /* Other code omitted */
    fclose(fp);
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-exit/">exit</a></b>(3), <b><a href="/docs/linux/man/3-sysexits-h/">sysexits.h</a></b>(3head)</p>
