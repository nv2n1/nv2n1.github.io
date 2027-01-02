---
title: "Math::Symbolic::Base(3)"
name: "math-symbolic-base"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-symbolic-base/"
description: "Math::Symbolic::Base – Base class for symbols in symbolic calculations"
---

<p>Math::Symbolic::Base – Base class for symbols in symbolic calculations</p> <h2>SYNOPSIS</h2>
<pre><code>  use Math::Symbolic::Base;</code></pre><h2>DESCRIPTION</h2>
<p>This is a base class for all Math::Symbolic::* terms such as Math::Symbolic::Operator, Math::Symbolic::Variable and Math::Symbolic::Constant objects.</p> <h3>EXPORT</h3>
<p>None by default.</p> <h2>METHODS</h2> <h3>Method to_string</h3>
<p>Default method for stringification just returns the object's value.</p> <h3>Method value</h3>
<p><b>value()</b> evaluates the Math::Symbolic tree to its numeric representation.</p>
<p><b>value()</b> without arguments requires that every variable in the tree contains a defined value attribute. Please note that this refers to every variable <i>object</i>, not just every named variable.</p>
<p><b>value()</b> with one argument sets the object's value (in case of a variable or constant).</p>
<p><b>value()</b> with named arguments (key/value pairs) associates variables in the tree with the value-arguments if the corresponging key matches the variable name. (Can one say this any more complicated?) Since version 0.132, an alternative syntax is to pass a single hash reference.</p>
<p>Example: $tree-&gt;value(x =&gt; 1, y =&gt; 2, z =&gt; 3, t =&gt; 0) assigns the value 1 to any occurrances of variables of the name &quot;x&quot;, aso.</p>
<p>If a variable in the tree has no value set (and no argument of value sets it temporarily), the call to <b>value()</b> returns undef.</p> <h3>Method signature</h3>
<p><b>signature()</b> returns a tree's signature.</p>
<p>In the context of Math::Symbolic, signatures are the list of variables any given tree depends on. That means the tree &quot;v*t+x&quot; depends on the variables v, t, and x. Thus, applying <b>signature()</b> on the tree that would be parsed from above example yields the sorted list ('t', 'v', 'x').</p>
<p>Constants do not depend on any variables and therefore return the empty list. Obviously, operators' dependencies vary.</p>
<p>Math::Symbolic::Variable objects, however, may have a slightly more involved signature. By convention, Math::Symbolic variables depend on themselves. That means their signature contains their own name. But they can also depend on various other variables because variables themselves can be viewed as placeholders for more compicated terms. For example in mechanics, the acceleration of a particle depends on its mass and the sum of all forces acting on it. So the variable 'acceleration' would have the signature ('acceleration', 'force1', 'force2',..., 'mass', 'time').</p>
<p>If you're just looking for a list of the names of all variables in the tree, you should use the <b>explicit_signature()</b> method instead.</p> <h3>Method explicit_signature</h3>
<p><b>explicit_signature()</b> returns a lexicographically sorted list of variable names in the tree.</p>
<p>See also: <b>signature()</b>.</p> <h3>Method set_signature</h3>
<p>set_signature expects any number of variable identifiers as arguments. It sets a variable's signature to this list of identifiers.</p> <h3>Method implement</h3>
<p><b>implement()</b> works in-place!</p>
<p>Takes key/value pairs as arguments. The keys are to be variable names and the values must be valid Math::Symbolic trees. All occurrances of the variables will be replaced with their implementation.</p> <h3>Method replace</h3>
<p>First argument must be a valid Math::Symbolic tree.</p>
<p><b>replace()</b> modifies the object it is called on in-place in that it replaces it with its first argument. Doing that, it retains the original object reference. This destroys the object it is called on.</p>
<p>However, this also means that you can create recursive trees of objects if the new tree is to contain the old tree. So make sure you clone the old tree using the <b>new()</b> method before using it in the replacement tree or you will end up with a program that eats your memory fast.</p> <h3>fill_in_vars</h3>
<p>This method returns a modified copy of the tree it was called on.</p>
<p>It walks the tree and replaces all variables whose value attribute is defined (either done at the time of object creation or using <b>set_value()</b>) with the corresponding constant objects. Variables whose value is not defined are unaffected. Take, for example, the following code:</p>

<pre>  $tree = parse_from_string('a*b+a*c');
  $tree-&gt;set_value(a =&gt; 4, c =&gt; 10); # value of b still not defined.
  print $tree-&gt;fill_in_vars();
  # prints &quot;(4 * b) + (4 * 10)&quot;
</pre> <h3>Method simplify</h3>
<p>Minimum method for term simpilification just clones.</p> <h3>Method descending_operands</h3>
<p>When called on an operator, descending_operands tries hard to determine which operands to descend into. (Which usually means all operands.) A list of these is returned.</p>
<p>When called on a constant or a variable, it returns the empty list.</p>
<p>Of course, some routines may have to descend into different branches of the Math::Symbolic tree, but this routine returns the default operands.</p>
<p>The first argument to this method may control its behaviour. If it is any of the following key-words, behaviour is modified accordingly:</p>

<pre>  default   -- obvious. Use default heuristics.
  
  These are all supersets of 'default':
  all       -- returns ALL operands. Use with caution.
  all_vars  -- returns all operands that may contain vars.
</pre> <h3>Method descend</h3>
<p>The method takes named arguments (key/value pairs). <b>descend()</b> descends (Who would have guessed?) into the Math::Symbolic tree recursively and for each node, it calls code references with a copy of the current node as argument. The copy may be modified and will be used for construction of the returned tree. The automatic copying behaviour may be turned off.</p>
<p>Returns a (modified) copy of the original tree. If in-place modification is turned on, the returned tree will not be a copy.</p>
<p>Available parameters are:</p>
<dl> 
<dt>before</dt> 
<dd>A code reference to be used as a callback that will be invoked before descent. Depending on whether or not the &quot;in_place&quot; option is set, the callback will be passed a copy of the current node (default) or the original node itself. <p>The callback may modify the tree node and the modified node will be used to construct <b>descend()</b>'s return value.</p> <p>The return value of this callback describes the way <b>descend()</b> handles the descent into the current node's operands.</p> <p>If it returns the empty list, the (possibly modified) copy of the current that was passed to the callback is used as the return value of <b>descend()</b>, but the recursive descent is continued for all of the current node's operands which may or may not be modified by the callback. The &quot;after&quot; callback will be called on the node after descent into the operands. (This is the normal behavior.)</p> <p>If the callback returns undef, the descent is stopped for the current branch and an exact copy of the current branch's children will be used for <b>descend()</b>'s return value. The &quot;after&quot; callback will be called immediately.</p> <p>If the callback returns a list of integers, these numbers are assumed to be the indexes of the current node's operands that are to be descended into. That means if the callback returns (1), descend will be called for the second operand and only the second. All other children/operands will be cloned. As usual, the &quot;after&quot; callback will be called after descent.</p> <p>Any other return lists will lead to hard-to-debug errors. Tough luck.</p> <p>Returning a hash reference from the callback allows for complete control over the <b>descend()</b> routine. The hash may contain the following elements:</p> </dd>
</dl> <dl> 
<dt>operands</dt> 
<dd>This is a referenced array that will be put in place of the previous operands. It is the callback's job to make sure the number of operands stays correct. The &quot;operands&quot; entry is evaluated <i>before</i> the &quot;descend_into&quot; entry.</dd> 
<dt>descend_into</dt> 
<dd>This is a referenced array of integers and references. The integers are assumed to be indices of the array of operands. Returning (1) results in descent into the second operand and only the second. <p>References are assumed to be operands to descend into. <b>descend()</b> will be directly called on them.</p> <p>If the array is empty, <b>descend()</b> will act just as if an empty list had been returned.</p> </dd> 
<dt>in_place</dt> 
<dd>Boolean indicating whether or not to modify the operands in-place or not. If this is true, <b>descend()</b> will be called with the &quot;in_place =&gt; 1&quot; parameter. If false, it will be called with &quot;in_place =&gt; 0&quot; instead. Defaults to false. (Cloning) <p>This does not affect the call to the &quot;after&quot; callback but only the descent into operands.</p> </dd> 
<dt>skip_after</dt> 
<dd>If this option exists and is set to true, the &quot;after&quot; callback will not be invoked. This only applies to the current node, not to its children/operands.</dd>
</dl> <p>The list of options may grow in future versions.</p> <dl> 
<dt>after</dt> 
<dd>This is a code reference which will be invoked as a callback after the descent into the operands.</dd> 
<dt>in_place</dt> 
<dd>Controls whether or not to modify the current tree node in-place. Defaults to false - cloning.</dd> 
<dt>operand_finder</dt> 
<dd>This option controls how the descend routine chooses which operands to recurse into by default. That means it controls which operands <b>descend()</b> recurses into if the 'before' routine returned the empty list or if no 'before' routine was specified. <p>The option may either be a code reference or a string. If it is a code reference, this code reference will be called with the current node as argument. If it is a string, the method with that name will be called on the current node object.</p> <p>By default, <b>descend()</b> calls the '<b>descending_operands()</b>' method on the current node to determine the operands to descend into.</p> </dd>
</dl> <h3>Method term_type</h3>
<p>Returns the type of the term. This is a stub to be overridden.</p> <h3>Method set_value</h3>
<p><b>set_value()</b> returns the tree it modifies, but acts in-place on the Math::Symbolic tree it was called on.</p>
<p><b>set_value()</b> requires named arguments (key/value pairs) that associate variable names of variables in the tree with the value-arguments if the corresponging key matches the variable name. (Can one say this any more complicated?) Since version 0.132, an alternative syntax is to pass a single hash reference to the method.</p>
<p>Example: $tree-&gt;set_value(x =&gt; 1, y =&gt; 2, z =&gt; 3, t =&gt; 0) assigns the value 1 to any occurrances of variables of the name &quot;x&quot;, aso.</p>
<p>As opposed to <b>value()</b>, <b>set_value()</b> assigns to the variables <i>permanently</i> and does not evaluate the tree.</p>
<p>When called on constants, <b>set_value()</b> sets their value to its first argument, but only if there is only one argument.</p> <h2>AUTHOR</h2>
<p>Please send feedback, bug reports, and support requests to the Math::Symbolic support mailing list: math-symbolic-support at lists dot sourceforge dot net. Please consider letting us know how you use Math::Symbolic. Thank you.</p>
<p>If you're interested in helping with the development or extending the module's functionality, please contact the developers' mailing list: math-symbolic-develop at lists dot sourceforge dot net.</p>
<p>List of contributors:</p>

<pre>  Steffen M�ller, symbolic-module at steffen-mueller dot net
  Stray Toaster, mwk at users dot sourceforge dot net
  Oliver Ebenh�h
</pre> <h2>SEE ALSO</h2>
<p>New versions of this module can be found on http://steffen-mueller.net or CPAN. The module development takes place on Sourceforge at http://sourceforge.net/projects/math-symbolic/</p>
<p>Math::Symbolic</p>
