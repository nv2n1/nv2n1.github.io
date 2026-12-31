---
title: "mat_rewind(3)"
name: "mat_rewind"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mat_rewind/"
description: "Mat_Rewind – Rewinds an open MAT file to the beginning."
---

<p><code>Mat_Rewind</code> – Rewinds an open MAT file to the beginning.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;matio.h&gt;
int
Mat_Rewind(mat_t *matfp);</code></pre><h2>DESCRIPTION</h2>
<p>Rewinds an open MAT file so that <code>Mat_VarReadNext</code>() or <code>Mat_VarReadNextInfo</code>() reads the first variable in the file.</p> <h2>RETURN VALUES</h2>
<p>The function returns 0 on success, or -1 on failure.</p> <h2>EXAMPLES</h2>
<p>The following example shows a list of variables in the MAT file, and prompts the user for the index of the variable to read. If the index is valid, the file is reset to the beginning, and variables read until the selected index is reached.</p> <pre>#include &lt;stdlib.h&gt;
#include &lt;stdio.h&gt;
#include &quot;matio.h&quot;

int
main(int argc, char **argv)
{
    mat_t    *matfp;
    matvar_t *matvar;
    int       idx, num_variables;

    matfp = Mat_Open(argv[1], MAT_ACC_RDONLY);
    if ( NULL == matfp ) {
        fprintf(stderr, &quot;Error opening MAT file %s0, argv[1]);
        return EXIT_FAILURE;
    }

    idx = 0;
    while ( NULL != (matvar = Mat_VarReadNextInfo(matfp)) ) {
        idx++;
        printf(&quot;%3d. %s0, idx, matvar-&gt;name);
        Mat_VarFree(matvar);
    }
    num_variables = idx;
    if ( num_variables &gt; 0 ) {
        printf(&quot;Which variable would you like to read? &quot;);
        if ( 0 == fscanf(stdin,&quot;%d&quot;,&amp;idx) ) {
            printf(&quot;Invalid variable selection!0);
        } else if ( idx &lt; 1 || idx &gt; num_variables ) {
            fprintf(stderr, &quot;That is an invalid variable index!0);
        } else {
            int k;
            Mat_Rewind(matfp);
            for ( k = 1; k &lt; idx; k++ ) {
                matvar = Mat_VarReadNextInfo(matfp);
                Mat_VarFree(matvar);
            }
            matvar = Mat_VarReadNext(matfp);
            Mat_VarPrint(matvar, 1);
            Mat_VarFree(matvar);
        }
    }

    Mat_Close(matfp);
    return EXIT_SUCCESS;
}</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-mat_open/">Mat_Open</a>(3), <a href="/docs/linux/man/3-mat_close/">Mat_Close</a>(3), <a href="/docs/linux/man/3-mat_varreadnext/">Mat_VarReadNext</a>(3), <a href="/docs/linux/man/3-mat_varreadnextinfo/">Mat_VarReadNextInfo</a>(3), Mat_VarPrint(3)</p>
