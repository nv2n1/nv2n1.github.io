---
title: "Math::Symbolic::ExportConstants(3)"
name: "math-symbolic-exportconstants"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-symbolic-exportconstants/"
description: "Math::Symbolic::ExportConstants – Export constants used for Math::Symbolic"
---

<p>Math::Symbolic::ExportConstants – Export constants used for Math::Symbolic</p> <h2>SYNOPSIS</h2>
<pre><code>  use Math::Symbolic::ExportConstants qw/:all/;</code></pre><h2>DESCRIPTION</h2>
<p>This just exports a number of constants on demand. Usually, you'd want to rather use Math::Symbolic instead. Math::Symbolic allows you to optionally export the same constants as this module, but using the ':constants' tag instead of the ':all' tag that you'd have to use with this module.</p>
<p>Please refer to the documentation of the Math::Symbolic module for a list of constants.</p> <h3>EXPORT</h3>
<p>None by default. But since exporting symbols is the only functionality of this module, you'll want to export the :all group of constants.</p> <h2>AUTHOR</h2>
<p>Please send feedback, bug reports, and support requests to the Math::Symbolic support mailing list: math-symbolic-support at lists dot sourceforge dot net. Please consider letting us know how you use Math::Symbolic. Thank you.</p>
<p>If you're interested in helping with the development or extending the module's functionality, please contact the developers' mailing list: math-symbolic-develop at lists dot sourceforge dot net.</p>
<p>List of contributors:</p>

<pre>  Steffen M�ller, symbolic-module at steffen-mueller dot net
  Stray Toaster, mwk at users dot sourceforge dot net
  Oliver Ebenh�h
</pre> <h2>SEE ALSO</h2>
<p>New versions of this module can be found on http://steffen-mueller.net or CPAN. The module development takes place on Sourceforge at http://sourceforge.net/projects/math-symbolic/</p>
<p>Math::Symbolic</p>
