---
title: "Float(3)"
name: "float"
section: "3"
letter: "f"
url: "/docs/linux/man/3-float/"
description: "Float – Floating-point arithmetic."
---

<p>Float – Floating-point arithmetic.</p> <h2>Module</h2>
<p>Module Float</p> <h2>Documentation</h2>
<p>Module <b>Float</b> <br/> : <b>sig end</b></p>

<p>Floating-point arithmetic.</p>
<p>OCaml's floating-point numbers follow the IEEE 754 standard, using double precision (64 bits) numbers. Floating-point operations never raise an exception on overflow, underflow, division by zero, etc. Instead, special IEEE numbers are returned as appropriate, such as <b>infinity</b> for <b>1.0 /. 0.0</b> , <b>neg_infinity</b> for <b>-1.0 /. 0.0</b> , and <b>nan</b> ('not a number') for <b>0.0 /. 0.0</b> . These special numbers then propagate through floating-point computations as expected: for instance, <b>1.0 /. infinity</b> is <b>0.0</b> , basic arithmetic operations ( <b>+.</b> , <b>-.</b> , <b>*.</b> , <b>/.</b> ) with <b>nan</b> as an argument return <b>nan</b> , ...</p>

<p><b>Since</b> 4.07</p>

<p><i>val zero</i> : <b>float</b></p>
<p>The floating point 0.</p>

<p><b>Since</b> 4.08</p>

<p><i>val one</i> : <b>float</b></p>
<p>The floating-point 1.</p>

<p><b>Since</b> 4.08</p>

<p><i>val minus_one</i> : <b>float</b></p>
<p>The floating-point -1.</p>

<p><b>Since</b> 4.08</p>

<p><i>val neg</i> : <b>float -&gt; float</b></p>
<p>Unary negation.</p>

<p><i>val add</i> : <b>float -&gt; float -&gt; float</b></p>
<p>Floating-point addition.</p>

<p><i>val sub</i> : <b>float -&gt; float -&gt; float</b></p>
<p>Floating-point subtraction.</p>

<p><i>val mul</i> : <b>float -&gt; float -&gt; float</b></p>
<p>Floating-point multiplication.</p>

<p><i>val div</i> : <b>float -&gt; float -&gt; float</b></p>
<p>Floating-point division.</p>

<p><i>val fma</i> : <b>float -&gt; float -&gt; float -&gt; float</b></p>

<p><b>fma x y z</b> returns <b>x * y + z</b> , with a best effort for computing this expression with a single rounding, using either hardware instructions (providing full IEEE compliance) or a software emulation.</p>
<p>On 64-bit Cygwin, 64-bit mingw-w64 and MSVC 2017 and earlier, this function may be emulated owing to known bugs on limitations on these platforms. Note: since software emulation of the fma is costly, make sure that you are using hardware fma support if performance matters.</p>

<p><b>Since</b> 4.08</p>

<p><i>val rem</i> : <b>float -&gt; float -&gt; float</b></p>

<p><b>rem a b</b> returns the remainder of <b>a</b> with respect to <b>b</b> . The returned value is <b>a -. n *. b</b> , where <b>n</b> is the quotient <b>a /. b</b> rounded towards zero to an integer.</p>

<p><i>val succ</i> : <b>float -&gt; float</b></p>

<p><b>succ x</b> returns the floating point number right after <b>x</b> i.e., the smallest floating-point number greater than <b>x</b> . See also <b>Float.next_after</b> .</p>

<p><b>Since</b> 4.08</p>

<p><i>val pred</i> : <b>float -&gt; float</b></p>

<p><b>pred x</b> returns the floating-point number right before <b>x</b> i.e., the greatest floating-point number smaller than <b>x</b> . See also <b>Float.next_after</b> .</p>

<p><b>Since</b> 4.08</p>

<p><i>val abs</i> : <b>float -&gt; float</b></p>

<p><b>abs f</b> returns the absolute value of <b>f</b> .</p>

<p><i>val infinity</i> : <b>float</b></p>
<p>Positive infinity.</p>

<p><i>val neg_infinity</i> : <b>float</b></p>
<p>Negative infinity.</p>

<p><i>val nan</i> : <b>float</b></p>
<p>A special floating-point value denoting the result of an undefined operation such as <b>0.0 /. 0.0</b> . Stands for 'not a number'. Any floating-point operation with <b>nan</b> as argument returns <b>nan</b> as result, unless otherwise specified in IEEE 754 standard. As for floating-point comparisons, <b>=</b> , <b>&lt;</b> , <b>&lt;=</b> , <b>&gt;</b> and <b>&gt;=</b> return <b>false</b> and <b>&lt;&gt;</b> returns <b>true</b> if one or both of their arguments is <b>nan</b> .</p>

<p><b>nan</b> is <b>quiet_nan</b> since 5.1; it was a signaling NaN before.</p>

<p><i>val signaling_nan</i> : <b>float</b></p>
<p>Signaling NaN. The corresponding signals do not raise OCaml exception, but the value can be useful for interoperability with C libraries.</p>

<p><b>Since</b> 5.1</p>

<p><i>val quiet_nan</i> : <b>float</b></p>
<p>Quiet NaN.</p>

<p><b>Since</b> 5.1</p>

<p><i>val pi</i> : <b>float</b></p>
<p>The constant pi.</p>

<p><i>val max_float</i> : <b>float</b></p>
<p>The largest positive finite value of type <b>float</b> .</p>

<p><i>val min_float</i> : <b>float</b></p>
<p>The smallest positive, non-zero, non-denormalized value of type <b>float</b> .</p>

<p><i>val epsilon</i> : <b>float</b></p>
<p>The difference between <b>1.0</b> and the smallest exactly representable floating-point number greater than <b>1.0</b> .</p>

<p><i>val is_finite</i> : <b>float -&gt; bool</b></p>

<p><b>is_finite x</b> is <b>true</b> if and only if <b>x</b> is finite i.e., not infinite and not <b>Float.nan</b> .</p>

<p><b>Since</b> 4.08</p>

<p><i>val is_infinite</i> : <b>float -&gt; bool</b></p>

<p><b>is_infinite x</b> is <b>true</b> if and only if <b>x</b> is <b>Float.infinity</b> or <b>Float.neg_infinity</b> .</p>

<p><b>Since</b> 4.08</p>

<p><i>val is_nan</i> : <b>float -&gt; bool</b></p>

<p><b>is_nan x</b> is <b>true</b> if and only if <b>x</b> is not a number (see <b>Float.nan</b> ).</p>

<p><b>Since</b> 4.08</p>

<p><i>val is_integer</i> : <b>float -&gt; bool</b></p>

<p><b>is_integer x</b> is <b>true</b> if and only if <b>x</b> is an integer.</p>

<p><b>Since</b> 4.08</p>

<p><i>val of_int</i> : <b>int -&gt; float</b></p>
<p>Convert an integer to floating-point.</p>

<p><i>val to_int</i> : <b>float -&gt; int</b></p>
<p>Truncate the given floating-point number to an integer. The result is unspecified if the argument is <b>nan</b> or falls outside the range of representable integers.</p>

<p><i>val of_string</i> : <b>string -&gt; float</b></p>
<p>Convert the given string to a float. The string is read in decimal (by default) or in hexadecimal (marked by <b>0x</b> or <b>0X</b> ). The format of decimal floating-point numbers is <b>[-] dd.ddd (e|E) [+|-] dd</b> , where <b>d</b> stands for a decimal digit. The format of hexadecimal floating-point numbers is <b>[-] 0(x|X) hh.hhh (p|P) [+|-] dd</b> , where <b>h</b> stands for an hexadecimal digit and <b>d</b> for a decimal digit. In both cases, at least one of the integer and fractional parts must be given; the exponent part is optional. The <b>_</b> (underscore) character can appear anywhere in the string and is ignored. Depending on the execution platforms, other representations of floating-point numbers can be accepted, but should not be relied upon.</p>

<p><b>Raises Failure</b> if the given string is not a valid representation of a float.</p>

<p><i>val of_string_opt</i> : <b>string -&gt; float option</b></p>
<p>Same as <b>of_string</b> , but returns <b>None</b> instead of raising.</p>

<p><i>val to_string</i> : <b>float -&gt; string</b></p>
<p>Return a string representation of a floating-point number.</p>
<p>This conversion can involve a loss of precision. For greater control over the manner in which the number is printed, see <b>Printf</b> .</p>
<p>This function is an alias for <b>string_of_float</b> .</p>

<p><i>type fpclass</i> = <b>fpclass</b> = <br/> | FP_normal (* Normal number, none of the below <br/> *) <br/> | FP_subnormal (* Number very close to 0.0, has reduced precision <br/> *) <br/> | FP_zero (* Number is 0.0 or -0.0 <br/> *) <br/> | FP_infinite (* Number is positive or negative infinity <br/> *) <br/> | FP_nan (* Not a number: result of an undefined operation <br/> *)</p>

<p>The five classes of floating-point numbers, as determined by the <b>Float.classify_float</b> function.</p>

<p><i>val classify_float</i> : <b>float -&gt; fpclass</b></p>
<p>Return the class of the given floating-point number: normal, subnormal, zero, infinite, or not a number.</p>

<p><i>val pow</i> : <b>float -&gt; float -&gt; float</b></p>
<p>Exponentiation.</p>

<p><i>val sqrt</i> : <b>float -&gt; float</b></p>
<p>Square root.</p>

<p><i>val cbrt</i> : <b>float -&gt; float</b></p>
<p>Cube root.</p>

<p><b>Since</b> 4.13</p>

<p><i>val exp</i> : <b>float -&gt; float</b></p>
<p>Exponential.</p>

<p><i>val exp2</i> : <b>float -&gt; float</b></p>
<p>Base 2 exponential function.</p>

<p><b>Since</b> 4.13</p>

<p><i>val log</i> : <b>float -&gt; float</b></p>
<p>Natural logarithm.</p>

<p><i>val log10</i> : <b>float -&gt; float</b></p>
<p>Base 10 logarithm.</p>

<p><i>val log2</i> : <b>float -&gt; float</b></p>
<p>Base 2 logarithm.</p>

<p><b>Since</b> 4.13</p>

<p><i>val expm1</i> : <b>float -&gt; float</b></p>

<p><b>expm1 x</b> computes <b>exp x -. 1.0</b> , giving numerically-accurate results even if <b>x</b> is close to <b>0.0</b> .</p>

<p><i>val log1p</i> : <b>float -&gt; float</b></p>

<p><b>log1p x</b> computes <b>log(1.0 +. x)</b> (natural logarithm), giving numerically-accurate results even if <b>x</b> is close to <b>0.0</b> .</p>

<p><i>val cos</i> : <b>float -&gt; float</b></p>
<p>Cosine. Argument is in radians.</p>

<p><i>val sin</i> : <b>float -&gt; float</b></p>
<p>Sine. Argument is in radians.</p>

<p><i>val tan</i> : <b>float -&gt; float</b></p>
<p>Tangent. Argument is in radians.</p>

<p><i>val acos</i> : <b>float -&gt; float</b></p>
<p>Arc cosine. The argument must fall within the range <b>[-1.0, 1.0]</b> . Result is in radians and is between <b>0.0</b> and <b>pi</b> .</p>

<p><i>val asin</i> : <b>float -&gt; float</b></p>
<p>Arc sine. The argument must fall within the range <b>[-1.0, 1.0]</b> . Result is in radians and is between <b>-pi/2</b> and <b>pi/2</b> .</p>

<p><i>val atan</i> : <b>float -&gt; float</b></p>
<p>Arc tangent. Result is in radians and is between <b>-pi/2</b> and <b>pi/2</b> .</p>

<p><i>val atan2</i> : <b>float -&gt; float -&gt; float</b></p>

<p><b>atan2 y x</b> returns the arc tangent of <b>y /. x</b> . The signs of <b>x</b> and <b>y</b> are used to determine the quadrant of the result. Result is in radians and is between <b>-pi</b> and <b>pi</b> .</p>

<p><i>val hypot</i> : <b>float -&gt; float -&gt; float</b></p>

<p><b>hypot x y</b> returns <b>sqrt(x *. x +. y *. y)</b> , that is, the length of the hypotenuse of a right-angled triangle with sides of length <b>x</b> and <b>y</b> , or, equivalently, the distance of the point <b>(x,y)</b> to origin. If one of <b>x</b> or <b>y</b> is infinite, returns <b>infinity</b> even if the other is <b>nan</b> .</p>

<p><i>val cosh</i> : <b>float -&gt; float</b></p>
<p>Hyperbolic cosine. Argument is in radians.</p>

<p><i>val sinh</i> : <b>float -&gt; float</b></p>
<p>Hyperbolic sine. Argument is in radians.</p>

<p><i>val tanh</i> : <b>float -&gt; float</b></p>
<p>Hyperbolic tangent. Argument is in radians.</p>

<p><i>val acosh</i> : <b>float -&gt; float</b></p>
<p>Hyperbolic arc cosine. The argument must fall within the range <b>[1.0, inf]</b> . Result is in radians and is between <b>0.0</b> and <b>inf</b> .</p>

<p><b>Since</b> 4.13</p>

<p><i>val asinh</i> : <b>float -&gt; float</b></p>
<p>Hyperbolic arc sine. The argument and result range over the entire real line. Result is in radians.</p>

<p><b>Since</b> 4.13</p>

<p><i>val atanh</i> : <b>float -&gt; float</b></p>
<p>Hyperbolic arc tangent. The argument must fall within the range <b>[-1.0, 1.0]</b> . Result is in radians and ranges over the entire real line.</p>

<p><b>Since</b> 4.13</p>

<p><i>val erf</i> : <b>float -&gt; float</b></p>
<p>Error function. The argument ranges over the entire real line. The result is always within <b>[-1.0, 1.0]</b> .</p>

<p><b>Since</b> 4.13</p>

<p><i>val erfc</i> : <b>float -&gt; float</b></p>
<p>Complementary error function ( <b>erfc x = 1 - erf x</b> ). The argument ranges over the entire real line. The result is always within <b>[0.0, 2.0]</b> .</p>

<p><b>Since</b> 4.13</p>

<p><i>val trunc</i> : <b>float -&gt; float</b></p>

<p><b>trunc x</b> rounds <b>x</b> to the nearest integer whose absolute value is less than or equal to <b>x</b> .</p>

<p><b>Since</b> 4.08</p>

<p><i>val round</i> : <b>float -&gt; float</b></p>

<p><b>round x</b> rounds <b>x</b> to the nearest integer with ties (fractional values of 0.5) rounded away from zero, regardless of the current rounding direction. If <b>x</b> is an integer, <b>+0.</b> , <b>-0.</b> , <b>nan</b> , or infinite, <b>x</b> itself is returned.</p>
<p>On 64-bit mingw-w64, this function may be emulated owing to a bug in the C runtime library (CRT) on this platform.</p>

<p><b>Since</b> 4.08</p>

<p><i>val ceil</i> : <b>float -&gt; float</b></p>
<p>Round above to an integer value. <b>ceil f</b> returns the least integer value greater than or equal to <b>f</b> . The result is returned as a float.</p>

<p><i>val floor</i> : <b>float -&gt; float</b></p>
<p>Round below to an integer value. <b>floor f</b> returns the greatest integer value less than or equal to <b>f</b> . The result is returned as a float.</p>

<p><i>val next_after</i> : <b>float -&gt; float -&gt; float</b></p>

<p><b>next_after x y</b> returns the next representable floating-point value following <b>x</b> in the direction of <b>y</b> . More precisely, if <b>y</b> is greater (resp. less) than <b>x</b> , it returns the smallest (resp. largest) representable number greater (resp. less) than <b>x</b> . If <b>x</b> equals <b>y</b> , the function returns <b>y</b> . If <b>x</b> or <b>y</b> is <b>nan</b> , a <b>nan</b> is returned. Note that <b>next_after max_float infinity = infinity</b> and that <b>next_after 0. infinity</b> is the smallest denormalized positive number. If <b>x</b> is the smallest denormalized positive number, <b>next_after x 0. = 0.</b></p>

<p><b>Since</b> 4.08</p>

<p><i>val copy_sign</i> : <b>float -&gt; float -&gt; float</b></p>

<p><b>copy_sign x y</b> returns a float whose absolute value is that of <b>x</b> and whose sign is that of <b>y</b> . If <b>x</b> is <b>nan</b> , returns <b>nan</b> . If <b>y</b> is <b>nan</b> , returns either <b>x</b> or <b>-. x</b> , but it is not specified which.</p>

<p><i>val sign_bit</i> : <b>float -&gt; bool</b></p>

<p><b>sign_bit x</b> is <b>true</b> if and only if the sign bit of <b>x</b> is set. For example <b>sign_bit 1.</b> and <b>signbit 0.</b> are <b>false</b> while <b>sign_bit (-1.)</b> and <b>sign_bit (-0.)</b> are <b>true</b> .</p>

<p><b>Since</b> 4.08</p>

<p><i>val frexp</i> : <b>float -&gt; float * int</b></p>

<p><b>frexp f</b> returns the pair of the significant and the exponent of <b>f</b> . When <b>f</b> is zero, the significant <b>x</b> and the exponent <b>n</b> of <b>f</b> are equal to zero. When <b>f</b> is non-zero, they are defined by <b>f = x *. 2 ** n</b> and <b>0.5 &lt;= x &lt; 1.0</b> .</p>

<p><i>val ldexp</i> : <b>float -&gt; int -&gt; float</b></p>

<p><b>ldexp x n</b> returns <b>x *. 2 ** n</b> .</p>

<p><i>val modf</i> : <b>float -&gt; float * float</b></p>

<p><b>modf f</b> returns the pair of the fractional and integral part of <b>f</b> .</p>

<p><i>type t</i> = <b>float</b></p>

<p>An alias for the type of floating-point numbers.</p>

<p><i>val compare</i> : <b>t -&gt; t -&gt; int</b></p>

<p><b>compare x y</b> returns <b>0</b> if <b>x</b> is equal to <b>y</b> , a negative integer if <b>x</b> is less than <b>y</b> , and a positive integer if <b>x</b> is greater than <b>y</b> . <b>compare</b> treats <b>nan</b> as equal to itself and less than any other float value. This treatment of <b>nan</b> ensures that <b>compare</b> defines a total ordering relation.</p>

<p><i>val equal</i> : <b>t -&gt; t -&gt; bool</b></p>
<p>The equal function for floating-point numbers, compared using <b>Float.compare</b> .</p>

<p><i>val min</i> : <b>t -&gt; t -&gt; t</b></p>

<p><b>min x y</b> returns the minimum of <b>x</b> and <b>y</b> . It returns <b>nan</b> when <b>x</b> or <b>y</b> is <b>nan</b> . Moreover <b>min (-0.) (+0.) = -0.</b></p>

<p><b>Since</b> 4.08</p>

<p><i>val max</i> : <b>float -&gt; float -&gt; float</b></p>

<p><b>max x y</b> returns the maximum of <b>x</b> and <b>y</b> . It returns <b>nan</b> when <b>x</b> or <b>y</b> is <b>nan</b> . Moreover <b>max (-0.) (+0.) = +0.</b></p>

<p><b>Since</b> 4.08</p>

<p><i>val min_max</i> : <b>float -&gt; float -&gt; float * float</b></p>

<p><b>min_max x y</b> is <b>(min x y, max x y)</b> , just more efficient.</p>

<p><b>Since</b> 4.08</p>

<p><i>val min_num</i> : <b>t -&gt; t -&gt; t</b></p>

<p><b>min_num x y</b> returns the minimum of <b>x</b> and <b>y</b> treating <b>nan</b> as missing values. If both <b>x</b> and <b>y</b> are <b>nan</b> , <b>nan</b> is returned. Moreover <b>min_num (-0.) (+0.) = -0.</b></p>

<p><b>Since</b> 4.08</p>

<p><i>val max_num</i> : <b>t -&gt; t -&gt; t</b></p>

<p><b>max_num x y</b> returns the maximum of <b>x</b> and <b>y</b> treating <b>nan</b> as missing values. If both <b>x</b> and <b>y</b> are <b>nan</b> <b>nan</b> is returned. Moreover <b>max_num (-0.) (+0.) = +0.</b></p>

<p><b>Since</b> 4.08</p>

<p><i>val min_max_num</i> : <b>float -&gt; float -&gt; float * float</b></p>

<p><b>min_max_num x y</b> is <b>(min_num x y, max_num x y)</b> , just more efficient. Note that in particular <b>min_max_num x nan = (x, x)</b> and <b>min_max_num nan y = (y, y)</b> .</p>

<p><b>Since</b> 4.08</p>

<p><i>val seeded_hash</i> : <b>int -&gt; t -&gt; int</b></p>
<p>A seeded hash function for floats, with the same output value as <b>Hashtbl.seeded_hash</b> . This function allows this module to be passed as argument to the functor <b>Hashtbl.MakeSeeded</b> .</p>

<p><b>Since</b> 5.1</p>

<p><i>val hash</i> : <b>t -&gt; int</b></p>
<p>An unseeded hash function for floats, with the same output value as <b>Hashtbl.hash</b> . This function allows this module to be passed as argument to the functor <b>Hashtbl.Make</b> .</p>

<p><i>module Array :</i> <b>sig end</b></p>

<p>Float arrays with packed representation.</p>

<p><i>module ArrayLabels :</i> <b>sig end</b></p>

<p>Float arrays with packed representation (labeled functions).</p>
