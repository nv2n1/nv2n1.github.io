---
title: "mat_createver(3)"
name: "mat_createver"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mat_createver/"
description: "Mat_CreateVer, Mat_Create – Creates a MATLAB MAT file."
---

<p><code>Mat_CreateVer</code>, <code>Mat_Create</code> – Creates a MATLAB MAT file.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;matio.h&gt;
mat_t *
Mat_CreateVer(const char *matname, const char *hdr_str, enum mat_ft mat_file_ver);
mat_t *
Mat_Create(const char *matname, const char *hdr_str);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>Mat_CreateVer</code>() function creates a MATLAB MAT file opened for write access. The <i>hdr_str</i> is a string written in the file header of MAT version 5 and 7.3 (HDF) files. Only the first 128 bytes of the string is written. If <i>hdr_str</i> is NULL, then a default string is written that contains the platform, date, matio library version.</p>
<p>The <i>mat_file_ver</i> argument specifies the MAT file version to create. The matio library can write version 4 files (MAT_FT_MAT4), version 5 files (MAT_FT_MAT5), and an HDF5 file format introduced in MATLAB version 7.3 (MAT_FT_MAT73).</p>
<p>The <code>Mat_Create</code>() function is equivalent to calling <code>Mat_CreateVer</code>() with MAT_FT_DEFAULT as the file version.</p> <h2>EXAMPLES</h2> <pre>#include &lt;stdlib.h&gt;
#include &lt;stdio.h&gt;
#include &quot;matio.h&quot;

int main(int argc, char **argv)
{
    mat_t *matfp;

    matfp = Mat_CreateVer(argv[1], NULL, MAT_FT_73);
    if ( NULL == matfp ) {
        fprintf(stderr, &quot;Error creating MAT file %s0, argv[1]);
        return EXIT_FAILURE;
    }

    Mat_Close(matfp);
    return EXIT_SUCCESS;
}

</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-mat_createver/">Mat_CreateVer</a>(3), <a href="/docs/linux/man/3-mat_close/">Mat_Close</a>(3)</p>
