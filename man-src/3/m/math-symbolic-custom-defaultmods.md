---
title: "Math::Symbolic::Custom::DefaultMods(3)"
name: "math-symbolic-custom-defaultmods"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-symbolic-custom-defaultmods/"
description: "Math::Symbolic::Custom::DefaultMods – Default Math::Symbolic transformations"
---

<p>Math::Symbolic::Custom::DefaultMods – Default Math::Symbolic transformations</p> <h2>SYNOPSIS</h2>
<pre><code>  use Math::Symbolic;</code></pre><h2>DESCRIPTION</h2>
<p>This is a class of default transformations for Math::Symbolic trees. Likewise, Math::Symbolic::Custom::DefaultTests defines default tree testing routines. For details on how the custom method delegation model works, please have a look at the Math::Symbolic::Custom and Math::Symbolic::Custom::Base classes.</p> <h3>EXPORT</h3>
<p>Please see the docs for Math::Symbolic::Custom::Base for details, but you should not try to use the standard Exporter semantics with this class.</p> <h2>SUBROUTINES</h2> <h3><b>apply_derivatives()</b></h3>
<p>Never modifies the tree in-place, but returns a modified copy of the original tree instead.</p>
<p>Applied to variables and constants, this method just clones.</p>
<p>Applied to operators and if the operator is a derivative, this applies the derivative to the derivative's first operand.</p>
<p>Regardless what kind of operator this is called on, apply_derivatives will be applied recursively on its operands.</p>
<p>If the first parameter to this function is an integer, at maximum that number of derivatives are applied (from top down the tree if possible).</p> <h3><b>apply_constant_fold()</b></h3>
<p>Does not modify the tree in-place by default, but returns a modified copy of the original tree instead. If the first argument is true, the tree will not be cloned. If it is false or not existant, the tree will be cloned.</p>
<p>Applied to variables and constants, this method just clones.</p>
<p>Applied to operators, all tree segments that contain constants and operators only will be replaced with Constant objects.</p> <h3>mod_add_constant</h3>
<p>Given a constant (object or number) as argument, this method tries hard to fold it into an existing constant of the object this is called on is already a sum or a difference.</p>
<p>Basically, this is the same as &quot;$tree + $constant&quot; but does some simplification.</p> <h3>mod_multiply_constant</h3>
<p>Given a constant (object or number) as argument, this method tries hard to fold it into an existing constant of the object this is called on is already a product or a division.</p>
<p>Basically, this is the same as &quot;$tree * $constant&quot; but does some simplification.</p> <h2>AUTHOR</h2>
<p>Please send feedback, bug reports, and support requests to the Math::Symbolic support mailing list: math-symbolic-support at lists dot sourceforge dot net. Please consider letting us know how you use Math::Symbolic. Thank you.</p>
<p>If you're interested in helping with the development or extending the module's functionality, please contact the developers' mailing list: math-symbolic-develop at lists dot sourceforge dot net.</p>
<p>List of contributors:</p>

<pre>  Steffen M�ller, symbolic-module at steffen-mueller dot net
  Stray Toaster, mwk at users dot sourceforge dot net
  Oliver Ebenh�h
</pre> <h2>SEE ALSO</h2>
<p>New versions of this module can be found on http://steffen-mueller.net or CPAN. The module development takes place on Sourceforge at http://sourceforge.net/projects/math-symbolic/</p>
<p>Math::Symbolic::Custom Math::Symbolic::Custom::DefaultDumpers Math::Symbolic::Custom::DefaultTests Math::Symbolic</p>
