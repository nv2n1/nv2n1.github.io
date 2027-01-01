---
title: "PDL::Guide::Migration::Scilab(3)"
name: "pdl-guide-migration-scilab"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdl-guide-migration-scilab/"
description: "PDL::Guide::Migration::Scilab – A guide for Scilab users."
---

<p>PDL::Guide::Migration::Scilab – A guide for Scilab users.</p> <h2>INTRODUCTION</h2>
<p>If you are a Scilab user, this page is for you. It explains the key differences between Scilab and PDL to help you get going as quickly as possible.</p>
<p><b>This document is not a tutorial</b>. For that, go to PDL::QuickStart. This document <b>complements</b> the Quick Start guide, as it highlights the key differences between Scilab and PDL.</p> <h2>Perl</h2>
<p>The key difference between Scilab and PDL is <b>Perl</b>.</p>
<p>Perl is a general purpose programming language with thousands of modules freely available on the web. PDL is an extension of Perl. This gives PDL programs access to more features than most numerical tools can dream of. At the same time, most syntax differences between Scilab and PDL are a result of its Perl foundation.</p>
<p><b>You do not have to learn much Perl to be effective with PDL</b>. But if you wish to learn Perl, there is excellent documentation available on-line (&lt;http://perldoc.perl.org&gt;) or through the command &quot;perldoc perl&quot;. There is also a beginner's portal (&lt;http://perl-begin.org&gt;).</p>
<p>Perl's module repository is called CPAN (&lt;http://www.cpan.org&gt;) and it has a vast array of modules. Run &quot;perldoc cpan&quot; for more information.</p> <h2>TERMINOLOGY: NDARRAY</h2>
<p>Scilab typically refers to vectors, matrices, and arrays. Perl already has arrays, and the terms &quot;vector&quot; and &quot;matrix&quot; typically refer to one- and two-dimensional collections of data. Having no good term to describe their object, PDL developers coined the term &quot;<i>ndarray</i>&quot; to give a name to their data type.</p>
<p>An <i>ndarray</i> consists of a series of numbers organized as an N-dimensional data set. ndarrays provide efficient storage and fast computation of large N-dimensional matrices. They are highly optimized for numerical work.</p>
<p>For more information, see &quot;<b>ndarrays vs Perl Arrays</b>&quot; later in this document.</p> <h2>COMMAND WINDOW AND IDE</h2>
<p>PDL does not come with a dedicated IDE. It does however come with an interactive shell and you can use a Perl IDE to develop PDL programs.</p> <h3>PDL interactive shell</h3>
<p>To start the interactive shell, open a terminal and run &quot;perldl&quot;. As in Scilab, the interactive shell is the best way to learn the language. To exit the shell, type &quot;exit&quot;, just like Scilab.</p> <h3>Writing PDL programs</h3>
<p>One popular IDE for Perl is called Padre (&lt;http://padre.perlide.org&gt;). It is cross platform and easy to use.</p>
<p>Whenever you write a stand-alone PDL program (i.e. outside the &quot;perldl&quot; shell) you must start the program with &quot;use PDL;&quot;. This command imports the PDL module into Perl. Here is a sample PDL program:</p>

<pre>  use PDL;             # Import main PDL module.
  use PDL::NiceSlice;  # Import additional PDL module.
  
  $y = pdl [2,3,4];              # Statements end in semicolon.
  $A = pdl [ [1,2,3],[4,5,6] ];  # 2-dimensional ndarray.
  
  print $A x $y-&gt;transpose;
</pre>
<p>Save this file as &quot;myprogram.pl&quot; and run it with:</p>

<pre>  perl myprogram.pl
</pre> <h3>New: Flexible syntax</h3>
<p>In very recent versions of PDL (version 2.4.7 or later) there is a flexible matrix syntax that can look extremely similar to Scilab:</p>
<p>1) Use a ';' to delimit rows:</p>

<pre>  $y = pdl q[ 2,3,4 ];
  $A = pdl q[ 1,2,3 ; 4,5,6 ];
</pre>
<p>2) Use spaces to separate elements:</p>

<pre>  $y = pdl q[ 2 3 4 ];
  $A = pdl q[ 1 2 3 ; 4 5 6 ];
</pre>
<p>Basically, as long as you put a &quot;q&quot; in front of the opening bracket, PDL should &quot;do what you mean&quot;. So you can write in a syntax that is more comfortable for you.</p> <h2>A MODULE FOR SCILAB USERS</h2>
<p>Here is a module that Scilab users will want to use:</p>
<dl> 
<dt>PDL::NiceSlice</dt> 
<dd>Gives PDL a syntax for slices (sub-matrices) that is shorter and more familiar to Scilab users.  <pre>  // Scilab
  b(1:5)            --&gt;  Selects the first 5 elements from b.
  
  # PDL without NiceSlice
  $y-&gt;slice(&quot;0:4&quot;)  --&gt;  Selects the first 5 elements from $y.
  
  # PDL with NiceSlice
  $y(0:4)           --&gt;  Selects the first 5 elements from $y.
    </pre> </dd>
</dl> <h2>BASIC FEATURES</h2>
<p>This section explains how PDL's syntax differs from Scilab. Most Scilab users will want to start here.</p> <h3>General &quot;gotchas&quot;</h3>
<dl> 
<dt>Indices</dt> 
<dd>In PDL, indices start at '0' (like C and Java), not 1 (like Scilab). For example, if $y is an array with 5 elements, the elements would be numbered from 0 to 4.</dd> 
<dt>Displaying an object</dt> 
<dd>Scilab normally displays object contents automatically. In PDL you display objects explicitly with the &quot;print&quot; command or the shortcut &quot;p&quot;: <p>Scilab:</p>  <pre> --&gt; a = 12
 a =  12.
 --&gt; b = 23;       // Suppress output.
 --&gt;
    </pre> <p>PerlDL:</p>  <pre> pdl&gt; $x = 12    # No output.
 pdl&gt; print $x   # Print object.
 12
 pdl&gt; p $x       # &quot;p&quot; is a shorthand for &quot;print&quot; in the shell.
 12
    </pre> </dd>
</dl> <h3>Creating ndarrays</h3>
<dl> 
<dt>Variables in PDL</dt> 
<dd>Variables always start with the '$' sign.  <pre> Scilab:    value  = 42
 PerlDL:    $value = 42
    </pre> </dd> 
<dt>Basic syntax</dt> 
<dd>Use the &quot;pdl&quot; constructor to create a new <i>ndarray</i>.  <pre> Scilab:    v  = [1,2,3,4]
 PerlDL:    $v = pdl [1,2,3,4]
 Scilab:    A  =      [ 1,2,3  ;  3,4,5 ]
 PerlDL:    $A = pdl [ [1,2,3] , [3,4,5] ]
    </pre> </dd> 
<dt>Simple matrices</dt> 
<dd> <pre>                      Scilab       PDL
                      ------       ------
  Matrix of ones      ones(5,5)    ones 5,5
  Matrix of zeros     zeros(5,5)   zeros 5,5
  Random matrix       rand(5,5)    random 5,5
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
    </pre> <p>Rather than trying to memorize Perl's order of precedence, it is best to use parentheses to make your code unambiguous.</p> </dd> 
<dt>Linearly spaced sequences</dt> 
<dd> <pre>  Scilab:   --&gt; linspace(2,10,5)
            ans = 2.  4.  6.  8.  10.
  
  PerlDL:   pdl&gt; p zeroes(5)-&gt;xlinvals(2,10)
            [2 4 6 8 10]
    </pre> <p><b>Explanation</b>: Start with a 1-dimensional ndarray of 5 elements and give it equally spaced values from 2 to 10.</p> <p>Scilab has a single function call for this. On the other hand, PDL's method is more flexible:</p>  <pre>  pdl&gt; p zeros(5,5)-&gt;xlinvals(2,10)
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
<dd>Extracting a subset from a collection of data is known as <i>slicing</i>. The PDL shell and Scilab have a similar syntax for slicing, but there are two important differences: <p>1) PDL indices start at 0, as in C and Java. Scilab starts indices at 1.</p> <p>2) In Scilab you think &quot;rows and columns&quot;. In PDL, think &quot;x and y&quot;.</p>  <pre>  Scilab                         PerlDL
  ------                         ------
  --&gt; A                           pdl&gt; p $A
  A =                            [
       1.  2.  3.                 [1 2 3]
       4.  5.  6.                 [4 5 6]
       7.  8.  9.                 [7 8 9]
                                 ]
  -------------------------------------------------------
  (row = 2, col = 1)             (x = 0, y = 1)
  --&gt; A(2,1)                      pdl&gt; p $A(0,1)
  ans =                          [
         4.                       [4]
                                 ]
  -------------------------------------------------------
  (row = 2 to 3, col = 1 to 2)   (x = 0 to 1, y = 1 to 2)
  --&gt; A(2:3,1:2)                  pdl&gt; p $A(0:1,1:2)
  ans =                          [
         4.  5.                   [4 5]
         7.  8.                   [7 8]
                                 ]
    </pre> </dd>
</dl> <dl> 
<dt><b>Warning</b></dt> 
<dd>When you write a stand-alone PDL program you have to include the PDL::NiceSlice module. See the previous section &quot;<b>MODULES FOR SCILAB USERS</b>&quot; for more information.  <pre>  use PDL;             # Import main PDL module.
  use PDL::NiceSlice;  # Nice syntax for slicing.
  
  $A = random 4,4;
  print $A(0,1);
    </pre> </dd>
</dl>  <h3>Matrix Operations</h3>
<dl> 
<dt>Matrix multiplication</dt> 
<dd> <pre> Scilab:    A * B
 PerlDL:    $A x $B
    </pre> </dd> 
<dt>Element-wise multiplication</dt> 
<dd> <pre> Scilab:    A .* B
 PerlDL:    $A * $B
    </pre> </dd> 
<dt>Transpose</dt> 
<dd> <pre> Scilab:    A'
 PerlDL:    $A-&gt;transpose
    </pre> </dd>
</dl> <h3>Functions that aggregate data</h3>
<p>Some functions (like &quot;sum&quot;, &quot;max&quot; and &quot;min&quot;) aggregate data for an N-dimensional data set. Scilab and PDL both give you the option to apply these functions to the entire data set or to just one dimension.</p>
<dl> 
<dt>Scilab</dt> 
<dd>In Scilab, these functions work along the entire data set by default, and an optional parameter &quot;r&quot; or &quot;c&quot; makes them act over rows or columns.  <pre>  --&gt; A = [ 1,5,4  ;  4,2,1 ]
  A = 1.  5.  4.
      4.  2.  1.
  --&gt; max(A)
  ans = 5
  --&gt; max(A, &quot;r&quot;)
  ans = 4.    5.    4.
  --&gt; max(A, &quot;c&quot;)
  ans = 5.
        4.
    </pre> </dd> 
<dt>PDL</dt> 
<dd>PDL offers two functions for each feature.  <pre>  sum   vs   sumover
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
    </pre> </dd>
</dl> <h3>Higher dimensional data sets</h3>
<p>A related issue is how Scilab and PDL understand data sets of higher dimension. Scilab was designed for 1D vectors and 2D matrices with higher dimensional objects added on top. In contrast, PDL was designed for N-dimensional ndarrays from the start. This leads to a few surprises in Scilab that don't occur in PDL:</p>
<dl> 
<dt>Scilab sees a vector as a 2D matrix.</dt> 
<dd> <pre>  Scilab                       PerlDL
  ------                       ------
  --&gt; vector = [1,2,3,4];       pdl&gt; $vector = pdl [1,2,3,4]
  --&gt; size(vector)              pdl&gt; p $vector-&gt;dims
  ans = 1 4                    4
    </pre> <p>Scilab sees &quot;[1,2,3,4]&quot; as a 2D matrix (1x4 matrix). PDL sees it as a 1D vector: A single dimension of size 4.</p> </dd> 
<dt>But Scilab ignores the last dimension of a 4x1x1 matrix.</dt> 
<dd> <pre>  Scilab                       PerlDL
  ------                       ------
  --&gt; A = ones(4,1,1);          pdl&gt; $A = ones 4,1,1
  --&gt; size(A)                   pdl&gt; p $A-&gt;dims
  ans = 4 1                    4 1 1
    </pre> </dd> 
<dt>And Scilab treats a 4x1x1 matrix differently from a 1x1x4 matrix.</dt> 
<dd> <pre>  Scilab                       PerlDL
  ------                       ------
  --&gt; A = ones(1,1,4);          pdl&gt; $A = ones 1,1,4
  --&gt; size(A)                   pdl&gt; p $A-&gt;dims
  ans = 1 1 4                  1 1 4
    </pre> </dd> 
<dt>Scilab has no direct syntax for N-D arrays.</dt> 
<dd> <pre>  pdl&gt; $A = pdl [ [[1,2,3],[4,5,6]], [[2,3,4],[5,6,7]] ]
  pdl&gt; p $A-&gt;dims
  3 2 2
    </pre> </dd> 
<dt>Feature support.</dt> 
<dd>In Scilab, several features are not available for N-D arrays. In PDL, just about any feature supported by 1D and 2D ndarrays, is equally supported by N-dimensional ndarrays. There is usually no distinction:  <pre>  Scilab                       PerlDL
  ------                       ------
  --&gt; A = ones(3,3,3);         pdl&gt; $A = ones(3,3,3);
  --&gt; A'                       pdl&gt; transpose $A
      =&gt; ERROR                         =&gt; OK
    </pre> </dd>
</dl> <h3>Loop Structures</h3>
<p>Perl has many loop structures, but we will only show the one that is most familiar to Scilab users:</p>

<pre>  Scilab              PerlDL
  ------              ------
  for i = 1:10        for $i (1..10) {
      disp(i)             print $i
  end                 }
</pre>
<dl> 
<dt><b>Note</b></dt> 
<dd>Never use for-loops for numerical work. Perl's for-loops are faster than Scilab's, but they both pale against a &quot;vectorized&quot; operation. PDL has many tools that facilitate writing vectorized programs. These are beyond the scope of this guide. To learn more, see: PDL::Indexing, PDL::Broadcasting, and PDL::PP. <p>Likewise, never use 1..10 for numerical work, even outside a for-loop. 1..10 is a Perl array. Perl arrays are designed for flexibility, not speed. Use <i>ndarrays</i> instead. To learn more, see the next section.</p> </dd>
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
<p>Perl has many conditionals, but we will only show the one that is most familiar to Scilab users:</p>

<pre>  Scilab                          PerlDL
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
<dd>Here is a &quot;gotcha&quot;:  <pre>  Scilab:  elseif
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
<p>PDL's syntax for declaring functions differs significantly from Scilab's.</p>

<pre>  Scilab                          PerlDL
  ------                          ------
  function retval = foo(x,y)      sub foo {
      retval = x.**2 + x.*y           my ($x, $y) = @_;
  endfunction                         return $x**2 + $x*$y;
                                  }
</pre>
<p>Don't be intimidated by all the new syntax. Here is a quick run through a function declaration in PDL:</p>
<p>1) &quot;<b>sub</b>&quot; stands for &quot;subroutine&quot;.</p>
<p>2) &quot;<b>my</b>&quot; declares variables to be local to the function.</p>
<p>3) &quot;<b>@_</b><b></b>&quot; is a special Perl array that holds all the function parameters. This might seem like a strange way to do functions, but it allows you to make functions that take a variable number of parameters. For example, the following function takes any number of parameters and adds them together:</p>

<pre>  sub mysum {
      my ($i, $total) = (0, 0);
      for $i (@_) {
          $total += $i;
      }
      return $total;
  }
</pre>
<p>4) You can assign values to several variables at once using the syntax:</p>

<pre>  ($x, $y, $z) = (1, 2, 3);
</pre>
<p>So, in the previous examples:</p>

<pre>  # This declares two local variables and initializes them to 0.
  my ($i, $total) = (0, 0);
  
  # This takes the first two elements of @_ and puts them in $x and $y.
  my ($x, $y) = @_;
</pre>
<p>5) The &quot;<b>return</b>&quot; statement gives the return value of the function, if any.</p> <h2>ADDITIONAL FEATURES</h2> <h3>Data structures</h3>
<p>To create complex data structures, Scilab uses &quot;<i>lists</i>&quot; and &quot;<i>structs</i>&quot;. Perl's arrays and hashes offer similar functionality. This section is only a quick overview of what Perl has to offer. To learn more about this, please go to &lt;http://perldoc.perl.org/perldata.html&gt; or run the command &quot;perldoc perldata&quot;.</p>
<dl> 
<dt>Arrays</dt> 
<dd>Perl arrays are similar to Scilab's lists. They are both a sequential data structure that can contain any data type.  <pre>  Scilab
  ------
  list( 1, 12, &quot;hello&quot;, zeros(3,3) , list( 1, 2) );
  
  PerlDL
  ------
  @array = ( 1, 12, &quot;hello&quot; , zeros(3,3), [ 1, 2 ] )
    </pre> <p>Notice that Perl array's start with the &quot;@&quot; prefix instead of the &quot;$&quot; used by ndarrays.</p> <p><i>To learn about Perl arrays, please go to &lt;http://perldoc.perl.org/perldata.html&gt;</i> <i>or run the command </i><i>&quot;perldoc perldata&quot;</i><i>.</i></p> </dd> 
<dt>Hashes</dt> 
<dd>Perl hashes are similar to Scilab's structure arrays:  <pre>  Scilab
  ------
  --&gt; drink = struct('type', 'coke', 'size', 'large', 'myarray', ones(3,3,3))
  --&gt; drink.type = 'sprite'
  --&gt; drink.price = 12          // Add new field to structure array.
  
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
<dd><b>Level</b>: Beginner <p>This beginner tutorial covers the standard &quot;vectorization&quot; feature that you already know from Scilab. Use this page to learn how to avoid for-loops to make your program more efficient.</p> </dd> 
<dt>PDL::Broadcasting</dt> 
<dd><b>Level</b>: Intermediate <p>PDL's &quot;vectorization&quot; feature goes beyond what most numerical software can do. In this tutorial you'll learn how to &quot;broadcast&quot; over higher dimensions, allowing you to vectorize your program further than is possible in Scilab.</p> </dd> 
<dt>Benchmarks</dt> 
<dd><b>Level</b>: Intermediate <p>Perl comes with an easy to use benchmarks module to help you find how long it takes to execute different parts of your code. It is a great tool to help you focus your optimization efforts. You can read about it online (&lt;http://perldoc.perl.org/Benchmark.html&gt;) or through the command &quot;perldoc Benchmark&quot;.</p> </dd> 
<dt>PDL::PP</dt> 
<dd><b>Level</b>: Advanced <p>PDL's Pre-Processor is one of PDL's most powerful features. You write a function definition in special markup and the pre-processor generates real C code which can be compiled. With PDL:PP you get the full speed of native C code without having to deal with the full complexity of the C language.</p> </dd>
</dl> <h3>Plotting</h3>
<p>PDL has full-featured plotting abilities. Unlike Scilab, PDL relies more on third-party libraries (pgplot and PLplot) for its 2D plotting features. Its 3D plotting and graphics uses OpenGL for performance and portability. PDL has three main plotting modules:</p>
<dl> 
<dt>PDL::Graphics::Simple</dt> 
<dd><b>Best for</b>: Plotting 2D functions and data sets. <p>Provides a simple library for line graphics and image display, giving a uniform plotting interface to PGPLOT, PLplot, Gnuplot, and Prima.</p> </dd> 
<dt>PDL::Graphics::PLplot</dt> 
<dd><b>Best for</b>: Plotting 2D functions as well as 2D and 3D data sets. <p>This is an interface to the PLplot plotting library. PLplot is a modern, open source library for making scientific plots. It supports plots of both 2D and 3D data sets. PLplot is best supported for unix/linux/macosx platforms. It has an active developers community and support for win32 platforms is improving.</p> </dd> 
<dt>PDL::Graphics::TriD</dt> 
<dd><b>Best for</b>: Plotting 3D functions. <p>The native PDL 3D graphics library using OpenGL as a backend for 3D plots and data visualization. With OpenGL, it is easy to manipulate the resulting 3D objects with the mouse in real time.</p> </dd>
</dl> <h3>Writing GUIs</h3>
<p>Through Perl, PDL has access to all the major toolkits for creating a cross platform graphical user interface. One popular option is wxPerl (&lt;http://wxperl.sourceforge.net&gt;). These are the Perl bindings for wxWidgets, a powerful GUI toolkit for writing cross-platform applications.</p>
<p>wxWidgets is designed to make your application look and feel like a native application in every platform. For example, the Perl IDE <b>Padre</b> is written with wxPerl.</p> <h3>Xcos / Scicos</h3>
<p>Xcos (formerly Scicos) is a graphical dynamical system modeler and simulator. It is part of the standard Scilab distribution. PDL and Perl do not have a direct equivalent to Scilab's Xcos. If this feature is important to you, you should probably keep a copy of Scilab around for that.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2010 Daniel Carrera (dcarrera@gmail.com). You can distribute and/or modify this document under the same terms as the current Perl license.</p>
<p>See: http://dev.perl.org/licenses/</p>
