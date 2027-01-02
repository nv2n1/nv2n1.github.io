---
title: "Math::Symbolic::Custom::DefaultTests(3)"
name: "math-symbolic-custom-defaulttests"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-symbolic-custom-defaulttests/"
description: "Math::Symbolic::Custom::DefaultTests – Default Math::Symbolic tree tests"
---

<p>Math::Symbolic::Custom::DefaultTests – Default Math::Symbolic tree tests</p> <h2>SYNOPSIS</h2>
<pre><code>  use Math::Symbolic;</code></pre><h2>DESCRIPTION</h2>
<p>This is a class of default tests for Math::Symbolic trees. Likewise, Math::Symbolic::Custom::DefaultMods defines default tree transformation routines. For details on how the custom method delegation model works, please have a look at the Math::Symbolic::Custom and Math::Symbolic::Custom::Base classes.</p> <h3>EXPORT</h3>
<p>Please see the docs for Math::Symbolic::Custom::Base for details, but you should not try to use the standard Exporter semantics with this class.</p> <h2>SUBROUTINES</h2> <h3><b>is_zero()</b></h3>
<p>Returns true (1) of the tree is a constant and '0'. Returns false (0) otherwise.</p> <h3><b>is_one()</b></h3>
<p>Returns true (1) of the tree is a constant and '1'. Returns false (0) otherwise.</p> <h3><b>is_zero_or_one()</b></h3>
<p>Returns true ('1' for 1, '0E0' for 0) of the tree is a constant and '1' or '0'. Returns false (0) otherwise.</p> <h3><b>is_integer()</b></h3>
<p><b>is_integer()</b> returns a boolean.</p>
<p>It returns true (1) if the tree is a constant object representing an integer value. It does <i>not</i> compute the value of the tree. (eg. '5*10' is <i>not</i> considered an integer, but '50' is.)</p>
<p>It returns false (0) otherwise.</p> <h3><b>is_simple_constant()</b></h3>
<p><b>is_simple_constant()</b> returns a boolean.</p>
<p>It returns true if the tree consists of only constants and operators. As opposed to <b>is_constant()</b>, <b>is_simple_constant()</b> does not apply derivatives if necessary.</p>
<p>It returns false (0) otherwise.</p> <h3><b>is_constant()</b></h3>
<p><b>is_constant()</b> returns a boolean.</p>
<p>It returns true (1) if the tree consists of only constants and operators or if it becomes a tree of only constants and operators after application of derivatives.</p>
<p>It returns false (0) otherwise.</p>
<p>If you need not pay the price of applying derivatives, you should use the <b>is_simple_constant()</b> method instead.</p> <h3><b>is_identical()</b></h3>
<p><b>is_identical()</b> returns a boolean.</p>
<p>It compares the tree it is called on to its first argument. If the first argument is not a Math::Symbolic tree, it is sent through the parser.</p>
<p><b>is_identical()</b> returns true (1) if the trees are completely identical. That includes operands of commutating operators having the same order, etc. This does <i>not</i> test of mathematical equivalence! (Which is <b>much, much</b> harder to test for. If you know how to, <i>please</i> let me know!)</p>
<p>It returns false (0) otherwise.</p> <h3>is_identical_base</h3>
<p><b>is_identical_base()</b> returns a boolean.</p>
<p>It compares the tree it is called on to its first argument. If the first argument is not a Math::Symbolic tree, it is sent through the parser.</p>
<p><b>is_identical_base()</b> returns true (1) if the trees are identical or if they are exponentiations with the same base. The same gotchas that apply to is_identical apply here, too.</p>
<p>For example, 'x*y' and '(x*y)^e' result in a true return value because 'x*y' is equal to '(x*y)^1' and this has the same base as '(x*y)^e'.</p>
<p>It returns false (0) otherwise.</p> <h3><b>is_sum()</b></h3>
<p>(beta)</p>
<p><b>is_constant()</b> returns a boolean.</p>
<p>It returns true (1) if the tree contains no variables (because it can then be evaluated to a single constant which is a sum). It also returns true if it is a sum or difference of constants and variables. Furthermore, it is true for products of integers and constants because those products are really sums of variables. If none of the above cases match, it applies all derivatives and tries again.</p>
<p>It returns false (0) otherwise.</p>
<p>Please contact the author in case you encounter bugs in the specs or implementation. The heuristics aren't all that great.</p> <h3><b>test_num_equiv()</b></h3>
<p>Takes another Math::Symbolic tree or a code ref as first argument. Tests the tree it is called on and the one passed in as first argument for equivalence by sampling random numbers for their parameters and evaluating them.</p>
<p>This is no guarantee that the functions are actually similar. The computation required for this test may be very high for large numbers of tests.</p>
<p>In case of a subroutine reference passed in, the values of the parameters of the Math::Symbolic tree are passed to the sub ref sorted by the parameter names.</p>
<p>Following the test-tree, there may be various options as key/value pairs:</p>

<pre>  limits: A hash reference with parameter names as keys and code refs
          as arguments. A code ref for parameter 'x', will be executed
          for every number of 'x' that is generated. If the code
          returns false, the number is discarded and regenerated.
  tests:  The number of tests to carry out. Default: 20
  epsilon: The accuracy of the numeric comparison. Default: 1e-7
  retries: The number of attempts to make if a function evaluation
           throws an error.
  upper:   Upper limit of the random numbers. Default: 10
  lower:   Lower limit of the random numbers. Default: -10
</pre> <h2>AUTHOR</h2>
<p>Please send feedback, bug reports, and support requests to the Math::Symbolic support mailing list: math-symbolic-support at lists dot sourceforge dot net. Please consider letting us know how you use Math::Symbolic. Thank you.</p>
<p>If you're interested in helping with the development or extending the module's functionality, please contact the developers' mailing list: math-symbolic-develop at lists dot sourceforge dot net.</p>
<p>List of contributors:</p>

<pre>  Steffen M�ller, symbolic-module at steffen-mueller dot net
  Stray Toaster, mwk at users dot sourceforge dot net
  Oliver Ebenh�h
</pre> <h2>SEE ALSO</h2>
<p>New versions of this module can be found on http://steffen-mueller.net or CPAN. The module development takes place on Sourceforge at http://sourceforge.net/projects/math-symbolic/</p>
<p>Math::Symbolic::Custom Math::Symbolic::Custom::DefaultDumpers Math::Symbolic::Custom::DefaultMods Math::Symbolic</p>
