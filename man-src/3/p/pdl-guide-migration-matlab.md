---
title: "PDL::Guide::Migration::MATLAB(3)"
name: "pdl-guide-migration-matlab"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdl-guide-migration-matlab/"
description: "PDL::Guide::Migration::MATLAB – A guide for MATLAB users."
---

<p>PDL::Guide::Migration::MATLAB – A guide for MATLAB users.</p> <h2>INTRODUCTION</h2>
<p>If you are a MATLAB user, this page is for you. It explains the key differences between MATLAB and PDL to help you get going as quickly as possible.</p>
<p><b>This document is not a tutorial</b>. For that, go to PDL::QuickStart. This document <b>complements</b> the Quick Start guide, as it highlights the key differences between MATLAB and PDL.</p> <h2>Perl</h2>
<p>The key differences between MATLAB and PDL are broadcasting, and <b>Perl</b>.</p>
<p>Broadcasting means you can get a reference to just a part of your data, and operate on it in a way that makes sense for your application. Those operations will be reflected in the original data.</p>
<p>Perl is a general purpose programming language with thousands of modules freely available on the web. PDL is an extension of Perl. This gives PDL programs access to more features than most numerical tools can dream of. At the same time, most syntax differences between MATLAB and PDL are a result of its Perl foundation.</p>
<p><b>You do not have to learn much Perl to be effective with PDL</b>. But if you wish to learn Perl, there is excellent documentation available on-line (&lt;http://perldoc.perl.org&gt;) or through the command &quot;perldoc perl&quot;. There is also a beginner's portal (&lt;http://perl-begin.org&gt;).</p>
<p>Perl's module repository is called CPAN (&lt;http://www.cpan.org&gt;) and it has a vast array of modules. Run &quot;perldoc cpan&quot; for more information.</p> <h2>TERMINOLOGY: NDARRAY</h2>
<p>MATLAB typically refers to vectors, matrices, and arrays. Perl already has arrays, and the terms &quot;vector&quot; and &quot;matrix&quot; typically refer to one- and two-dimensional collections of data. Having no good term to describe their object, PDL developers coined the term &quot;<i>ndarray</i>&quot; to give a name to their data type.</p>
<p>An <i>ndarray</i> consists of a series of numbers organized as an N-dimensional data set. ndarrays provide efficient storage and fast computation of large N-dimensional matrices. They are highly optimized for numerical work.</p>
<p>For more information, see &quot;<b>ndarrays vs Perl Arrays</b>&quot; later in this document.</p> <h2>COMMAND WINDOW AND IDE</h2>
<p>Unlike MATLAB, PDL does not come with a dedicated IDE. It does however come with an interactive shell and you can use a Perl IDE to develop PDL programs.</p> <h3>PDL interactive shell</h3>
<p>To start the interactive shell, open a terminal and run &quot;perldl&quot;. As in MATLAB, the interactive shell is the best way to learn the language. To exit the shell, type &quot;exit&quot;, just like MATLAB.</p> <h3>Writing PDL programs</h3>
<p>One popular IDE for Perl is called Padre (&lt;http://padre.perlide.org&gt;). It is cross platform and easy to use.</p>
<p>Whenever you write a stand-alone PDL program (i.e. outside the &quot;perldl&quot; shell) you must start the program with &quot;use PDL;&quot;. This command imports the PDL module into Perl. Here is a sample PDL program:</p>

<pre>  use PDL;             # Import main PDL module.
  use PDL::NiceSlice;  # Import additional PDL module.
  use PDL::AutoLoader; # Import additional PDL module.
  $y = pdl [2,3,4];              # Statements end in semicolon.
  $A = pdl [ [1,2,3],[4,5,6] ];  # 2-dimensional matrix.
  print $A x $y-&gt;transpose;
</pre>
<p>Save this file as &quot;myprogram.pl&quot; and run it with:</p>

<pre>  perl myprogram.pl
</pre> <h3>New: Flexible syntax</h3>
<p>In current versions of PDL (version 2.4.7 or later) there is a flexible matrix syntax that can look extremely similar to MATLAB:</p>
<p>1) Use spaces to separate elements:</p>

<pre>  $y = pdl q[ 2 3 4 ];
</pre>
<p>2) Use a ';' to delimit rows:</p>

<pre>  $A = pdl q[ 1,2,3 ; 4,5,6 ];
</pre>
<p>Basically, as long as you put a &quot;q&quot; in front of the opening bracket, PDL should &quot;do what you mean&quot;. So you can write in a syntax that is more comfortable for you.</p> <h2>MODULES FOR MATLAB USERS</h2>
<p>There are two modules that MATLAB users will want to use:</p>
<dl> 
<dt>PDL::NiceSlice</dt> 
<dd>Gives PDL a syntax for slices (sub-matrices) that is shorter and more familiar to MATLAB users.  <pre>  % MATLAB
  b(1:5)            --&gt;  Selects the first 5 elements from b.
  # PDL without NiceSlice
  $y-&gt;slice(&quot;0:4&quot;)  --&gt;  Selects the first 5 elements from $y.
  # PDL with NiceSlice
  $y(0:4)           --&gt;  Selects the first 5 elements from $y.
    </pre> </dd> 
<dt>PDL::AutoLoader</dt> 
<dd>Provides a MATLAB-style autoloader for PDL. If an unknown function foo() is called, PDL looks for a file called &quot;foo.pdl&quot;. If it finds one, it reads it.</dd>
</dl> <h2>BASIC FEATURES</h2>
<p>This section explains how PDL's syntax differs from MATLAB. Most MATLAB users will want to start here.</p> <h3>General &quot;gotchas&quot;</h3>
<dl> 
<dt>Indices</dt> 
<dd>In PDL, indices start at '0' (like C and Java), not 1 (like MATLAB or FORTRAN). For example, if $y is an array with 5 elements, the elements would be numbered from 0 to 4. This is different, but less difficult as soon as you need to do calculations based on offsets.</dd> 
<dt>Displaying an object</dt> 
<dd>MATLAB normally displays object contents automatically unless you end with a &quot;;&quot;. In the PDL shells you need to display objects explicitly with the &quot;print&quot; command or the shortcut &quot;p&quot;: <p>MATLAB:</p>  <pre> &gt;&gt; a = 12
 a =  12
 &gt;&gt; b = 23;       % Suppress output.
 &gt;&gt;
    </pre> <p>PDL Shell (perldl):</p>  <pre> pdl&gt; $x = 12    # No output.
 pdl&gt; print $x   # Print object.
 12
 pdl&gt; p $x       # &quot;p&quot; is a shorthand for &quot;print&quot; in the shell.
 12
 pdl&gt;
    </pre> <p>In perldl there is the &quot;do_print&quot; command that can turn on the &quot;print&quot; mode, which defaults to off. In &quot;print&quot; mode, expressions you enter on the command line will have their values printed. Just like MATLAB, if you end the command with &quot;;&quot;, nothing will be printed.</p> </dd>
</dl> <h3>Creating ndarrays</h3>
<dl> 
<dt>Variables in PDL</dt> 
<dd>Variables always start with the '$' sign.  <pre> MATLAB:    value  = 42
 PerlDL:    $value = 42
    </pre> </dd> 
<dt>Basic syntax</dt> 
<dd>Use the &quot;pdl&quot; constructor to create a new <i>ndarray</i>.  <pre> MATLAB:    v  = [1,2,3,4]
 PerlDL:    $v = pdl [1,2,3,4]
 MATLAB:    A  =      [ 1,2,3  ;  3,4,5 ]
 PerlDL:    $A = pdl [ [1,2,3] , [3,4,5] ]
    </pre> </dd> 
<dt>Simple matrices</dt> 
<dd> <pre>                      MATLAB       PDL
                      ------       ------
  Matrix of ones      ones(5)      ones 5,5
  Matrix of zeros     zeros(5)     zeros 5,5
  Random matrix       rand(5)      random 5,5
  Linear vector       1:5          sequence 5
    </pre> <p>Notice that in PDL the parenthesis in a function call are often optional. It is important to keep an eye out for possible ambiguities. For example:</p>  <pre>  pdl&gt; p zeros 2, 2 + 2
    </pre> <p>Should this be interpreted as &quot;zeros(2,2) + 2&quot; or as &quot;zeros 2, (2+2)&quot;? Both are valid statements:</p>  <pre>  pdl&gt; p zeros(2,2) + 2
  [
   [2 2]
   [2 2]
  ]
  pdl&gt; p zeros 2, (2+2)
  [
   [0 0]
   [0 0]
   [0 0]
   [0 0]
  ]
    </pre> <p>Rather than trying to memorize Perl's order of precedence, it is best to use parentheses to make your code unambiguous. Remember you may need to come back to your code, and parentheses make your own (as well as others') comprehension easier.</p> </dd> 
<dt>Linearly spaced sequences</dt> 
<dd> <pre>  MATLAB:   &gt;&gt; linspace(2,10,5)
            ans = 2 4 6 8 10
  PerlDL:   pdl&gt; p zeroes(5)-&gt;xlinvals(2,10)
            [2 4 6 8 10]
    </pre> <p><b>Explanation</b>: Start with a 1-dimensional ndarray of 5 elements and give it equally spaced values from 2 to 10.</p> <p>MATLAB has a single function call for this. On the other hand, PDL's method is more flexible:</p>  <pre>  pdl&gt; p zeros(5,5)-&gt;xlinvals(2,10)
  [
   [ 2  4  6  8 10]
   [ 2  4  6  8 10]
   [ 2  4  6  8 10]
   [ 2  4  6  8 10]
   [ 2  4  6  8 10]
  ]
  pdl&gt; p zeros(5,5)-&gt;ylinvals(2,10)
  [
   [ 2  2  2  2  2]
   [ 4  4  4  4  4]
   [ 6  6  6  6  6]
   [ 8  8  8  8  8]
   [10 10 10 10 10]
  ]
  pdl&gt; p zeros(3,3,3)-&gt;zlinvals(2,6)
  [
   [
    [2 2 2]
    [2 2 2]
    [2 2 2]
   ]
   [
    [4 4 4]
    [4 4 4]
    [4 4 4]
   ]
   [
    [6 6 6]
    [6 6 6]
    [6 6 6]
   ]
  ]
    </pre> </dd> 
<dt>Slicing and indices</dt> 
<dd>Extracting a subset from a collection of data is known as <i>slicing</i>. PDL and MATLAB have a similar syntax for slicing, but there are two important differences: <p>1) PDL indices start at 0, as in C and Java. MATLAB starts indices at 1.</p> <p>2) In MATLAB you think &quot;rows and columns&quot;. In PDL, think &quot;x and y&quot;.</p>  <pre>  MATLAB                         PerlDL
  ------                         ------
  &gt;&gt; A                           pdl&gt; p $A
  A =                            [
       1   2   3                  [1 2 3]
       4   5   6                  [4 5 6]
       7   8   9                  [7 8 9]
                                 ]
  -------------------------------------------------------
  (row = 2, col = 1)             (x = 0, y = 1)
  &gt;&gt; A(2,1)                      pdl&gt; p $A(0,1)
  ans =                          [
         4                        [4]
                                 ]
  -------------------------------------------------------
  (row = 2 to 3, col = 1 to 2)   (x = 0 to 1, y = 1 to 2)
  &gt;&gt; A(2:3,1:2)                  pdl&gt; p $A(0:1,1:2)
  ans =                          [
         4   5                    [4 5]
         7   8                    [7 8]
                                 ]
    </pre> </dd>
</dl> <dl> 
<dt><b>Warning</b></dt> 
<dd>When you write a stand-alone PDL program, if you want the &quot;nice slice&quot; syntax, you have to include the PDL::NiceSlice module. See the previous section &quot;<b>MODULES FOR MATLAB USERS</b>&quot; for more information.  <pre>  use PDL;             # Import main PDL module.
  use PDL::NiceSlice;  # Nice syntax for slicing.
  use PDL::AutoLoader; # MATLAB-like autoloader.
  $A = random 4,4;
  print $A(0,1);
    </pre> </dd>
</dl>  <h3>Matrix Operations</h3>
<dl> 
<dt>Matrix multiplication</dt> 
<dd> <pre> MATLAB:    A * B
 PerlDL:    $A x $B
    </pre> </dd> 
<dt>Element-wise multiplication</dt> 
<dd> <pre> MATLAB:    A .* B
 PerlDL:    $A * $B
    </pre> </dd> 
<dt>Transpose</dt> 
<dd> <pre> MATLAB:    A'
 PerlDL:    $A-&gt;transpose
    </pre> </dd>
</dl> <h3>Functions that aggregate data</h3>
<p>Some functions (like &quot;sum&quot;, &quot;max&quot; and &quot;min&quot;) aggregate data for an N-dimensional data set. This is a place where MATLAB and PDL take a different approach:</p>
<dl> 
<dt>In MATLAB, these functions all work along one dimension.</dt> 
<dd> <pre>  &gt;&gt; A = [ 1,5,4  ;  4,2,1 ]
  A = 1  5  4
      4  2  1
  &gt;&gt; max(A)
  ans = 4  5  4
  &gt;&gt; max(A')
  ans = 5  4
    </pre> <p>If you want the maximum for the entire data set, you can use the special A(:) notation which basically turns the entire data set into a single 1-dimensional vector.</p>  <pre>  &gt;&gt; max(A(:))
  ans =  5
  &gt;&gt; A = ones(2,2,2,2)
  &gt;&gt; max(A(:))
  ans = 1
    </pre> </dd> 
<dt>PDL offers two functions for each feature.</dt> 
<dd> <pre>  sum   vs   sumover
  avg   vs   average
  max   vs   maximum
  min   vs   minimum
    </pre> <p>The <b>long name</b> works over a dimension, while the <b>short name</b> works over the entire ndarray.</p>  <pre>  pdl&gt; p $A = pdl [ [1,5,4] , [4,2,1] ]
  [
   [1 5 4]
   [4 2 1]
  ]
  pdl&gt; p $A-&gt;maximum
  [5 4]
  pdl&gt; p $A-&gt;transpose-&gt;maximum
  [4 5 4]
  pdl&gt; p $A-&gt;max
  5
  pdl&gt; p ones(2,2,2)-&gt;max
  1
  pdl&gt; p ones(2,2,2,2)-&gt;max
  1
    </pre> </dd> 
<dt><b>Note</b></dt> 
<dd>Notice that PDL aggregates horizontally while MATLAB aggregates vertically. In other words:  <pre>  MATLAB              PerlDL
  max(A)       ==     $A-&gt;transpose-&gt;maximum
  max(A')      ==     $A-&gt;maximum
    </pre> <p><b>TIP</b>: In MATLAB you think &quot;rows and columns&quot;. In PDL, think &quot;x and y&quot;.</p> </dd>
</dl> <h3>Higher dimensional data sets</h3>
<p>A related issue is how MATLAB and PDL understand data sets of higher dimension. MATLAB was designed for 1D vectors and 2D matrices. Higher dimensional objects (&quot;N-D arrays&quot;) were added on top. In contrast, PDL was designed for N-dimensional ndarrays from the start. This leads to a few surprises in MATLAB that don't occur in PDL:</p>
<dl> 
<dt>MATLAB sees a vector as a 2D matrix.</dt> 
<dd> <pre>  MATLAB                       PerlDL
  ------                       ------
  &gt;&gt; vector = [1,2,3,4];       pdl&gt; $vector = pdl [1,2,3,4]
  &gt;&gt; size(vector)              pdl&gt; p $vector-&gt;dims
  ans = 1 4                    4
    </pre> <p>MATLAB sees &quot;[1,2,3,4]&quot; as a 2D matrix (1x4 matrix). PDL sees it as a 1D vector: A single dimension of size 4.</p> </dd> 
<dt>But MATLAB ignores the last dimension of a 4x1x1 matrix.</dt> 
<dd> <pre>  MATLAB                       PerlDL
  ------                       ------
  &gt;&gt; A = ones(4,1,1);          pdl&gt; $A = ones 4,1,1
  &gt;&gt; size(A)                   pdl&gt; p $A-&gt;dims
  ans = 4 1                    4 1 1
    </pre> </dd> 
<dt>And MATLAB treats a 4x1x1 matrix differently from a 1x1x4 matrix.</dt> 
<dd> <pre>  MATLAB                       PerlDL
  ------                       ------
  &gt;&gt; A = ones(1,1,4);          pdl&gt; $A = ones 1,1,4
  &gt;&gt; size(A)                   pdl&gt; p $A-&gt;dims
  ans = 1 1 4                  1 1 4
    </pre> </dd> 
<dt>MATLAB has no direct syntax for N-D arrays.</dt> 
<dd> <pre>  pdl&gt; $A = pdl [ [[1,2,3],[4,5,6]], [[2,3,4],[5,6,7]] ]
  pdl&gt; p $A-&gt;dims
  3 2 2
    </pre> </dd> 
<dt>Feature support.</dt> 
<dd>In MATLAB, several features such as sparse matrix support are not available for N-D arrays. In PDL, just about any feature supported by 1D and 2D ndarrays, is equally supported by N-dimensional ndarrays. There is usually no distinction.</dd>
</dl> <h3>Loop Structures</h3>
<p>Perl has many loop structures, but we will only show the one that is most familiar to MATLAB users:</p>

<pre>  MATLAB              PerlDL
  ------              ------
  for i = 1:10        for $i (1..10) {
      disp(i)             print $i
  endfor              }
</pre>
<dl> 
<dt><b>Note</b></dt> 
<dd>Never use for-loops for numerical work. Perl's for-loops are faster than MATLAB's, but they both pale against a &quot;vectorized&quot; operation. PDL has many tools that facilitate writing vectorized programs. These are beyond the scope of this guide. To learn more, see: PDL::Indexing, PDL::Broadcasting, and PDL::PP. <p>Likewise, never use 1..10 for numerical work, even outside a for-loop. 1..10 is a Perl array. Perl arrays are designed for flexibility, not speed. Use <i>ndarrays</i> instead. To learn more, see the next section.</p> </dd>
</dl> <h3>ndarrays vs Perl Arrays</h3>
<p>It is important to note the difference between an <i>ndarray</i> and a Perl array. Perl has a general-purpose array object that can hold any type of element:</p>

<pre>  @perl_array = 1..10;
  @perl_array = ( 12, &quot;Hello&quot; );
  @perl_array = ( 1, 2, 3, \@another_perl_array, sequence(5) );
</pre>
<p>Perl arrays allow you to create powerful data structures (see <b>Data structures</b> below), <b>but they are not designed for numerical work</b>. For that, use <i>ndarrays</i>:</p>

<pre>  $pdl = pdl [ 1, 2, 3, 4 ];
  $pdl = sequence 10_000_000;
  $pdl = ones 600, 600;
</pre>
<p>For example:</p>

<pre>  $points =  pdl  1..10_000_000    # 4.7 seconds
  $points = sequence 10_000_000    # milliseconds
</pre>
<p><b>TIP</b>: You can use underscores in numbers (&quot;10_000_000&quot; reads better than 10000000).</p> <h3>Conditionals</h3>
<p>Perl has many conditionals, but we will only show the one that is most familiar to MATLAB users:</p>

<pre>  MATLAB                          PerlDL
  ------                          ------
  if value &gt; MAX                  if ($value &gt; $MAX) {
      disp(&quot;Too large&quot;)               print &quot;Too large\n&quot;;
  elseif value &lt; MIN              } elsif ($value &lt; $MIN) {
      disp(&quot;Too small&quot;)               print &quot;Too small\n&quot;;
  else                            } else {
      disp(&quot;Perfect!&quot;)                print &quot;Perfect!\n&quot;;
  end                             }
</pre>
<dl> 
<dt><b>Note</b></dt> 
<dd>Here is a &quot;gotcha&quot;:  <pre>  MATLAB:  elseif
  PerlDL:  elsif
    </pre> <p>If your conditional gives a syntax error, check that you wrote your &quot;elsif&quot;'s correctly.</p> </dd>
</dl> <h3>TIMTOWDI (There Is More Than One Way To Do It)</h3>
<p>One of the most interesting differences between PDL and other tools is the expressiveness of the Perl language. TIMTOWDI, or &quot;There Is More Than One Way To Do It&quot;, is Perl's motto.</p>
<p>Perl was written by a linguist, and one of its defining properties is that statements can be formulated in different ways to give the language a more natural feel. For example, you are unlikely to say to a friend:</p>

<pre> &quot;While I am not finished, I will keep working.&quot;
</pre>
<p>Human language is more flexible than that. Instead, you are more likely to say:</p>

<pre> &quot;I will keep working until I am finished.&quot;
</pre>
<p>Owing to its linguistic roots, Perl is the only programming language with this sort of flexibility. For example, Perl has traditional while-loops and if-statements:</p>

<pre>  while ( ! finished() ) {
      keep_working();
  }
  if ( ! wife_angry() ) {
      kiss_wife();
  }
</pre>
<p>But it also offers the alternative <b>until</b> and <b>unless</b> statements:</p>

<pre>  until ( finished() ) {
      keep_working();
  }
  unless ( wife_angry() ) {
      kiss_wife();
  }
</pre>
<p>And Perl allows you to write loops and conditionals in &quot;postfix&quot; form:</p>

<pre>  keep_working() until finished();
  kiss_wife() unless wife_angry();
</pre>
<p>In this way, Perl often allows you to write more natural, easy to understand code than is possible in more restrictive programming languages.</p> <h3>Functions</h3>
<p>PDL's syntax for declaring functions differs significantly from MATLAB's.</p>

<pre>  MATLAB                          PerlDL
  ------                          ------
  function retval = foo(x,y)      sub foo {
      retval = x.**2 + x.*y           my ($x, $y) = @_;
  endfunction                         return $x**2 + $x*$y;
                                  }
</pre>
<p>Don't be intimidated by all the new syntax. Here is a quick run through a function declaration in PDL:</p>
<p>1) &quot;<b>sub</b>&quot; stands for &quot;subroutine&quot;.</p>
<p>2) &quot;<b>my</b>&quot; declares variables to be local to the function. This helps you not accidentally use undeclared variables, which is enforced if you &quot;use strict&quot;. See strict for more.</p>
<p>3) &quot;<b>@_</b><b></b>&quot; is a special Perl array that holds all the function parameters. This might seem like a strange way to do functions, but it allows you to make functions that take a variable number of parameters. For example, the following function takes any number of parameters and adds them together:</p>

<pre>  sub mysum {
      my ($i, $total) = (0, 0);
      for $i (@_) {
          $total += $i;
      }
      return $total;
  }
</pre>
<p>In more recent versions of Perl, you can &quot;use signatures&quot; for a different syntax for declaring function parameters. See signatures for more.</p>
<p>4) You can assign values to several variables at once using the syntax:</p>

<pre>  ($x, $y, $z) = (1, 2, 3);
</pre>
<p>So, in the previous examples:</p>

<pre>  # This declares two local variables and initializes them to 0.
  my ($i, $total) = (0, 0);
  # This takes the first two elements of @_ and puts them in $x and $y.
  my ($x, $y) = @_;
</pre>
<p>5) The &quot;<b>return</b>&quot; statement gives the return value of the function, if any.</p> <h2>ADDITIONAL FEATURES</h2> <h3>ASCII File IO</h3>
<p>To read data files containing whitespace separated columns of numbers (as would be read using the MATLAB <i>load</i> command) one uses the PDL <i>rcols</i> in PDL::IO::Misc. For a general review of the IO functionality available in PDL, see the documentation for PDL::IO, e.g., &quot;help PDL::IO&quot; in the <i>perldl</i> shell or &quot; pdldoc PDL::IO &quot; from the shell command line.</p> <h3>Data structures</h3>
<p>To create complex data structures, MATLAB uses &quot;<i>cell arrays</i>&quot; and &quot;<i>structure arrays</i>&quot;. Perl's arrays and hashes offer similar functionality but are more powerful and flexible. This section is only a quick overview of what Perl has to offer. To learn more about this, please go to &lt;http://perldoc.perl.org/perldata.html&gt; or run the command &quot;perldoc perldata&quot;.</p>
<dl> 
<dt>Arrays</dt> 
<dd>Perl arrays are similar to MATLAB's cell arrays, but more flexible. For example, in MATLAB, a cell array is still fundamentally a matrix. It is made of rows, and rows must have the same length.  <pre>  MATLAB
  ------
  array = {1, 12, 'hello'; rand(3, 2), ones(3), 'junk'}
  =&gt; OK
  array = {1, 12, 'hello'; rand(3, 2), ones(3) }
  =&gt; ERROR
    </pre> <p>A Perl array is a general purpose, sequential data structure. It can contain any data type.</p>  <pre>  PerlDL
  ------
  @array = ( [1, 12, 'hello'] , [ random(3,2), ones(3,3), 'junk' ] )
  =&gt; OK
  @array = ( [1, 12, 'hello'] , [ random(3,2), ones(3,3) ] )
  =&gt; OK
  @array = ( 5 , {'name' =&gt; 'Mike'} , [1, 12, 'hello'] )
  =&gt; OK
    </pre> <p>Notice that Perl array's start with the &quot;@&quot; prefix instead of the &quot;$&quot; used by ndarrays.</p> <p><i>To learn about Perl arrays, please go to &lt;http://perldoc.perl.org/perldata.html&gt;</i> <i>or run the command </i><i>&quot;perldoc perldata&quot;</i><i>.</i></p> </dd> 
<dt>Hashes</dt> 
<dd>Perl hashes are similar to MATLAB's structure arrays:  <pre>  MATLAB
  ------
  &gt;&gt; drink = struct('type', 'coke', 'size', 'large', 'myarray', {1,2,3})
  &gt;&gt; drink.type = 'sprite'
  &gt;&gt; drink.price = 12          % Add new field to structure array.
  PerlDL
  ------
  pdl&gt; %drink = ( type =&gt; 'coke' , size =&gt; 'large', myndarray =&gt; ones(3,3,3) )
  pdl&gt; $drink{type} = 'sprite'
  pdl&gt; $drink{price} = 12   # Add new field to hash.
    </pre> <p>Notice that Perl hashes start with the &quot;%&quot; prefix instead of the &quot;@&quot; for arrays and &quot;$&quot; used by ndarrays.</p> <p><i>To learn about Perl hashes, please go to &lt;http://perldoc.perl.org/perldata.html&gt;</i> <i>or run the command </i><i>&quot;perldoc perldata&quot;</i><i>.</i></p> </dd>
</dl> <h3>Performance</h3>
<p>PDL has powerful performance features, some of which are not normally available in numerical computation tools. The following pages will guide you through these features:</p>
<dl> 
<dt>PDL::Indexing</dt> 
<dd><b>Level</b>: Beginner <p>This beginner tutorial covers the standard &quot;vectorization&quot; feature that you already know from MATLAB. Use this page to learn how to avoid for-loops to make your program more efficient.</p> </dd> 
<dt>PDL::Broadcasting</dt> 
<dd><b>Level</b>: Intermediate <p>PDL's &quot;vectorization&quot; feature goes beyond what most numerical software can do. In this tutorial you'll learn how to &quot;broadcast&quot; over higher dimensions, allowing you to vectorize your program further than is possible in MATLAB.</p> </dd> 
<dt>Benchmarks</dt> 
<dd><b>Level</b>: Intermediate <p>Perl comes with an easy to use benchmarks module to help you find how long it takes to execute different parts of your code. It is a great tool to help you focus your optimization efforts. You can read about it online (&lt;http://perldoc.perl.org/Benchmark.html&gt;) or through the command &quot;perldoc Benchmark&quot;.</p> </dd> 
<dt>PDL::PP</dt> 
<dd><b>Level</b>: Advanced <p>PDL's Pre-Processor is one of PDL's most powerful features. You write a function definition in special markup and the pre-processor generates real C code which can be compiled. With PDL:PP you get the full speed of native C code without having to deal with the full complexity of the C language.</p> </dd>
</dl> <h3>Plotting</h3>
<p>PDL has full-featured plotting abilities. Unlike MATLAB, PDL relies more on third-party libraries (pgplot and PLplot) for its 2D plotting features. Its 3D plotting and graphics uses OpenGL for performance and portability. PDL has three main plotting modules:</p>
<dl> 
<dt>PDL::Graphics::Simple</dt> 
<dd><b>Best for</b>: Plotting 2D functions and data sets. <p>Provides a uniform interface to PGPLOT, PLplot, Gnuplot, and Prima.</p> </dd> 
<dt>PDL::Graphics::Gnuplot</dt> 
<dd><b>Best for</b>: Plotting 2D functions as well as 2D and 3D data sets. <p>This is an interface to Gnuplot, a modern, open source program for making scientific plots. It supports plots of both 2D and 3D data sets. It is supported for Unix/Linux/MacOS/Win32 platforms, with an active developers community.</p> </dd> 
<dt>PDL::Graphics::TriD</dt> 
<dd><b>Best for</b>: Plotting 3D functions. <p>The native PDL 3D graphics library using OpenGL as a backend for 3D plots and data visualization. With OpenGL, it is easy to manipulate the resulting 3D objects with the mouse in real time.</p> </dd>
</dl> <h3>Writing GUIs</h3>
<p>Through Perl, PDL has access to all the major toolkits for creating a cross platform graphical user interface. One popular option is wxPerl (&lt;http://wxperl.sourceforge.net&gt;). These are the Perl bindings for wxWidgets, a powerful GUI toolkit for writing cross-platform applications.</p>
<p>wxWidgets is designed to make your application look and feel like a native application in every platform. For example, the Perl IDE <b>Padre</b> is written with wxPerl.</p> <h3>Simulink</h3>
<p>Simulink is a graphical dynamical system modeler and simulator. It can be purchased separately as an add-on to MATLAB. PDL and Perl do not have a direct equivalent to MATLAB's Simulink. If this feature is important to you, then take a look at <b>Scilab</b>:</p>
<p>&lt;http://www.scilab.org&gt;</p>
<p>Scilab is another numerical analysis software. Like PDL, it is free and open source. It doesn't have PDL's unique features, but it is very similar to MATLAB. Scilab comes with <b>Xcos</b> (previously Scicos), a graphical system modeler and simulator similar to Simulink.</p> <h2>COMPARISON: REPEATED COPY OF MATRIX</h2>
<p>In MATLAB, the &quot;repmat&quot; function works like so:</p>

<pre>  &gt; A = reshape(0:5, 3, 2)' # similar to PDL::sequence(3, 2)
  ans =
     0   1   2
     3   4   5
  &gt; repmat(A, 2, 3) # double rows, triple columns
  ans =
     0   1   2   0   1   2   0   1   2
     3   4   5   3   4   5   3   4   5
     0   1   2   0   1   2   0   1   2
     3   4   5   3   4   5   3   4   5
</pre>
<p>This works (at least in Octave) at least up to 3 dimensions.</p>
<p>The PDL analog:</p>

<pre>  sub repmat {
    my $f=shift;
    my @n=@_; #number of repetitions along dimension
    my $sl = join ',', map &quot;:,*$_&quot;, @n; # insert right-size dummy after each real
    my $r = $f-&gt;slice($sl); #result
    $r = $r-&gt;clump($_, $_+1) for 0..$#n;
    $r;
  }
  &gt; p $x = sequence(3,2)
  [
   [0 1 2]
   [3 4 5]
  ]
  &gt; p repmat($x, 3, 2) # triple columns, double rows
  [
   [0 1 2 0 1 2 0 1 2]
   [3 4 5 3 4 5 3 4 5]
   [0 1 2 0 1 2 0 1 2]
   [3 4 5 3 4 5 3 4 5]
  ]
</pre> <h2>COMPARISON: FLOYD-WARSHALL ALGORITHM</h2>
<p>In graph theory &lt;https://en.wikipedia.org/wiki/Graph_theory&gt;, an apparently-simple but difficult problem is the &quot;shortest path&quot; problem, of finding the shortest path between any two nodes. A famous solution to this, albeit expensive (it is O(V^3) where &quot;V&quot; is the number of vertices) is the Floyd-Warshall algorithm, which iterates through all the possible paths.</p>
<p>Both the MATLAB solution and the PDL solution use vectorisation, so hopefully this is a useful comparison. The MATLAB version started with the code in code by Giorgos Dim &lt;https://uk.mathworks.com/matlabcentral/fileexchange/67503-floyd-warshall-vectorized&gt;, but modified as that code produces an incorrect path matrix.</p>
<p>Sample data (reflected on both the Wikipedia page, and the Rosetta Code website) for the weighted-edges matrix is, in PDL format:</p>

<pre>  my $we = pdl q[
   [Inf Inf  -2 Inf]
   [  4 Inf   3 Inf]
   [Inf Inf Inf   2]
   [Inf  -1 Inf Inf]
  ];
</pre>
<p>and in MATLAB format:</p>

<pre>  A = [0 Inf -2 Inf; 4 0 3 Inf; Inf Inf 0 2; Inf -1 Inf 0]
</pre> <h3>PDL version</h3>
<p>To solve for only distances without capturing the shortest actual paths:</p>

<pre>  $we .= $we-&gt;hclip($we-&gt;mslice('X', $_) + $we-&gt;mslice($_, 'X'))
    for 0..($we-&gt;dim(0)-1);
</pre>
<p>This loops over each possible intermediate point (&quot;k&quot; in the other literature), setting it to $_ (a Perl idiom). It uses &quot;hclip&quot; in PDL::Primitive for vectorised calculation of the distance between the intermediate point's predecessors and successors. Those are the two components of the addition expression, using &quot;slices&quot; alluded to above. The &quot;.=&quot; is the PDL syntax for updating an ndarray.</p>
<p>To capture the shortest-path &quot;next vertex&quot; matrix as well:</p>

<pre>  use PDL::Lite;
  my $d = $we-&gt;copy-&gt;inplace;
  $d-&gt;diagonal(0, 1) .= 0;
  my $suc = $we-&gt;copy-&gt;inplace;
  my $adjacent_coords = PDL::whichND($we-&gt;isfinite);
  $suc-&gt;indexND($adjacent_coords) .= $adjacent_coords-&gt;slice(0)-&gt;flat;
  $suc-&gt;diagonal(0, 1) .= PDL::Basic::sequence($d-&gt;dim(0));
  for (my $k = $d-&gt;dim(0)-1; $k &gt;= 0; $k--) {
    my $d_copy = $d-&gt;copy;
    $d .= $d-&gt;hclip($d-&gt;mslice('X', $k) + $d-&gt;mslice($k, 'X'));
    my $coords = PDL::whichND($d &lt; $d_copy);
    my $from_coords = $coords-&gt;copy-&gt;inplace;
    $from_coords-&gt;slice(0) .= $k;
    $suc-&gt;indexND($coords) .= $suc-&gt;indexND($from_coords);
  }
</pre>
<p>The &quot;diagonal&quot; and &quot;slice&quot; expressions show how to update data via a query syntax.</p> <h3>MATLAB version</h3>
<p>Path-lengths only:</p>

<pre>  function D = FloydWarshall(D)
    for k = 1:length(D)
      D = min(D,D(:,k) + D(k,:));
    end
  end
</pre>
<p>The path vertices-capturing as well:</p>

<pre>  function [D,P] = FloydWarshall(D)
    P = D;
    n = length(D);
    coords = find(isfinite(P));
    P(coords) = floor((coords-1) / n)+1; % the col in 1-based
    for v = 1:n; P(v, v) = v; end
    for k = 1:n
      prevD = D;
      D = min(D,D(:,k) + D(k,:));
      coords = find(D&lt;prevD);
      from_coords = n * (k-1) + mod(coords-1, n) + 1; % change col to k in 1-based
      P(coords) = P(from_coords);
    end
  end
</pre>
<p>By comparison, the lack of &quot;broadcasting&quot; means that to update the diagonal requires a for-loop, which in the sphere of vectorised calculations is a bad thing. The calculations of coordinates are complicated by the 1-based counting.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2010 Daniel Carrera (dcarrera@gmail.com). You can distribute and/or modify this document under the same terms as the current Perl license.</p>
<p>See: &lt;http://dev.perl.org/licenses/&gt;</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>I'd like to thank David Mertens, Chris Marshall and Sigrid Carrera for their immense help reviewing earlier drafts of this guide. Without their hours of work, this document would not be remotely as useful to MATLAB users as it is today.</p>
