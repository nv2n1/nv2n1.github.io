---
title: "Stdlib(3)"
name: "stdlib"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stdlib/"
description: "Stdlib – The OCaml Standard library."
---

<p>Stdlib – The OCaml Standard library.</p> <h2>Module</h2>
<p>Module Stdlib</p> <h2>Documentation</h2>
<p>Module <b>Stdlib</b> <br/> : <b>sig end</b></p>

<p>The OCaml Standard library.</p>
<p>This module is automatically opened at the beginning of each compilation. All components of this module can therefore be referred by their short name, without prefixing them by <b>Stdlib</b> .</p>
<p>In particular, it provides the basic operations over the built-in types (numbers, booleans, byte sequences, strings, exceptions, references, lists, arrays, input-output channels, ...) and the <b>modules</b> .</p>

 <h3>Exceptions</h3>
<p><i>val raise</i> : <b>exn -&gt; 'a</b></p>
<p>Raise the given exception value</p>

<p><i>val raise_notrace</i> : <b>exn -&gt; 'a</b></p>
<p>A faster version <b>raise</b> which does not record the backtrace.</p>

<p><b>Since</b> 4.02</p>

<p><i>val invalid_arg</i> : <b>string -&gt; 'a</b></p>
<p>Raise exception <b>Invalid_argument</b> with the given string.</p>

<p><i>val failwith</i> : <b>string -&gt; 'a</b></p>
<p>Raise exception <b>Failure</b> with the given string.</p>

<p><i>exception Exit</i></p>

<p>The <b>Exit</b> exception is not raised by any library function. It is provided for use in your programs.</p>

<p><i>exception Match_failure</i> <b>of</b> <b>(string * int * int)</b></p>

<p>Exception raised when none of the cases of a pattern-matching apply. The arguments are the location of the match keyword in the source code (file name, line number, column number).</p>

<p><i>exception Assert_failure</i> <b>of</b> <b>(string * int * int)</b></p>

<p>Exception raised when an assertion fails. The arguments are the location of the assert keyword in the source code (file name, line number, column number).</p>

<p><i>exception Invalid_argument</i> <b>of</b> <b>string</b></p>

<p>Exception raised by library functions to signal that the given arguments do not make sense. The string gives some information to the programmer. As a general rule, this exception should not be caught, it denotes a programming error and the code should be modified not to trigger it.</p>

<p><i>exception Failure</i> <b>of</b> <b>string</b></p>

<p>Exception raised by library functions to signal that they are undefined on the given arguments. The string is meant to give some information to the programmer; you must not pattern match on the string literal because it may change in future versions (use Failure _ instead).</p>

<p><i>exception Not_found</i></p>

<p>Exception raised by search functions when the desired object could not be found.</p>

<p><i>exception Out_of_memory</i></p>

<p>Exception raised by the garbage collector when there is insufficient memory to complete the computation. (Not reliable for allocations on the minor heap.)</p>

<p><i>exception Stack_overflow</i></p>

<p>Exception raised by the bytecode interpreter when the evaluation stack reaches its maximal size. This often indicates infinite or excessively deep recursion in the user's program.</p>
<p>Before 4.10, it was not fully implemented by the native-code compiler.</p>

<p><i>exception Sys_error</i> <b>of</b> <b>string</b></p>

<p>Exception raised by the input/output functions to report an operating system error. The string is meant to give some information to the programmer; you must not pattern match on the string literal because it may change in future versions (use Sys_error _ instead).</p>

<p><i>exception End_of_file</i></p>

<p>Exception raised by input functions to signal that the end of file has been reached.</p>

<p><i>exception Division_by_zero</i></p>

<p>Exception raised by integer division and remainder operations when their second argument is zero.</p>

<p><i>exception Sys_blocked_io</i></p>

<p>A special case of Sys_error raised when no I/O is possible on a non-blocking I/O channel.</p>

<p><i>exception Undefined_recursive_module</i> <b>of</b> <b>(string * int * int)</b></p>

<p>Exception raised when an ill-founded recursive module definition is evaluated. The arguments are the location of the definition in the source code (file name, line number, column number).</p>

 <h3>Comparisons</h3>
<p><i>val (=)</i> : <b>'a -&gt; 'a -&gt; bool</b></p>
<p>Alias of <b>Repr.equal</b> Left-associative operator, see <b>Ocaml_operators</b> for more information.</p>

<p><i>val (&lt;&gt;)</i> : <b>'a -&gt; 'a -&gt; bool</b></p>
<p>Negation of <b>Repr.equal</b> . Left-associative operator, see <b>Ocaml_operators</b> for more information.</p>

<p><i>val (&lt;)</i> : <b>'a -&gt; 'a -&gt; bool</b></p>
<p>See <b>(&gt;=)</b> . Left-associative operator, see <b>Ocaml_operators</b> for more information.</p>

<p><i>val (&gt;)</i> : <b>'a -&gt; 'a -&gt; bool</b></p>
<p>See <b>(&gt;=)</b> . Left-associative operator, see <b>Ocaml_operators</b> for more information.</p>

<p><i>val (&lt;=)</i> : <b>'a -&gt; 'a -&gt; bool</b></p>
<p>See <b>(&gt;=)</b> . Left-associative operator, see <b>Ocaml_operators</b> for more information.</p>

<p><i>val (&gt;=)</i> : <b>'a -&gt; 'a -&gt; bool</b></p>
<p>Structural ordering functions. These functions coincide with the usual orderings over integers, characters, strings, byte sequences and floating-point numbers, and extend them to a total ordering over all types. The ordering is compatible with <b>Repr.equal</b> . As in the case of <b>Repr.equal</b> , mutable structures are compared by contents. Comparison between functional values raises <b>Invalid_argument</b> . Comparison between cyclic structures may not terminate. Left-associative operator, see <b>Ocaml_operators</b> for more information.</p>

<p><i>val compare</i> : <b>'a -&gt; 'a -&gt; int</b></p>
<p>Alias of <b>Repr.compare</b> .</p>

<p><i>val min</i> : <b>'a -&gt; 'a -&gt; 'a</b></p>
<p>Alias of <b>Repr.min</b> .</p>

<p><i>val max</i> : <b>'a -&gt; 'a -&gt; 'a</b></p>
<p>Alias of <b>Repr.max</b> .</p>

<p><i>val (==)</i> : <b>'a -&gt; 'a -&gt; bool</b></p>
<p>Alias of <b>Repr.phys_equal</b> . Left-associative operator, see <b>Ocaml_operators</b> for more information.</p>

<p><i>val (!=)</i> : <b>'a -&gt; 'a -&gt; bool</b></p>
<p>Negation of <b>Repr.phys_equal</b> . Left-associative operator, see <b>Ocaml_operators</b> for more information.</p>

 <h3>Boolean operations</h3>
<p><i>val not</i> : <b>bool -&gt; bool</b></p>
<p>The boolean negation.</p>

<p><i>val (&amp;&amp;)</i> : <b>bool -&gt; bool -&gt; bool</b></p>
<p>The boolean 'and'. Evaluation is sequential, left-to-right: in <b>e1 &amp;&amp; e2</b> , <b>e1</b> is evaluated first, and if it returns <b>false</b> , <b>e2</b> is not evaluated at all. Right-associative operator, see <b>Ocaml_operators</b> for more information.</p>

<p><i>val (||)</i> : <b>bool -&gt; bool -&gt; bool</b></p>
<p>The boolean 'or'. Evaluation is sequential, left-to-right: in <b>e1 || e2</b> , <b>e1</b> is evaluated first, and if it returns <b>true</b> , <b>e2</b> is not evaluated at all. Right-associative operator, see <b>Ocaml_operators</b> for more information.</p>

 <h3>Debugging</h3>
<p><i>val __LOC__</i> : <b>string</b></p>

<p><b>__LOC__</b> returns the location at which this expression appears in the file currently being parsed by the compiler, with the standard error format of OCaml: &quot;File %S, line %d, characters %d-%d&quot;.</p>

<p><b>Since</b> 4.02</p>

<p><i>val __FILE__</i> : <b>string</b></p>

<p><b>__FILE__</b> returns the name of the file currently being parsed by the compiler.</p>

<p><b>Since</b> 4.02</p>

<p><i>val __LINE__</i> : <b>int</b></p>

<p><b>__LINE__</b> returns the line number at which this expression appears in the file currently being parsed by the compiler.</p>

<p><b>Since</b> 4.02</p>

<p><i>val __MODULE__</i> : <b>string</b></p>

<p><b>__MODULE__</b> returns the module name of the file being parsed by the compiler.</p>

<p><b>Since</b> 4.02</p>

<p><i>val __POS__</i> : <b>string * int * int * int</b></p>

<p><b>__POS__</b> returns a tuple <b>(file,lnum,cnum,enum)</b> , corresponding to the location at which this expression appears in the file currently being parsed by the compiler. <b>file</b> is the current filename, <b>lnum</b> the line number, <b>cnum</b> the character position in the line and <b>enum</b> the last character position in the line.</p>

<p><b>Since</b> 4.02</p>

<p><i>val __FUNCTION__</i> : <b>string</b></p>

<p><b>__FUNCTION__</b> returns the name of the current function or method, including any enclosing modules or classes.</p>

<p><b>Since</b> 4.12</p>

<p><i>val __LOC_OF__</i> : <b>'a -&gt; string * 'a</b></p>

<p><b>__LOC_OF__ expr</b> returns a pair <b>(loc, expr)</b> where <b>loc</b> is the location of <b>expr</b> in the file currently being parsed by the compiler, with the standard error format of OCaml: &quot;File %S, line %d, characters %d-%d&quot;.</p>

<p><b>Since</b> 4.02</p>

<p><i>val __LINE_OF__</i> : <b>'a -&gt; int * 'a</b></p>

<p><b>__LINE_OF__ expr</b> returns a pair <b>(line, expr)</b> , where <b>line</b> is the line number at which the expression <b>expr</b> appears in the file currently being parsed by the compiler.</p>

<p><b>Since</b> 4.02</p>

<p><i>val __POS_OF__</i> : <b>'a -&gt; (string * int * int * int) * 'a</b></p>

<p><b>__POS_OF__ expr</b> returns a pair <b>(loc,expr)</b> , where <b>loc</b> is a tuple <b>(file,lnum,cnum,enum)</b> corresponding to the location at which the expression <b>expr</b> appears in the file currently being parsed by the compiler. <b>file</b> is the current filename, <b>lnum</b> the line number, <b>cnum</b> the character position in the line and <b>enum</b> the last character position in the line.</p>

<p><b>Since</b> 4.02</p>

 <h3>Composition operators</h3>
<p><i>val (|&gt;)</i> : <b>'a -&gt; ('a -&gt; 'b) -&gt; 'b</b></p>
<p>Reverse-application operator: <b>x |&gt; f |&gt; g</b> is exactly equivalent to <b>g (f (x))</b> . Left-associative operator, see <b>Ocaml_operators</b> for more information.</p>

<p><b>Since</b> 4.01</p>

<p><i>val (@@)</i> : <b>('a -&gt; 'b) -&gt; 'a -&gt; 'b</b></p>
<p>Application operator: <b>g @@ f @@ x</b> is exactly equivalent to <b>g (f (x))</b> . Right-associative operator, see <b>Ocaml_operators</b> for more information.</p>

<p><b>Since</b> 4.01</p>

 <h3>Integer arithmetic</h3>
<p>Integers are <b>Sys.int_size</b> bits wide. All operations are taken modulo 2^ <b>Sys.int_size</b> . They do not fail on overflow.</p>
<p><i>val (~-)</i> : <b>int -&gt; int</b></p>
<p>Unary negation. You can also write <b>- e</b> instead of <b>~- e</b> . Unary operator, see <b>Ocaml_operators</b> for more information.</p>

<p><i>val (~+)</i> : <b>int -&gt; int</b></p>
<p>Unary addition. You can also write <b>+ e</b> instead of <b>~+ e</b> . Unary operator, see <b>Ocaml_operators</b> for more information.</p>

<p><b>Since</b> 3.12</p>

<p><i>val succ</i> : <b>int -&gt; int</b></p>

<p><b>succ x</b> is <b>x + 1</b> .</p>

<p><i>val pred</i> : <b>int -&gt; int</b></p>

<p><b>pred x</b> is <b>x - 1</b> .</p>

<p><i>val (+)</i> : <b>int -&gt; int -&gt; int</b></p>
<p>Integer addition. Left-associative operator, see <b>Ocaml_operators</b> for more information.</p>

<p><i>val (-)</i> : <b>int -&gt; int -&gt; int</b></p>
<p>Integer subtraction. Left-associative operator, , see <b>Ocaml_operators</b> for more information.</p>

<p><i>val ( * )</i> : <b>int -&gt; int -&gt; int</b></p>
<p>Integer multiplication. Left-associative operator, see <b>Ocaml_operators</b> for more information.</p>

<p><i>val (/)</i> : <b>int -&gt; int -&gt; int</b></p>
<p>Integer division. Integer division rounds the real quotient of its arguments towards zero. More precisely, if <b>x &gt;= 0</b> and <b>y &gt; 0</b> , <b>x / y</b> is the greatest integer less than or equal to the real quotient of <b>x</b> by <b>y</b> . Moreover, <b>(- x) / y = x / (- y) = - (x / y)</b> . Left-associative operator, see <b>Ocaml_operators</b> for more information.</p>

<p><b>Raises Division_by_zero</b> if the second argument is 0.</p>

<p><i>val (mod)</i> : <b>int -&gt; int -&gt; int</b></p>
<p>Integer remainder. If <b>y</b> is not zero, the result of <b>x mod y</b> satisfies the following properties: <b>x = (x / y) * y + x mod y</b> and <b>abs(x mod y) &lt;= abs(y) - 1</b> . If <b>y = 0</b> , <b>x mod y</b> raises <b>Division_by_zero</b> . Note that <b>x mod y</b> is negative only if <b>x &lt; 0</b> . Left-associative operator, see <b>Ocaml_operators</b> for more information.</p>

<p><b>Raises Division_by_zero</b> if <b>y</b> is zero.</p>

<p><i>val abs</i> : <b>int -&gt; int</b></p>

<p><b>abs x</b> is the absolute value of <b>x</b> . On <b>min_int</b> this is <b>min_int</b> itself and thus remains negative.</p>

<p><i>val max_int</i> : <b>int</b></p>
<p>The greatest representable integer.</p>

<p><i>val min_int</i> : <b>int</b></p>
<p>The smallest representable integer.</p>

 <h3>Bitwise operations</h3>
<p><i>val (land)</i> : <b>int -&gt; int -&gt; int</b></p>
<p>Bitwise logical and. Left-associative operator, see <b>Ocaml_operators</b> for more information.</p>

<p><i>val (lor)</i> : <b>int -&gt; int -&gt; int</b></p>
<p>Bitwise logical or. Left-associative operator, see <b>Ocaml_operators</b> for more information.</p>

<p><i>val (lxor)</i> : <b>int -&gt; int -&gt; int</b></p>
<p>Bitwise logical exclusive or. Left-associative operator, see <b>Ocaml_operators</b> for more information.</p>

<p><i>val lnot</i> : <b>int -&gt; int</b></p>
<p>Bitwise logical negation.</p>

<p><i>val (lsl)</i> : <b>int -&gt; int -&gt; int</b></p>

<p><b>n lsl m</b> shifts <b>n</b> to the left by <b>m</b> bits. The result is unspecified if <b>m &lt; 0</b> or <b>m &gt; Sys.int_size</b> . Right-associative operator, see <b>Ocaml_operators</b> for more information.</p>

<p><i>val (lsr)</i> : <b>int -&gt; int -&gt; int</b></p>

<p><b>n lsr m</b> shifts <b>n</b> to the right by <b>m</b> bits. This is a logical shift: zeroes are inserted regardless of the sign of <b>n</b> . The result is unspecified if <b>m &lt; 0</b> or <b>m &gt; Sys.int_size</b> . Right-associative operator, see <b>Ocaml_operators</b> for more information.</p>

<p><i>val (asr)</i> : <b>int -&gt; int -&gt; int</b></p>

<p><b>n asr m</b> shifts <b>n</b> to the right by <b>m</b> bits. This is an arithmetic shift: the sign bit of <b>n</b> is replicated. The result is unspecified if <b>m &lt; 0</b> or <b>m &gt; Sys.int_size</b> . Right-associative operator, see <b>Ocaml_operators</b> for more information.</p>

 <h3>Floating-point arithmetic</h3>
<p>OCaml's floating-point numbers follow the IEEE 754 standard, using double precision (64 bits) numbers. Floating-point operations never raise an exception on overflow, underflow, division by zero, etc. Instead, special IEEE numbers are returned as appropriate, such as <b>infinity</b> for <b>1.0 /. 0.0</b> , <b>neg_infinity</b> for <b>-1.0 /. 0.0</b> , and <b>nan</b> ('not a number') for <b>0.0 /. 0.0</b> . These special numbers then propagate through floating-point computations as expected: for instance, <b>1.0 /. infinity</b> is <b>0.0</b> , basic arithmetic operations ( <b>+.</b> , <b>-.</b> , <b>*.</b> , <b>/.</b> ) with <b>nan</b> as an argument return <b>nan</b> , ...</p>
<p><i>val (~-.)</i> : <b>float -&gt; float</b></p>
<p>Unary negation. You can also write <b>-. e</b> instead of <b>~-. e</b> . Unary operator, see <b>Ocaml_operators</b> for more information.</p>

<p><i>val (~+.)</i> : <b>float -&gt; float</b></p>
<p>Unary addition. You can also write <b>+. e</b> instead of <b>~+. e</b> . Unary operator, see <b>Ocaml_operators</b> for more information.</p>

<p><b>Since</b> 3.12</p>

<p><i>val (+.)</i> : <b>float -&gt; float -&gt; float</b></p>
<p>Floating-point addition. Left-associative operator, see <b>Ocaml_operators</b> for more information.</p>

<p><i>val (-.)</i> : <b>float -&gt; float -&gt; float</b></p>
<p>Floating-point subtraction. Left-associative operator, see <b>Ocaml_operators</b> for more information.</p>

<p><i>val ( *. )</i> : <b>float -&gt; float -&gt; float</b></p>
<p>Floating-point multiplication. Left-associative operator, see <b>Ocaml_operators</b> for more information.</p>

<p><i>val (/.)</i> : <b>float -&gt; float -&gt; float</b></p>
<p>Floating-point division. Left-associative operator, see <b>Ocaml_operators</b> for more information.</p>

<p><i>val ( ** )</i> : <b>float -&gt; float -&gt; float</b></p>
<p>Exponentiation. Right-associative operator, see <b>Ocaml_operators</b> for more information.</p>

<p><i>val sqrt</i> : <b>float -&gt; float</b></p>
<p>Square root.</p>

<p><i>val exp</i> : <b>float -&gt; float</b></p>
<p>Exponential.</p>

<p><i>val log</i> : <b>float -&gt; float</b></p>
<p>Natural logarithm.</p>

<p><i>val log10</i> : <b>float -&gt; float</b></p>
<p>Base 10 logarithm.</p>

<p><i>val expm1</i> : <b>float -&gt; float</b></p>

<p><b>expm1 x</b> computes <b>exp x -. 1.0</b> , giving numerically-accurate results even if <b>x</b> is close to <b>0.0</b> .</p>

<p><b>Since</b> 3.12</p>

<p><i>val log1p</i> : <b>float -&gt; float</b></p>

<p><b>log1p x</b> computes <b>log(1.0 +. x)</b> (natural logarithm), giving numerically-accurate results even if <b>x</b> is close to <b>0.0</b> .</p>

<p><b>Since</b> 3.12</p>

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

<p><b>hypot x y</b> returns <b>sqrt(x *. x + y *. y)</b> , that is, the length of the hypotenuse of a right-angled triangle with sides of length <b>x</b> and <b>y</b> , or, equivalently, the distance of the point <b>(x,y)</b> to origin. If one of <b>x</b> or <b>y</b> is infinite, returns <b>infinity</b> even if the other is <b>nan</b> .</p>

<p><b>Since</b> 4.00</p>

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

<p><i>val ceil</i> : <b>float -&gt; float</b></p>
<p>Round above to an integer value. <b>ceil f</b> returns the least integer value greater than or equal to <b>f</b> . The result is returned as a float.</p>

<p><i>val floor</i> : <b>float -&gt; float</b></p>
<p>Round below to an integer value. <b>floor f</b> returns the greatest integer value less than or equal to <b>f</b> . The result is returned as a float.</p>

<p><i>val abs_float</i> : <b>float -&gt; float</b></p>

<p><b>abs_float f</b> returns the absolute value of <b>f</b> .</p>

<p><i>val copysign</i> : <b>float -&gt; float -&gt; float</b></p>

<p><b>copysign x y</b> returns a float whose absolute value is that of <b>x</b> and whose sign is that of <b>y</b> . If <b>x</b> is <b>nan</b> , returns <b>nan</b> . If <b>y</b> is <b>nan</b> , returns either <b>x</b> or <b>-. x</b> , but it is not specified which.</p>

<p><b>Since</b> 4.00</p>

<p><i>val mod_float</i> : <b>float -&gt; float -&gt; float</b></p>

<p><b>mod_float a b</b> returns the remainder of <b>a</b> with respect to <b>b</b> . The returned value is <b>a -. n *. b</b> , where <b>n</b> is the quotient <b>a /. b</b> rounded towards zero to an integer.</p>

<p><i>val frexp</i> : <b>float -&gt; float * int</b></p>

<p><b>frexp f</b> returns the pair of the significant and the exponent of <b>f</b> . When <b>f</b> is zero, the significant <b>x</b> and the exponent <b>n</b> of <b>f</b> are equal to zero. When <b>f</b> is non-zero, they are defined by <b>f = x *. 2 ** n</b> and <b>0.5 &lt;= x &lt; 1.0</b> .</p>

<p><i>val ldexp</i> : <b>float -&gt; int -&gt; float</b></p>

<p><b>ldexp x n</b> returns <b>x *. 2 ** n</b> .</p>

<p><i>val modf</i> : <b>float -&gt; float * float</b></p>

<p><b>modf f</b> returns the pair of the fractional and integral part of <b>f</b> .</p>

<p><i>val float</i> : <b>int -&gt; float</b></p>
<p>Same as <b>float_of_int</b> .</p>

<p><i>val float_of_int</i> : <b>int -&gt; float</b></p>
<p>Convert an integer to floating-point.</p>

<p><i>val truncate</i> : <b>float -&gt; int</b></p>
<p>Same as <b>int_of_float</b> .</p>

<p><i>val int_of_float</i> : <b>float -&gt; int</b></p>
<p>Truncate the given floating-point number to an integer. The result is unspecified if the argument is <b>nan</b> or falls outside the range of representable integers.</p>

<p><i>val infinity</i> : <b>float</b></p>
<p>Positive infinity.</p>

<p><i>val neg_infinity</i> : <b>float</b></p>
<p>Negative infinity.</p>

<p><i>val nan</i> : <b>float</b></p>
<p>A special floating-point value denoting the result of an undefined operation such as <b>0.0 /. 0.0</b> . Stands for 'not a number'. Any floating-point operation with <b>nan</b> as argument returns <b>nan</b> as result, unless otherwise specified in IEEE 754 standard. As for floating-point comparisons, <b>=</b> , <b>&lt;</b> , <b>&lt;=</b> , <b>&gt;</b> and <b>&gt;=</b> return <b>false</b> and <b>&lt;&gt;</b> returns <b>true</b> if one or both of their arguments is <b>nan</b> .</p>

<p><b>nan</b> is a quiet NaN since 5.1; it was a signaling NaN before.</p>

<p><i>val max_float</i> : <b>float</b></p>
<p>The largest positive finite value of type <b>float</b> .</p>

<p><i>val min_float</i> : <b>float</b></p>
<p>The smallest positive, non-zero, non-denormalized value of type <b>float</b> .</p>

<p><i>val epsilon_float</i> : <b>float</b></p>
<p>The difference between <b>1.0</b> and the smallest exactly representable floating-point number greater than <b>1.0</b> .</p>

<p><i>type fpclass</i> = <br/> | FP_normal (* Normal number, none of the below <br/> *) <br/> | FP_subnormal (* Number very close to 0.0, has reduced precision <br/> *) <br/> | FP_zero (* Number is 0.0 or -0.0 <br/> *) <br/> | FP_infinite (* Number is positive or negative infinity <br/> *) <br/> | FP_nan (* Not a number: result of an undefined operation <br/> *)</p>

<p>The five classes of floating-point numbers, as determined by the <b>classify_float</b> function.</p>

<p><i>val classify_float</i> : <b>float -&gt; fpclass</b></p>
<p>Return the class of the given floating-point number: normal, subnormal, zero, infinite, or not a number.</p>

 <h3>String operations</h3>
<p>More string operations are provided in module <b>String</b> .</p>
<p><i>val (^)</i> : <b>string -&gt; string -&gt; string</b></p>
<p>String concatenation. Right-associative operator, see <b>Ocaml_operators</b> for more information.</p>

<p><b>Raises Invalid_argument</b> if the result is longer then than <b>Sys.max_string_length</b> bytes.</p>

 <h3>Character operations</h3>
<p>More character operations are provided in module <b>Char</b> .</p>
<p><i>val int_of_char</i> : <b>char -&gt; int</b></p>
<p>Return the ASCII code of the argument.</p>

<p><i>val char_of_int</i> : <b>int -&gt; char</b></p>
<p>Return the character with the given ASCII code.</p>

<p><b>Raises Invalid_argument</b> if the argument is outside the range 0--255.</p>

 <h3>Unit operations</h3>
<p><i>val ignore</i> : <b>'a -&gt; unit</b></p>
<p>Discard the value of its argument and return <b>()</b> . For instance, <b>ignore(f x)</b> discards the result of the side-effecting function <b>f</b> . It is equivalent to <b>f x; ()</b> , except that the latter may generate a compiler warning; writing <b>ignore(f x)</b> instead avoids the warning.</p>

 <h3>String conversion functions</h3>
<p><i>val string_of_bool</i> : <b>bool -&gt; string</b></p>
<p>Return the string representation of a boolean. As the returned values may be shared, the user should not modify them directly.</p>

<p><i>val bool_of_string_opt</i> : <b>string -&gt; bool option</b></p>
<p>Convert the given string to a boolean.</p>
<p>Return <b>None</b> if the string is not <b>&quot;true&quot;</b> or <b>&quot;false&quot;</b> .</p>

<p><b>Since</b> 4.05</p>

<p><i>val bool_of_string</i> : <b>string -&gt; bool</b></p>
<p>Same as <b>bool_of_string_opt</b> , but raise <b>Invalid_argument &quot;bool_of_string&quot;</b> instead of returning <b>None</b> .</p>

<p><i>val string_of_int</i> : <b>int -&gt; string</b></p>
<p>Return the string representation of an integer, in decimal.</p>

<p><i>val int_of_string_opt</i> : <b>string -&gt; int option</b></p>
<p>Convert the given string to an integer. The string is read in decimal (by default, or if the string begins with <b>0u</b> ), in hexadecimal (if it begins with <b>0x</b> or <b>0X</b> ), in octal (if it begins with <b>0o</b> or <b>0O</b> ), or in binary (if it begins with <b>0b</b> or <b>0B</b> ).</p>
<p>The <b>0u</b> prefix reads the input as an unsigned integer in the range <b>[0, 2*max_int+1]</b> . If the input exceeds <b>max_int</b> it is converted to the signed integer <b>min_int + input - max_int - 1</b> .</p>
<p>The <b>_</b> (underscore) character can appear anywhere in the string and is ignored.</p>
<p>Return <b>None</b> if the given string is not a valid representation of an integer, or if the integer represented exceeds the range of integers representable in type <b>int</b> .</p>

<p><b>Since</b> 4.05</p>

<p><i>val int_of_string</i> : <b>string -&gt; int</b></p>
<p>Same as <b>int_of_string_opt</b> , but raise <b>Failure &quot;int_of_string&quot;</b> instead of returning <b>None</b> .</p>

<p><i>val string_of_float</i> : <b>float -&gt; string</b></p>
<p>Return a string representation of a floating-point number.</p>
<p>This conversion can involve a loss of precision. For greater control over the manner in which the number is printed, see <b>Printf</b> .</p>

<p><i>val float_of_string_opt</i> : <b>string -&gt; float option</b></p>
<p>Convert the given string to a float. The string is read in decimal (by default) or in hexadecimal (marked by <b>0x</b> or <b>0X</b> ).</p>
<p>The format of decimal floating-point numbers is <b>[-] dd.ddd (e|E) [+|-] dd</b> , where <b>d</b> stands for a decimal digit.</p>
<p>The format of hexadecimal floating-point numbers is <b>[-] 0(x|X) hh.hhh (p|P) [+|-] dd</b> , where <b>h</b> stands for an hexadecimal digit and <b>d</b> for a decimal digit.</p>
<p>In both cases, at least one of the integer and fractional parts must be given; the exponent part is optional.</p>
<p>The <b>_</b> (underscore) character can appear anywhere in the string and is ignored.</p>
<p>Depending on the execution platforms, other representations of floating-point numbers can be accepted, but should not be relied upon.</p>
<p>Return <b>None</b> if the given string is not a valid representation of a float.</p>

<p><b>Since</b> 4.05</p>

<p><i>val float_of_string</i> : <b>string -&gt; float</b></p>
<p>Same as <b>float_of_string_opt</b> , but raise <b>Failure &quot;float_of_string&quot;</b> instead of returning <b>None</b> .</p>

 <h3>Pair operations</h3>
<p><i>val fst</i> : <b>'a * 'b -&gt; 'a</b></p>
<p>Return the first component of a pair.</p>

<p><i>val snd</i> : <b>'a * 'b -&gt; 'b</b></p>
<p>Return the second component of a pair.</p>

 <h3>List operations</h3>
<p>More list operations are provided in module <b>List</b> .</p>
<p><i>val (@)</i> : <b>'a list -&gt; 'a list -&gt; 'a list</b></p>

<p><b>l0 @ l1</b> appends <b>l1</b> to <b>l0</b> . Same function as <b>List.append</b> . Right-associative operator, see <b>Ocaml_operators</b> for more information.</p>

<p><b>Since</b> 5.1 this function is tail-recursive.</p>

 <h3>Input/output</h3>
<p>Note: all input/output functions can raise <b>Sys_error</b> when the system calls they invoke fail.</p>
<p><i>type in_channel</i></p>

<p>The type of input channel.</p>

<p><i>type out_channel</i></p>

<p>The type of output channel.</p>

<p><i>val stdin</i> : <b>in_channel</b></p>
<p>The standard input for the process.</p>

<p><i>val stdout</i> : <b>out_channel</b></p>
<p>The standard output for the process.</p>

<p><i>val stderr</i> : <b>out_channel</b></p>
<p>The standard error output for the process.</p>

 <h3>Output functions on standard output</h3>
<p><i>val print_char</i> : <b>char -&gt; unit</b></p>
<p>Print a character on standard output.</p>

<p><i>val print_string</i> : <b>string -&gt; unit</b></p>
<p>Print a string on standard output.</p>

<p><i>val print_bytes</i> : <b>bytes -&gt; unit</b></p>
<p>Print a byte sequence on standard output.</p>

<p><b>Since</b> 4.02</p>

<p><i>val print_int</i> : <b>int -&gt; unit</b></p>
<p>Print an integer, in decimal, on standard output.</p>

<p><i>val print_float</i> : <b>float -&gt; unit</b></p>
<p>Print a floating-point number, in decimal, on standard output.</p>
<p>The conversion of the number to a string uses <b>string_of_float</b> and can involve a loss of precision.</p>

<p><i>val print_endline</i> : <b>string -&gt; unit</b></p>
<p>Print a string, followed by a newline character, on standard output and flush standard output.</p>

<p><i>val print_newline</i> : <b>unit -&gt; unit</b></p>
<p>Print a newline character on standard output, and flush standard output. This can be used to simulate line buffering of standard output.</p>

 <h3>Output functions on standard error</h3>
<p><i>val prerr_char</i> : <b>char -&gt; unit</b></p>
<p>Print a character on standard error.</p>

<p><i>val prerr_string</i> : <b>string -&gt; unit</b></p>
<p>Print a string on standard error.</p>

<p><i>val prerr_bytes</i> : <b>bytes -&gt; unit</b></p>
<p>Print a byte sequence on standard error.</p>

<p><b>Since</b> 4.02</p>

<p><i>val prerr_int</i> : <b>int -&gt; unit</b></p>
<p>Print an integer, in decimal, on standard error.</p>

<p><i>val prerr_float</i> : <b>float -&gt; unit</b></p>
<p>Print a floating-point number, in decimal, on standard error.</p>
<p>The conversion of the number to a string uses <b>string_of_float</b> and can involve a loss of precision.</p>

<p><i>val prerr_endline</i> : <b>string -&gt; unit</b></p>
<p>Print a string, followed by a newline character on standard error and flush standard error.</p>

<p><i>val prerr_newline</i> : <b>unit -&gt; unit</b></p>
<p>Print a newline character on standard error, and flush standard error.</p>

 <h3>Input functions on standard input</h3>
<p><i>val read_line</i> : <b>unit -&gt; string</b></p>
<p>Flush standard output, then read characters from standard input until a newline character is encountered.</p>
<p>Return the string of all characters read, without the newline character at the end.</p>

<p><b>Raises End_of_file</b> if the end of the file is reached at the beginning of line.</p>

<p><i>val read_int_opt</i> : <b>unit -&gt; int option</b></p>
<p>Flush standard output, then read one line from standard input and convert it to an integer.</p>
<p>Return <b>None</b> if the line read is not a valid representation of an integer.</p>

<p><b>Since</b> 4.05</p>

<p><i>val read_int</i> : <b>unit -&gt; int</b></p>
<p>Same as <b>read_int_opt</b> , but raise <b>Failure &quot;int_of_string&quot;</b> instead of returning <b>None</b> .</p>

<p><i>val read_float_opt</i> : <b>unit -&gt; float option</b></p>
<p>Flush standard output, then read one line from standard input and convert it to a floating-point number.</p>
<p>Return <b>None</b> if the line read is not a valid representation of a floating-point number.</p>

<p><b>Since</b> 4.05</p>

<p><i>val read_float</i> : <b>unit -&gt; float</b></p>
<p>Same as <b>read_float_opt</b> , but raise <b>Failure &quot;float_of_string&quot;</b> instead of returning <b>None</b> .</p>

 <h3>General output functions</h3>
<p><i>type open_flag</i> = <br/> | Open_rdonly (* open for reading. <br/> *) <br/> | Open_wronly (* open for writing. <br/> *) <br/> | Open_append (* open for appending: always write at end of file. <br/> *) <br/> | Open_creat (* create the file if it does not exist. <br/> *) <br/> | Open_trunc (* empty the file if it already exists. <br/> *) <br/> | Open_excl (* fail if Open_creat and the file already exists. <br/> *) <br/> | Open_binary (* open in binary mode (no conversion). <br/> *) <br/> | Open_text (* open in text mode (may perform conversions). <br/> *) <br/> | Open_nonblock (* open in non-blocking mode. <br/> *)</p>

<p>Opening modes for <b>open_out_gen</b> and <b>open_in_gen</b> .</p>

<p><i>val open_out</i> : <b>string -&gt; out_channel</b></p>
<p>Open the named file for writing, and return a new output channel on that file, positioned at the beginning of the file. The file is truncated to zero length if it already exists. It is created if it does not already exists.</p>

<p><i>val open_out_bin</i> : <b>string -&gt; out_channel</b></p>
<p>Same as <b>open_out</b> , but the file is opened in binary mode, so that no translation takes place during writes. On operating systems that do not distinguish between text mode and binary mode, this function behaves like <b>open_out</b> .</p>

<p><i>val open_out_gen</i> : <b>open_flag list -&gt; int -&gt; string -&gt; out_channel</b></p>

<p><b>open_out_gen mode perm filename</b> opens the named file for writing, as described above. The extra argument <b>mode</b> specifies the opening mode. The extra argument <b>perm</b> specifies the file permissions, in case the file must be created. <b>open_out</b> and <b>open_out_bin</b> are special cases of this function.</p>

<p><i>val flush</i> : <b>out_channel -&gt; unit</b></p>
<p>Flush the buffer associated with the given output channel, performing all pending writes on that channel. Interactive programs must be careful about flushing standard output and standard error at the right time.</p>

<p><i>val flush_all</i> : <b>unit -&gt; unit</b></p>
<p>Flush all open output channels; ignore errors.</p>

<p><i>val output_char</i> : <b>out_channel -&gt; char -&gt; unit</b></p>
<p>Write the character on the given output channel.</p>

<p><i>val output_string</i> : <b>out_channel -&gt; string -&gt; unit</b></p>
<p>Write the string on the given output channel.</p>

<p><i>val output_bytes</i> : <b>out_channel -&gt; bytes -&gt; unit</b></p>
<p>Write the byte sequence on the given output channel.</p>

<p><b>Since</b> 4.02</p>

<p><i>val output</i> : <b>out_channel -&gt; bytes -&gt; int -&gt; int -&gt; unit</b></p>

<p><b>output oc buf pos len</b> writes <b>len</b> characters from byte sequence <b>buf</b> , starting at offset <b>pos</b> , to the given output channel <b>oc</b> .</p>

<p><b>Raises Invalid_argument</b> if <b>pos</b> and <b>len</b> do not designate a valid range of <b>buf</b> .</p>

<p><i>val output_substring</i> : <b>out_channel -&gt; string -&gt; int -&gt; int -&gt; unit</b></p>
<p>Same as <b>output</b> but take a string as argument instead of a byte sequence.</p>

<p><b>Since</b> 4.02</p>

<p><i>val output_byte</i> : <b>out_channel -&gt; int -&gt; unit</b></p>
<p>Write one 8-bit integer (as the single character with that code) on the given output channel. The given integer is taken modulo 256.</p>

<p><i>val output_binary_int</i> : <b>out_channel -&gt; int -&gt; unit</b></p>
<p>Write one integer in binary format (4 bytes, big-endian) on the given output channel. The given integer is taken modulo 2^32. The only reliable way to read it back is through the <b>input_binary_int</b> function. The format is compatible across all machines for a given version of OCaml.</p>

<p><i>val output_value</i> : <b>out_channel -&gt; 'a -&gt; unit</b></p>
<p>Write the representation of a structured value of any type to a channel. Circularities and sharing inside the value are detected and preserved. The object can be read back, by the function <b>input_value</b> . See the description of module <b>Marshal</b> for more information. <b>output_value</b> is equivalent to <b>Marshal.to_channel</b> with an empty list of flags.</p>

<p><i>val seek_out</i> : <b>out_channel -&gt; int -&gt; unit</b></p>

<p><b>seek_out chan pos</b> sets the current writing position to <b>pos</b> for channel <b>chan</b> . This works only for regular files. On files of other kinds (such as terminals, pipes and sockets), the behavior is unspecified.</p>

<p><i>val pos_out</i> : <b>out_channel -&gt; int</b></p>
<p>Return the current writing position for the given channel. Does not work on channels opened with the <b>Open_append</b> flag (returns unspecified results). For files opened in text mode under Windows, the returned position is approximate (owing to end-of-line conversion); in particular, saving the current position with <b>pos_out</b> , then going back to this position using <b>seek_out</b> will not work. For this programming idiom to work reliably and portably, the file must be opened in binary mode.</p>

<p><i>val out_channel_length</i> : <b>out_channel -&gt; int</b></p>
<p>Return the size (number of characters) of the regular file on which the given channel is opened. If the channel is opened on a file that is not a regular file, the result is meaningless.</p>

<p><i>val close_out</i> : <b>out_channel -&gt; unit</b></p>
<p>Close the given channel, flushing all buffered write operations. Output functions raise a <b>Sys_error</b> exception when they are applied to a closed output channel, except <b>close_out</b> and <b>flush</b> , which do nothing when applied to an already closed channel. Note that <b>close_out</b> may raise <b>Sys_error</b> if the operating system signals an error when flushing or closing.</p>

<p><i>val close_out_noerr</i> : <b>out_channel -&gt; unit</b></p>
<p>Same as <b>close_out</b> , but ignore all errors.</p>

<p><i>val set_binary_mode_out</i> : <b>out_channel -&gt; bool -&gt; unit</b></p>

<p><b>set_binary_mode_out oc true</b> sets the channel <b>oc</b> to binary mode: no translations take place during output. <b>set_binary_mode_out oc false</b> sets the channel <b>oc</b> to text mode: depending on the operating system, some translations may take place during output. For instance, under Windows, end-of-lines will be translated from <b>\n</b> to <b>\r\n</b> . This function has no effect under operating systems that do not distinguish between text mode and binary mode.</p>

 <h3>General input functions</h3>
<p><i>val open_in</i> : <b>string -&gt; in_channel</b></p>
<p>Open the named file for reading, and return a new input channel on that file, positioned at the beginning of the file.</p>

<p><i>val open_in_bin</i> : <b>string -&gt; in_channel</b></p>
<p>Same as <b>open_in</b> , but the file is opened in binary mode, so that no translation takes place during reads. On operating systems that do not distinguish between text mode and binary mode, this function behaves like <b>open_in</b> .</p>

<p><i>val open_in_gen</i> : <b>open_flag list -&gt; int -&gt; string -&gt; in_channel</b></p>

<p><b>open_in_gen mode perm filename</b> opens the named file for reading, as described above. The extra arguments <b>mode</b> and <b>perm</b> specify the opening mode and file permissions. <b>open_in</b> and <b>open_in_bin</b> are special cases of this function.</p>

<p><i>val input_char</i> : <b>in_channel -&gt; char</b></p>
<p>Read one character from the given input channel.</p>

<p><b>Raises End_of_file</b> if there are no more characters to read.</p>

<p><i>val input_line</i> : <b>in_channel -&gt; string</b></p>
<p>Read characters from the given input channel, until a newline character is encountered. Return the string of all characters read, without the newline character at the end.</p>

<p><b>Raises End_of_file</b> if the end of the file is reached at the beginning of line.</p>

<p><i>val input</i> : <b>in_channel -&gt; bytes -&gt; int -&gt; int -&gt; int</b></p>

<p><b>input ic buf pos len</b> reads up to <b>len</b> characters from the given channel <b>ic</b> , storing them in byte sequence <b>buf</b> , starting at character number <b>pos</b> . It returns the actual number of characters read, between 0 and <b>len</b> (inclusive). A return value of 0 means that the end of file was reached. A return value between 0 and <b>len</b> exclusive means that not all requested <b>len</b> characters were read, either because no more characters were available at that time, or because the implementation found it convenient to do a partial read; <b>input</b> must be called again to read the remaining characters, if desired. (See also <b>really_input</b> for reading exactly <b>len</b> characters.) Exception <b>Invalid_argument &quot;input&quot;</b> is raised if <b>pos</b> and <b>len</b> do not designate a valid range of <b>buf</b> .</p>

<p><i>val really_input</i> : <b>in_channel -&gt; bytes -&gt; int -&gt; int -&gt; unit</b></p>

<p><b>really_input ic buf pos len</b> reads <b>len</b> characters from channel <b>ic</b> , storing them in byte sequence <b>buf</b> , starting at character number <b>pos</b> .</p>

<p><b>Raises End_of_file</b> if the end of file is reached before <b>len</b> characters have been read.</p>

<p><b>Raises Invalid_argument</b> if <b>pos</b> and <b>len</b> do not designate a valid range of <b>buf</b> .</p>

<p><i>val really_input_string</i> : <b>in_channel -&gt; int -&gt; string</b></p>

<p><b>really_input_string ic len</b> reads <b>len</b> characters from channel <b>ic</b> and returns them in a new string.</p>

<p><b>Since</b> 4.02</p>

<p><b>Raises End_of_file</b> if the end of file is reached before <b>len</b> characters have been read.</p>

<p><i>val input_byte</i> : <b>in_channel -&gt; int</b></p>
<p>Same as <b>input_char</b> , but return the 8-bit integer representing the character.</p>

<p><b>Raises End_of_file</b> if the end of file was reached.</p>

<p><i>val input_binary_int</i> : <b>in_channel -&gt; int</b></p>
<p>Read an integer encoded in binary format (4 bytes, big-endian) from the given input channel. See <b>output_binary_int</b> .</p>

<p><b>Raises End_of_file</b> if the end of file was reached while reading the integer.</p>

<p><i>val input_value</i> : <b>in_channel -&gt; 'a</b></p>
<p>Read the representation of a structured value, as produced by <b>output_value</b> , and return the corresponding value. This function is identical to <b>Marshal.from_channel</b> ; see the description of module <b>Marshal</b> for more information, in particular concerning the lack of type safety.</p>

<p><i>val seek_in</i> : <b>in_channel -&gt; int -&gt; unit</b></p>

<p><b>seek_in chan pos</b> sets the current reading position to <b>pos</b> for channel <b>chan</b> . This works only for regular files. On files of other kinds, the behavior is unspecified.</p>

<p><i>val pos_in</i> : <b>in_channel -&gt; int</b></p>
<p>Return the current reading position for the given channel. For files opened in text mode under Windows, the returned position is approximate (owing to end-of-line conversion); in particular, saving the current position with <b>pos_in</b> , then going back to this position using <b>seek_in</b> will not work. For this programming idiom to work reliably and portably, the file must be opened in binary mode.</p>

<p><i>val in_channel_length</i> : <b>in_channel -&gt; int</b></p>
<p>Return the size (number of characters) of the regular file on which the given channel is opened. If the channel is opened on a file that is not a regular file, the result is meaningless. The returned size does not take into account the end-of-line translations that can be performed when reading from a channel opened in text mode.</p>

<p><i>val close_in</i> : <b>in_channel -&gt; unit</b></p>
<p>Close the given channel. Input functions raise a <b>Sys_error</b> exception when they are applied to a closed input channel, except <b>close_in</b> , which does nothing when applied to an already closed channel.</p>

<p><i>val close_in_noerr</i> : <b>in_channel -&gt; unit</b></p>
<p>Same as <b>close_in</b> , but ignore all errors.</p>

<p><i>val set_binary_mode_in</i> : <b>in_channel -&gt; bool -&gt; unit</b></p>

<p><b>set_binary_mode_in ic true</b> sets the channel <b>ic</b> to binary mode: no translations take place during input. <b>set_binary_mode_out ic false</b> sets the channel <b>ic</b> to text mode: depending on the operating system, some translations may take place during input. For instance, under Windows, end-of-lines will be translated from <b>\r\n</b> to <b>\n</b> . This function has no effect under operating systems that do not distinguish between text mode and binary mode.</p>

 <h3>Operations on large files</h3>
<p><i>module LargeFile :</i> <b>sig end</b></p>

<p>Operations on large files. This sub-module provides 64-bit variants of the channel functions that manipulate file positions and file sizes. By representing positions and sizes by 64-bit integers (type <b>int64</b> ) instead of regular integers (type <b>int</b> ), these alternate functions allow operating on files whose sizes are greater than <b>max_int</b> .</p>

 <h3>References</h3>
<p><i>type</i> <b>'a</b> <i>ref</i> = {</p>
<p><b>mutable</b> contents : <b>'a</b> ; <br/> }</p>

<p>The type of references (mutable indirection cells) containing a value of type <b>'a</b> .</p>

<p><i>val ref</i> : <b>'a -&gt; 'a ref</b></p>
<p>Return a fresh reference containing the given value.</p>

<p><i>val (!)</i> : <b>'a ref -&gt; 'a</b></p>

<p><b>!r</b> returns the current contents of reference <b>r</b> . Equivalent to <b>fun r -&gt; r.contents</b> . Unary operator, see <b>Ocaml_operators</b> for more information.</p>

<p><i>val (:=)</i> : <b>'a ref -&gt; 'a -&gt; unit</b></p>

<p><b>r := a</b> stores the value of <b>a</b> in reference <b>r</b> . Equivalent to <b>fun r v -&gt; r.contents &lt;- v</b> . Right-associative operator, see <b>Ocaml_operators</b> for more information.</p>

<p><i>val incr</i> : <b>int ref -&gt; unit</b></p>
<p>Increment the integer contained in the given reference. Equivalent to <b>fun r -&gt; r := succ !r</b> .</p>

<p><i>val decr</i> : <b>int ref -&gt; unit</b></p>
<p>Decrement the integer contained in the given reference. Equivalent to <b>fun r -&gt; r := pred !r</b> .</p>

 <h3>Result type</h3>
<p><i>type</i> <b>('a, 'b)</b> <i>result</i> = <br/> | Ok <b>of</b> <b>'a</b> <br/> | Error <b>of</b> <b>'b</b></p>

<p><b>Since</b> 4.03</p>

 <h3>Operations on format strings</h3>
<p>Format strings are character strings with special lexical conventions that defines the functionality of formatted input/output functions. Format strings are used to read data with formatted input functions from module <b>Scanf</b> and to print data with formatted output functions from modules <b>Printf</b> and <b>Format</b> .</p>
<p>Format strings are made of three kinds of entities:</p>
<p>-conversions specifications, introduced by the special character <b>'%'</b> followed by one or more characters specifying what kind of argument to read or print,</p>
<p>-formatting indications, introduced by the special character <b>'@'</b> followed by one or more characters specifying how to read or print the argument,</p>
<p>-plain characters that are regular characters with usual lexical conventions. Plain characters specify string literals to be read in the input or printed in the output.</p>
<p>There is an additional lexical rule to escape the special characters <b>'%'</b> and <b>'@'</b> in format strings: if a special character follows a <b>'%'</b> character, it is treated as a plain character. In other words, <b>&quot;%%&quot;</b> is considered as a plain <b>'%'</b> and <b>&quot;%@&quot;</b> as a plain <b>'@'</b> .</p>
<p>For more information about conversion specifications and formatting indications available, read the documentation of modules <b>Scanf</b> , <b>Printf</b> and <b>Format</b> .</p>
<p>Format strings have a general and highly polymorphic type <b>('a, 'b, 'c, 'd, 'e, 'f) format6</b> . The two simplified types, <b>format</b> and <b>format4</b> below are included for backward compatibility with earlier releases of OCaml.</p>
<p>The meaning of format string type parameters is as follows:</p>

<p>- <b>'a</b> is the type of the parameters of the format for formatted output functions ( <b>printf</b> -style functions); <b>'a</b> is the type of the values read by the format for formatted input functions ( <b>scanf</b> -style functions).</p>

<p>- <b>'b</b> is the type of input source for formatted input functions and the type of output target for formatted output functions. For <b>printf</b> -style functions from module <b>Printf</b> , <b>'b</b> is typically <b>out_channel</b> ; for <b>printf</b> -style functions from module <b>Format</b> , <b>'b</b> is typically <b>Format.formatter</b> ; for <b>scanf</b> -style functions from module <b>Scanf</b> , <b>'b</b> is typically <b>Scanf.Scanning.in_channel</b> .</p>
<p>Type argument <b>'b</b> is also the type of the first argument given to user's defined printing functions for <b>%a</b> and <b>%t</b> conversions, and user's defined reading functions for <b>%r</b> conversion.</p>

<p>- <b>'c</b> is the type of the result of the <b>%a</b> and <b>%t</b> printing functions, and also the type of the argument transmitted to the first argument of <b>kprintf</b> -style functions or to the <b>kscanf</b> -style functions.</p>

<p>- <b>'d</b> is the type of parameters for the <b>scanf</b> -style functions.</p>

<p>- <b>'e</b> is the type of the receiver function for the <b>scanf</b> -style functions.</p>

<p>- <b>'f</b> is the final result type of a formatted input/output function invocation: for the <b>printf</b> -style functions, it is typically <b>unit</b> ; for the <b>scanf</b> -style functions, it is typically the result type of the receiver function.</p>

<p><i>type</i> <b>('a, 'b, 'c, 'd, 'e, 'f)</b> <i>format6</i> = <b>('a, 'b, 'c, 'd, 'e, 'f) CamlinternalFormatBasics.format6</b></p>

<p><i>type</i> <b>('a, 'b, 'c, 'd)</b> <i>format4</i> = <b>('a, 'b, 'c, 'c, 'c, 'd) format6</b></p>

<p><i>type</i> <b>('a, 'b, 'c)</b> <i>format</i> = <b>('a, 'b, 'c, 'c) format4</b></p>

<p><i>val string_of_format</i> : <b>('a, 'b, 'c, 'd, 'e, 'f) format6 -&gt; string</b></p>
<p>Converts a format string into a string.</p>

<p><i>val format_of_string</i> : <b>('a, 'b, 'c, 'd, 'e, 'f) format6 -&gt;</b> <b>('a, 'b, 'c, 'd, 'e, 'f) format6</b></p>

<p><b>format_of_string s</b> returns a format string read from the string literal <b>s</b> . Note: <b>format_of_string</b> can not convert a string argument that is not a literal. If you need this functionality, use the more general <b>Scanf.format_from_string</b> function.</p>

<p><i>val (^^)</i> : <b>('a, 'b, 'c, 'd, 'e, 'f) format6 -&gt;</b> <b>('f, 'b, 'c, 'e, 'g, 'h) format6 -&gt;</b> <b>('a, 'b, 'c, 'd, 'g, 'h) format6</b></p>

<p><b>f1 ^^ f2</b> catenates format strings <b>f1</b> and <b>f2</b> . The result is a format string that behaves as the concatenation of format strings <b>f1</b> and <b>f2</b> : in case of formatted output, it accepts arguments from <b>f1</b> , then arguments from <b>f2</b> ; in case of formatted input, it returns results from <b>f1</b> , then results from <b>f2</b> . Right-associative operator, see <b>Ocaml_operators</b> for more information.</p>

 <h3>Program termination</h3>
<p><i>val exit</i> : <b>int -&gt; 'a</b></p>
<p>Terminate the process, returning the given status code to the operating system: usually 0 to indicate no errors, and a small positive integer to indicate failure. All open output channels are flushed with <b>flush_all</b> . The callbacks registered with <b>Domain.at_exit</b> are called followed by those registered with <b>at_exit</b> .</p>
<p>An implicit <b>exit 0</b> is performed each time a program terminates normally. An implicit <b>exit 2</b> is performed if the program terminates early because of an uncaught exception.</p>

<p><i>val at_exit</i> : <b>(unit -&gt; unit) -&gt; unit</b></p>
<p>Register the given function to be called at program termination time. The functions registered with <b>at_exit</b> will be called when the program does any of the following:</p>
<p>-executes <b>exit</b></p>

<p>-terminates, either normally or because of an uncaught exception</p>
<p>-executes the C function <b>caml_shutdown</b> . The functions are called in 'last in, first out' order: the function most recently added with <b>at_exit</b> is called first.</p>

 <h3>Standard library modules</h3>
<p><i>module Arg :</i> <b>(module Stdlib__Arg)</b></p>

<p><i>module Array :</i> <b>(module Stdlib__Array)</b></p>

<p><i>module ArrayLabels :</i> <b>(module Stdlib__ArrayLabels)</b></p>

<p><i>module Atomic :</i> <b>(module Stdlib__Atomic)</b></p>

<p><i>module Bigarray :</i> <b>(module Stdlib__Bigarray)</b></p>

<p><i>module Bool :</i> <b>(module Stdlib__Bool)</b></p>

<p><i>module Buffer :</i> <b>(module Stdlib__Buffer)</b></p>

<p><i>module Bytes :</i> <b>(module Stdlib__Bytes)</b></p>

<p><i>module BytesLabels :</i> <b>(module Stdlib__BytesLabels)</b></p>

<p><i>module Callback :</i> <b>(module Stdlib__Callback)</b></p>

<p><i>module Char :</i> <b>(module Stdlib__Char)</b></p>

<p><i>module Complex :</i> <b>(module Stdlib__Complex)</b></p>

<p><i>module Condition :</i> <b>(module Stdlib__Condition)</b></p>

<p><i>module Digest :</i> <b>(module Stdlib__Digest)</b></p>

<p><i>module Domain :</i> <b>(module Stdlib__Domain)</b></p>

<p><b>Alert unstable.</b> The Domain interface may change in incompatible ways in the future.</p>

<p><i>module Dynarray :</i> <b>(module Stdlib__Dynarray)</b></p>

<p><i>module Pqueue :</i> <b>(module Stdlib__Pqueue)</b></p>

<p><i>module Effect :</i> <b>(module Stdlib__Effect)</b></p>

<p><b>Alert unstable.</b> The Effect interface may change in incompatible ways in the future.</p>

<p><i>module Either :</i> <b>(module Stdlib__Either)</b></p>

<p><i>module Ephemeron :</i> <b>(module Stdlib__Ephemeron)</b></p>

<p><i>module Filename :</i> <b>(module Stdlib__Filename)</b></p>

<p><i>module Float :</i> <b>(module Stdlib__Float)</b></p>

<p><i>module Format :</i> <b>(module Stdlib__Format)</b></p>

<p><i>module Fun :</i> <b>(module Stdlib__Fun)</b></p>

<p><i>module Gc :</i> <b>(module Stdlib__Gc)</b></p>

<p><i>module Hashtbl :</i> <b>(module Stdlib__Hashtbl)</b></p>

<p><i>module Iarray :</i> <b>(module Stdlib__Iarray)</b></p>

<p><i>module In_channel :</i> <b>(module Stdlib__In_channel)</b></p>

<p><i>module Int :</i> <b>(module Stdlib__Int)</b></p>

<p><i>module Int32 :</i> <b>(module Stdlib__Int32)</b></p>

<p><i>module Int64 :</i> <b>(module Stdlib__Int64)</b></p>

<p><i>module Lazy :</i> <b>(module Stdlib__Lazy)</b></p>

<p><i>module Lexing :</i> <b>(module Stdlib__Lexing)</b></p>

<p><i>module List :</i> <b>(module Stdlib__List)</b></p>

<p><i>module ListLabels :</i> <b>(module Stdlib__ListLabels)</b></p>

<p><i>module Map :</i> <b>(module Stdlib__Map)</b></p>

<p><i>module Marshal :</i> <b>(module Stdlib__Marshal)</b></p>

<p><i>module MoreLabels :</i> <b>(module Stdlib__MoreLabels)</b></p>

<p><i>module Mutex :</i> <b>(module Stdlib__Mutex)</b></p>

<p><i>module Nativeint :</i> <b>(module Stdlib__Nativeint)</b></p>

<p><i>module Obj :</i> <b>(module Stdlib__Obj)</b></p>

<p><i>module Oo :</i> <b>(module Stdlib__Oo)</b></p>

<p><i>module Option :</i> <b>(module Stdlib__Option)</b></p>

<p><i>module Out_channel :</i> <b>(module Stdlib__Out_channel)</b></p>

<p><i>module Pair :</i> <b>(module Stdlib__Pair)</b></p>

<p><i>module Parsing :</i> <b>(module Stdlib__Parsing)</b></p>

<p><i>module Printexc :</i> <b>(module Stdlib__Printexc)</b></p>

<p><i>module Printf :</i> <b>(module Stdlib__Printf)</b></p>

<p><i>module Queue :</i> <b>(module Stdlib__Queue)</b></p>

<p><i>module Random :</i> <b>(module Stdlib__Random)</b></p>

<p><i>module Result :</i> <b>(module Stdlib__Result)</b></p>

<p><i>module Repr :</i> <b>(module Stdlib__Repr)</b></p>

<p><i>module Scanf :</i> <b>(module Stdlib__Scanf)</b></p>

<p><i>module Semaphore :</i> <b>(module Stdlib__Semaphore)</b></p>

<p><i>module Seq :</i> <b>(module Stdlib__Seq)</b></p>

<p><i>module Set :</i> <b>(module Stdlib__Set)</b></p>

<p><i>module Stack :</i> <b>(module Stdlib__Stack)</b></p>

<p><i>module StdLabels :</i> <b>(module Stdlib__StdLabels)</b></p>

<p><i>module String :</i> <b>(module Stdlib__String)</b></p>

<p><i>module StringLabels :</i> <b>(module Stdlib__StringLabels)</b></p>

<p><i>module Sys :</i> <b>(module Stdlib__Sys)</b></p>

<p><i>module Type :</i> <b>(module Stdlib__Type)</b></p>

<p><i>module Uchar :</i> <b>(module Stdlib__Uchar)</b></p>

<p><i>module Unit :</i> <b>(module Stdlib__Unit)</b></p>

<p><i>module Weak :</i> <b>(module Stdlib__Weak)</b></p>
