---

title: "fedisableexcept(3)"
name: "fedisableexcept"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fedisableexcept/"
description: "feclearexcept, fegetexceptflag, feraiseexcept, fesetexceptflag, fetestexcept, fegetenv, fegetround, feholdexcept, fesetround, fesetenv, feupdateenv, feenableexcept, fedisableexcept, fegetexcept – floating-point rounding and exception handling"
---

<p>feclearexcept, fegetexceptflag, feraiseexcept, fesetexceptflag, fetestexcept, fegetenv, fegetround, feholdexcept, fesetround, fesetenv, feupdateenv, feenableexcept, fedisableexcept, fegetexcept – floating-point rounding and exception handling</p> <h2>LIBRARY</h2>
<p>Math library (<i>libm</i>, <i>-lm</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fenv.h&gt;
int feclearexcept(int excepts);
int fegetexceptflag(fexcept_t *flagp, int excepts);
int feraiseexcept(int excepts);
int fesetexceptflag(const fexcept_t *flagp, int excepts);
int fetestexcept(int excepts);
int fegetround(void);
int fesetround(int rounding_mode);
int fegetenv(fenv_t *envp);
int feholdexcept(fenv_t *envp);
int fesetenv(const fenv_t *envp);
int feupdateenv(const fenv_t *envp);</code></pre><h2>DESCRIPTION</h2>
<p>These eleven functions were defined in C99, and describe the handling of floating-point rounding and exceptions (overflow, zero-divide, etc.).</p> <h3>Exceptions</h3>
<p>The <i>divide-by-zero</i> exception occurs when an operation on finite numbers produces infinity as exact answer.</p>
<p>The <i>overflow</i> exception occurs when a result has to be represented as a floating-point number, but has (much) larger absolute value than the largest (finite) floating-point number that is representable.</p>
<p>The <i>underflow</i> exception occurs when a result has to be represented as a floating-point number, but has smaller absolute value than the smallest positive normalized floating-point number (and would lose much accuracy when represented as a denormalized number).</p>
<p>The <i>inexact</i> exception occurs when the rounded result of an operation is not equal to the infinite precision result. It may occur whenever <i>overflow</i> or <i>underflow</i> occurs.</p>
<p>The <i>invalid</i> exception occurs when there is no well-defined result for an operation, as for 0/0 or infinity - infinity or sqrt(-1).</p> <h3>Exception handling</h3>
<p>Exceptions are represented in two ways: as a single bit (exception present/absent), and these bits correspond in some implementation-defined way with bit positions in an integer, and also as an opaque structure that may contain more information about the exception (perhaps the code address where it occurred).</p>
<p>Each of the macros <b>FE_DIVBYZERO</b>, <b>FE_INEXACT</b>, <b>FE_INVALID</b>, <b>FE_OVERFLOW</b>, <b>FE_UNDERFLOW</b> is defined when the implementation supports handling of the corresponding exception, and if so then defines the corresponding bit(s), so that one can call exception handling functions, for example, using the integer argument <b>FE_OVERFLOW</b>|<b>FE_UNDERFLOW</b>. Other exceptions may be supported. The macro <b>FE_ALL_EXCEPT</b> is the bitwise OR of all bits corresponding to supported exceptions.</p>
<p>The <b>feclearexcept</b>() function clears the supported exceptions represented by the bits in its argument.</p>
<p>The <b>fegetexceptflag</b>() function stores a representation of the state of the exception flags represented by the argument <i>excepts</i> in the opaque object <i>*flagp</i>.</p>
<p>The <b>feraiseexcept</b>() function raises the supported exceptions represented by the bits in <i>excepts</i>.</p>
<p>The <b>fesetexceptflag</b>() function sets the complete status for the exceptions represented by <i>excepts</i> to the value <i>*flagp</i>. This value must have been obtained by an earlier call of <b>fegetexceptflag</b>() with a last argument that contained all bits in <i>excepts</i>.</p>
<p>The <b>fetestexcept</b>() function returns a word in which the bits are set that were set in the argument <i>excepts</i> and for which the corresponding exception is currently set.</p> <h3>Rounding mode</h3>
<p>The rounding mode determines how the result of floating-point operations is treated when the result cannot be exactly represented in the significand. Various rounding modes may be provided: round to nearest (the default), round up (toward positive infinity), round down (toward negative infinity), and round toward zero.</p>
<p>Each of the macros <b>FE_TONEAREST</b>, <b>FE_UPWARD</b>, <b>FE_DOWNWARD</b>, and <b>FE_TOWARDZERO</b> is defined when the implementation supports getting and setting the corresponding rounding direction.</p>
<p>The <b>fegetround</b>() function returns the macro corresponding to the current rounding mode.</p>
<p>The <b>fesetround</b>() function sets the rounding mode as specified by its argument and returns zero when it was successful.</p>
<p>C99 and POSIX.1-2008 specify an identifier, <b>FLT_ROUNDS</b>, defined in <i>&lt;float.h&gt;</i>, which indicates the implementation-defined rounding behavior for floating-point addition. This identifier has one of the following values:</p>
<dl> 
<dt><b>-1</b></dt> 
<dd>The rounding mode is not determinable.</dd> 
<dt><b>0</b></dt> 
<dd>Rounding is toward 0.</dd> 
<dt><b>1</b></dt> 
<dd>Rounding is toward nearest number.</dd> 
<dt><b>2</b></dt> 
<dd>Rounding is toward positive infinity.</dd> 
<dt><b>3</b></dt> 
<dd>Rounding is toward negative infinity.</dd>
</dl>
<p>Other values represent machine-dependent, nonstandard rounding modes.</p>
<p>The value of <b>FLT_ROUNDS</b> should reflect the current rounding mode as set by <b>fesetround</b>() (but see BUGS).</p> <h3>Floating-point environment</h3>
<p>The entire floating-point environment, including control modes and status flags, can be handled as one opaque object, of type <i>fenv_t</i>. The default environment is denoted by <b>FE_DFL_ENV</b> (of type <i>const fenv_t *</i>). This is the environment setup at program start and it is defined by ISO C to have round to nearest, all exceptions cleared and a nonstop (continue on exceptions) mode.</p>
<p>The <b>fegetenv</b>() function saves the current floating-point environment in the object <i>*envp</i>.</p>
<p>The <b>feholdexcept</b>() function does the same, then clears all exception flags, and sets a nonstop (continue on exceptions) mode, if available. It returns zero when successful.</p>
<p>The <b>fesetenv</b>() function restores the floating-point environment from the object <i>*envp</i>. This object must be known to be valid, for example, the result of a call to <b>fegetenv</b>() or <b>feholdexcept</b>() or equal to <b>FE_DFL_ENV</b>. This call does not raise exceptions.</p>
<p>The <b>feupdateenv</b>() function installs the floating-point environment represented by the object <i>*envp</i>, except that currently raised exceptions are not cleared. After calling this function, the raised exceptions will be a bitwise OR of those previously set with those in <i>*envp</i>. As before, the object <i>*envp</i> must be known to be valid.</p> <h2>RETURN VALUE</h2>
<p>These functions return zero on success and nonzero if an error occurred.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>feclearexcept (), fegetexceptflag (), feraiseexcept (), fesetexceptflag (), fetestexcept (), fegetround (), fesetround (), fegetenv (), feholdexcept (), fesetenv (), feupdateenv (), feenableexcept (), fedisableexcept (), fegetexcept ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008, IEC 60559 (IEC 559:1989), ANSI/IEEE 854.</p> <h2>HISTORY</h2>
<p>C99, POSIX.1-2001. glibc 2.1.</p> <h2>NOTES</h2> <h3>glibc notes</h3>
<p>If possible, the GNU C Library defines a macro <b>FE_NOMASK_ENV</b> which represents an environment where every exception raised causes a trap to occur. You can test for this macro using <b>#ifdef</b>. It is defined only if <b>_GNU_SOURCE</b> is defined. The C99 standard does not define a way to set individual bits in the floating-point mask, for example, to trap on specific flags. Since glibc 2.2, glibc supports the functions <b>feenableexcept</b>() and <b>fedisableexcept</b>() to set individual floating-point traps, and <b>fegetexcept</b>() to query the state.</p>

<pre><b>#define _GNU_SOURCE</b>         /* See feature_test_macros(7) */
<b>#include &lt;fenv.h&gt;</b></pre>
<pre><b>int feenableexcept(int </b><i>excepts</i><b>);</b>
<b>int fedisableexcept(int </b><i>excepts</i><b>);</b>
<b>int fegetexcept(void);</b></pre>
<p>The <b>feenableexcept</b>() and <b>fedisableexcept</b>() functions enable (disable) traps for each of the exceptions represented by <i>excepts</i> and return the previous set of enabled exceptions when successful, and -1 otherwise. The <b>fegetexcept</b>() function returns the set of all currently enabled exceptions.</p> <h2>BUGS</h2>
<p>C99 specifies that the value of <b>FLT_ROUNDS</b> should reflect changes to the current rounding mode, as set by <b>fesetround</b>(). Currently, this does not occur: <b>FLT_ROUNDS</b> always has the value 1.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-math_error/">math_error</a></b>(7)</p>
