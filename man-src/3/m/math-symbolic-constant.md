---
title: "Math::Symbolic::Constant(3)"
name: "math-symbolic-constant"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-symbolic-constant/"
description: "Math::Symbolic::Constant – Constants in symbolic calculations"
---

<p>Math::Symbolic::Constant – Constants in symbolic calculations</p> <h2>SYNOPSIS</h2>
<pre><code>  use Math::Symbolic::Constant;
  my $const = Math::Symbolic::Constant-&gt;new(25);
  my $zero  = Math::Symbolic::Constant-&gt;zero();
  my $one   = Math::Symbolic::Constant-&gt;one();
  my $euler = Math::Symbolic::Constant-&gt;euler();
  # e = 2.718281828...</code></pre><h2>DESCRIPTION</h2>
<p>This module implements numeric constants for Math::Symbolic trees.</p> <h3>EXPORT</h3>
<p>None by default.</p> <h2>METHODS</h2> <h3>Constructor new</h3>
<p>Takes hash reference of key-value pairs as argument. Special case: a value for the constant instead of the hash. Returns a Math::Symbolic::Constant.</p> <h3>Constructor zero</h3>
<p>Arguments are treated as key-value pairs of object attributes. Returns a Math::Symbolic::Constant with value of 0.</p> <h3>Constructor one</h3>
<p>Arguments are treated as key-value pairs of object attributes. Returns a Math::Symbolic::Constant with value of 1.</p> <h3>Constructor euler</h3>
<p>Arguments are treated as key-value pairs of object attributes. Returns a Math::Symbolic::Constant with value of e, the Euler number. The object has its 'special' attribute set to 'euler'.</p> <h3>Constructor pi</h3>
<p>Arguments are treated as key-value pairs of object attributes. Returns a Math::Symbolic::Constant with value of pi. The object has its 'special' attribute set to 'pi'.</p> <h3>Method value</h3>
<p><b>value()</b> evaluates the Math::Symbolic tree to its numeric representation.</p>
<p><b>value()</b> without arguments requires that every variable in the tree contains a defined value attribute. Please note that this refers to every variable <i>object</i>, not just every named variable.</p>
<p><b>value()</b> with one argument sets the object's value if you're dealing with Variables or Constants. In case of operators, a call with one argument will assume that the argument is a hash reference. (see next paragraph)</p>
<p><b>value()</b> with named arguments (key/value pairs) associates variables in the tree with the value-arguments if the corresponging key matches the variable name. (Can one say this any more complicated?) Since version 0.132, an equivalent and valid syntax is to pass a single hash reference instead of a list.</p>
<p>Example: $tree-&gt;value(x =&gt; 1, y =&gt; 2, z =&gt; 3, t =&gt; 0) assigns the value 1 to any occurrances of variables of the name &quot;x&quot;, aso.</p>
<p>If a variable in the tree has no value set (and no argument of value sets it temporarily), the call to <b>value()</b> returns undef.</p> <h3>Method signature</h3>
<p><b>signature()</b> returns a tree's signature.</p>
<p>In the context of Math::Symbolic, signatures are the list of variables any given tree depends on. That means the tree &quot;v*t+x&quot; depends on the variables v, t, and x. Thus, applying <b>signature()</b> on the tree that would be parsed from above example yields the sorted list ('t', 'v', 'x').</p>
<p>Constants do not depend on any variables and therefore return the empty list. Obviously, operators' dependencies vary.</p>
<p>Math::Symbolic::Variable objects, however, may have a slightly more involved signature. By convention, Math::Symbolic variables depend on themselves. That means their signature contains their own name. But they can also depend on various other variables because variables themselves can be viewed as placeholders for more compicated terms. For example in mechanics, the acceleration of a particle depends on its mass and the sum of all forces acting on it. So the variable 'acceleration' would have the signature ('acceleration', 'force1', 'force2',..., 'mass', 'time').</p>
<p>If you're just looking for a list of the names of all variables in the tree, you should use the <b>explicit_signature()</b> method instead.</p> <h3>Method explicit_signature</h3>
<p><b>explicit_signature()</b> returns a lexicographically sorted list of variable names in the tree.</p>
<p>See also: <b>signature()</b>.</p> <h3>Method special</h3>
<p>Optional argument: sets the object's special attribute. Returns the object's special attribute.</p> <h3>Method to_string</h3>
<p>Returns a string representation of the constant.</p> <h3>Method term_type</h3>
<p>Returns the type of the term. (T_CONSTANT)</p> <h2>AUTHOR</h2>
<p>Please send feedback, bug reports, and support requests to the Math::Symbolic support mailing list: math-symbolic-support at lists dot sourceforge dot net. Please consider letting us know how you use Math::Symbolic. Thank you.</p>
<p>If you're interested in helping with the development or extending the module's functionality, please contact the developers' mailing list: math-symbolic-develop at lists dot sourceforge dot net.</p>
<p>List of contributors:</p>

<pre>  Steffen M�ller, symbolic-module at steffen-mueller dot net
  Stray Toaster, mwk at users dot sourceforge dot net
  Oliver Ebenh�h
</pre> <h2>SEE ALSO</h2>
<p>New versions of this module can be found on http://steffen-mueller.net or CPAN. The module development takes place on Sourceforge at http://sourceforge.net/projects/math-symbolic/</p>
<p>Math::Symbolic</p>
