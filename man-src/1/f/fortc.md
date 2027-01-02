---
title: "fortc(1)"
name: "fortc"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fortc/"
description: "fortc – Unidata utility to generate fortran-compatible C code"
---

<p><math> <mrow><mo>.</mo><mi fontstyle="italic">nr</mi><mn>0</mn><mi>C</mi><mn>0</mn><mo>.</mo><mi fontstyle="italic">cp</mi><mn>0</mn><mo>.</mo><mi fontstyle="italic">ds</mi><mn>10</mn><mo>.</mo><mi fontstyle="italic">cp</mi><mn>0</mn><mo>.</mo><mi fontstyle="italic">lf</mi><mn>7</mn></mrow>
</math></p> <h2>NAME</h2>
<p>fortc - Unidata utility to generate fortran-compatible C code</p> <h2>SYNOPSIS</h2>
<pre><code>fortc [-L LibDir] [-O OpSys] file</code></pre><h2>DESCRIPTION</h2>
<p><b>fortc</b> Reads C code from `<i>file</i>', transforms it into FORTRAN compatible code, and then writes the result to standard output. The transformation is operating-system dependent because there are no standards in this matter.</p>
<p>The target operating-system can be specified in several ways. If the `<b>-O</b>' option is given, then the operating-system specified by its argument is used; otherwise, if the environmental variable `<b>OS</b>' exists, then the operating-system specified by it's value is used; otherwise, the default operating-system -- determined at installation time -- is used.</p>
<p>Global names that are not function definitions but that are to be accessible from both C and FORTRAN should be enclosed by the `<b>FC_NAME()</b>' macro:</p>
 <pre>extern int FC_NAME(foo)(void);  /* FORTRAN function */

extern struct {
    float f;
    int   i;
} FC_NAME(comblk);              /* FORTRAN common block */

cfoo()
{
    return FC_NAME(foo)();      /* call FORTRAN function */
}</pre> 

<p>C functions which are to be called from FORTRAN are written as follows:</p>
 <pre>int
/*FORTRAN*/
foo(
    character        pathname,    /* file name of new file */
    real             amount,      /* amount to frobdicate by */
    doubleprecision  dbl,         /* amount to tizzle by */
    void function    errf,        /* error routine */
    integer          rcode        /* returned error code */)
{
...</pre> 
<p>or, equivalently,</p>
 <pre>int
/*FORTRAN*/
foo(char* pathname, float* amount, double* dbl, 
    void (*errf)(), int* rcode)
{
...</pre> 
<p>The points to note in writing FORTRAN-compatible functions are:</p>
<dl> 
<dt>1.</dt> 
<dd>Functions to be transformed are marked by a proceeding `<b>/*FORTRAN*/</b>' comment, which must appear on the line prior to the function name. Any return-type declarations must proceed the comment.</dd> 
<dt>2.</dt> 
<dd>The formal parameters must be declared within function parentheses and be separated by commas.</dd> 
<dt>3.</dt> 
<dd>The formal parameters are restricted to the following types:</dd>
</dl> <dl> 
<dt><b>character </b>or <b>char*</b></dt> 
<dd>For Fortran character-variables.</dd> 
<dt><b>doubleprecision </b>or <b>double*&quot;</b></dt> 
<dd>For double-precision floating-point values.</dd> 
<dt><b>real </b>or <b>float*</b></dt> 
<dd>For single-precision floating-point values.</dd> 
<dt><b>integer </b>or <b>int*</b></dt> 
<dd>For integer values.</dd> 
<dt><b><i>type</i> function <i>name</i> </b>or <b><i>type</i> (*<i>name</i>)()</b></dt> 
<dd>For functions returning type `<i>type</i>'.</dd>
</dl> <dl> 
<dt>4.</dt> 
<dd>There must be nothing important after the opening brace, `{', and on the same line.</dd>
</dl>
<p>The functions should be written using variables with the same names as the formal parameters, and with the same semantics. In the case of formal parameters of type `<b>character</b>' (i.e. Fortran character-variables), a variable with the same name will exist and will be of type `<b>char*</b>'. In addition, for each character-variable argument, a local variable of integral type will be created and its value will be the size of the associated character-variable. The name of this variable will be the name of the associated character variable with &quot;<b>_len</b>&quot; appended (e.g. &quot;<b>pathname_len</b>&quot;). These length variables may be used in the function just like any other variable.</p>
<p>For example, under SunOS the previous function would become (if it is contained in the file `<b>foo.src</b>'):</p>
 <pre>#line 1 &quot;foo.src&quot;
unsigned int
#line 2 &quot;foo.src&quot;
foo_(pathname, amount, errf, rcode, pathname_len)
    char      *pathname;
    int        pathname_len;
    float     *amount;
    void       (*errf)();
    int       *rcode; 
{
#line 9 &quot;foo.src&quot;</pre> 
<p>Note that 1) preprocessor line directives have been added; 2) the function name has been suffixed with an underscore; and 3) a formal parameter, `<b>pathname_len</b>', has been created.</p>
<p>Under UNICOS, the same file would become</p>
 <pre>#include &lt;fortran.h&gt;
#line 1  &quot;foo.src&quot;
unsigned int
#line 2  &quot;foo.src&quot;
FOO(pathnamed, amount, errf, rcode)
    _fcd       pathnamed;
    float     *amount;
    void       (*errf)();
    int       *rcode; 
{
    char      *pathname	= _fcdtocp (pathnamed);
    unsigned   pathname_len	= _fcdlen (pathnamed);
#line 9  &quot;foo.src&quot;</pre> 
<p>Note, in particular, the additional `<b>#include &lt;fortran.h&gt;</b>' and the creation and initialization of the local variables `<b>pathname</b>' and `<b>pathname_len</b>'.</p>
<p>This utility is implemented as a script and uses the system-supplied utilities <a href="/docs/linux/man/1-sed/">sed</a>(1) and <a href="/docs/linux/man/1-m4/">m4</a>(1).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-L </b><i>LibDir&quot;</i></dt> 
<dd>Defines the directory containing the `fortc' library files. The default is determined at installation time.</dd> 
<dt><b>-O </b><i>OpSys</i></dt> 
<dd>Defines the operating-system as <i>OpSys</i>. Known values include `aix', `convexos', `domainos', `hpux', `irix', `msoft', `next-absoft', `newsos', `sunos', `ultrix', `unicos', and `vms'. To allow for greater flexibility, the known values may have any suffix (e.g. `sunos_4.1').</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>OS</b></dt> 
<dd>Defines the operating system if the `-O' option is not specified. Known values are the same as the <i>-O</i> option.</dd>
</dl> <h2>FILES</h2>
<p>In the following, `LIBDIR' is the default library directory determined at installation time.</p>
<dl> 
<dt><b>LIBDIR/pre.sed</b></dt> 
<dd>A pre-m4, <a href="/docs/linux/man/1-sed/">sed</a>(1) script for transforming the input source into <a href="/docs/linux/man/1-m4/">m4</a>(1) source.</dd> 
<dt><b>LIBDIR/post.sed</b></dt> 
<dd>A post-m4, <a href="/docs/linux/man/1-sed/">sed</a>(1) script for transforming the <a href="/docs/linux/man/1-m4/">m4</a>(1) output into C code.</dd> 
<dt><b>LIBDIR/common.m4</b></dt> 
<dd>An <a href="/docs/linux/man/1-m4/">m4</a>(1) source common to all Fortran-calling-C implementations.</dd> 
<dt><b>LIBDIR/*.m4</b></dt> 
<dd>Operating-system-specific <a href="/docs/linux/man/1-m4/">m4</a>(1) sources.</dd>
</dl> <h2>BUGS</h2>
<p>The names of automatically generated variables might conflict with those of other, pre-existing variables.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-sed/">sed</a></b>(1), <b><a href="/docs/linux/man/1-m4/">m4</a></b>(1).</p>
