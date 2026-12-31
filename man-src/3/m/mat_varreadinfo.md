---
title: "mat_varreadinfo(3)"
name: "mat_varreadinfo"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mat_varreadinfo/"
description: "Mat_VarReadInfo – Reads the information for a specific variable in a MATLAB MAT file."
---

<p><code>Mat_VarReadInfo</code> – Reads the information for a specific variable in a MATLAB MAT file.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;matio.h&gt;
matvar_t *
Mat_VarReadInfo(mat_t *matfp, const char *name);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>Mat_VarReadInfo</code>() function reads the information for the variable <var>name</var> in the open MAT file.</p> <h2>RETURN VALUES</h2>
<p>If the variable was found in the MAT file and the information about the variable successfully read, a pointer to the MATLAB variable structure is returned. If the variable was not found, or there was an error reading the variable information, NULL is returned.</p> <h2>EXAMPLES</h2> <pre>#include &quot;matio.h&quot;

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

    matvar = Mat_VarReadInfo(matfp, &quot;x&quot;);
    if ( NULL != matvar ) {
        Mat_VarPrint(matvar);
        Mat_VarFree(matvar);
    }

    Mat_Close(matfp);
    return EXIT_SUCCESS;
}

</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-mat_varread/">Mat_VarRead</a>(3), <a href="/docs/linux/man/3-mat_varreadnextinfo/">Mat_VarReadNextInfo</a>(3), Mat_VarPrint(3)</p>
