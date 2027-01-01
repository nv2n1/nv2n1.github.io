---
title: "M_2_SQRTPI(3)"
name: "m_2_sqrtpi"
section: "3"
letter: "m"
url: "/docs/linux/man/3-m_2_sqrtpi/"
description: "avr_math – <math.h>: Mathematics"
---

<p>avr_math – &lt;math.h&gt;: Mathematics</p> <h2>SYNOPSIS</h2>
<h3>Macros</h3><pre><code>#define M_E 2.7182818284590452354
#define M_LOG2E 1.4426950408889634074
#define M_LOG10E 0.43429448190325182765
#define M_LN2 0.69314718055994530942
#define M_LN10 2.30258509299404568402
#define M_PI 3.14159265358979323846
#define M_PI_2 1.57079632679489661923
#define M_PI_4 0.78539816339744830962
#define M_1_PI 0.31830988618379067154
#define M_2_PI 0.63661977236758134308
#define M_2_SQRTPI 1.12837916709551257390
#define M_SQRT2 1.41421356237309504880
#define M_SQRT1_2 0.70710678118654752440
#define NAN __builtin_nan('')
#define nanf(__tagp)
#define nan(__tag)
#define nanl(__tag)
#define INFINITY __builtin_inf()
#define HUGE_VALF __builtin_huge_valf()
#define HUGE_VAL __builtin_huge_val()
#define HUGE_VALL __builtin_huge_vall()</code></pre><h3>Functions</h3><pre><code>float cosf (float x)
double cos (double x)
long double cosl (long double x)
float sinf (float x)
double sin (double x)
long double sinl (long double x)
float tanf (float x)
double tan (double x)
long double tanl (long double x)
static float fabsf (float __x)
static double fabs (double __x)
static long double fabsl (long double __x)
float fmodf (float x, float y)
double fmod (double x, double y)
long double fmodl (long double x, long double y)
float modff (float x, float *iptr)
double modf (double x, double *iptr)
long double modfl (long double x, long double *iptr)
float sqrtf (float x)
double sqrt (double x)
long double sqrtl (long double x)
float cbrtf (float x)
double cbrt (double x)
long double cbrtl (long double x)
float hypotf (float x, float y)
double hypot (double x, double y)
long double hypotl (long double x, long double y)
float floorf (float x)
double floor (double x)
long double floorl (long double x)
float ceilf (float x)
double ceil (double x)
long double ceill (long double x)
float frexpf (float x, int *pexp)
double frexp (double x, int *pexp)
long double frexpl (long double x, int *pexp)
float ldexpf (float x, int iexp)
double ldexp (double x, int iexp)
long double ldexpl (long double x, int iexp)
float expf (float x)
double exp (double x)
long double expl (long double x)
float coshf (float x)
double cosh (double x)
long double coshl (long double x)
float sinhf (float x)
double sinh (double x)
long double sinhl (long double x)
float tanhf (float x)
double tanh (double x)
long double tanhl (long double x)
float acosf (float x)
double acos (double x)
long double acosl (long double x)
float asinf (float x)
double asin (double x)
long double asinl (long double x)
float atanf (float x)
double atan (double x)
long double atanl (long double x)
float atan2f (float y, float x)
double atan2 (double y, double x)
long double atan2l (long double y, long double x)
float logf (float x)
double log (double x)
long double logl (long double x)
float log10f (float x)
double log10 (double x)
long double log10l (long double x)
float powf (float x, float y)
double pow (double x, double y)
long double powl (long double x, long double y)
int isnanf (float x)
int isnan (double x)
int isnanl (long double x)
int isinff (float x)
int isinf (double x)
int isinfl (long double x)
static int isfinitef (float __x)
static int isfinite (double __x)
static int isfinitel (long double __x)
static float copysignf (float __x, float __y)
static double copysign (double __x, double __y)
static long double copysignl (long double __x, long double __y)
int signbitf (float x)
int signbit (double x)
int signbitl (long double x)
float fdimf (float x, float y)
double fdim (double x, double y)
long double fdiml (long double x, long double y)
float fmaf (float x, float y, float z)
double fma (double x, double y, double z)
long double fmal (long double x, long double y, long double z)
float fmaxf (float x, float y)
double fmax (double x, double y)
long double fmaxl (long double x, long double y)
float fminf (float x, float y)
double fmin (double x, double y)
long double fminl (long double x, long double y)
float truncf (float x)
double trunc (double x)
long double truncl (long double x)
float roundf (float x)
double round (double x)
long double roundl (long double x)
long lroundf (float x)
long lround (double x)
long lroundl (long double x)
long lrintf (float x)
long lrint (double x)
long lrintl (long double x)</code></pre><h3>Non-Standard Math Functions</h3><pre><code>float squaref (float x)
double square (double x)
long double squarel (long double x)</code></pre><h2>Detailed Description</h2>
<pre>#include &lt;math.h&gt; 
</pre>
<p>This header file declares basic mathematics constants and functions.</p>

<p><b>Notes:</b></p> 
<ul> <li>Math functions do not raise exceptions and do not change the errno variable. Therefore the majority of them are declared with const attribute, for better optimization by GCC.</li> <li>64-bit floating-point arithmetic is only available in avr-gcc v10 and up. The size of the double and long double type can be selected at compile-time with options like -mdouble=64 and -mlong-double=32. Whether such options are available, and their default values, depend on how the compiler has been configured.</li> <li>The implementation of 64-bit floating-point arithmetic has some shortcomings and limitations, see the avr-gcc Wiki for details.</li> <li>In order to access the float functions, in avr-gcc v4.6 and older it is usually also required to link with -lm. In avr-gcc v4.7 and up, -lm is added automatically to all linker invocations.</li>
</ul> <h2>Macro Definition Documentation</h2> <h3>#define HUGE_VAL __builtin_huge_val()</h3>
<p>double infinity constant.</p> <h3>#define HUGE_VALF __builtin_huge_valf()</h3>
<p>float infinity constant.</p> <h3>#define HUGE_VALL __builtin_huge_vall()</h3>
<p>long double infinity constant.</p> <h3>#define INFINITY __builtin_inf()</h3>
<p>double infinity constant.</p> <h3>#define M_1_PI 0.31830988618379067154</h3>
<p>The constant <i>1/pi</i>.</p> <h3>#define M_2_PI 0.63661977236758134308</h3>
<p>The constant <i>2/pi</i>.</p> <h3>#define M_2_SQRTPI 1.12837916709551257390</h3>
<p>The constant <i>2/sqrt</i>(pi).</p> <h3>#define M_E 2.7182818284590452354</h3>
<p>The constant Euler's number <i>e</i>.</p> <h3>#define M_LN10 2.30258509299404568402</h3>
<p>The constant natural logarithm of 10.</p> <h3>#define M_LN2 0.69314718055994530942</h3>
<p>The constant natural logarithm of 2.</p> <h3>#define M_LOG10E 0.43429448190325182765</h3>
<p>The constant logarithm of Euler's number <i>e</i> to base 10.</p> <h3>#define M_LOG2E 1.4426950408889634074</h3>
<p>The constant logarithm of Euler's number <i>e</i> to base 2.</p> <h3>#define M_PI 3.14159265358979323846</h3>
<p>The constant <i>pi</i>.</p> <h3>#define M_PI_2 1.57079632679489661923</h3>
<p>The constant <i>pi/2</i>.</p> <h3>#define M_PI_4 0.78539816339744830962</h3>
<p>The constant <i>pi/4</i>.</p> <h3>#define M_SQRT1_2 0.70710678118654752440</h3>
<p>The constant <i>1/sqrt</i>(2).</p> <h3>#define M_SQRT2 1.41421356237309504880</h3>
<p>The square root of 2.</p> <h3>#define NAN __builtin_nan('')</h3>
<p>The double representation of a constant quiet NaN.</p> <h3>#define nan( __tag)</h3>
<p><b>Value:</b></p>
<pre>__builtin_nan(__tag)</pre>

<p>The double representation of a constant quiet NaN. __tag is a string constant like &quot;&quot; or &quot;123&quot;.</p> <h3>#define nanf( __tagp)</h3>
<p><b>Value:</b></p>
<pre>__builtin_nanf(__tag)</pre>

<p>The float representation of a constant quiet NaN. __tag is a string constant like &quot;&quot; or &quot;123&quot;.</p> <h3>#define nanl( __tag)</h3>
<p><b>Value:</b></p>
<pre>__builtin_nanl(__tag)</pre>

<p>The long double representation of a constant quiet NaN. __tag is a string constant like &quot;&quot; or &quot;123&quot;.</p> <h2>Function Documentation</h2> <h3>double acos (double x) [extern]</h3>
<p>The <b>acos()</b> function computes the principal value of the arc cosine of <i>x</i>. The returned value is in the range [0, pi] radians or NaN.</p> <h3>float acosf (float x) [extern]</h3>
<p>The <b>acosf()</b> function computes the principal value of the arc cosine of <i>x</i>. The returned value is in the range [0, pi] radians. A domain error occurs for arguments not in the range [1, +1].</p> <h3>long double acosl (long double x) [extern]</h3>
<p>The <b>acosl()</b> function computes the principal value of the arc cosine of <i>x</i>. The returned value is in the range [0, pi] radians or NaN.</p> <h3>double asin (double x) [extern]</h3>
<p>The <b>asin()</b> function computes the principal value of the arc sine of <i>x</i>. The returned value is in the range [pi/2, pi/2] radians or NaN.</p> <h3>float asinf (float x) [extern]</h3>
<p>The <b>asinf()</b> function computes the principal value of the arc sine of <i>x</i>. The returned value is in the range [pi/2, pi/2] radians. A domain error occurs for arguments not in the range [1, +1].</p> <h3>long double asinl (long double x) [extern]</h3>
<p>The <b>asinl()</b> function computes the principal value of the arc sine of <i>x</i>. The returned value is in the range [pi/2, pi/2] radians or NaN.</p> <h3>double atan (double x) [extern]</h3>
<p>The <b>atan()</b> function computes the principal value of the arc tangent of <i>x</i>. The returned value is in the range [pi/2, pi/2] radians.</p> <h3>double atan2 (double y, double x) [extern]</h3>
<p>The <b>atan2()</b> function computes the principal value of the arc tangent of <i>y / x</i>, using the signs of both arguments to determine the quadrant of the return value. The returned value is in the range [pi, +pi] radians.</p> <h3>float atan2f (float y, float x) [extern]</h3>
<p>The <b>atan2f()</b> function computes the principal value of the arc tangent of <i>y / x</i>, using the signs of both arguments to determine the quadrant of the return value. The returned value is in the range [pi, +pi] radians.</p> <h3>long double atan2l (long double y, long double x) [extern]</h3>
<p>The <b>atan2l()</b> function computes the principal value of the arc tangent of <i>y / x</i>, using the signs of both arguments to determine the quadrant of the return value. The returned value is in the range [pi, +pi] radians.</p> <h3>float atanf (float x) [extern]</h3>
<p>The <b>atanf()</b> function computes the principal value of the arc tangent of <i>x</i>. The returned value is in the range [pi/2, pi/2] radians.</p> <h3>long double atanl (long double x) [extern]</h3>
<p>The <b>atanl()</b> function computes the principal value of the arc tangent of <i>x</i>. The returned value is in the range [pi/2, pi/2] radians.</p> <h3>double cbrt (double x) [extern]</h3>
<p>The <b>cbrt()</b> function returns the cube root of <i>x</i>.</p> <h3>float cbrtf (float x) [extern]</h3>
<p>The <b>cbrtf()</b> function returns the cube root of <i>x</i>.</p> <h3>long double cbrtl (long double x) [extern]</h3>
<p>The <b>cbrtl()</b> function returns the cube root of <i>x</i>.</p> <h3>double ceil (double x) [extern]</h3>
<p>The <b>ceil()</b> function returns the smallest integral value greater than or equal to <i>x</i>, expressed as a floating-point number.</p> <h3>float ceilf (float x) [extern]</h3>
<p>The <b>ceilf()</b> function returns the smallest integral value greater than or equal to <i>x</i>, expressed as a floating-point number.</p> <h3>long double ceill (long double x) [extern]</h3>
<p>The <b>ceill()</b> function returns the smallest integral value greater than or equal to <i>x</i>, expressed as a floating-point number.</p> <h3>double copysign (double __x, double __y) [inline], [static]</h3>
<p>The <b>copysign()</b> function returns <i>__x</i> but with the sign of <i>__y</i>. They work even if <i>__x</i> or <i>__y</i> are NaN or zero.</p> <h3>float copysignf (float __x, float __y) [inline], [static]</h3>
<p>The <b>copysignf()</b> function returns <i>__x</i> but with the sign of <i>__y</i>. They work even if <i>__x</i> or <i>__y</i> are NaN or zero.</p> <h3>long double copysignl (long double __x, long double __y) [inline], [static]</h3>
<p>The <b>copysignl()</b> function returns <i>__x</i> but with the sign of <i>__y</i>. They work even if <i>__x</i> or <i>__y</i> are NaN or zero.</p> <h3>double cos (double x) [extern]</h3>
<p>The <b>cos()</b> function returns the cosine of <i>x</i>, measured in radians.</p> <h3>float cosf (float x) [extern]</h3>
<p>The <b>cosf()</b> function returns the cosine of <i>x</i>, measured in radians.</p> <h3>double cosh (double x) [extern]</h3>
<p>The <b>cosh()</b> function returns the hyperbolic cosine of <i>x</i>.</p> <h3>float coshf (float x) [extern]</h3>
<p>The <b>coshf()</b> function returns the hyperbolic cosine of <i>x</i>.</p> <h3>long double coshl (long double x) [extern]</h3>
<p>The <b>coshl()</b> function returns the hyperbolic cosine of <i>x</i>.</p> <h3>long double cosl (long double x) [extern]</h3>
<p>The <b>cosl()</b> function returns the cosine of <i>x</i>, measured in radians.</p> <h3>double exp (double x) [extern]</h3>
<p>The <b>exp()</b> function returns the exponential value of <i>x</i>.</p> <h3>float expf (float x) [extern]</h3>
<p>The <b>expf()</b> function returns the exponential value of <i>x</i>.</p> <h3>long double expl (long double x) [extern]</h3>
<p>The <b>expl()</b> function returns the exponential value of <i>x</i>.</p> <h3>double fabs (double __x) [inline], [static]</h3>
<p>The <b>fabs()</b> function computes the absolute value of a floating-point number <i>x</i>.</p> <h3>float fabsf (float __x) [inline], [static]</h3>
<p>The <b>fabsf()</b> function computes the absolute value of a floating-point number <i>x</i>.</p> <h3>long double fabsl (long double __x) [inline], [static]</h3>
<p>The <b>fabsl()</b> function computes the absolute value of a floating-point number <i>x</i>.</p> <h3>double fdim (double x, double y) [extern]</h3>
<p>The <b>fdim()</b> function returns <i>max(x y, 0)</i>. If <i>x</i> or <i>y</i> or both are NaN, NaN is returned.</p> <h3>float fdimf (float x, float y) [extern]</h3>
<p>The <b>fdimf()</b> function returns <i>max(x y, 0)</i>. If <i>x</i> or <i>y</i> or both are NaN, NaN is returned.</p> <h3>long double fdiml (long double x, long double y) [extern]</h3>
<p>The <b>fdiml()</b> function returns <i>max(x y, 0)</i>. If <i>x</i> or <i>y</i> or both are NaN, NaN is returned.</p> <h3>double floor (double x) [extern]</h3>
<p>The <b>floor()</b> function returns the largest integral value less than or equal to <i>x</i>, expressed as a floating-point number.</p> <h3>float floorf (float x) [extern]</h3>
<p>The <b>floorf()</b> function returns the largest integral value less than or equal to <i>x</i>, expressed as a floating-point number.</p> <h3>long double floorl (long double x) [extern]</h3>
<p>The <b>floorl()</b> function returns the largest integral value less than or equal to <i>x</i>, expressed as a floating-point number.</p> <h3>double fma (double x, double y, double z) [extern]</h3>
<p>The <b>fma()</b> function performs floating-point multiply-add. This is the operation <i>(x * y) + z</i>, but the intermediate result is not rounded to the destination type. This can sometimes improve the precision of a calculation.</p> <h3>float fmaf (float x, float y, float z) [extern]</h3>
<p>The <b>fmaf()</b> function performs floating-point multiply-add. This is the operation <i>(x * y) + z</i>, but the intermediate result is not rounded to the destination type. This can sometimes improve the precision of a calculation.</p> <h3>long double fmal (long double x, long double y, long double z) [extern]</h3>
<p>The <b>fmal()</b> function performs floating-point multiply-add. This is the operation <i>(x * y) + z</i>, but the intermediate result is not rounded to the destination type. This can sometimes improve the precision of a calculation.</p> <h3>double fmax (double x, double y) [extern]</h3>
<p>The <b>fmax()</b> function returns the greater of the two values <i>x</i> and <i>y</i>. If an argument is NaN, the other argument is returned. If both arguments are NaN, NaN is returned.</p> <h3>float fmaxf (float x, float y) [extern]</h3>
<p>The <b>fmaxf()</b> function returns the greater of the two values <i>x</i> and <i>y</i>. If an argument is NaN, the other argument is returned. If both arguments are NaN, NaN is returned.</p> <h3>long double fmaxl (long double x, long double y) [extern]</h3>
<p>The <b>fmaxl()</b> function returns the greater of the two values <i>x</i> and <i>y</i>. If an argument is NaN, the other argument is returned. If both arguments are NaN, NaN is returned.</p> <h3>double fmin (double x, double y) [extern]</h3>
<p>The <b>fmin()</b> function returns the lesser of the two values <i>x</i> and <i>y</i>. If an argument is NaN, the other argument is returned. If both arguments are NaN, NaN is returned.</p> <h3>float fminf (float x, float y) [extern]</h3>
<p>The <b>fminf()</b> function returns the lesser of the two values <i>x</i> and <i>y</i>. If an argument is NaN, the other argument is returned. If both arguments are NaN, NaN is returned.</p> <h3>long double fminl (long double x, long double y) [extern]</h3>
<p>The <b>fminl()</b> function returns the lesser of the two values <i>x</i> and <i>y</i>. If an argument is NaN, the other argument is returned. If both arguments are NaN, NaN is returned.</p> <h3>double fmod (double x, double y) [extern]</h3>
<p>The function <b>fmod()</b> returns the floating-point remainder of <i>x / y</i>.</p> <h3>float fmodf (float x, float y) [extern]</h3>
<p>The function <b>fmodf()</b> returns the floating-point remainder of <i>x / y</i>.</p> <h3>long double fmodl (long double x, long double y) [extern]</h3>
<p>The function <b>fmodl()</b> returns the floating-point remainder of <i>x / y</i>.</p> <h3>double frexp (double x, int * pexp) [extern]</h3>
<p>The <b>frexp()</b> function breaks a floating-point number into a normalized fraction and an integral power of 2. It stores the integer in the int object pointed to by <i>pexp</i>.</p>

<p>If <i>x</i> is a normal float point number, the <b>frexp()</b> function returns the value v, such that v has a magnitude in the interval [1/2, 1) or zero, and <i>x</i> equals v times 2 raised to the power <i>pexp</i>. If <i>x</i> is zero, both parts of the result are zero. If <i>x</i> is not a finite number, the <b>frexp()</b> returns <i>x</i> as is and stores 0 by <i>pexp</i>.</p> <h3>float frexpf (float x, int * pexp) [extern]</h3>
<p>The <b>frexpf()</b> function breaks a floating-point number into a normalized fraction and an integral power of 2. It stores the integer in the int object pointed to by <i>pexp</i>.</p>

<p>If <i>x</i> is a normal float point number, the <b>frexpf()</b> function returns the value v, such that v has a magnitude in the interval [1/2, 1) or zero, and <i>x</i> equals v times 2 raised to the power <i>pexp</i>. If <i>x</i> is zero, both parts of the result are zero. If <i>x</i> is not a finite number, the <b>frexpf()</b> returns <i>x</i> as is and stores 0 by <i>pexp</i>.</p>

<p><b>Note</b></p>
<p>This implementation permits a zero pointer as a directive to skip a storing the exponent.</p> <h3>long double frexpl (long double x, int * pexp) [extern]</h3>
<p>The <b>frexpl()</b> function breaks a floating-point number into a normalized fraction and an integral power of 2. It stores the integer in the int object pointed to by <i>pexp</i>.</p>

<p>If <i>x</i> is a normal float point number, the <b>frexpl()</b> function returns the value v, such that v has a magnitude in the interval [1/2, 1) or zero, and <i>x</i> equals v times 2 raised to the power <i>pexp</i>. If <i>x</i> is zero, both parts of the result are zero. If <i>x</i> is not a finite number, the <b>frexpl()</b> returns <i>x</i> as is and stores 0 by <i>pexp</i>.</p> <h3>double hypot (double x, double y) [extern]</h3>
<p>The <b>hypot()</b> function returns <i>sqrt(x*x + y*y)</i>. This is the length of the hypotenuse of a right triangle with sides of length <i>x</i> and <i>y</i>, or the distance of the point (<i>x</i>, <i>y</i>) from the origin. Using this function instead of the direct formula is wise, since the error is much smaller. No underflow with small <i>x</i> and <i>y</i>. No overflow if result is in range.</p> <h3>float hypotf (float x, float y) [extern]</h3>
<p>The <b>hypotf()</b> function returns <i>sqrtf(x*x + y*y)</i>. This is the length of the hypotenuse of a right triangle with sides of length <i>x</i> and <i>y</i>, or the distance of the point (<i>x</i>, <i>y</i>) from the origin. Using this function instead of the direct formula is wise, since the error is much smaller. No underflow with small <i>x</i> and <i>y</i>. No overflow if result is in range.</p> <h3>long double hypotl (long double x, long double y) [extern]</h3>
<p>The <b>hypotl()</b> function returns <i>sqrtl(x*x + y*y)</i>. This is the length of the hypotenuse of a right triangle with sides of length <i>x</i> and <i>y</i>, or the distance of the point (<i>x</i>, <i>y</i>) from the origin. Using this function instead of the direct formula is wise, since the error is much smaller. No underflow with small <i>x</i> and <i>y</i>. No overflow if result is in range.</p> <h3>int isfinite (double __x) [inline], [static]</h3>
<p>The <b>isfinite()</b> function returns a nonzero value if <i>__x</i> is finite: not plus or minus infinity, and not NaN.</p> <h3>int isfinitef (float __x) [inline], [static]</h3>
<p>The <b>isfinitef()</b> function returns a nonzero value if <i>__x</i> is finite: not plus or minus infinity, and not NaN.</p> <h3>int isfinitel (long double __x) [inline], [static]</h3>
<p>The <b>isfinite()</b> function returns a nonzero value if <i>__x</i> is finite: not plus or minus infinity, and not NaN.</p> <h3>int isinf (double x) [extern]</h3>
<p>The function <b>isinf()</b> returns 1 if the argument <i>x</i> is positive infinity, 1 if <i>x</i> is negative infinity, and 0 otherwise.</p> <h3>int isinff (float x) [extern]</h3>
<p>The function <b>isinff()</b> returns 1 if the argument <i>x</i> is positive infinity, 1 if <i>x</i> is negative infinity, and 0 otherwise.</p> <h3>int isinfl (long double x) [extern]</h3>
<p>The function <b>isinfl()</b> returns 1 if the argument <i>x</i> is positive infinity, 1 if <i>x</i> is negative infinity, and 0 otherwise.</p> <h3>int isnan (double x) [extern]</h3>
<p>The function <b>isnan()</b> returns 1 if the argument <i>x</i> represents a &quot;not-a-number&quot; (NaN) object, otherwise 0.</p> <h3>int isnanf (float x) [extern]</h3>
<p>The function <b>isnanf()</b> returns 1 if the argument <i>x</i> represents a &quot;not-a-number&quot; (NaN) object, otherwise 0.</p> <h3>int isnanl (long double x) [extern]</h3>
<p>The function <b>isnanl()</b> returns 1 if the argument <i>x</i> represents a &quot;not-a-number&quot; (NaN) object, otherwise 0.</p> <h3>double ldexp (double x, int iexp) [extern]</h3>
<p>The <b>ldexp()</b> function multiplies a floating-point number by an integral power of 2. It returns the value of <i>x</i> times 2 raised to the power <i>iexp</i>.</p> <h3>float ldexpf (float x, int iexp) [extern]</h3>
<p>The <b>ldexpf()</b> function multiplies a floating-point number by an integral power of 2. It returns the value of <i>x</i> times 2 raised to the power <i>iexp</i>.</p> <h3>long double ldexpl (long double x, int iexp) [extern]</h3>
<p>The <b>ldexpl()</b> function multiplies a floating-point number by an integral power of 2. It returns the value of <i>x</i> times 2 raised to the power <i>iexp</i>.</p> <h3>double log (double x) [extern]</h3>
<p>The <b>log()</b> function returns the natural logarithm of argument <i>x</i>.</p> <h3>double log10 (double x) [extern]</h3>
<p>The <b>log10()</b> function returns the logarithm of argument <i>x</i> to base 10.</p> <h3>float log10f (float x) [extern]</h3>
<p>The <b>log10f()</b> function returns the logarithm of argument <i>x</i> to base 10.</p> <h3>long double log10l (long double x) [extern]</h3>
<p>The <b>log10l()</b> function returns the logarithm of argument <i>x</i> to base 10.</p> <h3>float logf (float x) [extern]</h3>
<p>The <b>logf()</b> function returns the natural logarithm of argument <i>x</i>.</p> <h3>long double logl (long double x) [extern]</h3>
<p>The <b>logl()</b> function returns the natural logarithm of argument <i>x</i>.</p> <h3>long lrint (double x) [extern]</h3>
<p>The <b>lrint()</b> function rounds <i>x</i> to the nearest integer, rounding the halfway cases to the even integer direction. (That is both 1.5 and 2.5 values are rounded to 2). This function is similar to rint() function, but it differs in type of return value and in that an overflow is possible.</p>

<p><b>Returns</b></p>
<p>The rounded long integer value. If <i>x</i> is not a finite number or an overflow was, this realization returns the LONG_MIN value (0x80000000).</p> <h3>long lrintf (float x) [extern]</h3>
<p>The <b>lrintf()</b> function rounds <i>x</i> to the nearest integer, rounding the halfway cases to the even integer direction. (That is both 1.5 and 2.5 values are rounded to 2). This function is similar to rintf() function, but it differs in type of return value and in that an overflow is possible.</p>

<p><b>Returns</b></p>
<p>The rounded long integer value. If <i>x</i> is not a finite number or an overflow was, this realization returns the LONG_MIN value (0x80000000).</p> <h3>long lrintl (long double x) [extern]</h3>
<p>The <b>lrintl()</b> function rounds <i>x</i> to the nearest integer, rounding the halfway cases to the even integer direction. (That is both 1.5 and 2.5 values are rounded to 2). This function is similar to rintl() function, but it differs in type of return value and in that an overflow is possible.</p>

<p><b>Returns</b></p>
<p>The rounded long integer value. If <i>x</i> is not a finite number or an overflow was, this realization returns the LONG_MIN value (0x80000000).</p> <h3>long lround (double x) [extern]</h3>
<p>The <b>lround()</b> function rounds <i>x</i> to the nearest integer, but rounds halfway cases away from zero (instead of to the nearest even integer). This function is similar to <b>round()</b> function, but it differs in type of return value and in that an overflow is possible.</p>

<p><b>Returns</b></p>
<p>The rounded long integer value. If <i>x</i> is not a finite number or an overflow was, this realization returns the LONG_MIN value (0x80000000).</p> <h3>long lroundf (float x) [extern]</h3>
<p>The <b>lroundf()</b> function rounds <i>x</i> to the nearest integer, but rounds halfway cases away from zero (instead of to the nearest even integer). This function is similar to <b>round()</b> function, but it differs in type of return value and in that an overflow is possible.</p>

<p><b>Returns</b></p>
<p>The rounded long integer value. If <i>x</i> is not a finite number or an overflow was, this realization returns the LONG_MIN value (0x80000000).</p> <h3>long lroundl (long double x) [extern]</h3>
<p>The <b>lroundl()</b> function rounds <i>x</i> to the nearest integer, but rounds halfway cases away from zero (instead of to the nearest even integer). This function is similar to <b>round()</b> function, but it differs in type of return value and in that an overflow is possible.</p>

<p><b>Returns</b></p>
<p>The rounded long integer value. If <i>x</i> is not a finite number or an overflow was, this realization returns the LONG_MIN value (0x80000000).</p> <h3>double modf (double x, double * iptr) [extern]</h3>
<p>The <b>modf()</b> function breaks the argument <i>x</i> into integral and fractional parts, each of which has the same sign as the argument. It stores the integral part as a double in the object pointed to by <i>iptr</i>.</p>

<p>The <b>modf()</b> function returns the signed fractional part of <i>x</i>.</p> <h3>float modff (float x, float * iptr) [extern]</h3>
<p>The <b>modff()</b> function breaks the argument <i>x</i> into integral and fractional parts, each of which has the same sign as the argument. It stores the integral part as a float in the object pointed to by <i>iptr</i>.</p>

<p>The <b>modff()</b> function returns the signed fractional part of <i>x</i>.</p>

<p><b>Note</b></p>
<p>This implementation skips writing by zero pointer. However, the GCC 4.3 can replace this function with inline code that does not permit to use NULL address for the avoiding of storing.</p> <h3>long double modfl (long double x, long double * iptr) [extern]</h3>
<p>The <b>modfl()</b> function breaks the argument <i>x</i> into integral and fractional parts, each of which has the same sign as the argument. It stores the integral part as a long double in the object pointed to by <i>iptr</i>.</p>

<p>The <b>modf()</b> function returns the signed fractional part of <i>x</i>.</p> <h3>double pow (double x, double y) [extern]</h3>
<p>The function <b>pow()</b> returns the value of <i>x</i> to the exponent <i>y</i>. <br/> Notice that for integer exponents, there is the more efficient double __builtin_powi(double x, int y).</p> <h3>float powf (float x, float y) [extern]</h3>
<p>The function <b>powf()</b> returns the value of <i>x</i> to the exponent <i>y</i>. <br/> Notice that for integer exponents, there is the more efficient float __builtin_powif(float x, int y).</p> <h3>long double powl (long double x, long double y) [extern]</h3>
<p>The function <b>powl()</b> returns the value of <i>x</i> to the exponent <i>y</i>. <br/> Notice that for integer exponents, there is the more efficient long double __builtin_powil(long double x, int y).</p> <h3>double round (double x) [extern]</h3>
<p>The <b>round()</b> function rounds <i>x</i> to the nearest integer, but rounds halfway cases away from zero (instead of to the nearest even integer). Overflow is impossible.</p>

<p><b>Returns</b></p>
<p>The rounded value. If <i>x</i> is an integral or infinite, <i>x</i> itself is returned. If <i>x</i> is NaN, then NaN is returned.</p> <h3>float roundf (float x) [extern]</h3>
<p>The <b>roundf()</b> function rounds <i>x</i> to the nearest integer, but rounds halfway cases away from zero (instead of to the nearest even integer). Overflow is impossible.</p>

<p><b>Returns</b></p>
<p>The rounded value. If <i>x</i> is an integral or infinite, <i>x</i> itself is returned. If <i>x</i> is NaN, then NaN is returned.</p> <h3>long double roundl (long double x) [extern]</h3>
<p>The <b>roundl()</b> function rounds <i>x</i> to the nearest integer, but rounds halfway cases away from zero (instead of to the nearest even integer). Overflow is impossible.</p>

<p><b>Returns</b></p>
<p>The rounded value. If <i>x</i> is an integral or infinite, <i>x</i> itself is returned. If <i>x</i> is NaN, then NaN is returned.</p> <h3>int signbit (double x) [extern]</h3>
<p>The <b>signbit()</b> function returns a nonzero value if the value of <i>x</i> has its sign bit set. This is not the same as `<i>x</i> &lt; 0.0', because IEEE 754 floating point allows zero to be signed. The comparison '0.0 &lt; 0.0' is false, but `signbit (0.0)' will return a nonzero value.</p> <h3>int signbitf (float x) [extern]</h3>
<p>The <b>signbitf()</b> function returns a nonzero value if the value of <i>x</i> has its sign bit set. This is not the same as `<i>x</i> &lt; 0.0', because IEEE 754 floating point allows zero to be signed. The comparison '0.0 &lt; 0.0' is false, but `signbit (0.0)' will return a nonzero value.</p> <h3>int signbitl (long double x) [extern]</h3>
<p>The <b>signbitl()</b> function returns a nonzero value if the value of <i>x</i> has its sign bit set. This is not the same as `<i>x</i> &lt; 0.0', because IEEE 754 floating point allows zero to be signed. The comparison '0.0 &lt; 0.0' is false, but `signbit (0.0)' will return a nonzero value.</p> <h3>double sin (double x) [extern]</h3>
<p>The <b>sin()</b> function returns the sine of <i>x</i>, measured in radians.</p> <h3>float sinf (float x) [extern]</h3>
<p>The <b>sinf()</b> function returns the sine of <i>x</i>, measured in radians.</p> <h3>double sinh (double x) [extern]</h3>
<p>The <b>sinh()</b> function returns the hyperbolic sine of <i>x</i>.</p> <h3>float sinhf (float x) [extern]</h3>
<p>The <b>sinhf()</b> function returns the hyperbolic sine of <i>x</i>.</p> <h3>long double sinhl (long double x) [extern]</h3>
<p>The <b>sinhl()</b> function returns the hyperbolic sine of <i>x</i>.</p> <h3>long double sinl (long double x) [extern]</h3>
<p>The <b>sinl()</b> function returns the sine of <i>x</i>, measured in radians.</p> <h3>double sqrt (double x) [extern]</h3>
<p>The <b>sqrt()</b> function returns the non-negative square root of <i>x</i>.</p> <h3>float sqrtf (float x) [extern]</h3>
<p>The <b>sqrtf()</b> function returns the non-negative square root of <i>x</i>.</p> <h3>long double sqrtl (long double x) [extern]</h3>
<p>The <b>sqrtl()</b> function returns the non-negative square root of <i>x</i>.</p> <h3>double square (double x) [extern]</h3>
<p>The function <b>square()</b> returns <i>x * x</i>.</p>
<p><b>Note</b></p>
<p>This function does not belong to the C standard definition.</p> <h3>float squaref (float x) [extern]</h3>
<p>The function <b>squaref()</b> returns <i>x * x</i>.</p>
<p><b>Note</b></p>
<p>This function does not belong to the C standard definition.</p> <h3>long double squarel (long double x) [extern]</h3>
<p>The function <b>squarel()</b> returns <i>x * x</i>.</p>
<p><b>Note</b></p>
<p>This function does not belong to the C standard definition.</p> <h3>double tan (double x) [extern]</h3>
<p>The <b>tan()</b> function returns the tangent of <i>x</i>, measured in radians.</p> <h3>float tanf (float x) [extern]</h3>
<p>The <b>tanf()</b> function returns the tangent of <i>x</i>, measured in radians.</p> <h3>double tanh (double x) [extern]</h3>
<p>The <b>tanh()</b> function returns the hyperbolic tangent of <i>x</i>.</p> <h3>float tanhf (float x) [extern]</h3>
<p>The <b>tanhf()</b> function returns the hyperbolic tangent of <i>x</i>.</p> <h3>long double tanhl (long double x) [extern]</h3>
<p>The <b>tanhl()</b> function returns the hyperbolic tangent of <i>x</i>.</p> <h3>long double tanl (long double x) [extern]</h3>
<p>The <b>tanl()</b> function returns the tangent of <i>x</i>, measured in radians.</p> <h3>double trunc (double x) [extern]</h3>
<p>The <b>trunc()</b> function rounds <i>x</i> to the nearest integer not larger in absolute value.</p> <h3>float truncf (float x) [extern]</h3>
<p>The <b>truncf()</b> function rounds <i>x</i> to the nearest integer not larger in absolute value.</p> <h3>long double truncl (long double x) [extern]</h3>
<p>The <b>truncl()</b> function rounds <i>x</i> to the nearest integer not larger in absolute value.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for AVR-LibC from the source code.</p>
