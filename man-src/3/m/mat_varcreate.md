---
title: "mat_varcreate(3)"
name: "mat_varcreate"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mat_varcreate/"
description: "Mat_VarCreate – Creates a MAT variable structure."
---

<p><code>Mat_VarCreate</code> – Creates a MAT variable structure.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;matio.h&gt;
matvar_t *
Mat_VarCreate(const char *name, enum matio_classes class_type, enum matio_types data_type, int rank, const size_t *dims, const void *data, int opt);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>Mat_VarCreate</code>() function creates a MAT structure variable named <var>name</var> that can be written to a MAT file. The <var>class_type</var> argument specifies the class of the variable, and the <var>data_type</var> argument specifies the type of the data. For example, a double-precision class would use <code>MAT_C_DOUBLE</code> for the class type and <code>MAT_T_DOUBLE</code> for the data type. In some instances, the data type may not match the class type. For example, an array of integers can be written in the double-precision class by using <code>MAT_T_INT32</code> for <var>data_type.</var></p>
<p>The <var>rank</var> argument specifies how many dimensions the data has. The number of elements in each dimension is specified in the array <var>dims.</var></p>
<p>The <var>data</var> argument is a pointer to the variable data. The pointer is typically a pointer to a numeric array (e.g. double, float, int, etc.) for real variables. For complex variables, the pointer is a pointer to a <var>mat_complex_split_t</var> which contains pointers to the real and imaginary data as fields of the structure. For sparse variables, the pointer should be a <var>mat_sparse_t *.</var></p> <h2>RETURN VALUES</h2>
<p>If the variable was successfully created, a pointer to the variable is returned. Otherwise NULL is returned. The variable should be free'd when no longer needed using <code>Mat_VarFree</code>().</p> <h2>EXAMPLES</h2>
<p>The example program below creates a MAT file named <var>test.mat,</var> and writes two real numeric variables <var>x</var> and <var>y</var> and a complex variable <var>z</var> to the file.</p> <pre>#include &lt;stdlib.h&gt;
#include &lt;stdio.h&gt;
#include &quot;matio.h&quot;

int
main(int argc,char **argv)
{
    mat_t    *matfp;
    matvar_t *matvar;
    size_t    dims[2] = {10,1};
    double    x[10] = { 1, 2, 3, 4, 5, 6, 7, 8, 9,10},
              y[10] = {11,12,13,14,15,16,17,18,19,20};
    struct mat_complex_split_t z = {x, y};

    matfp = Mat_CreateVer(&quot;test.mat&quot;, NULL, MAT_FT_DEFAULT);
    if ( NULL == matfp ) {
        fprintf(stderr, &quot;Error creating MAT file
        return EXIT_FAILURE;
    }

    matvar = Mat_VarCreate(&quot;x&quot;, MAT_C_DOUBLE, MAT_T_DOUBLE, 2, dims, x, 0);
    if ( NULL == matvar ) {
        fprintf(stderr, &quot;Error creating variable for 'x'0);
    } else {
        Mat_VarWrite(matfp, matvar, MAT_COMPRESSION_NONE);
        Mat_VarFree(matvar);
    }

    matvar = Mat_VarCreate(&quot;y&quot;, MAT_C_DOUBLE, MAT_T_DOUBLE, 2, dims, y, 0);
    if ( NULL == matvar ) {
        fprintf(stderr, &quot;Error creating variable for 'y'0);
    } else {
        Mat_VarWrite(matfp, matvar, MAT_COMPRESSION_NONE);
        Mat_VarFree(matvar);
    }

    matvar = Mat_VarCreate(&quot;z&quot;, MAT_C_DOUBLE, MAT_T_DOUBLE, 2, dims, &amp;z,
                 MAT_F_COMPLEX);
    if ( NULL == matvar ) {
        fprintf(stderr, &quot;Error creating variable for 'z'0);
    } else {
        Mat_VarWrite(matfp, matvar, MAT_COMPRESSION_NONE);
        Mat_VarFree(matvar);
    }

    Mat_Close(matfp);
    return EXIT_SUCCESS;
}</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-mat_varcreatestruct/">Mat_VarCreateStruct</a>(3), <a href="/docs/linux/man/3-mat_varfree/">Mat_VarFree</a>(3), <a href="/docs/linux/man/3-mat_varwrite/">Mat_VarWrite</a>(3)</p>
