---
title: "rq_query(3)"
name: "rq_query"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rq_query/"
description: "rq_query – RaptorQ Query Functions"
---

<p>rq_query – RaptorQ Query Functions</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lcrq.h&gt;
uint8_t rq_Al(const rq_t * const rq);
uint64_t rq_F(const rq_t * const rq);
uint16_t rq_K(const rq_t * const rq);
uint16_t rq_KP(const rq_t * const rq);
uint16_t rq_T(const rq_t * const rq);
uint16_t rq_N(const rq_t * const rq);
uint8_t rq_Z(const rq_t * const rq);</code></pre><p>Compile and link with -llcrq.</p><h2>DESCRIPTION</h2>
<p>The RaptorQ query functions return the value of their respective RaptorQ parameters.</p>
<p><b>F</b> Transfer Length (F): 40-bit unsigned integer. A non-negative integer that is at most 946270874880. This is the transfer length of the object in units of octets.</p>
<p><b>T</b> Symbol Size (T): 16-bit unsigned integer. A positive integer that is less than 2^^16. This is the size of a symbol in units of octets. This MUST be a multiple of Al.</p>
<p><b>Al</b> A symbol alignment parameter (Al): 8-bit unsigned integer.</p>
<p><b>Z</b> The number of source blocks (Z): 16-bit unsigned integer.</p>
<p><b>K</b> The number of source symbols.</p>
<p><b>KP (K')</b> The number of source and padding symbols.</p>
<p>The parameter <i>rq</i> must be a pointer to RaptorQ context initialized with <i>rq_init<i>(3)</i></i></p> <h2>RETURN VALUE</h2>
<p>These functions return the RQ parameters as unsigned integers.</p> <h2>ERRORS</h2>
<p>These functions do not return errors.</p> <h2>EXAMPLE</h2> <h3>Program source</h3>

<pre>/* params - example program to create RaptorQ context and print derived parameters */
#include &lt;lcrq.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
int usage(const char *progname)
{
        fprintf(stderr, &quot;usage: `%s F T`  (F = object size, T = symbol size)0, progname);
}
int main(int argc, char *argv[])
{
        rq_t *rq;
        uint64_t F;
        uint16_t T, K, KP, N, Z;
        uint8_t Al;
        if (argc != 3) return usage(argv[0]);
        F = atoll(argv[1]);
        T = atoll(argv[2]);
        /* initialize RaptorQ context */
        rq = rq_init(F, T);
        /* Query parameters */
        K = rq_K(rq);
        KP = rq_KP(rq);
        N = rq_N(rq);
        Z = rq_Z(rq);
        /* free RaptorQ context */
        rq_free(rq);
        printf(&quot;F  %12lusize of object to encode (40 bits)0, F);
        printf(&quot;T  %12usymbol (payload) size0, T);
        printf(&quot;K  %12unumber of original symbols0, K);
        printf(&quot;K' %12unumber of symbols, including padding symbols0, KP);
        printf(&quot;N  %12unumber of sub-blocks0, N);
        printf(&quot;Z  %12unumber of blocks0, Z);
        return 0;
}
rq_free(rq); /* free context when done */
</pre> <h2>SEE ALSO</h2>
<p><b>rq_init</b>(3), <b>rq_free</b>(3), <b>rq_decode</b>(3), <b>rq_encode</b>(3), <b>rq_symbol</b>(3), <b>lcrq</b>(7)</p>
