---
title: "Perl::Critic::Policy::CodeLayout::ProhibitParensWithBuiltins(3)"
name: "perl-critic-policy-codelayout-prohibitparenswithbuiltins"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-codelayout-prohibitparenswithbuiltins/"
description: "Perl::Critic::Policy::CodeLayout::ProhibitParensWithBuiltins – Write \"open $handle, $path\" instead of \"open($handle, $path)\"."
---

<p>Perl::Critic::Policy::CodeLayout::ProhibitParensWithBuiltins – Write &quot;open $handle, $path&quot; instead of &quot;open($handle, $path)&quot;.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>Conway suggests that all built-in functions be called without parentheses around the argument list. This reduces visual clutter and disambiguates built-in functions from user functions. Exceptions are made for &quot;my&quot;, &quot;local&quot;, and &quot;our&quot; which require parentheses when called with multiple arguments.</p>

<pre>    open($handle, '&gt;', $filename); #not ok
    open $handle, '&gt;', $filename;  #ok
    split(/$pattern/, @list); #not ok
    split /$pattern/, @list;  #ok
</pre> <h2>CONFIGURATION</h2>
<p>This Policy is not configurable except for the standard options.</p> <h2>NOTES</h2>
<p>Coding with parentheses can sometimes lead to verbose and awkward constructs, so I think the intent of Conway's guideline is to remove only the <i>unnecessary</i> parentheses. This policy makes exceptions for some common situations where parentheses are usually required. However, you may find other situations where the parentheses are necessary to enforce precedence, but they cause still violations. In those cases, consider using the '## no critic' comments to silence Perl::Critic.</p> <h2>BUGS</h2>
<p>Some builtin functions (particularly those that take a variable number of scalar arguments) should probably get parentheses. This policy should be enhanced to allow the user to specify a list of builtins that are exempt from the policy.</p> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@imaginative-software.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-2011 Imaginative Software Systems. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
