---
title: "mat_varreadnext(3)"
name: "mat_varreadnext"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mat_varreadnext/"
description: "Mat_VarReadNext – Reads the information and data for the next variable in a MATLAB MAT file."
---

<p><code>Mat_VarReadNext</code> – Reads the information and data for the next variable in a MATLAB MAT file.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;matio.h&gt;
matvar_t *
Mat_VarReadNext(mat_t *matfp);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>Mat_VarReadNext</code>() function reads the information and data for the next variable stored in the open MAT file.</p> <h2>RETURN VALUES</h2>
<p>If there is another variable in the MAT file and is read successfully, a pointer to the MATLAB variable structure is returned. If there are no more variables, or there was an error reading the variable, NULL is returned.</p> <h2>EXAMPLES</h2>
<p>This example program opens a MAT file named by the first argument to the program, and uses <code>Mat_VarReadNext</code>() to read each variable in the file. For each variable read, the <code>Mat_VarPrint</code>(<var>3</var>) function is used to display the information and data of the variable.</p> <pre>#include &lt;stdlib.h&gt;
#include &lt;stdio.h&gt;
#include &quot;matio.h&quot;

int
main(int argc, char **argv)
{
    mat_t    *matfp;
    matvar_t *matvar;

    matfp = Mat_Open(argv[1], MAT_ACC_RDONLY);
    if ( NULL == matfp ) {
        fprintf(stderr, &quot;Error opening MAT file %s0, argv[1]);
        return EXIT_FAILURE;
    }

    while ( NULL != (matvar = Mat_VarReadNext(matfp)) ) {
        Mat_VarPrint(matvar, 1);
        Mat_VarFree(matvar);
    }

    Mat_Close(matfp);
    return EXIT_SUCCESS;
}</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-mat_varread/">Mat_VarRead</a>(3), <a href="/docs/linux/man/3-mat_varreadnextinfo/">Mat_VarReadNextInfo</a>(3), Mat_VarPrint(3)</p>
