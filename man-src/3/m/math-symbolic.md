---
title: "Math::Symbolic(3)"
name: "math-symbolic"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-symbolic/"
description: "Math::Symbolic – Symbolic calculations"
---

<p>Math::Symbolic – Symbolic calculations</p> <h2>SYNOPSIS</h2>
<pre><code>  use Math::Symbolic;
  
  my $tree = Math::Symbolic-&gt;parse_from_string('1/2 * m * v^2');
  # Now do symbolic calculations with $tree.
  # ... like deriving it...
  
  my ($sub) = Math::Symbolic::Compiler-&gt;compile_to_sub($tree);
  my $kinetic_energy = $sub-&gt;($mass, $velocity);</code></pre><h2>DESCRIPTION</h2>
<p>Math::Symbolic is intended to offer symbolic calculation capabilities to the Perl programmer without using external (and commercial) libraries and/or applications.</p>
<p>Unless, however, some interested and knowledgable developers turn up to participate in the development, the library will be severely limited by my experience in the area. Symbolic calculations are an active field of research in CS.</p>
<p>There are several ways to construct Math::Symbolic trees. There are no actual Math::Symbolic objects, but rather trees of objects of subclasses of Math::Symbolic. The most general but unfortunately also the least intuitive way of constructing trees is to use the constructors of the Math::Symbolic::Operator, Math::Symbolic::Variable, and Math::Symbolic::Constant classes to create (nested) objects of the corresponding types.</p>
<p>Furthermore, you may use the overloaded interface to apply the standard Perl operators (and functions, see &quot;OVERLOADED OPERATORS&quot;) to existing Math::Symbolic trees and standard Perl expressions.</p>
<p>Possibly the most convenient way of constructing Math::Symbolic trees is using the builtin parser to generate trees from expressions such as &quot;2 * x^5&quot;. You may use the &quot;Math::Symbolic-&gt;parse_from_string()&quot; class method for this.</p>
<p>Of course, you may combine the overloaded interface with the parser to generate trees with Perl code such as &quot;$term * 5 * 'sin(omega*t+phi)'&quot; which will create a tree of the existing tree $term times 5 times the sine of the vars omega times t plus phi.</p>
<p>There are several modules in the distribution that contain subroutines related to calculus. These are not loaded by Math::Symbolic by default. Furthermore, there are several extensions to Math::Symbolic available from CPAN as separate distributions. Please refer to &quot;SEE ALSO&quot; for an incomplete list of these.</p>
<p>For example, Math::Symbolic::MiscCalculus come with &quot;Math::Symbolic&quot; and contains routines to compute Taylor Polynomials and the associated errors.</p>
<p>Routines related to vector calculus such as grad, div, rot, and Jacobi- and Hesse matrices are available through the Math::Symbolic::VectorCalculus module. This module is also able to compute Taylor Polynomials of functions of two variables, directional derivatives, total differentials, and Wronskian Determinants.</p>
<p>Some basic support for linear algebra can be found in Math::Symbolic::MiscAlgebra. This includes a routine to compute the determinant of a matrix of &quot;Math::Symbolic&quot; trees.</p> <h3>EXPORT</h3>
<p>None by default, but you may choose to have the following constants exported to your namespace using the standard Exporter semantics. There are two export tags: :all and :constants. :all will export all constants and the parse_from_string subroutine.</p>

<pre>  Constants for transcendetal numbers:
    EULER (2.7182...)
    PI    (3.14159...)
    
  Constants representing operator types: (First letter indicates arity)
  (These evaluate to the same numbers that are returned by the type()
   method of Math::Symbolic::Operator objects.)
    B_SUM
    B_DIFFERENCE
    B_PRODUCT
    B_DIVISION
    B_LOG
    B_EXP
    U_MINUS
    U_P_DERIVATIVE (partial derivative)
    U_T_DERIVATIVE (total derivative)
    U_SINE
    U_COSINE
    U_TANGENT
    U_COTANGENT
    U_ARCSINE
    U_ARCCOSINE
    U_ARCTANGENT
    U_ARCCOTANGENT
    U_SINE_H
    U_COSINE_H
    U_AREASINE_H
    U_AREACOSINE_H
    B_ARCTANGENT_TWO
    
  Constants representing Math::Symbolic term types:
  (These evaluate to the same numbers that are returned by the term_type()
   methods.)
    T_OPERATOR
    T_CONSTANT
    T_VARIABLE
  
  Subroutines:
    parse_from_string (returns Math::Symbolic tree)
</pre> <h2>CLASS DATA</h2>
<p>The package variable $Parser will contain a Parse::RecDescent object that is used to parse strings at runtime.</p> <h2>SUBROUTINES</h2> <h3>parse_from_string</h3>
<p>This subroutine takes a string as argument and parses it using a Parse::RecDescent parser taken from the package variable $Math::Symbolic::Parser. It generates a Math::Symbolic tree from the string and returns that tree.</p>
<p>The string may contain any identifiers matching /[a-zA-Z][a-zA-Z0-9_]*/ which will be parsed as variables of the corresponding name.</p>
<p>Please refer to Math::Symbolic::Parser for more information.</p> <h2>EXAMPLES</h2>
<p>This example demonstrates variable and operator creation using object prototypes as well as partial derivatives and the various ways of applying derivatives and simplifying terms. Furthermore, it shows how to use the compiler for simple expressions.</p>

<pre>  use Math::Symbolic qw/:all/;
  
  my $energy = parse_from_string(&lt;&lt;'HERE');
        kinetic(mass, velocity, time) +
        potential(mass, z, time)
  HERE
  
  $energy-&gt;implement(kinetic =&gt; '(1/2) * mass * velocity(time)^2');
  $energy-&gt;implement(potential =&gt; 'mass * g * z(t)');
  
  $energy-&gt;set_value(g =&gt; 9.81); # permanently
  
  print &quot;Energy is: $energy\n&quot;;
  
  # Is how does the energy change with the height?
  my $derived = $energy-&gt;new('partial_derivative', $energy, 'z');
  $derived = $derived-&gt;apply_derivatives()-&gt;simplify();
  
  print &quot;Changes with the heigth as: $derived\n&quot;;
  
  # With whatever values you fancy:
  print &quot;Putting in some sample values: &quot;,
        $energy-&gt;value(mass =&gt; 20, velocity =&gt; 10, z =&gt; 5),
        &quot;\n&quot;;
  
  # Too slow?
  $energy-&gt;implement(g =&gt; '9.81'); # To get rid of the variable
  
  my ($sub) = Math::Symbolic::Compiler-&gt;compile($energy);
  
  print &quot;This was much faster: &quot;,
        $sub-&gt;(20, 10, 5),  # vars ordered alphabetically
        &quot;\n&quot;;
</pre> <h2>OVERLOADED OPERATORS</h2>
<p>Since version 0.102, several arithmetic operators have been overloaded.</p>
<p>That means you can do most arithmetic with Math::Symbolic trees just as if they were plain Perl scalars.</p>
<p>The following operators are currently overloaded to produce valid Math::Symbolic trees when applied to an expression involving at least one Math::Symbolic object:</p>

<pre>  +, -, *, /, **, sqrt, log, exp, sin, cos
</pre>
<p>Furthermore, some contexts have been overloaded with particular behaviour: '&quot;&quot;' (stringification context) has been overloaded to produce the string representation of the object. '0+' (numerical context) has been overloaded to produce the value of the object. 'bool' (boolean context) has been overloaded to produce the value of the object.</p>
<p>If one of the operands of an overloaded operator is a Math::Symbolic tree and the over is undef, the module will throw an error <i>unless the operator</i> <i>is a + or a -</i>. If the operator is an addition, the result will be the original Math::Symbolic tree. If the operator is a subtraction, the result will be the negative of the Math::Symbolic tree. Reason for this inconsistent behaviour is that it makes idioms like the following possible:</p>

<pre>  @objects = (... list of Math::Symbolic trees ...);
  $sum += $_ foreach @objects;
</pre>
<p>Without this behaviour, you would have to shift the first object into $sum before using it. This is not a problem in this case, but if you are applying some complex calculation to each object in the loop body before adding it to the sum, you'd have to either split the code into two loops or replicate the code required for the complex calculation when <b>shift()</b>ing the first object into $sum.</p>
<p><b>Warning:</b> The operator to use for exponentiation is the normal Perl operator for exponentiation &quot;**&quot;, NOT the caret &quot;^&quot; which denotes exponentiation in the notation that is recognized by the Math::Symbolic parsers! The &quot;^&quot; operator will be interpreted as the normal binary xor.</p> <h2>EXTENDING THE MODULE</h2>
<p>Due to several design decisions, it is probably rather difficult to extend the Math::Symbolic related modules through subclassing. Instead, we chose to make the module extendable through delegation.</p>
<p>That means you can introduce your own methods to extend Math::Symbolic's functionality. How this works in detail can be read in Math::Symbolic::Custom.</p>
<p>Some of the extensions available via CPAN right now are listed in the &quot;SEE ALSO&quot; section.</p> <h2>PERFORMANCE</h2>
<p>Math::Symbolic can become quite slow if you use it wrong. To be honest, it can even be slow if you use it correctly. This section is meant to give you an idea about what you can do to have Math::Symbolic compute as quickly as possible. It has some explanation and a couple of 'red flags' to watch out for. We'll focus on two central points: Creation and evaluation.</p> <h3>CREATING Math::Symbolic TREES</h3>
<p>Math::Symbolic provides several means of generating Math::Symbolic trees (which are just trees of Math::Symbolic::Constant, Math::Symbolic::Variable and most importantly Math::Symbolic::Operator objects).</p>
<p>The most convenient way is to use the builtin parser (for example via the parse_from_string() subroutine). Problem is, this darn thing becomes really slow for long input strings. This is a known problem for Parse::RecDescent parsers and the Math::Symbolic grammar isn't the shortest either.</p>
<p><b>Try to break the formulas you parse into smallish bits. Test the parser</b> <b>performance to see how small they need to be.</b></p>
<p>I'll give a simple example where this first advice is gospel:</p>

<pre>  use Math::Symbolic qw/parse_from_string/;
  my @formulas;
  foreach my $var (qw/x y z foo bar baz/) {
      my $formula = parse_from_string(&quot;sin(x)*$var+3*y^z-$var*x&quot;);
      push @formulas, $formula;
  }
</pre>
<p>So what's wrong here? I'm parsing the whole formula every time. How about this?</p>

<pre>  use Math::Symbolic qw/parse_from_string/;
  my @formulas;
  my $sin = parse_from_string('sin(x)');
  my $term = parse_from_string('3*y^z');
  my $x = Math::Symbolic::Variable-&gt;new('x');
  foreach my $var (qw/x y z foo bar baz/) {
          my $v = $x-&gt;new($var);
      my $formula = $sin*$var + $term - $var*$x;
      push @formulas, $formula;
  }
</pre>
<p>I wouldn't call that more legible, but you notice how I moved all the heavy lifting out of the loop. You'll know and do this for normal code, but it's maybe not as obvious when dealing with such code. Now, since this is still slow and - if anything - ugly, we'll do something really clever now to get the best of both worlds!</p>

<pre>  use Math::Symbolic qw/parse_from_string/;
  my @formulas;
  my $proto = parse_from_string('sin(x)*var+3*y^z-var*x&quot;);
  foreach my $var (qw/x y z foo bar baz/) {
      my $formula = $proto-&gt;new();
      $formula-&gt;implement(var =&gt; Math::Symbolic::Variable-&gt;new($var));
      push @formulas, $formula;
  }
</pre>
<p>Notice how we can combine legibility of a clean formula with removing all parsing work from the loop? The implement() method is described in detail in Math::Symbolic::Base.</p>
<p>On a side note: One thing you could do to bring your computer to its knees is to take a function like <i>sin(a*x)*cos(b*x)/e^(2*x)</i>, derive that in respect to <i>x</i> a couple of times (like, erm, 50 times?), call to_string() on it and parse that string again.</p>
<p>Almost as convenient as the parser is the overloaded interface. That means, you create a Math::Symbolic object and use it in algebraic expressions as if it was a variable or number. This way, you can even multiply a Math::Symbolic tree with a string and have the string be parsed as a subtree. Example:</p>

<pre>  my $x = Math::Symbolic::Variable-&gt;new('x');
  my $formula = $x - sin(3*$x); # $formula will be a M::S tree
  # or:
  my $another = $x - 'sin(3*x)'; # have the string parsed as M::S tree
</pre>
<p>This, however, turns out to be rather slow, too. It is only about two to five times faster than parsing the formula all the way.</p>
<p><b>Use the overloaded interface to construct trees from existing Math::Symbolic</b> <b>objects, but if you need to create new trees quickly, resort to building</b> <b>them by hand.</b></p>
<p>Finally, you can create objects using the new() constructors from Math::Symbolic::Operator and friends. These can be called in two forms, a long one that gives you complete control (signature for variables, etc.) and a short hand. Even if it is just to protect your finger tips from burning, you should use the short hand whenever possible. It is also <i>slightly</i> faster.</p>
<p><b>Use the constructors to build Math::Symbolic trees if you need speed.</b> <b>Using a prototype object and calling </b><b>new()</b><b> on that may help with the</b> <b>typing effort and should not result in a slow down</b>.</p> <h3>CRUNCHING NUMBERS WITH Math::Symbolic</h3>
<p>As with the generation of Math::Symbolic trees, the evaluation of a formula can be done in distinct ways.</p>
<p>The simplest is, of course, to call value() on the tree and have that calculate the value of the formula. You might have to supply some input values to the formula via value(), but you can also call set_value() before using value(). But that's not faster. For each call to value(), the computer walks the complete Math::Symbolic tree and evaluates the nodes. If it reaches a leaf, the resulting value is propagated back up the tree. (It's a depth-first search.)</p>
<p><b>Calling value() on a Math::Symbolic tree requires walking the tree for</b> <b>every evaluation of the formula. Use this if you'll evaluate the formula</b> <b>only a few times.</b></p>
<p>You may be able to make the formula simpler using the Math::Symbolic simplification routines (like simplify() or some stuff in the Math::Symbolic::Custom::* modules). Simpler formula are quicker to evaluate. In particular, the simplification should fold constants.</p>
<p><b>If you're going to evaluate a tree many times, try simplifying it first.</b></p>
<p>But again, your mileage may vary. Test first.</p>
<p>If the overhead of calling value() is unaccepable, you should use the Math::Symbolic::Compiler to compile the tree to Perl code. (Which usually comes in compiled form as an anonymous subroutine.) Example:</p>

<pre>  my $tree = parse_from_string('3*x+sin(y)^(z+1)');
  my $sub = $tree-&gt;to_sub(y =&gt; 0, x =&gt; 1, z =&gt; 2);
  foreach (1..100) {
    # define $x, $y, and $z
    my $res = $sub-&gt;($y, $x, $z);
    # faster than $tree-&gt;value(x =&gt; $x, y =&gt; $y, z =&gt; $z) !!!
  }
</pre>
<p><b>Compile your Math::Symbolic trees to Perl subroutines for evaluation in</b> <b>tight loops. The speedup is in the range of a few thousands.</b></p>
<p>On an interesting side note, the subroutines compiled from Math::Symbolic trees are just as fast as hand-crafted, &quot;performance tuned&quot; subroutines.</p>
<p>If you have extremely long formulas, you can choose to even resort to more extreme measures than generating Perl code. You can have Math::Symbolic generate C code for you, compile that and link it into your application at run time. It will then be available to you as a subroutine.</p>
<p>This is not the most portable thing to do. (You need Inline::C which in turn needs the C compiler that was used to compile your perl.) Therefore, you need to install an extra module for this. It's called Math::Symbolic::Custom::CCompiler. The speed-up for short formulas is only about factor 2 due to the overhead of calling the Perl subroutine, but with sufficiently complicated formulas, you should be able to get a boost up to factor 100 or even 1000.</p>
<p><b>For raw execution speed, compile your trees to C code using</b> <b>Math::Symbolic::Custom::CCompiler.</b></p> <h3>PROOF</h3>
<p>In the last two sections, you were told a lot about the performance of two important aspects of Math::Symbolic handling. But eventhough benchmarks are very system dependent and have limited meaning to the general case, I'll supply some proof for what I claimed. This is Perl 5.8.6 on linux-2.6.9, x86_64 (Athlon64 3200+).</p>
<p>In the following tables, <i>value</i> means evaluation using the value() method, <i>eval</i> means evaluation of Perl code as a string, <i>sub</i> is a hand-crafted Perl subroutine, <i>compiled</i> is the compiled Perl code, <i>c</i> is the compiled C code. Evaluation of a very simple function yields:</p>

<pre>  f(x) = x*2
                Rate    value     eval      sub compiled        c
  value      17322/s       --     -68%     -99%     -99%     -99%
  eval       54652/s     215%       --     -97%     -97%     -97%
  sub      1603578/s    9157%    2834%       --      -1%     -16%
  compiled 1616630/s    9233%    2858%       1%       --     -15%
  c        1907541/s   10912%    3390%      19%      18%       --
</pre>
<p>We see that resorting to C is a waste in such simple cases. Compiling to a Perl sub, however is a good idea.</p>

<pre>  f(x,y,z) = x*y*z+sin(x*y*z)-cos(x*y*z)
                Rate    value     eval compiled      sub        c
  value       1993/s       --     -88%    -100%    -100%    -100%
  eval       16006/s     703%       --     -97%     -97%     -99%
  compiled  544217/s   27202%    3300%       --      -2%     -56%
  sub       556737/s   27830%    3378%       2%       --     -55%
  c        1232362/s   61724%    7599%     126%     121%       --
  
  f(x,y,z,a,b) = x^y^tan(a*z)^(y*sin(x^(z*b)))
               Rate    value     eval compiled      sub        c
  value      2181/s       --     -84%     -99%     -99%    -100%
  eval      13613/s     524%       --     -97%     -97%     -98%
  compiled 394945/s   18012%    2801%       --      -5%     -48%
  sub      414328/s   18901%    2944%       5%       --     -46%
  c        763985/s   34936%    5512%      93%      84%       --
</pre>
<p>These more involved examples show that using <b><i>value()</i></b><i></i> can become unpractical even if you're just doing a 2D plot with just a few thousand points. The C routines aren't <i>that</i> much faster, but they scale much better.</p>
<p>Now for something different. Let's see whether I lied about the creation of Math::Symbolic trees. <i>parse</i> indicates that the parser was used to create the object tree. <i>long</i> indicates that the long syntax of the constructor was used. <i>short</i>... well. <i>proto</i> means that the objects were created from prototypes of the same class. For <i>ol_long</i> and <i>ol_parse</i>, I used the overloaded interface in conjunction with constructors or parsing (a la &quot;$x * 'y+z'&quot;).</p>

<pre>  f(x) = x
               Rate  parse  long   short  ol_long  ol_parse  proto
  parse       258/s     --  -100%  -100%    -100%     -100%  -100%
  long      95813/s 37102%     --   -33%     -34%      -34%   -35%
  short    143359/s 55563%    50%     --      -2%       -2%    -3%
  ol_long  146022/s 56596%    52%     2%       --       -0%    -1%
  ol_parse 146256/s 56687%    53%     2%       0%        --    -1%
  proto    147119/s 57023%    54%     3%       1%        1%     --
</pre>
<p>Obviously, the parser gets blown to pieces, performance-wise. If you want to use it, but cannot accept its tranquility, you can resort to Math::SymbolicX::Inline and have the formulas parsed at compile time. (Which isn't faster, but means that they are available when the program runs.) All other methods are about the same speed. Note, that the ol_* tests are just the same as <i>short</i> here, because in case of &quot;f(x) = x&quot;, you cannot make use of the overloaded interface.</p>

<pre>  f(x,y,a,b) = x*y(a,b)
              Rate  parse  ol_parse ol_long   long  proto  short
  parse      125/s     --      -41%    -41%  -100%  -100%  -100%
  ol_parse   213/s    70%        --     -0%   -99%   -99%   -99%
  ol_long    213/s    70%        0%      --   -99%   -99%   -99%
  long     26180/s 20769%    12178%  12171%     --    -6%   -10%
  proto    27836/s 22089%    12955%  12947%     6%     --    -5%
  short    29148/s 23135%    13570%  13562%    11%     5%     --
  f(x,a) = sin(x+a)*3-5*x
              Rate    parse ol_long ol_parse     proto     short
  parse     41.2/s       --    -83%     -84%     -100%     -100%
  ol_long    250/s     505%      --      -0%      -97%      -98%
  ol_parse   250/s     506%      0%       --      -97%      -98%
  proto     9779/s   23611%   3819%    3810%        --       -3%
  short    10060/s   24291%   3932%    3922%        3%        --
</pre>
<p>The picture changes when we're dealing with slightly longer functions. The performance of the overloaded interface isn't that much better than the parser. (Since it uses the parser to convert non-Math::Symbolic operands.) <i>ol_long</i> should, however, be faster than <i>ol_parse</i>. I'll refine the benchmark somewhen. The three other construction methods are still about the same speed. I omitted the long version in the last benchmark because the typing work involved was unnerving.</p> <h2>SEE ALSO</h2>
<p>New versions of this module can be found on http://steffen-mueller.net or CPAN. The module development takes place on Sourceforge at http://sourceforge.net/projects/math-symbolic/</p>
<p>The following modules come with this distribution:</p>
<p>Math::Symbolic::ExportConstants, Math::Symbolic::AuxFunctions</p>
<p>Math::Symbolic::Base, Math::Symbolic::Operator, Math::Symbolic::Constant, Math::Symbolic::Variable</p>
<p>Math::Symbolic::Custom, Math::Symbolic::Custom::Base, Math::Symbolic::Custom::DefaultTests, Math::Symbolic::Custom::DefaultMods Math::Symbolic::Custom::DefaultDumpers</p>
<p>Math::Symbolic::Derivative, Math::Symbolic::MiscCalculus, Math::Symbolic::VectorCalculus, Math::Symbolic::MiscAlgebra</p>
<p>Math::Symbolic::Parser, Math::Symbolic::Parser::Precompiled, Math::Symbolic::Compiler</p>
<p>The following modules are extensions on CPAN that do not come with this distribution in order to keep the distribution size reasonable.</p>
<p>Math::SymbolicX::Inline - (Inlined Math::Symbolic functions)</p>
<p>Math::Symbolic::Custom::CCompiler (Compile Math::Symbolic trees to C for speed or for use in C code)</p>
<p>Math::SymbolicX::BigNum (Big number support for the Math::Symbolic parser)</p>
<p>Math::SymbolicX::Complex (Complex number support for the Math::Symbolic parser)</p>
<p>Math::Symbolic::Custom::Contains (Find subtrees in Math::Symbolic expressions)</p>
<p>Math::SymbolicX::ParserExtensionFactory (Generate parser extensions for the Math::Symbolic parser)</p>
<p>Math::Symbolic::Custom::ErrorPropagation (Calculate Gaussian Error Propagation)</p>
<p>Math::SymbolicX::Statistics::Distributions (Statistical Distributions as Math::Symbolic functions)</p>
<p>Math::SymbolicX::NoSimplification (Turns off Math::Symbolic simplifications)</p> <h2>AUTHOR</h2>
<p>Please send feedback, bug reports, and support requests to the Math::Symbolic support mailing list: math-symbolic-support at lists dot sourceforge dot net. Please consider letting us know how you use Math::Symbolic. Thank you.</p>
<p>If you're interested in helping with the development or extending the module's functionality, please contact the developers' mailing list: math-symbolic-develop at lists dot sourceforge dot net.</p>
<p>List of contributors:</p>

<pre>  Steffen M�ller, smueller at cpan dot org
  Stray Toaster, mwk at users dot sourceforge dot net
  Oliver Ebenh�h
</pre> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010, 2011, 2013 by Steffen Mueller</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.6.1 or, at your option, any later version of Perl 5 you may have available.</p>
