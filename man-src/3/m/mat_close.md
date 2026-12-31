---
title: "mat_close(3)"
name: "mat_close"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mat_close/"
description: "Mat_Close – Closes an open MATLAB MAT file."
---

<p><code>Mat_Close</code> – Closes an open MATLAB MAT file.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;matio.h&gt;
int
Mat_Close(mat_t *matfp);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>Mat_Close</code>() function closes a MATLAB MAT file opened with <code>Mat_Open</code>() or created with <code>Mat_CreateVer</code>().</p> <h2>RETURN VALUES</h2>
<p>The function returns 0 on success. Otherwise, an error value is returned.</p> <h2>EXAMPLES</h2> <pre>#include &quot;matio.h&quot;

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
<p><a href="/docs/linux/man/3-mat_open/">Mat_Open</a>(3), <a href="/docs/linux/man/3-mat_createver/">Mat_CreateVer</a>(3)</p>
