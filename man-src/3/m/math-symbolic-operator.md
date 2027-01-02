---
title: "Math::Symbolic::Operator(3)"
name: "math-symbolic-operator"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-symbolic-operator/"
description: "Math::Symbolic::Operator – Operators in symbolic calculations"
---

<p>Math::Symbolic::Operator – Operators in symbolic calculations</p> <h2>SYNOPSIS</h2>
<pre><code>  use Math::Symbolic::Operator;
  
  my $sum = Math::Symbolic::Operator-&gt;new('+', $term1, $term2);
  
  # or:
  my $division =
    Math::Symbolic::Operator-&gt;new(
      {
        type     =&gt; B_DIVISON,
        operands =&gt; [$term1, $term2],
      }
    );
  
  my $derivative =
    Math::Symbolic::Operator-&gt;new(
      {
        type     =&gt; U_P_DERIVATIVE,
        operands =&gt; [$term],
      }
    );</code></pre><h2>DESCRIPTION</h2>
<p>This module implements all Math::Symbolic::Operator objects. These objects are overloaded in stringification-context to call the <b>to_string()</b> method on the object. In numeric and boolean context, they evaluate to their numerical representation.</p>
<p>For a list of supported operators, please refer to the list found below, in the documentation for the <b>new()</b> constructor.</p>
<p>Math::Symbolic::Operator inherits from Math::Symbolic::Base.</p> <h3>EXPORT</h3>
<p>None.</p> <h2>CLASS DATA</h2>
<p>Math::Symbolic::Operator contains several class data structures. Usually, you should not worry about dealing with any of them because they are mostly an implementation detail, but for the sake of completeness, here's the gist, but feel free to skip this section of the docs:</p>
<p>One of these is the %Op_Symbols hash that associates operator (and function) symbols with the corresponding constant as exported by Math::Symbolic or Math::Symbolic::ExportConstants. (For example, '+' =&gt; B_SUM which in turn is 0, if I recall correctly. But I didn't tell you that. Because you're supposed to use the supplied (inlined and hence fast) constants so I can change their internal order if I deem it necessary.)</p>
<p>The array @Op_Types associates operator indices (recall those nifty constants?) with anonymous hash datastructures that contain some info on the operator such as its arity, the rule used to derive it, its infix string, its prefix string, and information on how to actually apply it to numbers.</p> <h2>METHODS</h2> <h3>Constructor new</h3>
<p>Expects a hash reference as first argument. That hash's contents will be treated as key-value pairs of object attributes. Important attributes are 'type' =&gt; OPERATORTYPE (use constants as exported by Math::Symbolic::ExportConstants!) and 'operands=&gt;[op1,op2,...]'. Where the operands themselves may either be valid Math::Symbolic::* objects or strings that will be parsed as such.</p>
<p>Special case: if no hash reference was found, first argument is assumed to be the operator's symbol and the operator is assumed to be binary. The following 2 arguments will be treated as operands. This special case will ignore attempts to clone objects but if the operands are no valid Math::Symbolic::* objects, they will be sent through a Math::Symbolic::Parser to construct Math::Symbolic trees.</p>
<p>Returns a Math::Symbolic::Operator.</p>
<p>Supported operator symbols: (number of operands and their function in parens)</p>

<pre>  +                  =&gt; sum (2)
  -                  =&gt; difference (2)
  *                  =&gt; product (2)
  /                  =&gt; division (2)
  log                =&gt; logarithm (2: base, function)
  ^                  =&gt; exponentiation (2: base, exponent)
  neg                =&gt; unary minus (1)
  partial_derivative =&gt; partial derivative (2: function, var)
  total_derivative   =&gt; total derivative (2: function, var)
  sin                =&gt; sine (1)
  cos                =&gt; cosine (1)
  tan                =&gt; tangent (1)
  cot                =&gt; cotangent (1)
  asin               =&gt; arc sine (1)
  acos               =&gt; arc cosine (1)
  atan               =&gt; arc tangent (1)
  atan2              =&gt; arc tangent of y/x (2: y, x)
  acot               =&gt; arc cotangent (1)
  sinh               =&gt; hyperbolic sine (1)
  cosh               =&gt; hyperbolic cosine (1)
  asinh              =&gt; hyperbolic area sine (1)
  acosh              =&gt; hyperbolic area cosine (1)
</pre> <h3>Method arity</h3>
<p>Returns the operator's arity as an integer.</p> <h3>Method type</h3>
<p>Optional integer argument that sets the operator's type. Returns the operator's type as an integer.</p> <h3>Method to_string</h3>
<p>Returns a string representation of the operator and its operands. Optional argument: 'prefix' or 'infix'. Defaults to 'infix'.</p> <h3>Method term_type</h3>
<p>Returns the type of the term. ( T_OPERATOR )</p> <h3>Method simplify</h3>
<p>Term simpilification. First argument: Boolean indicating that the tree does not need to be cloned, but can be restructured instead. While this is faster, you might not be able to use the old tree any more.</p>
<p>Example:</p>

<pre>  my $othertree = $tree-&gt;simplify();
  # can use $othertree and $tree now.
  my $yetanothertree = $tree-&gt;simplify(1);
  # must not use $tree any more because its internal
  # representation might have been destroyed.
</pre>
<p>If you want to optimize a routine and you're sure that you won't need the unsimplified tree any more, go ahead and use the first parameter. In all other cases, you should go the safe route.</p> <h3>Methods op1 and op2</h3>
<p>Returns first/second operand of the operator if it exists or undef.</p> <h3>Method apply</h3>
<p>Applies the operation to its operands' <b>value()</b> and returns the result as a constant (-object).</p>
<p>Without arguments, all variables in the tree are required to have a value. If any don't, the call to <b>apply()</b> returns undef.</p>
<p>To (temorarily, for this single method call) assign values to variables in the tree, you may provide key/value pairs of variable names and values. Instead of passing a list of key/value pairs, you may also pass a single hash reference containing the variable mappings.</p>
<p>You usually want to call the <b>value()</b> instead of this.</p> <h3>Method value</h3>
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
<p>See also: <b>signature()</b>.</p> <h2>AUTHOR</h2>
<p>Please send feedback, bug reports, and support requests to the Math::Symbolic support mailing list: math-symbolic-support at lists dot sourceforge dot net. Please consider letting us know how you use Math::Symbolic. Thank you.</p>
<p>If you're interested in helping with the development or extending the module's functionality, please contact the developers' mailing list: math-symbolic-develop at lists dot sourceforge dot net.</p>
<p>List of contributors:</p>

<pre>  Steffen M�ller, symbolic-module at steffen-mueller dot net
  Stray Toaster, mwk at users dot sourceforge dot net
  Oliver Ebenh�h
</pre> <h2>SEE ALSO</h2>
<p>New versions of this module can be found on http://steffen-mueller.net or CPAN. The module development takes place on Sourceforge at http://sourceforge.net/projects/math-symbolic/</p>
<p>Math::Symbolic</p>
