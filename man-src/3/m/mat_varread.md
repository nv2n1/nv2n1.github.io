---
title: "mat_varread(3)"
name: "mat_varread"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mat_varread/"
description: "Mat_VarRead – Reads the information and data for a specific variable in a MATLAB MAT file."
---

<p><code>Mat_VarRead</code> – Reads the information and data for a specific variable in a MATLAB MAT file.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;matio.h&gt;
matvar_t *
Mat_VarRead(mat_t *matfp, const char *name);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>Mat_VarRead</code>() function reads the information and data for the variable <var>name</var> in the open MAT file.</p> <h2>RETURN VALUES</h2>
<p>If the variable was found in the MAT file and successfully read, a pointer to the MATLAB variable structure is returned. If the variable was not found, or there was an error reading the variable, NULL is returned.</p> <h2>EXAMPLES</h2>
<p>This example program opens a MAT file named by the first argument to the program, and reads a variable named <i>x</i> from the file. The matio function Mat_VarPrint is used to print the information and data from the file.</p> <pre>#include &quot;matio.h&quot;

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

    matvar = Mat_VarRead(matfp, &quot;x&quot;);
    if ( NULL != matvar ) {
        Mat_VarPrint(matvar);
        Mat_VarFree(matvar);
    }

    Mat_Close(matfp);
    return EXIT_SUCCESS;
}

</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-mat_varreadinfo/">Mat_VarReadInfo</a>(3), <a href="/docs/linux/man/3-mat_varreadnext/">Mat_VarReadNext</a>(3), Mat_VarPrint(3)</p>
