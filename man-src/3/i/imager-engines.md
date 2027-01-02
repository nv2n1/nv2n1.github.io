---
title: "Imager::Engines(3)"
name: "imager-engines"
section: "3"
letter: "i"
url: "/docs/linux/man/3-imager-engines/"
description: "Imager::Engines – Programmable transformation operations"
---

<p>Imager::Engines – Programmable transformation operations</p> <h2>SYNOPSIS</h2>
<pre><code>  use Imager;
  my %opts;
  my @imgs;
  my $img;
  ...
  my $newimg = $img-&gt;transform(
      xexpr=&gt;'x',
      yexpr=&gt;'y+10*sin((x+y)/10)')
    or die $img-&gt;errstr;
  my $newimg = Imager::transform2(\%opts, @imgs)
    or die "transform2 failed: $Imager::ERRSTR";
  my $newimg = $img-&gt;matrix_transform(
     matrix=&gt;[ -1, 0, $img-&gt;getwidth-1,
                0,  1, 0,
                0,  0, 1 ]);</code></pre><h2>DESCRIPTION</h2> <h3><b>transform()</b></h3>
<p>The transform() function can be used to generate spatial warps and rotations and such effects. It only operates on a single image and its only function is to displace pixels.</p>
<p>It can be given the operations in postfix notation or the module Affix::Infix2Postfix can be used to generate postfix code from infix code. Look in the test case t/t55trans.t for an example.</p>
<p>transform() needs expressions (or opcodes) that determine the source pixel for each target pixel. Source expressions are infix expressions using any of the +, -, *, / or ** binary operators, the - unary operator, ( and ) for grouping and the sin() and cos() functions. The target pixel is input as the variables x and y.</p>
<p>You specify the x and y expressions as &quot;xexpr&quot; and &quot;yexpr&quot; respectively. You can also specify opcodes directly, but that's magic deep enough that you can look at the source code.</p>
<p>Note: You can still use the <b>transform()</b> function, but the <b>transform2()</b> function is just as fast and is more likely to be enhanced and maintained.</p>

<pre>  $new_img=$img-&gt;transform(xexpr=&gt;'x',yexpr=&gt;'y+10*sin((x+y)/10)')
  $new_img=$img-&gt;transform(xexpr=&gt;'x+0.1*y+5*sin(y/10.0+1.57)',
                           yexpr=&gt;'y+10*sin((x+y-0.785)/10)')
</pre> <h3><b>transform2()</b></h3>
<p>Imager also supports a transform2() class method which allows you perform a more general set of operations, rather than just specifying a spatial transformation as with the <b>transform()</b> method, you can also perform color transformations, image synthesis and image combinations from multiple source images.</p>
<p>transform2() takes an reference to an options hash, and a list of images to operate one (this list may be empty):</p>

<pre>  my %opts;
  my @imgs;
  ...
  my $img = Imager::transform2(\%opts, @imgs)
      or die &quot;transform2 failed: $Imager::ERRSTR&quot;;
</pre>
<p>The options hash may define a transformation function, and optionally:</p>
<ul> <li>width - the width of the image in pixels. If this isn't supplied the width of the first input image is used. If there are no input images an error occurs.</li> <li>height - the height of the image in pixels. If this isn't supplied the height of the first input image is used. If there are no input images an error occurs.</li> <li>constants - a reference to hash of constants to define for the expression engine. Some extra constants are defined by Imager</li> <li>channels - the number of channels in the output image. If this isn't supplied a 3 channel image will be created.</li>
</ul>
<p>The transformation function is specified using either the &quot;expr&quot; or &quot;rpnexpr&quot; member of the options.</p>
<p><i>Infix expressions</i></p>
<p>You can supply infix expressions to transform 2 with the &quot;expr&quot; keyword.</p>

<pre>  $opts{expr} = 'return getp1(w-x, h-y)'
</pre>
<p>The 'expression' supplied follows this general grammar:</p>

<pre>   ( identifier '=' expr ';' )* 'return' expr
</pre>
<p>This allows you to simplify your expressions using variables.</p>
<p>A more complex example might be:</p>

<pre>  $opts{expr} = 'pix = getp1(x,y); return if(value(pix)&gt;0.8,pix*0.8,pix)'
</pre>
<p>Currently to use infix expressions you must have the Parse::RecDescent module installed (available from CPAN). There is also what might be a significant delay the first time you run the infix expression parser due to the compilation of the expression grammar.</p>
<p><i>Postfix expressions</i></p>
<p>You can supply postfix or reverse-polish notation expressions to <b>transform2()</b> through the &quot;rpnexpr&quot; keyword.</p>
<p>The parser for &quot;rpnexpr&quot; emulates a stack machine, so operators will expect to see their parameters on top of the stack. A stack machine isn't actually used during the image transformation itself.</p>
<p>You can store the value at the top of the stack in a variable called &quot;foo&quot; using &quot;!foo&quot; and retrieve that value again using @foo. The !foo notation will pop the value from the stack.</p>
<p>An example equivalent to the infix expression above:</p>

<pre> $opts{rpnexpr} = 'x y getp1 !pix @pix value 0.8 gt @pix 0.8 * @pix ifp'
</pre>
<p>At the end of the expression there should be a single pixel value left on the stack, which is used as the output pixel.</p>
<p><i>Operators</i></p>
<p><b>transform2()</b> has a fairly rich range of operators.</p>
<p>Each entry below includes the usage with &quot;rpnexpr&quot;, formatted as:</p>

<p><i>operand</i> <i>operand</i> ... <b><i>operator</i></b><b></b> -- <i>result</i></p>
<p>If the operand or result begins with &quot;N&quot; it is a numeric value, if it begins with &quot;C&quot; it is a color or pixel value.</p>
<dl> 
<dt>+, *, -, /, %, **</dt> 
<dd>multiplication, addition, subtraction, division, remainder and exponentiation. Multiplication, addition and subtraction can be used on color values too - though you need to be careful - adding 2 white values together and multiplying by 0.5 will give you gray, not white. <p>Division by zero (or a small number) just results in a large number. Modulo zero (or a small number) results in zero. % is implemented using <b>fmod()</b> so you can use this to take a value mod a floating point value.</p> <p>&quot;rpnexpr&quot; usage:</p> </dd>
</dl> 
<p><i>N1</i> <i>N2</i> <b>+</b> -- <i>N</i></p><p><i>N1</i> <i>N2</i> <b>*</b> -- <i>N</i></p>
<p><i>N1</i> <i>N2</i> <b>-</b> -- <i>N</i></p>
<p><i>N1</i> <i>N2</i> <b>/</b> -- <i>N</i></p>
<p><i>N1</i> <i>N2</i> <b>**</b> -- <i>N</i></p>
<p><i>N1</i> <b>uminus</b> -- <i>N</i></p> 
<dl> 
<dt>sin(N), cos(N), atan2(y,x)</dt> 
<dd>Some basic trig functions. They work in radians, so you can't just use the hue values. <p>&quot;rpnexpr&quot; usage:</p> </dd>
</dl> 
<p><i>N</i> <b>sin</b> -- <i>N</i></p><p><i>N</i> <b>cos</b> -- <i>N</i></p>
<p><i>Ny</i> <i>Nx</i> <b>atan2</b> -- <i>N</i></p> 
<dl> 
<dt>distance(x1, y1, x2, y2)</dt> 
<dd>Find the distance between two points. This is handy (along with <b>atan2()</b>) for producing circular effects. <p>&quot;rpnexpr&quot; usage:</p> </dd>
</dl> 
<p><i>Nx1</i> <i>Ny1</i> <i>Nx2</i> <i>Ny2</i> <b>distance</b> -- <i>N</i></p> 
<dl> 
<dt>sqrt(n)</dt> 
<dd>Find the square root. I haven't had much use for this since adding the <b>distance()</b> function. <p>&quot;rpnexpr&quot; usage:</p> </dd>
</dl> 
<p><i>N</i> <b>sqrt</b> -- <i>N</i></p> 
<dl> 
<dt>abs(n)</dt> 
<dd>Find the absolute value. <p>&quot;rpnexpr&quot; usage:</p> </dd>
</dl> 
<p><i>N</i> <b>abs</b> -- <i>N</i></p> 
<dl> 
<dt>getp1(x,y), getp2(x,y), getp3(x, y)</dt> 
<dd>Get the pixel at position (x,y) from the first, second or third image respectively. I may add a <b>getpn()</b> function at some point, but this prevents static checking of the instructions against the number of images actually passed in. <p>&quot;rpnexpr&quot; usage:</p> </dd>
</dl> 
<p><i>Nx</i> <i>Ny</i> <b>getp1</b> -- <i>C</i></p><p><i>Nx</i> <i>Ny</i> <b>getp2</b> -- <i>C</i></p>
<p><i>Nx</i> <i>Ny</i> <b>getp3</b> -- <i>C</i></p> 
<dl> 
<dt>value(c), hue(c), sat(c), hsv(h,s,v), hsva(h,s,v,alpha)</dt> 
<dd>Separates a color value into it's value (brightness), hue (color) and saturation elements. Use <b>hsv()</b> to put them back together (after suitable manipulation), or <b>hsva()</b> to include a transparency value. <p>&quot;rpnexpr&quot; usage:</p> </dd>
</dl> 
<p><i>C</i> <b>value</b> -- <i>N</i></p><p><i>C</i> <b>hue</b> -- <i>N</i></p>
<p><i>C</i> <b>sat</b> -- <i>N</i></p>
<p><i>Nh</i> <i>Ns</i> <i>Nv</i> <b>hsv</b> -- <i>C</i></p>
<p><i>Nh</i> <i>Ns</i> <i>Nv</i> <i>Na</i> <b>hsva</b> -- <i>C</i></p> 
<dl> 
<dt>red(c), green(c), blue(c), rgb(r,g,b), rgba(r,g,b,a)</dt> 
<dd>Separates a color value into it's red, green and blue colors. Use rgb(r,g,b) to put it back together, or <b>rgba()</b> to include a transparency value. <p>&quot;rpnexpr&quot; usage:</p> </dd>
</dl> 
<p><i>C</i> <b>red</b> -- <i>N</i></p><p><i>C</i> <b>green</b> -- <i>N</i></p>
<p><i>C</i> <b>blue</b> -- <i>N</i></p>
<p><i>Nr</i> <i>Ng</i> <i>Nb</i> <b>rgb</b> -- <i>C</i></p>
<p><i>Nr</i> <i>Ng</i> <i>Nb</i> <i>Na</i> <b>rgba</b> -- <i>C</i></p> 
<dl> 
<dt>alpha(c)</dt> 
<dd>Retrieve the alpha value from a color. <p>&quot;rpnexpr&quot; usage:</p> </dd>
</dl> 
<p><i>C</i> <b>alpha</b> -- <i>N</i></p> 
<dl> 
<dt>int(n)</dt> 
<dd>Convert a value to an integer. Uses a C int cast, so it may break on large values. <p>&quot;rpnexpr&quot; usage:</p> </dd>
</dl> 
<p><i>N</i> <b>int</b> -- <i>N</i></p> 
<dl> 
<dt>if(cond,ntrue,nfalse), if(cond,ctrue,cfalse)</dt> 
<dd>A simple (and inefficient) if function. <p>&quot;rpnexpr&quot; usage:</p> </dd>
</dl> 
<p><i>Ncond</i> <i>N-true-result</i> <i>N-false-result</i> <b>if</b> -- <i>N</i></p><p><i>Ncond</i> <i>C-true-result</i> <i>C-false-result</i> <b>if</b> -- <i>C</i></p>
<p><i>Ncond</i> <i>C-true-result</i> <i>C-false-result</i> <b>ifp</b> -- <i>C</i></p> 
<dl> 
<dt>&lt;=,&lt;,==,&gt;=,&gt;,!=</dt> 
<dd>Relational operators (typically used with <b>if()</b>). Since we're working with floating point values the equalities are 'near equalities' - an epsilon value is used.</dd>
</dl> 
<p><i>N1</i> <i>N2</i> <b>&lt;=</b> -- <i>N</i></p><p><i>N1</i> <i>N2</i> <b>&lt;</b> -- <i>N</i></p>
<p><i>N1</i> <i>N2</i> <b>&gt;=</b> -- <i>N</i></p>
<p><i>N1</i> <i>N2</i> <b>&gt;</b> -- <i>N</i></p>
<p><i>N1</i> <i>N2</i> <b>==</b> -- <i>N</i></p>
<p><i>N1</i> <i>N2</i> <b>!=</b> -- <i>N</i></p> 
<dl> 
<dt>&amp;&amp;, ||, not(n)</dt> 
<dd>Basic logical operators. <p>&quot;rpnexpr&quot; usage:</p> </dd>
</dl> 
<p><i>N1</i> <i>N2</i> <b>and</b> -- <i>N</i></p><p><i>N1</i> <i>N2</i> <b>or</b> -- <i>N</i></p>
<p><i>N</i> <b>not</b> -- <i>N</i></p> 
<dl> 
<dt>log(n), exp(n)</dt> 
<dd>Natural logarithm and exponential. <p>&quot;rpnexpr&quot; usage:</p> </dd>
</dl> 
<p><i>N</i> <b>log</b> -- <i>N</i></p><p><i>N</i> <b>exp</b> -- <i>N</i></p> 
<dl> 
<dt>det(a, b, c, d)</dt> 
<dd>Calculate the determinant of the 2 x 2 matrix;  <pre>  a b
  c d
    </pre> <p>&quot;rpnexpr&quot; usage:</p> </dd>
</dl> 
<p><i>Na</i> <i>Nb</i> <i>Nc</i> <i>Nd</i> <b>det</b> -- <i>N</i></p> 
<p><i>Constants</i></p>
<p><b>transform2()</b> defines the following constants:</p>
<dl> 
<dt>&quot;pi&quot;</dt> 
<dd>The classical constant.</dd> 
<dt>&quot;w&quot;</dt> 
 
<dt>&quot;h&quot;</dt> 
<dd>The width and height of the output image.</dd> 
<dt>&quot;cx&quot;</dt> 
 
<dt>&quot;cy&quot;</dt> 
<dd>The center of the output image.</dd> 
<dt>&quot;w&quot;<i>image number</i></dt> 
 
<dt>&quot;h&quot;<i>image number</i></dt> 
<dd>The width and height of each of the input images, &quot;w1&quot; is the width of the first input image and so on.</dd> 
<dt>&quot;cx&quot;<i>image number</i></dt> 
 
<dt>&quot;cy&quot;<i>image number</i></dt> 
<dd>The center of each of the input images, (&quot;cx1&quot;, &quot;cy1&quot;) is the center of the first input image and so on.</dd>
</dl>
<p>A few examples:</p>

<pre>  rpnexpr=&gt;'x 25 % 15 * y 35 % 10 * getp1 !pat x y getp1 !pix @pix sat 0.7 gt @pat @pix ifp'
</pre>

<p>tiles a smaller version of the input image over itself where the color has a saturation over 0.7.</p>
<pre>  rpnexpr=&gt;'x 25 % 15 * y 35 % 10 * getp1 !pat y 360 / !rat x y getp1 1 @rat - pmult @pat @rat pmult padd'
</pre>
<p>tiles the input image over itself so that at the top of the image the full-size image is at full strength and at the bottom the tiling is most visible.</p>

<pre>  rpnexpr=&gt;'x y getp1 !pix @pix value 0.96 gt @pix sat 0.1 lt and 128 128 255 rgb @pix ifp'
</pre>
<p>replace pixels that are white or almost white with a palish blue</p>

<pre>  rpnexpr=&gt;'x 35 % 10 * y 45 % 8 * getp1 !pat x y getp1 !pix @pix sat 0.2 lt @pix value 0.9 gt and @pix @pat @pix value 2 / 0.5 + pmult ifp'
</pre>
<p>Tiles the input image over it self where the image isn't white or almost white.</p>

<pre>  rpnexpr=&gt;'x y 160 180 distance !d y 180 - x 160 - atan2 !a @d 10 / @a + 3.1416 2 * % !a2 @a2 180 * 3.1416 / 1 @a2 sin 1 + 2 / hsv'
</pre>
<p>Produces a spiral.</p>

<pre>  rpnexpr=&gt;'x y 160 180 distance !d y 180 - x 160 - atan2 !a @d 10 / @a + 3.1416 2 * % !a2 @a 180 * 3.1416 / 1 @a2 sin 1 + 2 / hsv'
</pre>
<p>A spiral built on top of a color wheel.</p> <p>For details on expression parsing see Imager::Expr. For details on the virtual machine used to transform the images, see Imager::regmach.</p>

<pre>  # generate a colorful spiral
  # requires that Parse::RecDescent be installed
  my $newimg = Imager::transform2({
                                   width =&gt; 160, height=&gt;160,
                                   expr =&gt; &lt;&lt;EOS
  dist = distance(x, y, w/2, h/2);
  angle = atan2(y-h/2, x-w/2);
  angle2 = (dist / 10 + angle) % ( 2 * pi );
  return hsv(angle*180/pi, 1, (sin(angle2)+1)/2);
  EOS
                                  });
  # replace green portions of an image with another image
  my $newimg = Imager::transform2({
                                   rpnexpr =&gt; &lt;&lt;EOS
  x y getp2 !pat # used to replace green portions
  x y getp1 !pix # source with &quot;green screen&quot;
  @pix red 10 lt @pix blue 10 lt &amp;&amp; # low blue and red
  @pix green 254 gt &amp;&amp; # and high green
  @pat @pix ifp
  EOS
                                  }, $source, $background);
</pre> <h3>Matrix Transformations</h3>
<dl> 
<dt><b>matrix_transform()</b></dt> 
<dd>Rather than having to write code in a little language, you can use a matrix to perform affine transformations, using the <b>matrix_transform()</b> method:  <pre>  my $newimg = $img-&gt;matrix_transform(matrix=&gt;[ -1, 0, $img-&gt;getwidth-1,
                                            0,  1, 0,
                                            0,  0, 1 ]);
    </pre> <p>By default the output image will be the same size as the input image, but you can supply the &quot;xsize&quot; and &quot;ysize&quot; parameters to change the size.</p> <p>Rather than building matrices by hand you can use the Imager::Matrix2d module to build the matrices. This class has methods to allow you to scale, shear, rotate, translate and reflect, and you can combine these with an overloaded multiplication operator.</p> <p>WARNING: the matrix you provide in the matrix operator transforms the co-ordinates within the <b>destination</b> image to the co-ordinates within the <i>source</i> image. This can be confusing.</p> <p>You can also supply a &quot;back&quot; argument which acts as a background color for the areas of the image with no samples available (outside the rectangle of the source image.) This can be either an Imager::Color or Imager::Color::Float object. This is <b>not</b> mixed transparent pixels in the middle of the source image, it is <b>only</b> used for pixels where there is no corresponding pixel in the source image.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Tony Cook &lt;tonyc@cpan.org&gt;, Arnar M. Hrafnkelsson</p>
