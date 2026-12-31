---
title: "mat_varreadnextinfo(3)"
name: "mat_varreadnextinfo"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mat_varreadnextinfo/"
description: "Mat_VarReadNextInfo – Reads the information for the next variable in a MATLAB MAT file."
---

<p><code>Mat_VarReadNextInfo</code> – Reads the information for the next variable in a MATLAB MAT file.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;matio.h&gt;
matvar_t *
Mat_VarReadNextInfo(mat_t *matfp);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>Mat_VarReadNextInfo</code>() function reads the information for the next variable stored in the open MAT file.</p> <h2>RETURN VALUES</h2>
<p>If there is another variable in the MAT file and is read successfully, a pointer to the MATLAB variable structure is returned. If there are no more variables, or there was an error reading the variable, NULL is returned.</p> <h2>EXAMPLES</h2>
<p>This example program opens a MAT file named by the first argument to the program, and uses <code>Mat_VarReadNextInfo</code>() to read the information about each variable in the file. For each variable read, the name, size, and class are printed in a format similar to the MATLAB whos command.</p> <pre>#include &lt;math.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;stdio.h&gt;
#include &quot;matio.h&quot;

static char *mxclass[17] = {&quot;cell&quot;, &quot;struct&quot;, &quot;object&quot;, &quot;char&quot;, &quot;sparse&quot;,
                            &quot;double&quot;, &quot;single&quot;, &quot;int8&quot;, &quot;uint8&quot;, &quot;int16&quot;,
                            &quot;uint16&quot;, &quot;int32&quot;, &quot;uint32&quot;, &quot;int64&quot;, &quot;uint64&quot;,
                            &quot;function&quot;, &quot;opaque&quot;
                           };

int
main(int argc, char **argv)
{
    mat_t *matfp;
    matvar_t *matvar;
    char size[32] = {' ',};

    matfp = Mat_Open(argv[1], MAT_ACC_RDONLY);
    if ( NULL == matfp ) {
        fprintf(stderr, &quot;Error opening MAT file %s0, argv[1]);
        return EXIT_FAILURE;
    }

    printf(&quot;%-32s%-16s%-16s%-16s0, &quot;Name&quot;, &quot;Size&quot;, &quot;Bytes&quot;, &quot;Class&quot;);
    while ( NULL != (matvar = Mat_VarReadNextInfo(matfp)) ) {
        printf(&quot;%-32s&quot;, matvar-&gt;name);
        if ( matvar-&gt;rank &gt; 0 ) {
            int cnt;
            int i;
            cnt = snprintf(size, sizeof(size), &quot;%zd&quot;, matvar-&gt;dims[0]);
            for ( i = 1; i &lt; matvar-&gt;rank; i++ ) {
                if ( ceil(log10((double)matvar-&gt;dims[i])) + 1 &lt; 32 ) {
                    cnt += snprintf(size + cnt, sizeof(size) - cnt,
                        &quot;x%zd&quot;, matvar-&gt;dims[i]);
                    if ( cnt &gt;= sizeof(size) ) {
                        break;
                    }
                }
            }
            printf(&quot;%-16s&quot;, size);
        } else {
            printf(&quot;                &quot;);
        }
        snprintf(size, sizeof(size), &quot;%zd&quot;, Mat_VarGetSize(matvar));
        printf(&quot;%-16s&quot;, size);
        printf(&quot;%-16s0, mxclass[matvar-&gt;class_type - 1]);

        Mat_VarFree(matvar);
    }

    Mat_Close(matfp);
    return EXIT_SUCCESS;
}</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-mat_varread/">Mat_VarRead</a>(3), <a href="/docs/linux/man/3-mat_varreadinfo/">Mat_VarReadInfo</a>(3), <a href="/docs/linux/man/3-mat_varreadnext/">Mat_VarReadNext</a>(3)</p>
