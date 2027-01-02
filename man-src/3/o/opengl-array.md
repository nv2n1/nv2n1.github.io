---
title: "OpenGL::Array(3)"
name: "opengl-array"
section: "3"
letter: "o"
url: "/docs/linux/man/3-opengl-array/"
description: "OpenGL::Array – Perl Array handling and conversion between Perl arrays and C array pointers."
---

<p>OpenGL::Array – Perl Array handling and conversion between Perl arrays and C array pointers.</p> <h2>SYNOPSIS</h2>
<pre><code>    use OpenGL qw(GL_FLOAT);
    my $array = OpenGL::Array-&gt;new(4, GL_FLOAT);
    my $c_ptr = $array-&gt;ptr(); # can be passed to OpenGL _c based functions
    $array-&gt;calc('col,27,+');
    my @val = $array-&gt;retrieve(0, 4);</code></pre><h2>DESCRIPTION</h2>
<p>OpenGL::Array (OGA) objects provide Perl Array handling and conversion between Perl arrays and C array pointers.</p>
<p>Due to the difference between how Perl and C handle pointers, all Perl OpenGL (POGL) APIs that require pointers are suffixed with _c. OGAs provide a means to convert Perl arrays into C pointers that can be passed into these APIs.</p>
<p>Many POGL _c APIs also have a _s version to support SDL's packed string APIs; OGA provides APIs to convert between C arrays and packed strings.</p>
<p>POGL also provides many _p APIs that accept native Perl arrays, or in some cases OGAs directly. In the case of VBOs, OGAs may be bound to GPU buffers, automatically switching buffers at render time.</p>
<p>Note: Since OGAs are stored as typed C arrays, there is no conversion/copy/casting when passing them to POGL APIs, resulting in significant performance improvements over other non-compiled bindings (SDL, PyOpenGL, etc).</p> <h2>CREATING OpenGL::Array OBJECTS</h2>
<dl> 
<dt>&quot;new&quot;</dt> 
<dd> <pre>    my $array = OpenGL::Array-&gt;new($count,@types);
    </pre> <p>Creates an empty array object of $count rows made up data types @types.</p> </dd> 
<dt>&quot;new_list&quot;</dt> 
<dd> <pre>    my $array = OpenGL::Array-&gt;new_list($type,@data);
    </pre> <p>Creates and populates a uniform array object made up @data of type $type.</p> </dd> 
<dt>&quot;new_pointer&quot;</dt> 
<dd> <pre>    my $array = OpenGL::Array-&gt;new_pointer($type,ptr,$elements);
    </pre> <p>Creates an array object wrapper around a C pointer ptr of type $type and array length $elements. Caches C pointer directly; does not copy data.</p> <p>Note: because OpenGL::Arrays store to direct memory addresses, it is possible to assign to the array the pointer was obtained from and the results will be available in the array created by new_pointer - and vice versa (because they are viewing portions of the same memory).</p> </dd> 
<dt>&quot;new_scalar&quot;</dt> 
<dd> <pre>    my $str = pack 'C*', 1 .. 255;
    my $array = OpenGL::Array-&gt;new_scalar(GL_UNSIGNED_BYTE, $str, length($str));
    </pre> <p>Creates an array object from a perl scalar.</p> </dd> 
<dt>&quot;new_from_pointer&quot;</dt> 
<dd> <pre>    my $array1 = OpenGL::Array-&gt;new_list(GL_UNSIGNED_BYTE, 1..9);
    my $array2 = OpenGL::Array-&gt;new_from_pointer($array1-&gt;ptr(), 9);
    </pre> <p>Special case, creates a uniform GL_UNSIGNED_BYTE from a pointer.</p> </dd>
</dl> <h2>USING OpenGL::Array OBJECT'S C POINTERS</h2>
<p>OpenGL::Array objects are Perl references; in order to use them in OpenGL APIs that expect C pointers, you need to use the native pointer:</p>

<pre>      my $array = OpenGL::Array-&gt;new(4, GL_INT);
      glGetIntegerv_c(GL_VIEWPORT, $array-&gt;ptr);
      my @viewport = $array-&gt;retrieve(0, 4);
</pre> <h2>OpenGL::Array ACCESSORS</h2>
<dl> 
<dt>&quot;assign&quot;</dt> 
<dd> <pre>    $array-&gt;assign($pos, @data);
    </pre> <p>Sets array data starting at element position $pos using @data.</p> </dd> 
<dt>&quot;assign_data&quot;</dt> 
<dd> <pre>    $array-&gt;assign_data($pos, $data);
    </pre> <p>Sets array data element position $pos using packed string $data.</p> </dd> 
<dt>&quot;retrieve&quot;</dt> 
<dd> <pre>    my @data = $array-&gt;retrieve($pos, $len);
    </pre> <p>Returns an array of $len elements from an array object.</p> </dd> 
<dt>&quot;retrieve_data&quot;</dt> 
<dd> <pre>    my $data = $array-&gt;retrieve_data($pos, $len);
    </pre> <p>Returns a packed string of length $len bytes from an array object.</p> </dd> 
<dt>&quot;elements&quot;</dt> 
<dd> <pre>    my $count = $array-&gt;elements();
    </pre> <p>Returns the element count from an array object.</p> </dd> 
<dt>&quot;ptr&quot;</dt> 
<dd> <pre>    ptr = $array-&gt;ptr(); # typically passed to opengl _c functions
    </pre> <p>Returns a C pointer to an array object.</p> <p>Returns a C pointer to an array object.</p> </dd> 
<dt>&quot;offset&quot;</dt> 
<dd> <pre>    ptr = $array-&gt;offset($pos);
    </pre> <p>Returns a C pointer to the $pos element of an array object.</p> </dd> 
<dt>&quot;update_ptr&quot;</dt> 
<dd> <pre>    $array-&gt;update_pointer($ptr);
    </pre> <p>Points the existing OpenGL::Array to a different data pointer.</p> </dd>
</dl> <h2>BINDING TO VBOs</h2>
<p>Helps abstract Vertex Array and VBO rendering.</p>
<p># Requires GL_ARB_vertex_buffer_object extension and POGL 0.55_01 or newer</p>
<dl> 
<dt>&quot;bind&quot;</dt> 
<dd> <pre>    $array-&gt;bind($id);
    </pre> <p>Binds a GPU buffer to an array object. If bound, glXxxPointer_p APIs will call glBindBufferARB.</p> </dd> 
<dt>&quot;bound&quot;</dt> 
<dd> <pre>    my $id = $array-&gt;bound();
    </pre> <p>Return bound buffer ID, or 0 if not bound.</p> </dd>
</dl> <h2>AFFINE TRANSFORMS ON OpenGL::Array OBJECTS</h2>
<p>Eventually, this API will abstract CPU vs GPU-based affine transforms for the best performance.</p>
<dl> 
<dt>&quot;affine&quot;</dt> 
<dd> <pre>    $array-&gt;affine($xform);
    # $xform is an NxN OpenGL::Array object used to transform $array.
    #N must be one element wider than the width of the array.
    </pre> </dd>
</dl> <h2>Calc: POPULATING AND MANIPULATING OpenGL::Array OBJECTS</h2>
<dl> 
<dt>&quot;calc&quot;</dt> 
<dd>Used to populate or mathematically modify an POGL array. Uses Reverse Polish Notation (RPN) for mathematical operations. At the moment, any array used with calc must be made of only of GL_FLOAT types.  <pre>    $array-&gt;calc($value);
    </pre> <p>Populates the array with $value.</p>  <pre>    $array-&gt;calc(@values);
    </pre> <p>Populates each row of the array with @values, assuming rows have the same width as the length of @values. If the number of passed values must be evenly divisible by the number of elements in the array. The number of values becomes the number of &quot;columns.&quot; The number of &quot;rows&quot; is the total number of elements of the array divided by the columns.</p>  <pre>    $array-&gt;calc(1.0, '3,*', '2,*,rand,+', '');
    </pre> <p>Resets the first column of each row to 1.0; multiplies the values in the second column by 3; multiplies the third column by 2, then adds a random number between 0 and 1; leaves the fourth column alone. During this particular calc operation there would be 4 columns.</p> <p>&quot;calc&quot; maintains a push/pop stack and a &quot;register&quot; for each column.</p> <p>&quot;calc&quot; also allows for other OpenGL::Arrays to be passed in. If multiple arrays are passed they must all have the same number of elements. Only the calling array will be operated on, but as each element is visited, the values from the other arrays are pre-added to the stack (in reverse order).</p>  <pre>    $array-&gt;calc($array2, $array3, $array4, @values);
    </pre> <p>calc currently supports the following primitives:</p> </dd>
</dl> <dl> 
<dt>&quot;!&quot;</dt> 
<dd>Logical &quot;Not&quot; for End of Stack (S0) for the current column; becomes 1.0 if empty or 0. otherwise 1.0</dd> 
<dt>&quot;-&quot;</dt> 
<dd>Arithmetic Negation of S0</dd> 
<dt>&quot;+&quot;</dt> 
<dd>Add S0 and Next on Stack (S1), pop operands and push result (Result)</dd> 
<dt>&quot;*&quot;</dt> 
<dd>Multiply S0 and S1; Result</dd> 
<dt>&quot;/&quot;</dt> 
<dd>Divide S1 by S0; Result</dd> 
<dt>&quot;%&quot;</dt> 
<dd>S1 Modulus S0; Result</dd> 
<dt>&quot;=&quot;</dt> 
<dd>Test S0 equality to S1; pop operands and push non-zero (1.0) for true, otherwise 0.0 (Boolean)</dd> 
<dt>&quot;&gt;&quot;</dt> 
<dd>Test if S0 Greater than S1; Boolean</dd> 
<dt>&quot;&lt;&quot;</dt> 
<dd>Test if S0 Lesser than S1; Boolean</dd> 
<dt>&quot;?&quot;</dt> 
<dd>If S0 is true (non-zero), pop S0 and S1; otherwise pop s0-3, push s1</dd> 
<dt>&quot;pop&quot;</dt> 
<dd>Pop s0</dd> 
<dt>&quot;rand&quot;</dt> 
<dd>Push a random number from 0.0 to 1.0</dd> 
<dt>&quot;dup&quot;</dt> 
<dd>Push a copy of S0</dd> 
<dt>&quot;swap&quot;</dt> 
<dd>Swap values of S0 and S1</dd> 
<dt>&quot;set&quot;</dt> 
<dd>Copy S0 to the column's Register</dd> 
<dt>&quot;get&quot;</dt> 
<dd>Push the column's Register onto the column's Stack</dd> 
<dt>&quot;store&quot;</dt> 
<dd>Pop S0, and copy the values from the matching row of the passed OpenGL::Array at that index. Values are copied into the current column registers.  <pre>  my $o1 = OpenGL::Array-&gt;new_list(GL_FLOAT, 1, 2, 3,  4, 5, 6);
  my $o2 = OpenGL::Array-&gt;new_list(GL_FLOAT, 7, 8 ,9,  10, 11, 12);
  $o1-&gt;calc($o2, &quot;1,store,get&quot;,&quot;&quot;,&quot;get&quot;);
  $o1-&gt;retreive(0,6) will be (7, 2, 9,  10, 5, 12)
    </pre> </dd> 
<dt>&quot;load&quot;</dt> 
<dd>Pop S0, and set the values of the matching row of the passed OpenGL::Array named at that index. Values are copied from the current column registers.  <pre>  my $o1 = OpenGL::Array-&gt;new_list(GL_FLOAT, 1, 2, 3,  4, 5, 6);
  my $o2 = OpenGL::Array-&gt;new_list(GL_FLOAT, 7, 8 ,9,  10, 11, 12);
  $o1-&gt;calc($o2, &quot;set&quot;,&quot;&quot;, &quot;set,1,load&quot;);
  $o2-&gt;retreive(0,6) will be (1, 0, 3,  5, 0, 6)
    </pre> </dd> 
<dt>&quot;colget&quot;</dt> 
<dd>Pop S0, and push the column S0 value onto the current stack.  <pre>   $o = OpenGL::Array-&gt;new_list(GL_FLOAT, 1, 2, 3,  4, 5, 6);
   $o-&gt;calc('2,colget','','');
   # $o-&gt;retreive(0,6) will be (3, 2, 3, 6, 5, 6)
    </pre> </dd> 
<dt>&quot;colset&quot;</dt> 
<dd>Pop S0, and set the column S0 value to the new top of the stack.  <pre>   $o = OpenGL::Array-&gt;new_list(GL_FLOAT, 1, 2, 3,  4, 5, 6);
   $o-&gt;calc('27,2,colset','','');
   # $o-&gt;retreive(0,6) will be (1, 2, 27,  4, 5, 27)
    </pre> </dd> 
<dt>&quot;rowget&quot;</dt> 
<dd>Pop S0 and S1, and push the column S0 value from row S1 onto the current stack.  <pre>   $o = OpenGL::Array-&gt;new_list(GL_FLOAT, 1, 2, 3,  4, 5, 6);
   $o-&gt;calc('1,2,rowget','','');
   # $o-&gt;retreive(0,6) equiv (6, 2, 3,  6, 5, 6)
    </pre> </dd> 
<dt>&quot;rowset&quot;</dt> 
<dd>Pop S0 and S1, and set the column S0 value of row S1 to the new top of the stack.  <pre>   $o = OpenGL::Array-&gt;new_list(GL_FLOAT, 1, 2, 3,  4, 5, 6);
   $o-&gt;calc('27,1,2,rowset','','');
   # $o-&gt;retreive(0,6) will be (1, 2, 3,  4, 5, 27)
    </pre> </dd> 
<dt>&quot;end&quot;</dt> 
<dd>End processing; column unchanged</dd> 
<dt>&quot;endif&quot;</dt> 
<dd>Pop S0, End if true; column unchanged</dd> 
<dt>&quot;endrow&quot;</dt> 
<dd>End processing of current row; column unchanged</dd> 
<dt>&quot;endrowif&quot;</dt> 
<dd>Pop S0, End processing of current row if true; column unchanged</dd> 
<dt>&quot;return&quot;</dt> 
<dd>End processing; column value set to s0</dd> 
<dt>&quot;returnif&quot;</dt> 
<dd>Pop S0, End if true; column value set to s0</dd> 
<dt>&quot;returnrow&quot;</dt> 
<dd>End processing of current row; column value set to s0</dd> 
<dt>&quot;returnrowif&quot;</dt> 
<dd>Pop S0, End processing of current row if true; column value set to s0</dd> 
<dt>&quot;if&quot;</dt> 
<dd>alias to &quot;?&quot;</dd> 
<dt>&quot;or&quot;</dt> 
<dd>alias to &quot;+&quot;</dd> 
<dt>&quot;and&quot;</dt> 
<dd>alias to &quot;*&quot;</dd> 
<dt>&quot;inc&quot;</dt> 
<dd>Add 1 to S0</dd> 
<dt>&quot;dec&quot;</dt> 
<dd>Subtract 1 from S0</dd> 
<dt>&quot;sum&quot;</dt> 
<dd>Add and pop everything in stack; push result</dd> 
<dt>&quot;avg&quot;</dt> 
<dd>Average and pop everything in stack; push result</dd> 
<dt>&quot;abs&quot;</dt> 
<dd>Replace S0 with its absolute value</dd> 
<dt>&quot;power&quot;</dt> 
<dd>Raise S1 to the power of S0; Result</dd> 
<dt>&quot;min&quot;</dt> 
<dd>The lower of S0 and S1; Result</dd> 
<dt>&quot;max&quot;</dt> 
<dd>The higher of S0 and S1; Result</dd> 
<dt>&quot;sin&quot;</dt> 
<dd>Sine of S0 in Radians; Result</dd> 
<dt>&quot;cos&quot;</dt> 
<dd>Cosine of S0; Result</dd> 
<dt>&quot;tan&quot;</dt> 
<dd>Tangent of S0; Result</dd> 
<dt>&quot;atan2&quot;</dt> 
<dd>ArcTangent of S1 over s0; Result</dd> 
<dt>&quot;count&quot;</dt> 
<dd>Push the number of elements in the array</dd> 
<dt>&quot;index&quot;</dt> 
<dd>Push the current element index (zero-based)</dd> 
<dt>&quot;columns&quot;</dt> 
<dd>Push the number of columns in the array</dd> 
<dt>&quot;column&quot;</dt> 
<dd>Push the current column index</dd> 
<dt>&quot;rows&quot;</dt> 
<dd>Push the number of rows in the array</dd> 
<dt>&quot;row&quot;</dt> 
<dd>Push the current row index</dd> 
<dt>&quot;pi&quot;</dt> 
<dd>Push the the value of PI (but remember calc is just for floats)</dd> 
<dt>&quot;dump&quot;</dt> 
<dd>Print a dump of the current stack to standard out.  <pre>    OpenGL::Array-&gt;new_list(GL_FLOAT,7)-&gt;calc(&quot;dup,dec,2,swap,10,4,set,dump&quot;);
    </pre> <p>Would print:</p>  <pre>    -----------------(row: 0, col: 0)----
    Register: 4.0000000
    Stack  4: 7.0000000
    Stack  3: 2.0000000
    Stack  2: 6.0000000
    Stack  1: 10.0000000
    Stack  0: 4.0000000
    </pre> </dd>
</dl>  <h2>AUTHOR</h2>
<p>Bulk of documentation taken from http://graphcomp.com/pogl.cgi?v=0111s3p1&amp;r=s3p6</p>
<p>Additions by Paul Seamons</p>
