---
title: "blt::vector(3)"
name: "blt-vector"
section: "3"
letter: "b"
url: "/docs/linux/man/3-blt-vector/"
description: "vector – Vector data type for Tcl"
---

<p>vector – Vector data type for Tcl</p> <h2>SYNOPSIS</h2>
<p>vector configure option value ...</p><p>vector create vecName ?vecName...? ?switches?</p><p>vector destroy vecName ?vecName...?</p><p>vector expr expression</p><p>vector names ?pattern...?</p><p>vector op operation vecName ?arg?...</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>vector</b> command creates a vector of floating point values. The vector's components can be manipulated in three ways: through a Tcl array variable, a Tcl command, or the C API.</p> <h2>INTRODUCTION</h2>
<p>A vector is simply an ordered set of numbers. The components of a vector are real numbers, indexed by counting numbers.</p>
<p>Vectors are common data structures for many applications. For example, a graph may use two vectors to represent the X-Y coordinates of the data plotted. The graph will automatically be redrawn when the vectors are updated or changed. By using vectors, you can separate data analysis from the graph widget. This makes it easier, for example, to add data transformations, such as splines. It's possible to plot the same data to in multiple graphs, where each graph presents a different view or scale of the data.</p>
<p>You could try to use Tcl's associative arrays as vectors. Tcl arrays are easy to use. You can access individual elements randomly by specifying the index, or the set the entire array by providing a list of index and value pairs for each element. The disadvantages of associative arrays as vectors lie in the fact they are implemented as hash tables.</p>
<dl> 
<dt>•</dt> 
<dd>There's no implied ordering to the associative arrays. If you used vectors for plotting, you would want to insure the second component comes after the first, an so on. This isn't possible since arrays are actually hash tables. For example, you can't get a range of values between two indices. Nor can you sort an array.</dd> 
<dt>•</dt> 
<dd>Arrays consume lots of memory when the number of elements becomes large (tens of thousands). This is because each element's index and value are stored as strings in the hash table.</dd> 
<dt>•</dt> 
<dd>The C programming interface is unwieldy. Normally with vectors, you would like to view the Tcl array as you do a C array, as an array of floats or doubles. But with hash tables, you must convert both the index and value to and from decimal strings, just to access an element in the array. This makes it cumbersome to perform operations on the array as a whole.</dd>
</dl>
<p>The <b>vector</b> command tries to overcome these disadvantages while still retaining the ease of use of Tcl arrays. The <b>vector</b> command creates both a new Tcl command and associate array which are linked to the vector components. You can randomly access vector components though the elements of array. Not all indices are generated for the array, so printing the array (using the <b>parray</b> procedure) does not print out all the component values. You can use the Tcl command to access the array as a whole. You can copy, append, or sort vector using its command. If you need greater performance, or customized behavior, you can write your own C code to manage vectors.</p> <h2>EXAMPLE</h2>
<p>You create vectors using the <b>vector</b> command and its <b>create</b> operation.</p> <pre>
# Create a new vector. 
vector create y(50)</pre> <p>This creates a new vector named <b>y</b>. It has fifty components, by default, initialized to <b>0.0</b>. In addition, both a Tcl command and array variable, both named <b>y</b>, are created. You can use either the command or variable to query or modify components of the vector.</p> <pre>
# Set the first value. 
set y(0) 9.25
puts &quot;y has [y length] components&quot;</pre> <p>The array <b>y</b> can be used to read or set individual components of the vector. Vector components are indexed from zero. The array index must be a number less than the number of components. For example, it's an error if you try to set the 51st element of <b>y</b>.</p> <pre>
# This is an error. The vector only has 50 components.
set y(50) 0.02</pre> <p>You can also specify a range of indices using a colon (:) to separate the first and last indices of the range.</p> <pre>
# Set the first six components of y 
set y(0:5) 25.2</pre> <p>If you don't include an index, then it will default to the first and/or last component of the vector.</p> <pre>
# Print out all the components of y 
puts &quot;y = $y(:)&quot;</pre> <p>There are special non-numeric indices. The index <b>end</b>, specifies the last component of the vector. It's an error to use this index if the vector is empty (length is zero). The index <b>++end</b> can be used to extend the vector by one component and initialize it to a specific value. You can't read from the array using this index, though.</p> <pre>
# Extend the vector by one component.
set y(++end) 0.02</pre> <p>The other special indices are <b>min</b> and <b>max</b>. They return the current smallest and largest components of the vector.</p> <pre>
# Print the bounds of the vector
puts &quot;min=$y(min) max=$y(max)&quot;</pre> <p>To delete components from a vector, simply unset the corresponding array element. In the following example, the first component of <b>y</b> is deleted. All the remaining components of <b>y</b> will be moved down by one index as the length of the vector is reduced by one.</p> <pre>
# Delete the first component
unset y(0)
puts &quot;new first element is $y(0)&quot;</pre> <p>The vector's Tcl command can also be used to query or set the vector.</p> <pre>
# Create and set the components of a new vector
vector create x
x set { 0.02 0.04 0.06 0.08 0.10 0.12 0.14 0.16 0.18 0.20 }</pre> <p>Here we've created a vector <b>x</b> without a initial length specification. In this case, the length is zero. The <b>set</b> operation resets the vector, extending it and setting values for each new component.</p>
<p>There are several operations for vectors. The <b>range</b> operation lists the components of a vector between two indices.</p> <pre>
# List the components 
puts &quot;x = [x range 0 end]&quot;</pre> <p>You can search for a particular value using the <b>search</b> operation. It returns a list of indices of the components with the same value. If no component has the same value, it returns <b>&quot;&quot;</b>.</p> <pre>
# Find the index of the biggest component
set indices [x search $x(max)]</pre> <p>Other operations copy, append, or sort vectors. You can append vectors or new values onto an existing vector with the <b>append</b> operation.</p> <pre>
# Append assorted vectors and values to x
x append x2 x3 { 2.3 4.5 } x4</pre> <p>The <b>sort</b> operation sorts the vector. If any additional vectors are specified, they are rearranged in the same order as the vector. For example, you could use it to sort data points represented by x and y vectors.</p> <pre>
# Sort the data points
x sort y</pre> <p>The vector <b>x</b> is sorted while the components of <b>y</b> are rearranged so that the original x,y coordinate pairs are retained.</p>
<p>The <b>expr</b> operation lets you perform arithmetic on vectors. The result is stored in the vector.</p> <pre>
# Add the two vectors and a scalar
x expr { x + y }
x expr { x * 2 }</pre> <p>When a vector is modified, resized, or deleted, it may trigger call-backs to notify the clients of the vector. For example, when a vector used in the <b>graph</b> widget is updated, the vector automatically notifies the widget that it has changed. The graph can then redrawn itself at the next idle point. By default, the notification occurs when Tk is next idle. This way you can modify the vector many times without incurring the penalty of the graph redrawing itself for each change. You can change this behavior using the <b>notify</b> operation.</p> <pre>
# Make vector x notify after every change
x notify always
	...
# Never notify
x notify never
	...
# Force notification now
x notify now
# Set Tcl callback for update of Tktable widget .t.
x notify callback {.t conf -padx [.t cget -padx]; .t reread}
</pre> <p>To delete a vector, use the <b>vector delete</b> command. Both the vector and its corresponding Tcl command are destroyed.</p> <pre>
# Remove vector x
vector destroy x</pre> <p>The psuedo vector <b>last</b> can be used at the end of an expression to implement running totals. During execution it resolves to the result from the previous vector element evaluation.</p> <pre>
vector create A(10)
vector create B(10)
vector create S(10)
vector create T(10)
S expr A+B
T expr S+last; # Running total</pre>  <h2>SYNTAX</h2>
<p>Vectors are created using the <b>vector create</b> operation. Th <b>create</b> operation can be invoked in one of three forms:</p>
<dl> 
<dt><b>vector create </b><i>vecName</i></dt> 
<dd>This creates a new vector <i>vecName</i> which initially has no components.</dd> 
<dt><b>vector create </b><i>vecName</i>(<i>size</i>)</dt> 
<dd>This second form creates a new vector which will contain <i>size</i> number of components. The components will be indexed starting from zero (0). The default value for the components is <b>0.0</b>.</dd> 
<dt><b>vector create </b><i>vecName</i>(<i>rows,columns</i>)</dt> 
<dd>This form allows creation of a matrix with the specified columns and <i>rows*columns</i> elements. See the <i>matrix</i> section for more details.</dd> 
<dt><b>vector create </b><i>vecName</i>(<i>first</i>:<i>last</i>)</dt> 
<dd>The last form creates a new vector of indexed <i>first</i> through <i>last</i>. <i>First</i> and <i>last</i> can be any integer value so long as <i>first</i> is less than <i>last</i>.</dd>
</dl>
<p>Vector names must start with a letter and consist of letters, digits, or underscores.</p> <pre>
# Error: must start with letter
vector create 1abc</pre> <p>You can automatically generate vector names using the &quot;<b>#auto</b>&quot; vector name. The <b>create</b> operation will generate a unique vector name.</p> <pre>
set vec [vector create #auto]
puts &quot;$vec has [$vec length] components&quot;</pre>  <h3>VECTOR INDICES</h3>
<p>Vectors are indexed by integers. You can access the individual vector components via its array variable or Tcl command. The string representing the index can be an integer, a numeric expression, a range, or a special keyword.</p>
<p>The index must lie within the current range of the vector, otherwise an an error message is returned. Normally the indices of a vector are start from 0. But you can use the <b>offset</b> operation to change a vector's indices on-the-fly.</p> <pre>
puts $vecName(0)
vecName offset -5
puts $vecName(-5)</pre> <p>When <i>matrix numcols</i> is &gt; 1, 2D indexes are supported using ROW,COL form.</p> <pre>
vecName matrix numcols 3
puts vecName(0,2)</pre> <p>You can also use numeric expressions as indices. The result of the expression must be an integer value.</p> <pre>
set n 21
set vecName($n+3) 50.2</pre> <p>The following special non-numeric indices are available: <b>min</b>, <b>max</b>, <b>end</b>, and <b>++end</b>.</p> <pre>
puts &quot;min = $vecName($min)&quot;
set vecName(end) -1.2</pre> <p>The indices <b>min</b> and <b>max</b> will return the minimum and maximum values of the vector. Also available are: <b>prod</b>, <b>sum</b>, and <b>mean</b>. The index <b>end</b> returns the value of the last component in the vector. he index <b>end,0</b> returns the value of the last row in column 0 of the vector. The index <b>++end</b> is used to append new value onto the vector. It automatically extends the vector by numcols and sets its value.</p> <pre>
# Append an new component to the end
set vecName(++end) 3.2</pre> <p>A range of indices can be indicated by a colon (:).</p> <pre>
# Set the first six components to 1.0
set vecName(0:5) 1.0</pre> <p>If no index is supplied the first or last component is assumed.</p> <pre>
# Print the values of all the components
puts $vecName(:)</pre>  <h2>VECTOR OPERATIONS</h2>
<dl> 
<dt><b>vector configure </b><i>? -flush bool -watchunset bool -oldcreate bool -maxsize int -novariable bool -nocommand bool?</i></dt> 
<dd>The <b>configure</b> operation sets the default options used in creating vectors: these options are global to the interpreter. The <i>-maxsize</i> option, when non-zero, limits creation size. The <i>-oldcreate</i> enable the creation shortcut: <b>vector vec1 vec2 ...</b>. See the create command for details on the others. By default, these are all disabled or zero.</dd>
</dl><dl> 
<dt><b>vector create </b><i>vecName</i>?(<i>size</i>)?... ?<i>switches</i>?</dt> 
<dd>The <b>create</b> operation creates a new vector <i>vecName</i>. The <i>size</i> may be an integer, a START:END range or ROW,COL (see matrix). This creates both a Tcl command and array variable called <i>vecName</i>. The name <i>vecName</i> must be unique, so another Tcl command or array variable can not already exist in the current scope. You may access the components of the vector using the variable. If you change a value in the array, or unset an array element, the vector is updated to reflect the changes. When the variable <i>vecName</i> is unset, the vector and its Tcl command are also destroyed. <p>The vector has optional switches that affect how the vector is created. They are as follows:</p> </dd>
</dl> <dl> 
<dt><b>-variable </b><i>varName</i></dt> 
<dd>Specifies the name of a Tcl variable to be mapped to the vector. If the variable already exists, it is first deleted, then recreated. If <i>varName</i> is the empty string, then no variable will be mapped. You can always map a variable back to the vector using the vector's <b>variable</b> operation.</dd> 
<dt><b>-command </b><i>cmdName</i></dt> 
<dd>Maps a Tcl command to the vector. The vector can be accessed using <i>cmdName</i> and one of the vector instance operations. A Tcl command by that name cannot already exist. If <i>cmdName</i> is the empty string, no command mapping will be made.</dd> 
<dt><b>-watchunset </b><i>boolean</i></dt> 
<dd>Indicates that the vector should automatically delete itself if the variable associated with the vector is unset. By default, the vector will not be deleted. This is different from previous releases. Set <i>boolean</i> to &quot;true&quot; to get the old behavior.</dd> 
<dt><b>-flush </b><i>boolean</i></dt> 
<dd>Indicates that the vector should automatically flush the cached variable elements which unsets all the elements of the Tcl array variable associated with the vector, freeing memory associated with the variable. This includes both the hash table and the hash keys. The down side is that this effectively flushes the caching of vector elements in the array. This means that the subsequent reads of the array will require a decimal to string conversion. By default, flushing is disabled.</dd>
</dl> <dl> 
<dt><b>vector destroy </b><i>vecName</i> ?<i>vecName...</i>?</dt> 
<dd>Destroy vectors.</dd> 
<dt><b>vector expr </b><i>expression</i></dt> 

</dl>
<p>All binary operators take vectors as operands (remember that numbers are treated as one-component vectors).The exact action of binary operators depends upon the length of the second operand. If the second operand has only one component, then each element of the first vector operand is computed by that value. For example, the expression &quot;x * 2&quot; multiples all elements of the vector x by 2. If the second operand has more than one component, both operands must be the same length. Each pair of corresponding elements are computed. So &quot;x + y&quot; adds the the first components of x and y together, the second, and so on.</p><p>The valid operators are listed below, grouped in decreasing order of precedence:</p>
<dl> 
<dt><b>-  !</b></dt> 
<dd>Unary minus and logical NOT. The unary minus flips the sign of each component in the vector. The logical not operator returns a vector of whose values are 0.0 or 1.0. For each non-zero component 1.0 is returned, 0.0 otherwise.</dd> 
<dt><b>^</b></dt> 
<dd>Exponentiation.</dd> 
<dt><b>*  /  %</b></dt> 
<dd>Multiply, divide, remainder.</dd> 
<dt><b>+  -</b></dt> 
<dd>Add and subtract.</dd> 
<dt><b>&lt;&lt;  &gt;&gt;</b></dt> 
<dd>Left and right shift. Circularly shifts the values of the vector</dd> 
<dt><b>&lt;  &gt;  &lt;=  &gt;=</b></dt> 
<dd>Boolean less, greater, less than or equal, and greater than or equal. Each operator returns a vector of ones and zeros. If the condition is true, 1.0 is the component value, 0.0 otherwise.</dd> 
<dt><b>==  !=</b></dt> 
<dd>Boolean equal and not equal. Each operator returns a vector of ones and zeros. If the condition is true, 1.0 is the component value, 0.0 otherwise.</dd> 
<dt><b>&amp;&amp;</b></dt> 
<dd>Logical AND. Produces a 1 result if both operands are non-zero, 0 otherwise.</dd> 
<dt><b>||</b></dt> 
<dd>Logical OR. Produces a 0 result if both operands are zero, 1 otherwise.</dd> 
<dt><i>x</i><b>?</b><i>y</i><b>:</b><i>z</i></dt> 
<dd>If-then-else, as in C.</dd>
</dl>
<p>See the C manual for more details on the results produced by each operator. All of the binary operators group left-to-right within the same precedence level.</p>
<p>Several mathematical functions are supported for vectors. Each of the following functions invokes the math library function of the same name; see the manual entries for the library functions for details on what they do. The operation is applied to all elements of the vector returning the results. All functions take a vector operand. If no vector operand is used in the call, the current vector is assumed. eg.</p> <pre>
vector create aVec
aVec seq 0 100
aVec expr {2*abs(aVec)-1}
aVec length 100
aVec expr {2*row()}
vector expr {2*row()} ; # ERROR!</pre>  <pre>
<b>acos</b>	<b>cos</b>	<b>hypot</b>	<b>sinh</b> 
<b>asin</b>	<b>cosh</b>	<b>log</b>	<b>sqrt</b> 
<b>atan</b>	<b>exp</b>	<b>log10</b>	<b>tan</b>  
<b>ceil</b>	<b>floor</b>	<b>sin</b>	<b>tanh</b> </pre> <p>Additional functions are:</p>
<dl> 
<dt><b>abs</b></dt> 
<dd>Returns the absolute value of each component.</dd> 
<dt><b>random</b></dt> 
<dd>Returns a vector of non-negative values uniformly distributed between [0.0, 1.0) using <i>drand48</i>. The seed comes from the internal clock of the machine or may be set manual with the srandom function.</dd> 
<dt><b>round</b></dt> 
<dd>Rounds each component of the vector.</dd> 
<dt><b>srandom</b></dt> 
<dd>Initializes the random number generator using <i>srand48</i>. The high order 32-bits are set using the integral portion of the first vector component. All other components are ignored. The low order 16-bits are set to an arbitrary value.</dd>
</dl>
<p>The following functions return a single value.</p>
<dl> 
<dt><b>adev</b></dt> 
<dd>Returns the average deviation (defined as the sum of the absolute values of the differences between component and the mean, divided by the length of the vector).</dd> 
<dt><b>kurtosis</b></dt> 
<dd>Returns the degree of peakedness (fourth moment) of the vector.</dd> 
<dt><b>length</b></dt> 
<dd>Returns the number of components in the vector.</dd> 
<dt><b>max</b></dt> 
<dd>Returns the vector's maximum value.</dd> 
<dt><b>mean</b></dt> 
<dd>Returns the mean value of the vector.</dd> 
<dt><b>median</b></dt> 
<dd>Returns the median of the vector.</dd> 
<dt><b>min</b></dt> 
<dd>Returns the vector's minimum value.</dd> 
<dt><b>q1</b></dt> 
<dd>Returns the first quartile of the vector.</dd> 
<dt><b>q3</b></dt> 
<dd>Returns the third quartile of the vector.</dd> 
<dt><b>prod</b></dt> 
<dd>Returns the product of the components.</dd> 
<dt><b>sdev</b></dt> 
<dd>Returns the standard deviation (defined as the square root of the variance) of the vector.</dd> 
<dt><b>skew</b></dt> 
<dd>Returns the skewness (or third moment) of the vector. This characterizes the degree of asymmetry of the vector about the mean.</dd> 
<dt><b>sum</b></dt> 
<dd>Returns the sum of the components.</dd> 
<dt><b>var</b></dt> 
<dd>Returns the variance of the vector. The sum of the squared differences between each component and the mean is computed. The variance is the sum divided by the length of the vector minus 1.</dd>
</dl>
<p>This last set of functions returns a vector of the same length as the argument.</p>
<dl> 
<dt><b>invert</b></dt> 
<dd>Returns vector with elements in reversed order.</dd> 
<dt><b>norm</b></dt> 
<dd>Scales the values of the vector to lie in the range [0.0..1.0].</dd> 
<dt><b>row</b></dt> 
<dd>Psuedo function to get the current row.</dd> 
<dt><b>sort</b></dt> 
<dd>Returns the vector components sorted in ascending order.</dd> 
<dt><b>shift(nVec,N)</b></dt> 
<dd>This is the only function taking a second arg. It provides a version of <i>nvec</i> shifted by N places. When N is a scalar or vector with only one element, shift fills vacant area with 0. Otherwise the second element of <i>nVec</i> is used for the fill value. One use for this is providing running totals.</dd>
</dl> <dl> 
<dt><b>vector names </b>?<i>pattern</i>?</dt> 
<dd>Return names of all defined vectors.</dd>
</dl><dl> 
<dt><b>vector op</b> <i>operation vecName</i> ?<i>arg</i>?...</dt> 
<dd>Invoke instance operation. Supported operations are defined in the next section. Op is the only way to invoke instance operation sub-commands when -command is defined as empty in a vector. It also allows writing vector code that is checkable by a syntax checkers. eg.</dd>
</dl> <pre>
vector create v1
v1 op append {1 2 3}
v1 op modify 1 2.1
</pre>  <h2>INSTANCE OPERATIONS</h2>
<p>You can also use the vector's Tcl command to query or modify it. The general form is</p> <pre><i>vecName </i><i>operation</i> ?<i>arg</i>?...</pre> <p>Note this is equivalent to the form:</p> <pre><b>vector op</b> <i>operation vecName</i> ?<i>arg</i>?...</pre> <p>Both <i>operation</i> and its arguments determine the exact behavior of the command. The operations available for vectors are listed below.</p>
<dl> 
<dt><i>vecName </i><b>+</b> <i>item</i></dt> 
<dd><i>vecName </i><b>-</b> <i>item</i> <i>vecName </i><b>*</b> <i>item</i> <i>vecName </i><b>/</b> <i>item</i> Perform binary op and return result as a list.</dd> 
<dt><i>vecName </i><b>append</b> <i>item</i> ?<i>item</i>?...</dt> 
<dd>Appends the component values from <i>item</i> to <i>vecName</i>. <i>Item</i> can be either the name of a vector or a list of numeric values.</dd> 
<dt><i>vecName </i><b>binread</b> <i>channel</i> ?<i>length</i>? ?<i>switches</i>?</dt> 
<dd>Reads binary values from a Tcl channel. Values are either appended to the end of the vector or placed at a given index (using the <b>-at</b> option), overwriting existing values. Data is read until EOF is found on the channel or a specified number of values <i>length</i> are read (note that this is not necessarily the same as the number of bytes). The following switches are supported:</dd>
</dl> <dl> 
<dt><b>-swap</b></dt> 
<dd>Swap bytes and words. The default endian is the host machine.</dd> 
<dt><b>-at </b><i>index</i></dt> 
<dd>New values will start at vector index <i>index</i>. This will overwrite any current values.</dd> 
<dt><b>-format</b> <i>format</i></dt> 
<dd>Specifies the format of the data. <i>Format</i> can be one of the following: &quot;i1&quot;, &quot;i2&quot;, &quot;i4&quot;, &quot;i8&quot;, &quot;u1, &quot;u2&quot;, &quot;u4&quot;, &quot;u8&quot;, &quot;r4&quot;, &quot;r8&quot;, or &quot;r16&quot;. The number indicates the number of bytes required for each value. The letter indicates the type: &quot;i&quot; for signed, &quot;u&quot; for unsigned, &quot;r&quot; or real. The default format is &quot;r16&quot;.</dd>
</dl> <dl> 
<dt><i>vecName </i><b>binwrite</b> <i>channel</i> ?<i>length</i>? ?<i>-at index</i>?</dt> 
<dd>Like <b>binread</b>, but writes data.</dd> 
<dt><i>vecName </i><b>clear</b></dt> 
<dd>Clears the element indices from the array variable associated with <i>vecName</i>. This doesn't affect the components of the vector. By default, the number of entries in the Tcl array doesn't match the number of components in the vector. This is because its too expensive to maintain decimal strings for both the index and value for each component. Instead, the index and value are saved only when you read or write an element with a new index. This command removes the index and value strings from the array. This is useful when the vector is large.</dd> 
<dt><i>vecName </i><b>delete</b> <i>index</i> ?<i>index</i>?...</dt> 
<dd>Deletes the <i>index</i>th component from the vector <i>vecName</i>. <i>Index</i> is the index of the element to be deleted. This is the same as unsetting the array variable element <i>index</i>. The vector is compacted after all the indices have been deleted.</dd> 
<dt><i>vecName </i><b>dup</b> <i>destName</i></dt> 
<dd>Copies <i>vecName</i> to <i>destName</i>. <i>DestName</i> is the name of a destination vector. If a vector <i>destName</i> already exists, it is overwritten with the components of <i>vecName</i>. Otherwise a new vector is created.</dd> 
<dt><i>vecName </i><b>expr</b> <i>expression</i></dt> 
<dd>Computes the expression and resets the values of the vector accordingly. Both scalar and vector math operations are allowed. All values in expressions are either real numbers or names of vectors. All numbers are treated as one component vectors.</dd> 
<dt><i>vecName </i><b>index</b> <i>index</i> ?<i>value</i>?...</dt> 
<dd>Get/set individual vector values. This provides element updating when <i>-variable</i> is set to empty.</dd> 
<dt><i>vecName </i><b>insert</b> <i>index</i> <i>item</i> ?<i>item</i>?...</dt> 
<dd>Inserts the component values from <i>item</i> to <i>vecName</i> at <i>index</i> <i>Item</i> can be either the name of a vector or a list of numeric values.</dd> 
<dt><i>vecName </i><b>length</b> ?<i>newSize</i>?</dt> 
<dd>Queries or resets the number of components in <i>vecName</i>. <i>NewSize</i> is a number specifying the new size of the vector. If <i>newSize</i> is smaller than the current size of <i>vecName</i>, <i>vecName</i> is truncated. If <i>newSize</i> is greater, the vector is extended and the new components are initialized to <b>0.0</b>. If no <i>newSize</i> argument is present, the current length of the vector is returned.</dd> 
<dt><i>vecName </i><b>matrix </b><i> ...</i></dt> 
<dd>Matrix provides a 2D array view into 1D data. It provides indexing operations in ROW,COL form making it suitable for use with TkTable. Data storage remains unchanged: vectors are still just a single long array. For example, here are two ways to create a 3 column by 10 row matrix:</dd>
</dl> <pre>
vector create aVec(10,3)
vector create bVec(30)
bVec matrix numcols 3
set aVec(0,0) 99
set bVec(29,2) -99
aVec append {5 6 7}; # aVec now has 11 rows.
aVec append 1 2;     # Now aVec has 13 rows!
</pre> <p>Note that data is appended only in increments of numcols. Elements 0-2 make up the first row, 3-5 the second, etc. Elements will appear only in increments of the column size.</p> <dl> 
<dt><i>vecName </i><b>matrix copy </b><i>dstcolumn</i> <i>srccolumn</i> <i>?srcVec?</i></dt> 
<dd>Copy a column of element values to column <i>dstcolumn</i> from <i>srccolumn</i>. If vector <i>srcVec</i> is given, and not the same as <i>vecName</i>, the columns numbers must be different. If the <i>srcVec</i> column is longer, <i>vecName</i> will be extended. If shorter, remaining destination values are not overwritten.</dd> 
<dt><i>vecName </i><b>matrix delete </b><i>column</i>.</dt> 
<dd>Delete elements in a column. Note that <b>numcols</b>, which must be greater than 1, will be decremented.</dd> 
<dt><i>vecName </i><b>matrix get </b><i>column</i></dt> 
<dd>Get the element in a column: this number must be less than <b>numcols</b>. Note that <b>numcols</b> must be non-zero.</dd> 
<dt><i>vecName </i><b>matrix insert </b><i>column</i> <i>?initvalue?</i> .</dt> 
<dd>Insert a new column of elements at column (default 0). The new column is initialized with <i>initvalue</i>, or <i>0.0</i> if not specified. Note that <b>numcols</b> will be incremented.</dd> 
<dt><i>vecName </i><b>matrix multiply </b><i>srcVec</i> ?<i>dstVec</i>?</dt> 
<dd>Perform matrix multiplication using <b>srcVec</b>, placing results either in <b>dstVec</b>, or returned as a list. The numrows of <i>srcVec</i> must equal numcols in <i>vecName</i>. One application for multiply is coordinate transformation.</dd> 
<dt><i>vecName </i><b>matrix numcols </b><i>?size?</i></dt> 
<dd>Get or set the number of columns for a vectors data. Values &gt;1 enable array variables to accept 2d matrix indexes. For example with a numcols of 10, <b>$vec1(1,2)</b> refers to the 13th element in the vector. A vectors size is also constrained to multiples of numcols, as is it's offset. By default, numcols is 1.</dd> 
<dt><i>vecName </i><b>matrix numrows </b><i>?size?</i></dt> 
<dd>Get or set the length of rows in a columns for a vector. By default, this is just the <i>vector length/numcols</i>. Setting this value simply provides a convenient way to increase or decrease the vector size by multiples of <i>numcols</i>.</dd> 
<dt><i>vecName </i><b>matrix set </b><i>column</i> <i>?valuelist?</i></dt> 
<dd>Set value elements in a column: this number must be less than <b>numcols</b>. The <i>valuelist</i> is a list values. If this list is shorter than the column, it's last value is used for all remaining columns. The column gets set to the values of <i>item</i>, or <i>0.0</i> by default.</dd> 
<dt><i>vecName </i><b>matrix shift </b><i>column</i> <i>amount</i> ?<i>startoffset</i>?</dt> 
<dd>Shifts the values of a column by integer in<i>amount</i>. A negative value shifts upward. The <i>startoffset</i> indicates where to start shifting from.</dd> 
<dt><i>vecName </i><b>matrix sort </b><i>column</i> <i>?-reverse?</i></dt> 
<dd>Sort the vector by the given column.</dd> 
<dt><i>vecName </i><b>matrix transpose</b></dt> 
<dd>Transpose all columns with rows in matrix. Note that this is a no-op if <b>numcols</b> is 1. Otherwise, numcols will change to <b>vectorLength/numcols</b>.</dd>
</dl> <dl> 
<dt><i>vecName </i><b>merge</b> <i>srcName</i> ?<i>srcName</i>?...</dt> 
<dd>Merges the named vectors into a single vector. The resulting vector is formed by merging the components of each source vector one index at a time.</dd> 
<dt><i>vecName </i><b>notify</b> ?<i>keyword</i>? ?<i>script</i>?</dt> 
<dd>Queries or controls how vector clients are notified of changes to the vector. Also allows setting a notifier callback. The exact behavior is determined by <i>keyword</i>.</dd>
</dl> <dl> 
<dt><b>always</b></dt> 
<dd>Indicates that clients are to be notified immediately whenever the vector is updated.</dd> 
<dt><b>never</b></dt> 
<dd>Indicates that no clients are to be notified.</dd> 
<dt><b>whenidle</b></dt> 
<dd>Indicates that clients are to be notified at the next idle point whenever the vector is updated.</dd> 
<dt><b>now</b></dt> 
<dd>If any client notifications is currently pending, they are notified immediately.</dd> 
<dt><b>cancel</b></dt> 
<dd>Cancels pending notifications of clients using the vector.</dd> 
<dt><b>pending</b></dt> 
<dd>Returns <b>1</b> if a client notification is pending, and <b>0</b> otherwise.</dd> 
<dt><b>callback</b> ?<i>script</i>?</dt> 
<dd>Query or set a Tcl callback script that is evaluated when a vector is updated.</dd>
</dl> <dl> 
<dt><i>vecName </i><b>populate</b> <i>destName</i> ?<i>density</i>?</dt> 
<dd>Creates a vector <i>destName</i> which is a superset of <i>vecName</i>. <i>DestName</i> will include all the components of <i>vecName</i>, in addition the interval between each of the original components will contain a <i>density</i> number of new components, whose values are evenly distributed between the original components values. This is useful for generating abscissas to be interpolated along a spline.</dd> 
<dt><i>vecName </i><b>range</b> <i>firstIndex</i> ?<i>lastIndex</i>?...</dt> 
<dd>Returns a list of numeric values representing the vector components between two indices. Both <i>firstIndex</i> and <i>lastIndex</i> are indices representing the range of components to be returned. If <i>lastIndex</i> is less than <i>firstIndex</i>, the components are listed in reverse order.</dd> 
<dt><i>vecName </i><b>search</b> <i>value</i> ?<i>value</i>?</dt> 
<dd>Searches for a value or range of values among the components of <i>vecName</i>. If one <i>value</i> argument is given, a list of indices of the components which equal <i>value</i> is returned. If a second <i>value</i> is also provided, then the indices of all components which lie within the range of the two values are returned. If no components are found, then <b>&quot;&quot;</b> is returned.</dd> 
<dt><i>vecName </i><b>set</b> <i>item</i></dt> 
<dd>Resets the components of the vector to <i>item</i>. <i>Item</i> can be either a list of numeric expressions or another vector.</dd> 
<dt><i>vecName </i><b>seq</b> <i>start</i> ?<i>finish</i>? ?<i>step</i>?</dt> 
<dd>Generates a sequence of values starting with the value <i>start</i>. <i>Finish</i> indicates the terminating value of the sequence. The vector is automatically resized to contain just the sequence. If three arguments are present, <i>step</i> designates the interval. <p>With only two arguments (no <i>finish</i> argument), the sequence will continue until the vector is filled. With one argument, the interval defaults to 1.0.</p> </dd> 
<dt><i>vecName </i><b>sort</b> ?<b>-reverse</b>? ?<i>argName</i>?...</dt> 
<dd>Sorts the vector <i>vecName</i> in increasing order. If the <b>-reverse</b> flag is present, the vector is sorted in decreasing order. If other arguments <i>argName</i> are present, they are the names of vectors which will be rearranged in the same manner as <i>vecName</i>. Each vector must be the same length as <i>vecName</i>. You could use this to sort the x vector of a graph, while still retaining the same x,y coordinate pairs in a y vector.</dd> 
<dt><i>vecName </i><b>split</b> <i>dstName</i> ?<i>dstName</i>?...</dt> 
<dd>Split the vector into a multiple vectors. The resulting N vectors each contain the mod-Nth element from source.</dd> 
<dt><i>vecName </i><b>variable</b> <i>varName</i></dt> 
<dd>Maps a Tcl variable to the vector, creating another means for accessing the vector. The variable <i>varName</i> can't already exist. This overrides any current variable mapping the vector may have.</dd>
</dl> <h2>C LANGUAGE API</h2>
<p>You can create, modify, and destroy vectors from C code, using library routines. You need to include the header file <b>blt.h</b>. It contains the definition of the structure <b>Blt_Vector</b>, which represents the vector. It appears below.</p> <pre>
typedef struct {
    double *<i>valueArr</i>; 
    int <i>numValues</i>;    
    int <i>arraySize</i>;    
    double <i>min</i>, <i>max</i>;  
} <b>Blt_Vector</b>;</pre> <p>The field <i>valueArr</i> points to memory holding the vector components. The components are stored in a double precision array, whose size size is represented by <i>arraySize</i>. <i>NumValues</i> is the length of vector. The size of the array is always equal to or larger than the length of the vector. <i>Min</i> and <i>max</i> are minimum and maximum component values.</p> <h2>LIBRARY ROUTINES</h2>
<p>The following routines are available from C to manage vectors. Vectors are identified by the vector name.</p>
<p><b>Blt_CreateVector</b></p> <dl> 
<dt>Synopsis:</dt> 

</dl> <pre>
int <b>Blt_CreateVector</b> (<i>interp</i>, <i>vecName</i>, <i>length</i>, <i>vecPtrPtr</i>)</pre> <pre>Tcl_Interp *<i>interp</i>;
char *<i>vecName</i>;
int <i>length</i>;
Blt_Vector **<i>vecPtrPtr</i>;</pre>  
<dl> 
<dt>Description:</dt> 
<dd>Creates a new vector <i>vecName</i> with a length of <i>length</i>. <b>Blt_CreateVector</b> creates both a new Tcl command and array variable <i>vecName</i>. Neither a command nor variable named <i>vecName</i> can already exist. A pointer to the vector is placed into <i>vecPtrPtr</i>.</dd> 
<dt>Results:</dt> 
<dd>Returns <b>TCL_OK</b> if the vector is successfully created. If <i>length</i> is negative, a Tcl variable or command <i>vecName</i> already exists, or memory cannot be allocated for the vector, then <b>TCL_ERROR</b> is returned and <i>interp-&gt;result</i> will contain an error message.</dd>
</dl> 
<p><b>Blt_DeleteVectorByName</b></p> <dl> 
<dt>Synopsis:</dt> 

</dl> <pre>
int <b>Blt_DeleteVectorByName</b> (<i>interp</i>, <i>vecName</i>)</pre> <pre>Tcl_Interp *<i>interp</i>;
char *<i>vecName</i>;</pre>  
<dl> 
<dt>Description:</dt> 
<dd>Removes the vector <i>vecName</i>. <i>VecName</i> is the name of a vector which must already exist. Both the Tcl command and array variable <i>vecName</i> are destroyed. All clients of the vector will be notified immediately that the vector has been destroyed.</dd> 
<dt>Results:</dt> 
<dd>Returns <b>TCL_OK</b> if the vector is successfully deleted. If <i>vecName</i> is not the name a vector, then <b>TCL_ERROR</b> is returned and <i>interp-&gt;result</i> will contain an error message.</dd>
</dl> 
<p><b>Blt_DeleteVector</b></p> <dl> 
<dt>Synopsis:</dt> 

</dl> <pre>
int <b>Blt_DeleteVector</b> (<i>vecPtr</i>)</pre> <pre>Blt_Vector *<i>vecPtr</i>;</pre>  
<dl> 
<dt>Description:</dt> 
<dd>Removes the vector pointed to by <i>vecPtr</i>. <i>VecPtr</i> is a pointer to a vector, typically set by <b>Blt_GetVector</b> or <b>Blt_CreateVector</b>. Both the Tcl command and array variable of the vector are destroyed. All clients of the vector will be notified immediately that the vector has been destroyed.</dd> 
<dt>Results:</dt> 
<dd>Returns <b>TCL_OK</b> if the vector is successfully deleted. If <i>vecName</i> is not the name a vector, then <b>TCL_ERROR</b> is returned and <i>interp-&gt;result</i> will contain an error message.</dd>
</dl> 
<p><b>Blt_GetVector</b></p> <dl> 
<dt>Synopsis:</dt> 

</dl> <pre>
int <b>Blt_GetVector</b> (<i>interp</i>, <i>vecName</i>, <i>vecPtrPtr</i>)</pre> <pre>Tcl_Interp *<i>interp</i>;
char *<i>vecName</i>;
Blt_Vector **<i>vecPtrPtr</i>;</pre>  
<dl> 
<dt>Description:</dt> 
<dd>Retrieves the vector <i>vecName</i>. <i>VecName</i> is the name of a vector which must already exist. <i>VecPtrPtr</i> will point be set to the address of the vector.</dd> 
<dt>Results:</dt> 
<dd>Returns <b>TCL_OK</b> if the vector is successfully retrieved. If <i>vecName</i> is not the name of a vector, then <b>TCL_ERROR</b> is returned and <i>interp-&gt;result</i> will contain an error message.</dd>
</dl> 
<p><b>Blt_ResetVector</b></p>
 <dl> 
<dt>Synopsis:</dt> 

</dl> <pre>
int <b>Blt_ResetVector</b> (<i>vecPtr</i>, <i>dataArr</i>, 
	<i>numValues</i>, <i>arraySize</i>, <i>freeProc</i>)</pre> <pre>Blt_Vector *<i>vecPtr</i>;
double *<i>dataArr</i>;
int *<i>numValues</i>;
int *<i>arraySize</i>;
Tcl_FreeProc *<i>freeProc</i>;</pre>  
<dl> 
<dt>Description:</dt> 
<dd>Resets the components of the vector pointed to by <i>vecPtr</i>. Calling <b>Blt_ResetVector</b> will trigger the vector to dispatch notifications to its clients. <i>DataArr</i> is the array of doubles which represents the vector data. <i>NumValues</i> is the number of elements in the array. <i>ArraySize</i> is the actual size of the array (the array may be bigger than the number of values stored in it). <i>FreeProc</i> indicates how the storage for the vector component array (<i>dataArr</i>) was allocated. It is used to determine how to reallocate memory when the vector is resized or destroyed. It must be <b>TCL_DYNAMIC</b>, <b>TCL_STATIC</b>, <b>TCL_VOLATILE</b>, or a pointer to a function to free the memory allocated for the vector array. If <i>freeProc</i> is <b>TCL_VOLATILE</b>, it indicates that <i>dataArr</i> must be copied and saved. If <i>freeProc</i> is <b>TCL_DYNAMIC</b>, it indicates that <i>dataArr</i> was dynamically allocated and that Tcl should free <i>dataArr</i> if necessary. <b>Static</b> indicates that nothing should be done to release storage for <i>dataArr</i>.</dd> 
<dt>Results:</dt> 
<dd>Returns <b>TCL_OK</b> if the vector is successfully resized. If <i>newSize</i> is negative, a vector <i>vecName</i> does not exist, or memory cannot be allocated for the vector, then <b>TCL_ERROR</b> is returned and <i>interp-&gt;result</i> will contain an error message.</dd>
</dl> 
<p><b>Blt_ResizeVector</b></p> <dl> 
<dt>Synopsis:</dt> 

</dl> <pre>
int <b>Blt_ResizeVector</b> (<i>vecPtr</i>, <i>newSize</i>)</pre> <pre>Blt_Vector *<i>vecPtr</i>;
int <i>newSize</i>;</pre>  
<dl> 
<dt>Description:</dt> 
<dd>Resets the length of the vector pointed to by <i>vecPtr</i> to <i>newSize</i>. If <i>newSize</i> is smaller than the current size of the vector, it is truncated. If <i>newSize</i> is greater, the vector is extended and the new components are initialized to <b>0.0</b>. Calling <b>Blt_ResetVector</b> will trigger the vector to dispatch notifications.</dd> 
<dt>Results:</dt> 
<dd>Returns <b>TCL_OK</b> if the vector is successfully resized. If <i>newSize</i> is negative or memory can not be allocated for the vector, then <b>TCL_ERROR</b> is returned and <i>interp-&gt;result</i> will contain an error message.  </dd>
</dl>
<p><b>Blt_VectorExists</b></p> <dl> 
<dt>Synopsis:</dt> 

</dl> <pre>
int <b>Blt_VectorExists</b> (<i>interp</i>, <i>vecName</i>)</pre> <pre>Tcl_Interp *<i>interp</i>;
char *<i>vecName</i>;</pre>  
<dl> 
<dt>Description:</dt> 
<dd>Indicates if a vector named <i>vecName</i> exists in <i>interp</i>.</dd> 
<dt>Results:</dt> 
<dd>Returns <b>1</b> if a vector <i>vecName</i> exists and <b>0</b> otherwise.</dd>
</dl> 
<p>If your application needs to be notified when a vector changes, it can allocate a unique <i>client identifier</i> for itself. Using this identifier, you can then register a call-back to be made whenever the vector is updated or destroyed. By default, the call-backs are made at the next idle point. This can be changed to occur at the time the vector is modified. An application can allocate more than one identifier for any vector. When the client application is done with the vector, it should free the identifier.</p>
<p>The call-back routine must of the following type.</p> <pre>
</pre> <pre>typedef void (<b>Blt_VectorChangedProc</b>) (Tcl_Interp *<i>interp</i>, </pre> <pre>ClientData <i>clientData</i>, Blt_VectorNotify <i>notify</i>);</pre>   <p> <br/> <i>ClientData</i> is passed to this routine whenever it is called. You can use this to pass information to the call-back. The <i>notify</i> argument indicates whether the vector has been updated of destroyed. It is an enumerated type.</p> <pre>
</pre> <pre>typedef enum {
    <b>BLT_VECTOR_NOTIFY_UPDATE</b>=1,
    <b>BLT_VECTOR_NOTIFY_DESTROY</b>=2
} <b>Blt_VectorNotify</b>;

</pre>  
<p><b>Blt_AllocVectorId</b></p> <dl> 
<dt>Synopsis:</dt> 

</dl> <pre>
Blt_VectorId <b>Blt_AllocVectorId</b> (<i>interp</i>, <i>vecName</i>)</pre> <pre>Tcl_Interp *<i>interp</i>;
char *<i>vecName</i>;</pre>  
<dl> 
<dt>Description:</dt> 
<dd>Allocates an client identifier for with the vector <i>vecName</i>. This identifier can be used to specify a call-back which is triggered when the vector is updated or destroyed.</dd> 
<dt>Results:</dt> 
<dd>Returns a client identifier if successful. If <i>vecName</i> is not the name of a vector, then <b>NULL</b> is returned and <i>interp-&gt;result</i> will contain an error message.</dd>
</dl> 
<p><b>Blt_GetVectorById</b></p> <dl> 
<dt>Synopsis:</dt> 

</dl> <pre>
int <b>Blt_GetVector</b> (<i>interp</i>, <i>clientId</i>, <i>vecPtrPtr</i>)</pre> <pre>Tcl_Interp *<i>interp</i>;
Blt_VectorId <i>clientId</i>;
Blt_Vector **<i>vecPtrPtr</i>;</pre>  
<dl> 
<dt>Description:</dt> 
<dd>Retrieves the vector used by <i>clientId</i>. <i>ClientId</i> is a valid vector client identifier allocated by <b>Blt_AllocVectorId</b>. <i>VecPtrPtr</i> will point be set to the address of the vector.</dd> 
<dt>Results:</dt> 
<dd>Returns <b>TCL_OK</b> if the vector is successfully retrieved.</dd>
</dl> 
<p><b>Blt_SetVectorChangedProc</b></p> <dl> 
<dt>Synopsis:</dt> 

</dl> <pre>
void <b>Blt_SetVectorChangedProc</b> (<i>clientId</i>, <i>proc</i>, <i>clientData</i>);</pre> <pre>Blt_VectorId <i>clientId</i>;
Blt_VectorChangedProc *<i>proc</i>;
ClientData *<i>clientData</i>;</pre>  
<dl> 
<dt>Description:</dt> 
<dd>Specifies a call-back routine to be called whenever the vector associated with <i>clientId</i> is updated or deleted. <i>Proc</i> is a pointer to call-back routine and must be of the type <b>Blt_VectorChangedProc</b>. <i>ClientData</i> is a one-word value to be passed to the routine when it is invoked. If <i>proc</i> is <b>NULL</b>, then the client is not notified.</dd> 
<dt>Results:</dt> 
<dd>The designated call-back procedure will be invoked when the vector is updated or destroyed.</dd>
</dl> 
<p><b>Blt_FreeVectorId</b></p> <dl> 
<dt>Synopsis:</dt> 

</dl> <pre>
void <b>Blt_FreeVectorId</b> (<i>clientId</i>);</pre> <pre>Blt_VectorId <i>clientId</i>;</pre>  
<dl> 
<dt>Description:</dt> 
<dd>Frees the client identifier. Memory allocated for the identifier is released. The client will no longer be notified when the vector is modified.</dd> 
<dt>Results:</dt> 
<dd>The designated call-back procedure will be no longer be invoked when the vector is updated or destroyed.</dd>
</dl> 
<p><b>Blt_NameOfVectorId</b></p> <dl> 
<dt>Synopsis:</dt> 

</dl> <pre>
char *<b>Blt_NameOfVectorId</b> (<i>clientId</i>);</pre> <pre>Blt_VectorId <i>clientId</i>;</pre>  
<dl> 
<dt>Description:</dt> 
<dd>Retrieves the name of the vector associated with the client identifier <i>clientId</i>.</dd> 
<dt>Results:</dt> 
<dd>Returns the name of the vector associated with <i>clientId</i>. If <i>clientId</i> is not an identifier or the vector has been destroyed, <b>NULL</b> is returned.</dd>
</dl> 
<p><b>Blt_InstallIndexProc</b></p> <dl> 
<dt>Synopsis:</dt> 

</dl> <pre>
void <b>Blt_InstallIndexProc</b> (<i>indexName</i>, <i>procPtr</i>)</pre> <pre>char *<i>indexName</i>;
Blt_VectorIndexProc *<i>procPtr</i>;</pre>  
<dl> 
<dt>Description:</dt> 
<dd>Registers a function to be called to retrieved the index <i>indexName</i> from the vector's array variable. <p>typedef double Blt_VectorIndexProc(Vector *vecPtr);</p> <p>The function will be passed a pointer to the vector. The function must return a double representing the value at the index.</p> </dd> 
<dt>Results:</dt> 
<dd>The new index is installed into the vector.</dd>
</dl> <h2>C API EXAMPLE</h2>
<p>The following example opens a file of binary data and stores it in an array of doubles. The array size is computed from the size of the file. If the vector &quot;data&quot; exists, calling <b>Blt_VectorExists</b>, <b>Blt_GetVector</b> is called to get the pointer to the vector. Otherwise the routine <b>Blt_CreateVector</b> is called to create a new vector and returns a pointer to it. Just like the Tcl interface, both a new Tcl command and array variable are created when a new vector is created. It doesn't make any difference what the initial size of the vector is since it will be reset shortly. The vector is updated when <b>lt_ResetVector</b> is called. Blt_ResetVector makes the changes visible to the Tcl interface and other vector clients (such as a graph widget).</p>
 <pre>
#include &lt;tcl.h&gt;
#include &lt;blt.h&gt;				
...
Blt_Vector *vecPtr;
double *newArr;
FILE *f;
struct stat statBuf;
int numBytes, numValues;
f = fopen(&quot;binary.dat&quot;, &quot;r&quot;);
fstat(fileno(f), &amp;statBuf);
numBytes = (int)statBuf.st_size;
/* Allocate an array big enough to hold all the data */
newArr = (double *)malloc(numBytes);
numValues = numBytes / sizeof(double);
fread((void *)newArr, numValues, sizeof(double), f);
fclose(f);
if (Blt_VectorExists(interp, &quot;data&quot;))  {
    if (Blt_GetVector(interp, &quot;data&quot;, &amp;vecPtr) != TCL_OK) {
	return TCL_ERROR;
    }
} else {
   if (Blt_CreateVector(interp, &quot;data&quot;, 0, &amp;vecPtr) != TCL_OK) {
	return TCL_ERROR;
   }
}
/* 
 * Reset the vector. Clients will be notified when Tk is idle. 
 * TCL_DYNAMIC tells the vector to free the memory allocated 
 * if it needs to reallocate or destroy the vector.
 */
if (Blt_ResetVector(vecPtr, newArr, numValues, numValues, 
	TCL_DYNAMIC) != TCL_OK) {
    return TCL_ERROR;
}</pre>  <h2>INCOMPATIBILITIES</h2>
<p>In previous versions, if the array variable isn't global (i.e. local to a Tcl procedure), the vector is automatically destroyed when the procedure returns.</p> <pre>
proc doit {} {
    # Temporary vector x
    vector x(10)
    set x(9) 2.0
      ...
}</pre> 
<p>This has changed. Variables are not automatically destroyed when their variable is unset. You can restore the old behavior by setting the &quot;-watchunset&quot; switch. <br/>
</p>
 <h2>KEYWORDS</h2>
<p>vector, graph, widget</p>
