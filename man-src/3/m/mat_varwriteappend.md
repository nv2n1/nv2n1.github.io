---
title: "Mat_VarWriteAppend(3)"
name: "mat_varwriteappend"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mat_varwriteappend/"
description: "Mat_VarWriteAppend – Writes/appends a MATLAB variable to an HDF5 format MATLAB MAT file."
---

<p><code>Mat_VarWriteAppend</code> – Writes/appends a MATLAB variable to an HDF5 format MATLAB MAT file.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;matio.h&gt;
int
Mat_VarWriteAppend(mat_t *matfp, matvar_t *matvar, enum matio_compression compress, int dim);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>Mat_VarWriteAppend</code>() function writes (and optionally appends) the MATLAB variable <var>matvar</var> to the MAT file <var>matfp</var> which must be opened for writing. If the MATLAB variable already exists in the MAT file, the new data is appended to this variable along the (index 1 based) dimension <var>d</var>. The <var>compress</var> option allows the variable to be written using zlib compression if available. If compression is not available, the variable is written uncompressed.</p> <h2>RETURN VALUES</h2>
<p>The function returns 0 if the variable was successfully written/appended to the MAT file. Otherwise, an error value is returned.</p> <h2>EXAMPLES</h2>
<p>This example program creates a MAT file named by the first argument to the program, and writes the variable named <i>m_pi</i> to the file in order to build a 2x1 array.</p> <pre>#include &lt;math.h&gt;
#include &quot;matio.h&quot;

int
main(int argc, char **argv)
{
    mat_t    *matfp;
    matvar_t *matvar;
    size_t    dims[2] = {1, 1};
    double    m_pi = M_PI;

    matfp = Mat_CreateVer(argv[1], NULL, MAT_FT_MAT73);
    if ( NULL == matfp ) {
        fprintf(stderr, &quot;Error creating MAT file %s0, argv[1]);
        return EXIT_FAILURE;
    }

    matvar = Mat_VarCreate(&quot;m_pi&quot;, MAT_C_DOUBLE, MAT_T_DOUBLE,
                           2, dims, &amp;m_pi, 0);
    if ( NULL != matvar ) {
        int dim = 1;
        Mat_VarWriteAppend(matfp, matvar, MAT_COMPRESSION_ZLIB, dim);
        Mat_VarWriteAppend(matfp, matvar, MAT_COMPRESSION_ZLIB, dim);
        Mat_VarFree(matvar);
    }

    Mat_Close(matfp);
    return EXIT_SUCCESS;
}

</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-mat_createver/">Mat_CreateVer</a>(3), <a href="/docs/linux/man/3-mat_open/">Mat_Open</a>(3), <a href="/docs/linux/man/3-mat_varread/">Mat_VarRead</a>(3), <a href="/docs/linux/man/3-mat_varwrite/">Mat_VarWrite</a>(3)</p>
