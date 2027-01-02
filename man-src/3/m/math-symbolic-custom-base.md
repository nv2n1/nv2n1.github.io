---
title: "Math::Symbolic::Custom::Base(3)"
name: "math-symbolic-custom-base"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-symbolic-custom-base/"
description: "Math::Symbolic::Custom::Base – Base class for tree tests and transformations"
---

<p>Math::Symbolic::Custom::Base – Base class for tree tests and transformations</p> <h2>SYNOPSIS</h2>
<pre><code>  # Extending the Math::Symbolic::Custom class:
  package Math::Symbolic::Custom::MyTransformations;
  use Math::Symbolic::Custom::Base;
  BEGIN {*import = \&amp;Math::Symbolic::Custom::Base::aggregate_import}
  
  our $Aggregate_Export = [qw/apply_transformation1 .../];
  sub apply_transformation1 {
     # ...
  }</code></pre><h2>DESCRIPTION</h2>
<p>This is a base class for your extensions to the Math::Symbolic::Custom class.</p>
<p>To extend the class, just use the following template for your custom class:</p>

<pre>  package Math::Symbolic::Custom::MyTransformations;
  use Math::Symbolic::Custom::Base;
  BEGIN {*import = \&amp;Math::Symbolic::Custom::Base::aggregate_import}
  
  our $Aggregate_Export = [...]; # exported subroutines listed here.
  
  # Now implement the subroutines.
  # Exported subroutine names must start with 'apply_', 'mod_',
  # 'is_', 'test_', 'contains_', or 'to_'
  
  # ...
  
  1;
</pre> <h3>EXPORT</h3>
<p>Uses a custom exporter implementation to export certain routines from the invoking namespace to the Math::Symbolic::Custom namespace. But... Nevermind.</p> <h2>SUBROUTINES</h2> <h3>aggregate_import</h3>
<p><b>aggregate_import()</b> is the only public subroutine defined by Math::Symbolic::Custom::Base and should only be called in BEGIN blocks like the one shown in the SYNOPSIS above.</p> <h2>AUTHOR</h2>
<p>Please send feedback, bug reports, and support requests to the Math::Symbolic support mailing list: math-symbolic-support at lists dot sourceforge dot net. Please consider letting us know how you use Math::Symbolic. Thank you.</p>
<p>If you're interested in helping with the development or extending the module's functionality, please contact the developers' mailing list: math-symbolic-develop at lists dot sourceforge dot net.</p>
<p>List of contributors:</p>

<pre>  Steffen M�ller, symbolic-module at steffen-mueller dot net
  Stray Toaster, mwk at users dot sourceforge dot net
  Oliver Ebenh�h
</pre> <h2>SEE ALSO</h2>
<p>New versions of this module can be found on http://steffen-mueller.net or CPAN. The module development takes place on Sourceforge at http://sourceforge.net/projects/math-symbolic/</p>
<p>Math::Symbolic</p>
