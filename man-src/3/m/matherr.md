---

title: "matherr(3)"
name: "matherr"
section: "3"
letter: "m"
url: "/docs/linux/man/3-matherr/"
description: "matherr – SVID math library exception handling"
---

<p>matherr – SVID math library exception handling</p> <h2>LIBRARY</h2>
<p>Math library (<i>libm</i>, <i>-lm</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;math.h&gt;
[[deprecated]] int matherr(struct exception *exc);
[[deprecated]] extern _LIB_VERSION_TYPE _LIB_VERSION;</code></pre><h2>DESCRIPTION</h2>
<p><i>Note</i>: the mechanism described in this page is no longer supported by glibc. Before glibc 2.27, it had been marked as obsolete. Since glibc 2.27, the mechanism has been removed altogether. New applications should use the techniques described in <b><a href="/docs/linux/man/7-math_error/">math_error</a></b>(7) and <b><a href="/docs/linux/man/3-fenv/">fenv</a></b>(3). This page documents the <b>matherr</b>() mechanism as an aid for maintaining and porting older applications.</p>
<p>The System V Interface Definition (SVID) specifies that various math functions should invoke a function called <b>matherr</b>() if a math exception is detected. This function is called before the math function returns; after <b>matherr</b>() returns, the system then returns to the math function, which in turn returns to the caller.</p>
<p>To employ <b>matherr</b>(), the programmer must define the <b>_SVID_SOURCE</b> feature test macro (before including <i>any</i> header files), and assign the value <b>_SVID_</b> to the external variable <b>_LIB_VERSION</b>.</p>
<p>The system provides a default version of <b>matherr</b>(). This version does nothing, and returns zero (see below for the significance of this). The default <b>matherr</b>() can be overridden by a programmer-defined version, which will be invoked when an exception occurs. The function is invoked with one argument, a pointer to an <i>exception</i> structure, defined as follows:</p>

<pre>struct exception {
    int    type;      /* Exception type */
    char  *name;      /* Name of function causing exception */
    double arg1;      /* 1st argument to function */
    double arg2;      /* 2nd argument to function */
    double retval;    /* Function return value */
}
</pre><p>The <i>type</i> field has one of the following values:</p>
<dl> 
<dt><b>DOMAIN</b></dt> 
<dd>A domain error occurred (the function argument was outside the range for which the function is defined). The return value depends on the function; <i>errno</i> is set to <b>EDOM</b>.</dd> 
<dt><b>SING</b></dt> 
<dd>A pole error occurred (the function result is an infinity). The return value in most cases is <b>HUGE</b> (the largest single precision floating-point number), appropriately signed. In most cases, <i>errno</i> is set to <b>EDOM</b>.</dd> 
<dt><b>OVERFLOW</b></dt> 
<dd>An overflow occurred. In most cases, the value <b>HUGE</b> is returned, and <i>errno</i> is set to <b>ERANGE</b>.</dd> 
<dt><b>UNDERFLOW</b></dt> 
<dd>An underflow occurred. 0.0 is returned, and <i>errno</i> is set to <b>ERANGE</b>.</dd> 
<dt><b>TLOSS</b></dt> 
<dd>Total loss of significance. 0.0 is returned, and <i>errno</i> is set to <b>ERANGE</b>.</dd> 
<dt><b>PLOSS</b></dt> 
<dd>Partial loss of significance. This value is unused on glibc (and many other systems).</dd>
</dl>
<p>The <i>arg1</i> and <i>arg2</i> fields are the arguments supplied to the function (<i>arg2</i> is undefined for functions that take only one argument).</p>
<p>The <i>retval</i> field specifies the return value that the math function will return to its caller. The programmer-defined <b>matherr</b>() can modify this field to change the return value of the math function.</p>
<p>If the <b>matherr</b>() function returns zero, then the system sets <i>errno</i> as described above, and may print an error message on standard error (see below).</p>
<p>If the <b>matherr</b>() function returns a nonzero value, then the system does not set <i>errno</i>, and doesn't print an error message.</p> <h3>Math functions that employ matherr()</h3>
<p>The table below lists the functions and circumstances in which <b>matherr</b>() is called. The &quot;Type&quot; column indicates the value assigned to <i>exc-&gt;type</i> when calling <b>matherr</b>(). The &quot;Result&quot; column is the default return value assigned to <i>exc-&gt;retval</i>.</p>
<p>The &quot;Msg?&quot; and &quot;errno&quot; columns describe the default behavior if <b>matherr</b>() returns zero. If the &quot;Msg?&quot; columns contains &quot;y&quot;, then the system prints an error message on standard error.</p>
<p>The table uses the following notations and abbreviations:</p>
 <table> <tr> <td>x first argument to function</td> </tr> <tr> <td>y second argument to function</td> </tr> <tr> <td>fin finite value for argument</td> </tr> <tr> <td>neg negative value for argument</td> </tr> <tr> <td>int integral value for argument</td> </tr> <tr> <td>o/f result overflowed</td> </tr> <tr> <td>u/f result underflowed</td> </tr> <tr> <td>|x| absolute value of x</td> </tr> <tr> <td>X_TLOSS is a constant defined in <i>&lt;math.h&gt;</i></td> </tr>
</table> <table> <tr> <td><b>Function</b></td> <td><b>Type</b></td> <td><b>Result</b></td> <td style="text-align: center;"><b>Msg?</b></td> <td><b>errno</b></td> </tr> <tr> <td>acos(|x|&gt;1)</td> <td>DOMAIN</td> <td>HUGE</td> <td style="text-align: center;">y</td> <td>EDOM</td> </tr> <tr> <td>asin(|x|&gt;1)</td> <td>DOMAIN</td> <td>HUGE</td> <td style="text-align: center;">y</td> <td>EDOM</td> </tr> <tr> <td>atan2(0,0)</td> <td>DOMAIN</td> <td>HUGE</td> <td style="text-align: center;">y</td> <td>EDOM</td> </tr> <tr> <td>acosh(x&lt;1)</td> <td>DOMAIN</td> <td>NAN</td> <td style="text-align: center;">y</td> <td>EDOM</td> </tr> <tr> <td>atanh(|x|&gt;1)</td> <td>DOMAIN</td> <td>NAN</td> <td style="text-align: center;">y</td> <td>EDOM</td> </tr> <tr> <td>atanh(|x|==1)</td> <td>SING</td> <td>(x&gt;0.0)?</td> <td style="text-align: center;">y</td> <td>EDOM</td> </tr> <tr> <td> </td> <td> </td> <td>HUGE_VAL :</td> </tr> <tr> <td> </td> <td> </td> <td>-HUGE_VAL</td> </tr> <tr> <td>cosh(fin) o/f</td> <td>OVERFLOW</td> <td>HUGE</td> <td style="text-align: center;">n</td> <td>ERANGE</td> </tr> <tr> <td>sinh(fin) o/f</td> <td>OVERFLOW</td> <td>(x&gt;0.0) ?</td> <td style="text-align: center;">n</td> <td>ERANGE</td> </tr> <tr> <td> </td> <td> </td> <td>HUGE : -HUGE</td> </tr> <tr> <td>sqrt(x&lt;0)</td> <td>DOMAIN</td> <td>0.0</td> <td style="text-align: center;">y</td> <td>EDOM</td> </tr> <tr> <td>hypot(fin,fin) o/f</td> <td>OVERFLOW</td> <td>HUGE</td> <td style="text-align: center;">n</td> <td>ERANGE</td> </tr> <tr> <td>exp(fin) o/f</td> <td>OVERFLOW</td> <td>HUGE</td> <td style="text-align: center;">n</td> <td>ERANGE</td> </tr> <tr> <td>exp(fin) u/f</td> <td>UNDERFLOW</td> <td>0.0</td> <td style="text-align: center;">n</td> <td>ERANGE</td> </tr> <tr> <td>exp2(fin) o/f</td> <td>OVERFLOW</td> <td>HUGE</td> <td style="text-align: center;">n</td> <td>ERANGE</td> </tr> <tr> <td>exp2(fin) u/f</td> <td>UNDERFLOW</td> <td>0.0</td> <td style="text-align: center;">n</td> <td>ERANGE</td> </tr> <tr> <td>exp10(fin) o/f</td> <td>OVERFLOW</td> <td>HUGE</td> <td style="text-align: center;">n</td> <td>ERANGE</td> </tr> <tr> <td>exp10(fin) u/f</td> <td>UNDERFLOW</td> <td>0.0</td> <td style="text-align: center;">n</td> <td>ERANGE</td> </tr> <tr> <td>j0(|x|&gt;X_TLOSS)</td> <td>TLOSS</td> <td>0.0</td> <td style="text-align: center;">y</td> <td>ERANGE</td> </tr> <tr> <td>j1(|x|&gt;X_TLOSS)</td> <td>TLOSS</td> <td>0.0</td> <td style="text-align: center;">y</td> <td>ERANGE</td> </tr> <tr> <td>jn(|x|&gt;X_TLOSS)</td> <td>TLOSS</td> <td>0.0</td> <td style="text-align: center;">y</td> <td>ERANGE</td> </tr> <tr> <td>y0(x&gt;X_TLOSS)</td> <td>TLOSS</td> <td>0.0</td> <td style="text-align: center;">y</td> <td>ERANGE</td> </tr> <tr> <td>y1(x&gt;X_TLOSS)</td> <td>TLOSS</td> <td>0.0</td> <td style="text-align: center;">y</td> <td>ERANGE</td> </tr> <tr> <td>yn(x&gt;X_TLOSS)</td> <td>TLOSS</td> <td>0.0</td> <td style="text-align: center;">y</td> <td>ERANGE</td> </tr> <tr> <td>y0(0)</td> <td>DOMAIN</td> <td>-HUGE</td> <td style="text-align: center;">y</td> <td>EDOM</td> </tr> <tr> <td>y0(x&lt;0)</td> <td>DOMAIN</td> <td>-HUGE</td> <td style="text-align: center;">y</td> <td>EDOM</td> </tr> <tr> <td>y1(0)</td> <td>DOMAIN</td> <td>-HUGE</td> <td style="text-align: center;">y</td> <td>EDOM</td> </tr> <tr> <td>y1(x&lt;0)</td> <td>DOMAIN</td> <td>-HUGE</td> <td style="text-align: center;">y</td> <td>EDOM</td> </tr> <tr> <td>yn(n,0)</td> <td>DOMAIN</td> <td>-HUGE</td> <td style="text-align: center;">y</td> <td>EDOM</td> </tr> <tr> <td>yn(x&lt;0)</td> <td>DOMAIN</td> <td>-HUGE</td> <td style="text-align: center;">y</td> <td>EDOM</td> </tr> <tr> <td>lgamma(fin) o/f</td> <td>OVERFLOW</td> <td>HUGE</td> <td style="text-align: center;">n</td> <td>ERANGE</td> </tr> <tr> <td>lgamma(-int) or</td> <td>SING</td> <td>HUGE</td> <td style="text-align: center;">y</td> <td>EDOM</td> </tr> <tr> <td>  lgamma(0)</td> </tr> <tr> <td>tgamma(fin) o/f</td> <td>OVERFLOW</td> <td>HUGE_VAL</td> <td style="text-align: center;">n</td> <td>ERANGE</td> </tr> <tr> <td>tgamma(-int)</td> <td>SING</td> <td>NAN</td> <td style="text-align: center;">y</td> <td>EDOM</td> </tr> <tr> <td>tgamma(0)</td> <td>SING</td> <td>copysign(</td> <td style="text-align: center;">y</td> <td>ERANGE</td> </tr> <tr> <td> </td> <td> </td> <td>HUGE_VAL,x)</td> </tr> <tr> <td>log(0)</td> <td>SING</td> <td>-HUGE</td> <td style="text-align: center;">y</td> <td>EDOM</td> </tr> <tr> <td>log(x&lt;0)</td> <td>DOMAIN</td> <td>-HUGE</td> <td style="text-align: center;">y</td> <td>EDOM</td> </tr> <tr> <td>log2(0)</td> <td>SING</td> <td>-HUGE</td> <td style="text-align: center;">n</td> <td>EDOM</td> </tr> <tr> <td>log2(x&lt;0)</td> <td>DOMAIN</td> <td>-HUGE</td> <td style="text-align: center;">n</td> <td>EDOM</td> </tr> <tr> <td>log10(0)</td> <td>SING</td> <td>-HUGE</td> <td style="text-align: center;">y</td> <td>EDOM</td> </tr> <tr> <td>log10(x&lt;0)</td> <td>DOMAIN</td> <td>-HUGE</td> <td style="text-align: center;">y</td> <td>EDOM</td> </tr> <tr> <td>pow(0.0,0.0)</td> <td>DOMAIN</td> <td>0.0</td> <td style="text-align: center;">y</td> <td>EDOM</td> </tr> <tr> <td>pow(x,y) o/f</td> <td>OVERFLOW</td> <td>HUGE</td> <td style="text-align: center;">n</td> <td>ERANGE</td> </tr> <tr> <td>pow(x,y) u/f</td> <td>UNDERFLOW</td> <td>0.0</td> <td style="text-align: center;">n</td> <td>ERANGE</td> </tr> <tr> <td>pow(NaN,0.0)</td> <td>DOMAIN</td> <td>x</td> <td style="text-align: center;">n</td> <td>EDOM</td> </tr> <tr> <td>0**neg</td> <td>DOMAIN</td> <td>0.0</td> <td style="text-align: center;">y</td> <td>EDOM</td> </tr> <tr> <td>neg**non-int</td> <td>DOMAIN</td> <td>0.0</td> <td style="text-align: center;">y</td> <td>EDOM</td> </tr> <tr> <td>scalb() o/f</td> <td>OVERFLOW</td> <td>(x&gt;0.0) ?</td> <td style="text-align: center;">n</td> <td>ERANGE</td> </tr> <tr> <td> </td> <td> </td> <td>HUGE_VAL :</td> </tr> <tr> <td> </td> <td> </td> <td>-HUGE_VAL</td> </tr> <tr> <td>scalb() u/f</td> <td>UNDERFLOW</td> <td>copysign(</td> <td style="text-align: center;">n</td> <td>ERANGE</td> </tr> <tr> <td> </td> <td> </td> <td>  0.0,x)</td> </tr> <tr> <td>fmod(x,0)</td> <td>DOMAIN</td> <td>x</td> <td style="text-align: center;">y</td> <td>EDOM</td> </tr> <tr> <td>remainder(x,0)</td> <td>DOMAIN</td> <td>NAN</td> <td style="text-align: center;">y</td> <td>EDOM</td> </tr>
</table> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>matherr ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>EXAMPLES</h2>
<p>The example program demonstrates the use of <b>matherr</b>() when calling <b><a href="/docs/linux/man/3-log/">log</a></b>(3). The program takes up to three command-line arguments. The first argument is the floating-point number to be given to <b><a href="/docs/linux/man/3-log/">log</a></b>(3). If the optional second argument is provided, then <b>_LIB_VERSION</b> is set to <b>_SVID_</b> so that <b>matherr</b>() is called, and the integer supplied in the command-line argument is used as the return value from <b>matherr</b>(). If the optional third command-line argument is supplied, then it specifies an alternative return value that <b>matherr</b>() should assign as the return value of the math function.</p>
<p>The following example run, where <b><a href="/docs/linux/man/3-log/">log</a></b>(3) is given an argument of 0.0, does not use <b>matherr</b>():</p>

<pre>$<b> ./a.out 0.0</b>
errno: Numerical result out of range
x=-inf
</pre><p>In the following run, <b>matherr</b>() is called, and returns 0:</p>

<pre>$<b> ./a.out 0.0 0</b>
matherr SING exception in log() function
        args:   0.000000, 0.000000
        retval: -340282346638528859811704183484516925440.000000
log: SING error
errno: Numerical argument out of domain
x=-340282346638528859811704183484516925440.000000
</pre><p>The message &quot;log: SING error&quot; was printed by the C library.</p>
<p>In the following run, <b>matherr</b>() is called, and returns a nonzero value:</p>

<pre>$<b> ./a.out 0.0 1</b>
matherr SING exception in log() function
        args:   0.000000, 0.000000
        retval: -340282346638528859811704183484516925440.000000
x=-340282346638528859811704183484516925440.000000
</pre><p>In this case, the C library did not print a message, and <i>errno</i> was not set.</p>
<p>In the following run, <b>matherr</b>() is called, changes the return value of the math function, and returns a nonzero value:</p>

<pre>$<b> ./a.out 0.0 1 12345.0</b>
matherr SING exception in log() function
        args:   0.000000, 0.000000
        retval: -340282346638528859811704183484516925440.000000
x=12345.000000
</pre><h3>Program source</h3>

<pre>#define _SVID_SOURCE
#include &lt;errno.h&gt;
#include &lt;math.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
static int matherr_ret = 0;     /* Value that matherr()
                                   should return */
static int change_retval = 0;   /* Should matherr() change
                                   function's return value? */
static double new_retval;       /* New function return value */
int
matherr(struct exception *exc)
{
    fprintf(stderr, &quot;matherr %s exception in %s() function\n&quot;,
            (exc-&gt;type == DOMAIN) ?    &quot;DOMAIN&quot; :
            (exc-&gt;type == OVERFLOW) ?  &quot;OVERFLOW&quot; :
            (exc-&gt;type == UNDERFLOW) ? &quot;UNDERFLOW&quot; :
            (exc-&gt;type == SING) ?      &quot;SING&quot; :
            (exc-&gt;type == TLOSS) ?     &quot;TLOSS&quot; :
            (exc-&gt;type == PLOSS) ?     &quot;PLOSS&quot; : &quot;???&quot;,
            exc-&gt;name);
    fprintf(stderr, &quot;        args:   %f, %f\n&quot;,
            exc-&gt;arg1, exc-&gt;arg2);
    fprintf(stderr, &quot;        retval: %f\n&quot;, exc-&gt;retval);
    if (change_retval)
        exc-&gt;retval = new_retval;
    return matherr_ret;
}
int
main(int argc, char *argv[])
{
    double x;
    if (argc &lt; 2) {
        fprintf(stderr, &quot;Usage: %s &lt;argval&gt;&quot;
                &quot; [&lt;matherr-ret&gt; [&lt;new-func-retval&gt;]]\n&quot;, argv[0]);
        exit(EXIT_FAILURE);
    }
    if (argc &gt; 2) {
        _LIB_VERSION = _SVID_;
        matherr_ret = atoi(argv[2]);
    }
    if (argc &gt; 3) {
        change_retval = 1;
        new_retval = atof(argv[3]);
    }
    x = log(atof(argv[1]));
    if (errno != 0)
        perror(&quot;errno&quot;);
    printf(&quot;x=%f\n&quot;, x);
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-fenv/">fenv</a></b>(3), <b><a href="/docs/linux/man/7-math_error/">math_error</a></b>(7), <b><a href="/docs/linux/man/7-standards/">standards</a></b>(7)</p>
