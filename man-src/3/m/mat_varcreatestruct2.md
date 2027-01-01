---
title: "Mat_VarCreateStruct2(3)"
name: "mat_varcreatestruct2"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mat_varcreatestruct2/"
description: "Mat_VarCreateStruct2 – Creates a structure variable."
---

<p><code>Mat_VarCreateStruct2</code> – Creates a structure variable.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;matio.h&gt;
matvar_t *
Mat_VarCreateStruct(const char *name, int rank, const size_t *dims, const char *const *fields);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>Mat_VarCreateStruct2</code>() function creates a structure variable named <var>name</var> that can be written to a MAT file.</p> <h2>RETURN VALUES</h2>
<p>If the structure variable was successfully created, a pointer to the variable is returned. Otherwise NULL is returned. The structure variable pointer should be free'd when no longer needed using <code>Mat_VarFree</code>(). The names of the fields are copied in the function, and thus should be released after calling the function if necessary. The names of the fields has to be a NULL-terminated array.</p> <h2>EXAMPLES</h2>
<p>This example program opens a MAT file named by the first argument to the program, and writes a structure named <i>a</i> to the file.</p> <pre>#include &quot;matio.h&quot;

int
main(int argc, char **argv)
{
    mat_t    *matfp;
    matvar_t *matvar;
    matvar_t *field;
    const char *fields[3] = {&quot;field1&quot;, &quot;field2&quot;, NULL};
    double       data1 = 1, data2 = 2;
    size_t       dims[2] = {1, 1};

    matfp = Mat_Open(argv[1], MAT_ACC_RDWR);
    if ( NULL == matfp ) {
        fprintf(stderr, &quot;Error opening MAT file %s0, argv[1]);
        return EXIT_FAILURE;
    }

    dims[0] = 1; dims[1] = 1;
    matvar = Mat_VarCreateStruct2(&quot;a&quot;, 2, dims, fields);
    if ( NULL == matvar ) {
        Mat_Close(matfp);
        return EXIT_FAILURE;
    }

    field = Mat_VarCreate(NULL, MAT_C_DOUBLE, MAT_T_DOUBLE, 2, dims, &amp;data1,
                MAT_F_DONT_COPY_DATA);
    Mat_VarSetStructFieldByName(matvar, &quot;field1&quot;, 0, field);

    field = Mat_VarCreate(NULL, MAT_C_DOUBLE, MAT_T_DOUBLE, 2, dims, &amp;data2,
                MAT_F_DONT_COPY_DATA);
    Mat_VarSetStructFieldByName(matvar, &quot;field2&quot;, 0, field);

    Mat_VarWrite(matfp, matvar, MAT_COMPRESSION_NONE);
    Mat_VarFree(matvar);

    Mat_Close(matfp);
    return EXIT_SUCCESS;
}</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-mat_varcreate/">Mat_VarCreate</a>(3), Mat_VarSetStructFieldByName(3)</p>
