---
title: "r3.mapcalc(1)"
name: "r3-mapcalc"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r3-mapcalc/"
description: "r3.mapcalc – Raster map calculator."
---

<p><i></i><b>r3.mapcalc</b> - Raster map calculator.</p> <h2>KEYWORDS</h2>
<p>raster, algebra</p> <h2>SYNOPSIS</h2>
<p>r3.mapcalc r3.mapcalc --help r3.mapcalc [-sl] [expression=string] [region=string] [file=name] [seed=integer] [nprocs=integer] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-s</b></dt> 
<dd>Generate random seed (result is non-deterministic) [deprecated] <br/> This flag is deprecated and will be removed in a future release. Seeding is automatic or use parameter seed.</dd> 
<dt><b>-l</b></dt> 
<dd>List input and output maps</dd> 
<dt><b>--overwrite</b></dt> 
<dd>Allow output files to overwrite existing files</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>expression</b>=<i>string</i></dt> 
<dd>Expression to evaluate</dd> 
<dt><b>region</b>=<i>string</i></dt> 
<dd>The computational region that should be used. <br/> Options: <i>current, intersect, union</i> <br/> Default: <i>current</i> <br/> <b>current</b>: current uses the current region of the mapset <br/> <b>intersect</b>: intersect computes the intersection region between all input maps and uses the smallest resolution <br/> <b>union</b>: union computes the union extent of all map regions and uses the smallest resolution</dd> 
<dt><b>file</b>=<i>name</i></dt> 
<dd>File containing expression(s) to evaluate</dd> 
<dt><b>seed</b>=<i>integer</i></dt> 
<dd>Seed value for the random number generator <br/> Using the same seed ensures identical results, while a randomly generated seed produces different outcomes in each run.</dd> 
<dt><b>nprocs</b>=<i>integer</i></dt> 
<dd>Number of threads for parallel computing <br/> 0: use OpenMP default; &gt;0: use nprocs; &lt;0: use MAX-nprocs <br/> Default: <i>0</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r3.mapcalc</i> performs arithmetic on raster map layers. New raster map layers can be created which are arithmetic expressions involving existing raster map layers, integer or floating point constants, and functions.</p> <h3>Program use</h3>
<p><i>r3.mapcalc</i> expression have the form:</p>
<p><b>result =</b><i> expression</i></p>
<p>where <i>result</i> is the name of a raster map layer to contain the result of the calculation and <b>expression</b> is any legal arithmetic expression involving existing raster map layers (except <i>result</i> itself), integer or floating point constants, and functions known to the calculator. Parentheses are allowed in the expression and may be nested to any depth. <i>result</i> will be created in the user’s current mapset.</p>
<p>As <b>expression=</b> is the first option, it is the default. This means that passing an expression on the command line is possible as long as the expression is quoted and a space is included before the first <i>=</i> sign. Example (’foo’ is the resulting map): <br/>
</p>
<pre>r3.mapcalc &quot;foo = 1&quot;
</pre><p>or:
</p><pre>r3.mapcalc ’foo = 1’
</pre><p>An unquoted expression (i.e. split over multiple arguments) won’t work, nor will omitting the space before the = sign:
</p><pre>r3.mapcalc ’foo=1’
Sorry, &lt;foo&gt; is not a valid parameter
</pre><p>If no options are given, it manufactures &quot;file=-&quot; (which reads from stdin), so you can continue to use e.g.:
</p><pre>r3.mapcalc &lt; file
</pre><p>or:
</p><pre>r3.mapcalc &lt;&lt;EOF
foo = 1
EOF
</pre><p>But unless you need compatibility with previous versions, use file= explicitly, e.g.:
</p><pre>r3.mapcalc file=file
</pre><p>or:
</p><pre>r3.mapcalc file=- &lt;&lt;EOF
foo = 1
EOF
</pre>
<p>The formula entered to <i>r3.mapcalc</i> by the user is recorded both in the <i>result</i> map title (which appears in the category file for <i>result</i>) and in the history file for <i>result</i>.</p>
<p>Some characters have special meaning to the command shell. If the user is entering input to <i>r3.mapcalc</i> on the command line, expressions should be enclosed within single quotes. See NOTES, below.</p> <h3>Operators and order of precedence</h3>
<p>The following operators are supported: <br/>
</p>
<pre>     Operator   Meaning                    Type        Precedence
     --------------------------------------------------------------
     -          negation                   Arithmetic  12
     ~          one’s complement           Bitwise     12
     !          not                        Logical     12
     ^          exponentiation             Arithmetic  11
     %          modulus                    Arithmetic  10
     /          division                   Arithmetic  10
     *          multiplication             Arithmetic  10
     +          addition                   Arithmetic   9
     -          subtraction                Arithmetic   9
     &lt;&lt;         left shift                 Bitwise      8
     &gt;&gt;         right shift                Bitwise      8
     &gt;&gt;&gt;        right shift (unsigned)     Bitwise      8
     &gt;          greater than               Logical      7
     &gt;=         greater than or equal      Logical      7
     &lt;          less than                  Logical      7
     &lt;=         less than or equal         Logical      7
     ==         equal                      Logical      6
     !=         not equal                  Logical      6
     &amp;          bitwise and                Bitwise      5
     |          bitwise or                 Bitwise      4
     &amp;&amp;         logical and                Logical      3
     &amp;&amp;&amp;        logical and[1]             Logical      3
     ||         logical or                 Logical      2
     |||        logical or[1]              Logical      2
     ?:         conditional                Logical      1
</pre>
<p>(modulus is the remainder upon division)</p>
<p>[1] The &amp;&amp;&amp; and ||| operators handle null values differently to other operators. See the section entitled <b>NULL support</b> below for more details.</p>
<p>The operators are applied from left to right, with those of higher precedence applied before those with lower precedence. Division by 0 and modulus by 0 are acceptable and give a NULL result. The logical operators give a 1 result if the comparison is true, 0 otherwise.</p> <h3>3D Grid names</h3>
<p>Anything in the expression which is not a number, operator, or function name is taken to be a 3D grid name. Examples:</p>

<pre>volume
x3
3d.his
</pre>
<p>Most GRASS raster map layers and 3D grids meet this naming convention. However, if a 3D grid has a name which conflicts with the above rule, it should be quoted. For example, the expression</p>

<pre>x = a-b
</pre>
<p>would be interpreted as: x equals a minus b, whereas</p>

<pre>x = &quot;a-b&quot;
</pre>
<p>would be interpreted as: x equals the 3D grid named <i>a-b</i></p>
<p>Also</p>

<pre>x = 3107
</pre>
<p>would create <i>x</i> filled with the number 3107, while</p>

<pre>x = &quot;3107&quot;
</pre>
<p>would copy the 3D grid <i>3107</i> to the 3D grid <i>x</i>.</p>
<p>Quotes are not required unless the 3D grid names look like numbers or contain operators, OR unless the program is run non-interactively. Examples given here assume the program is run interactively. See NOTES, below.</p>
<p><i>r3.mapcalc</i> will look for the 3D grids according to the user’s current mapset search path. It is possible to override the search path and specify the mapset from which to select the 3D grid. This is done by specifying the 3D grid name in the form:</p>

<pre>name@mapset
</pre>
<p>For example, the following is a legal expression:</p>

<pre>result = x@PERMANENT / y@SOILS
</pre>
<p>The mapset specified does not have to be in the mapset search path. (This method of overriding the mapset search path is common to all GRASS commands, not just <i>r3.mapcalc</i>.)</p> <h3>The neighborhood modifier</h3>
<p>3D grids are data base files stored in voxel format, i.e., three-dimensional matrices of float/double values. In <i>r3.mapcalc</i>, 3D grids may be followed by a <i>neighborhood</i> modifier that specifies a relative offset from the current cell being evaluated. The format is <i>map[r,c,d]</i>, where <i>r</i> is the row offset, <i>c</i> is the column offset and <i>d</i> is the depth offset. For example, <i>map[1,2,3]</i> refers to the cell one row below, two columns to the right and 3 levels below of the current cell, <i>map[-3,-2,-1]</i> refers to the cell three rows above, two columns to the left and one level below of the current cell, and <i>map[0,1,0]</i> refers to the cell one column to the right of the current cell. This syntax permits the development of neighborhood-type filters within a single 3D grid or across multiple 3D grids.</p> <h3>Functions</h3>
<p>The functions currently supported are listed in the table below. The type of the result is indicated in the last column. <i>F</i> means that the functions always results in a floating point value, <i>I</i> means that the function gives an integer result, and <i>*</i> indicates that the result is float if any of the arguments to the function are floating point values and integer if all arguments are integer.</p>

<pre>function                description                                     type
---------------------------------------------------------------------------
abs(x)                  return absolute value of x                      *
acos(x)                 inverse cosine of x (result is in degrees)      F
asin(x)                 inverse sine of x (result is in degrees)        F
atan(x)                 inverse tangent of x (result is in degrees)     F
atan(x,y)               inverse tangent of y/x (result is in degrees)   F
ceil(x)                 the smallest integral value not less than x     *
cos(x)                  cosine of x (x is in degrees)                   F
double(x)               convert x to double-precision floating point    F
eval([x,y,...,]z)       evaluate values of listed expr, pass results to z
exp(x)                  exponential function of x                       F
exp(x,y)                x to the power y                                F
float(x)                convert x to single-precision floating point    F
floor(x)                the largest integral value not greater than x   *
graph(x,x1,y1[x2,y2..]) convert the x to a y based on points in a graph F
graph2(x,x1[,x2,..],y1[,y2..])
                        alternative form of graph()                     F
if                      decision options:                               *
if(x)                   1 if x not zero, 0 otherwise
if(x,a)                 a if x not zero, 0 otherwise
if(x,a,b)               a if x not zero, b otherwise
if(x,a,b,c)             a if x &gt; 0, b if x is zero, c if x &lt; 0
int(x)                  convert x to integer [ truncates ]              I
isnull(x)               check if x = NULL
log(x)                  natural log of x                                F
log(x,b)                log of x base b                                 F
max(x,y[,z...])         largest value of those listed                   *
median(x,y[,z...])      median value of those listed                    *
min(x,y[,z...])         smallest value of those listed                  *
mod(x,y)                return the modulus (the remainder) of x/y       *
mode(x,y[,z...])        mode value of those listed                      *
nmax(x,y[,z...])        largest value of those listed, excluding NULLs  *
nmedian(x,y[,z...])     median value of those listed, excluding NULLs   *
nmin(x,y[,z...])        smallest value of those listed, excluding NULLs *
nmode(x,y[,z...])       mode value of those listed, excluding NULLs     *
not(x)                  1 if x is zero, 0 otherwise
pow(x,y)                x to the power y                                *
rand(a,b)               random value x : a &lt;= x &lt; b                     *
round(x)                round x to nearest integer                      I
round(x,y)              round x to nearest multiple of y
round(x,y,z)            round x to nearest y*i+z for some integer i
sin(x)                  sine of x (x is in degrees)                     F
sqrt(x)                 square root of x                                F
tan(x)                  tangent of x (x is in degrees)                  F
xor(x,y)                exclusive-or (XOR) of x and y                   I
</pre><pre>Internal variables:
 row()                  current row of moving window                    I
 col()                  current col of moving window                    I
 depth()                return current depth                            I
 nrows()                number of rows in computation region            I
 ncols()                number of columns in computation region         I
 ndepths()              number of depth levels in computation region    I
 x()                    current x-coordinate of moving window           F
 y()                    current y-coordinate of moving window           F
 z()                    return current z value                          F
 ewres()                current east-west resolution                    F
 nsres()                current north-south resolution                  F
 tbres()                current top-bottom resolution                   F
 area()                 area of current cell in square meters           F
 null()                 NULL value
</pre><p>Note, that the row(), col() and depth() indexing starts with 1.</p><h3>Floating point values in the expression</h3>
<p>Floating point numbers are allowed in the expression. A floating point number is a number which contains a decimal point: <br/>
</p>
<pre>    2.3   12.0   12.   .81
</pre>
<p>Floating point values in the expression are handled in a special way. With arithmetic and logical operators, if either operand is float, the other is converted to float and the result of the operation is float. This means, in particular that division of integers results in a (truncated) integer, while division of floats results in an accurate floating point value. With functions of type * (see table above), the result is float if any argument is float, integer otherwise.</p>
<p>Note: If you calculate with integer numbers, the resulting map will be integer. If you want to get a float result, add the decimal point to integer number(s).</p>
<p>If you want floating point division, at least one of the arguments has to be a floating point value. Multiplying one of them by 1.0 will produce a floating-point result, as will using float(): <br/>
</p>
<pre>      r3.mapcalc &quot;ratio = float(soil.4 - soil.3) / soil.3)&quot;
</pre> <h3>NULL support</h3> <ul> <li>Division by zero should result in NULL.</li> <li>Modulus by zero should result in NULL.</li> <li>NULL-values in any arithmetic or logical operation should result in NULL. (however, &amp;&amp;&amp; and ||| are treated specially, as described below).</li> <li>The &amp;&amp;&amp; and ||| operators observe the following axioms even when x is NULL: <br/> <pre>    x &amp;&amp;&amp; false == false
    false &amp;&amp;&amp; x == false
    x ||| true == true
    true ||| x == true
    </pre> </li> <li>NULL-values in function arguments should result in NULL (however, if(), eval() and isnull() are treated specially, as described below).</li> <li>The eval() function always returns its last argument</li> <li>The situation for if() is: <br/> <pre>if(x)
    NULL if x is NULL; 0 if x is zero; 1 otherwise
if(x,a)
    NULL if x is NULL; a if x is non-zero; 0 otherwise
if(x,a,b)
    NULL if x is NULL; a if x is non-zero; b otherwise
if(x,n,z,p)
    NULL if x is NULL; n if x is negative;
z if x is zero; p if x is positive
    </pre> </li> <li>The (new) function isnull(x) returns: 1 if x is NULL; 0 otherwise. The (new) function null() (which has no arguments) returns an integer NULL.</li> <li>Non-NULL, but invalid, arguments to functions should result in NULL. <br/> <pre>Examples:
log(-2)
sqrt(-2)
pow(a,b) where a is negative and b is not an integer
    </pre> </li>
</ul> <p>NULL support: Please note that any math performed with NULL cells always results in a NULL value for these cells. If you want to replace a NULL cell on-the-fly, use the isnull() test function in a if-statement.</p>
<p>Example: The users wants the NULL-valued cells to be treated like zeros. To add maps A and B (where B contains NULLs) to get a map C the user can use a construction like:</p>

<pre>C = A + if(isnull(B),0,B)
</pre>
<p><b>NULL and conditions:</b></p>
<p>For the one argument form: <br/>
</p>
<pre>if(x) = NULL        if x is NULL
if(x) = 0        if x = 0
if(x) = 1        otherwise (i.e. x is neither NULL nor 0).
</pre>
<p>For the two argument form: <br/>
</p>
<pre>if(x,a) = NULL        if x is NULL
if(x,a) = 0        if x = 0
if(x,a) = a        otherwise (i.e. x is neither NULL nor 0).
</pre>
<p>For the three argument form: <br/>
</p>
<pre>if(x,a,b) = NULL    if x is NULL
if(x,a,b) = b        if x = 0
if(x,a,b) = a        otherwise (i.e. x is neither NULL nor 0).
</pre>
<p>For the four argument form: <br/>
</p>
<pre>if(x,a,b,c) = NULL    if x is NULL
if(x,a,b,c) = a        if x &gt; 0
if(x,a,b,c) = b        if x = 0
if(x,a,b,c) = c        if x &lt; 0
</pre><p>More generally, all operators and most functions return NULL if *any* of their arguments are NULL.
<br/>
The functions if(), isnull() and eval() are exceptions.
<br/>
The function isnull() returns 1 if its argument is NULL and 0 otherwise. If the user wants the opposite, the ! operator, e.g. &quot;!isnull(x)&quot; must be used.</p><p>All forms of if() return NULL if the first argument is NULL. The 2, 3 and 4 argument forms of if() return NULL if the &quot;selected&quot; argument is NULL, e.g.: <br/>
</p>
<pre>if(0,a,b) = b    regardless of whether a is NULL
if(1,a,b) = a    regardless of whether b is NULL
</pre><p>eval() always returns its last argument, so it only returns NULL if the last argument is NULL.</p><p><b>Note</b>: The user cannot test for NULL using the == operator, as that returns NULL if either or both arguments are NULL, i.e. if x and y are both NULL, then &quot;x == y&quot; and &quot;x != y&quot; are both NULL rather than 1 and 0 respectively. <br/> The behaviour makes sense if the user considers NULL as representing an unknown quantity. E.g. if x and y are both unknown, then the values of &quot;x == y&quot; and &quot;x != y&quot; are also unknown; if they both have unknown values, the user doesn’t know whether or not they both have the same value.</p> <h2>NOTES</h2> <h3>Usage from command line</h3>
<p>Extra care must be taken if the expression is given on the command line. Some characters have special meaning to the UNIX shell. These include, among others: <br/>
</p>
<pre>* ( ) &gt; &amp; |
</pre>
<p>It is advisable to put single quotes around the expression; e.g.: <br/>
</p>
<pre>’result = volume * 2’
</pre>
<p>Without the quotes, the *, which has special meaning to the UNIX shell, would be altered and <i>r3.mapcalc</i> would see something other than the *.</p> <h3>Multiple computations</h3>
<p>In general, it’s preferable to do as much as possible in each r3.mapcalc command using multi-line input.</p> <h3>Backwards compatibility</h3>
<p>For the backwards compatibility with GRASS 6, if no options are given, it manufactures file=- (which reads from stdin), so you can continue to use e.g.: <br/>
</p>
<pre>r3.mapcalc &lt; file
</pre>
<p>or: <br/>
</p>
<pre>r3.mapcalc &lt;&lt;EOF
foo = 1
EOF
</pre>
<p>But unless you need compatibility with previous GRASS versions, use file= explicitly, as stated above.</p>
<p>When the map name contains uppercase letter(s) or a dot which are not allowed to be in module option names, the <i>r3.mapcalc</i> command will be valid also without quotes: <br/>
</p>
<pre>r3.mapcalc volume_A=1
r3.mapcalc volume.1=1
</pre><p>However, this syntax is not recommended as quotes as stated above more safe. Using quotes is both backwards compatible and valid in future.</p><h3>Interactive input in command line</h3>
<p>For formulas that the user enters from standard input (rather than from the command line), a line continuation feature now exists. If the user adds a backslash to the end of an input line, <i>r3.mapcalc</i> assumes that the formula being entered by the user continues on to the next input line. There is no limit to the possible number of input lines or to the length of a formula.</p>
<p>If the <i>r3.mapcalc</i> formula entered by the user is very long, the map title will contain only some of it, but most (if not all) of the formula will be placed into the history file for the <i>result</i> map.</p>
<p>When the user enters input to <i>r3.mapcalc</i> non-interactively on the command line, the program will not warn the user not to overwrite existing map layers. Users should therefore take care to assign program outputs raster map names that do not yet exist in their current mapsets.</p> <h3>3D GRID mask handling</h3>
<p><i>r3.mapcalc</i> follows the common GRASS behavior of raster mask handling, so the mask is only applied when reading an existing GRASS raster map. This implies that, for example, the command: <br/>
</p>
<pre>r3.mapcalc &quot;volume_amplified = volume * 3&quot;
</pre>
<p>create a map with NULL cells for the masked-out cells if raster mask is active.</p>
<p>However, when creating a map which is not based on any map, e.g. a map from a constant: <br/>
</p>
<pre>r3.mapcalc &quot;volume_const = 200.0&quot;
</pre><p>the created raster map is limited only by a computation region but it is not affected by an active raster mask. This is expected because, as mentioned above, the mask is only applied when reading, not when writing a raster map. If the raster mask should be applied in this case, an if() function including the mask raster should be used, e.g. (assuming the mask is called MASK):
</p><pre>r3.mapcalc &quot;volume_const = if(MASK, 200.0, null())&quot;
</pre>
<p>When testing expressions related to mask handling keep in mind that when the raster mask is active, you don’t see data in masked areas even if they are not NULL. See <i>r3.mask</i> for details.</p> <h3>Random number generator initialization</h3>
<p>The pseudo-random number generator used by the rand() function can be initialised to a specific value using the <b>seed</b> option. This can be used to replicate a previous calculation.</p>
<p>Alternatively, it can be initialised from the system time and the PID using the <b>-r</b> flag. This should result in a different seed being used each time.</p>
<p>In either case, the seed will be written to the map’s history, and can be seen using <i>r.info</i>.</p>
<p>If you want other people to be able to verify your results, it’s preferable to use the <b>seed</b> option to supply a seed which is either specified in the script or generated from a deterministic process such as a pseudo-random number generator given an explicit seed.</p>
<p>Note that the rand() function will generate a fatal error if neither the <b>seed</b> option nor the <b>-s</b> flag are given.</p> <h2>EXAMPLES</h2>
<p>To compute the average of two 3D grids <i>a</i> and <i>b</i>: <br/>
</p>
<pre>ave = (a + b)/2
</pre>
<p>To form a weighted average: <br/>
</p>
<pre>ave = (5*a + 3*b)/8.0
</pre>
<p>To produce a binary representation of the 3D grid <i>a</i> so that category 0 remains 0 and all other categories become 1: <br/>
</p>
<pre>mask = a != 0
</pre>
<p>This could also be accomplished by: <br/>
</p>
<pre>mask = if(a)
</pre>
<p>To mask 3D grid <i>b</i> by 3D grid <i>a</i>: <br/>
</p>
<pre>result = if(a,b)
</pre>
<p>To change all values below 5 to NULL, keep value otherwise: <br/>
</p>
<pre>newmap = if(map &lt; 5, null(), map)
</pre>
<p>The graph() function allows users to specify a x-y conversion using pairs of x,y coordinates. In some situations a transformation from one value to another is not easily established mathematically, but can be represented by a 2-D graph and then linearly interpolated. The graph() function provides the opportunity to accomplish this. An x-axis value is provided to the graph function along with the associated graph represented by a series of x,y pairs. The x values must be monotonically increasing (each larger than or equal to the previous). The graph function linearly interpolates between pairs. Any x value lower the lowest x value (i.e. first) will have the associated y value returned. Any x value higher than the last will similarly have the associated y value returned. Consider the request: <br/>
</p>
<pre>newmap = graph(map, 1,10, 2,25, 3,50)
</pre>
<p>X (map) values supplied and y (newmap) values returned: <br/>
</p>
<pre>0, 10
1, 10
1.5, 17.5
2.9, 47.5
4, 50
100, 50
</pre> <h2>KNOWN ISSUES</h2>
<p>The <i>result</i> variable on the left hand side of the equation should not appear in the <i>expression</i> on the right hand side. <br/>
</p>
<pre>mymap = if( mymap &gt; 0, mymap, 0)
</pre>
<p>Any maps generated by a <i>r3.mapcalc</i> command only exist after the entire command has completed. All maps are generated concurrently, row-by-row (i.e. there is an implicit &quot;for row in rows {...}&quot; around the entire expression). Thus the #, @, and [ ] operators cannot be used on a map generated within same <i>r3.mapcalc</i> command run. <br/>
</p>
<pre>newmap = oldmap * 3.14
othermap = newmap[-1, 0] / newmap[1, 0]
</pre>
<p>Continuation lines must end with a \ and have <i>no</i> trailing white space (blanks or tabs). If the user does leave white space at the end of continuation lines, the error messages produced by <i>r3.mapcalc</i> will be meaningless and the equation will not work as the user intended. This is particularly important for the eval() function.</p>
<p>Currently, there is no comment mechanism in <i>r3.mapcalc</i>. Perhaps adding a capability that would cause the entire line to be ignored when the user inserted a # at the start of a line as if it were not present, would do the trick.</p>
<p>The function should require the user to type &quot;end&quot; or &quot;exit&quot; instead of simply a blank line. This would make separation of multiple scripts separable by white space.</p>
<p><i>r3.mapcalc</i> does not print a warning in case of operations on NULL cells. It is left to the user to utilize the isnull() function.</p> <h2>REFERENCES</h2>
<p><b>r.mapcalc: An Algebra for GIS and Image</b> <b>Processing</b>, by Michael Shapiro and Jim Westervelt, U.S. Army Construction Engineering Research Laboratory (March/1991).</p>
<p><b>Performing Map Calculations on GRASS Data:</b> <b>r.mapcalc Program Tutorial</b>, by Marji Larson, Michael Shapiro and Scott Tweddale, U.S. Army Construction Engineering Research Laboratory (December 1991)</p>
<p>Neteler, M. (2001): Volume modelling of soils using GRASS GIS 3D tools. - in: Brovelli, M. (ed.)(2001): The Geomatics Workbook N. 2. Politecnico di Milano, Italy (ISSN 1591-092X) (PDF)</p> <h2>SEE ALSO</h2>
<p><i></i> <i>g.region,</i> <i>r3.colors,</i> <i>r.mapcalc</i> <i></i></p> <h2>AUTHORS</h2>
<p>Tomas Paudits &amp; Jaro Hofierka, funded by GeoModel s.r.o., Slovakia <br/> tpaudits@mailbox.sk, hofierka@geomodel.sk</p>
<p>Glynn Clements</p> <h2>SOURCE CODE</h2>
<p>Available at: r3.mapcalc source code (history)</p>
<p>Accessed: Tuesday Sep 08 11:54:19 2026</p>
<p>Main index | 3D raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
