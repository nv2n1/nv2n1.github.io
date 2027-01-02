---
title: "Math::Symbolic::Parser::Precompiled(3)"
name: "math-symbolic-parser-precompiled"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-symbolic-parser-precompiled/"
description: "Math::Symbolic::Parser::Precompiled – Precompiled Math::Symbolic Parser"
---

<p>Math::Symbolic::Parser::Precompiled – Precompiled Math::Symbolic Parser</p> <h2>DESCRIPTION</h2>
<p>This module is a precompiled version of the Parse::RecDescent grammar that can be found in $Math::Symbolic::Parser::Grammar. It is used internally to improve startup performance. Please use the <b>new()</b> method in the Math::Symbolic::Parser namespace to generate new parsers.</p>
<p>Also note that some modules on CPAN (like Math::SymbolicX::Complex, etc.) modify the parser which is stored in $Math::Symbolic::Parser at the time of loading the module.</p> <h2>AUTHOR</h2>
<p>Please send feedback, bug reports, and support requests to the Math::Symbolic support mailing list: math-symbolic-support at lists dot sourceforge dot net. Please consider letting us know how you use Math::Symbolic. Thank you.</p>
<p>If you're interested in helping with the development or extending the module's functionality, please contact the developers' mailing list: math-symbolic-develop at lists dot sourceforge dot net.</p>
<p>List of contributors:</p>

<pre>  Steffen Müller, symbolic-module at steffen-mueller dot net
  Stray Toaster, mwk at users dot sourceforge dot net
  Oliver Ebenhöh
</pre> <h2>SEE ALSO</h2>
<p>New versions of this module can be found on http://steffen-mueller.net or CPAN. The module development takes place on Sourceforge at http://sourceforge.net/projects/math-symbolic/</p>
<p>Math::Symbolic</p>
<p>Math::Symbolic::Parser</p>
