---
title: "mat_open(3)"
name: "mat_open"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mat_open/"
description: "Mat_Open – Opens a MATLAB MAT file."
---

<p><code>Mat_Open</code> – Opens a MATLAB MAT file.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;matio.h&gt;
mat_t
Mat_Open(const char *matname, int mode);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>Mat_Open</code>() function opens a MATLAB MAT file for read only or read-write access.</p> <h2>EXAMPLES</h2> <pre>#include &lt;stdlib.h&gt;
#include &lt;stdio.h&gt;
#include &quot;matio.h&quot;

int main(int argc, char **argv)
{
    mat_t *matfp;

    matfp = Mat_Open(argv[1], MAT_ACC_RDONLY);
    if ( NULL == matfp ) {
        fprintf(stderr, &quot;Error opening MAT file %s0, argv[1]);
        return EXIT_FAILURE;
    }

    Mat_Close(matfp);
    return EXIT_SUCCESS;
}

</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-mat_createver/">Mat_CreateVer</a>(3), <a href="/docs/linux/man/3-mat_close/">Mat_Close</a>(3)</p>
