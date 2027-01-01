---
title: "Perl::Critic::Policy::ValuesAndExpressions::RequireUpperCaseHeredocTerminator(3)"
name: "perl-critic-policy-valuesandexpressions-requireuppercaseheredocterminator"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-valuesandexpressions-requireuppercaseheredocterminator/"
description: "Perl::Critic::Policy::ValuesAndExpressions::RequireUpperCaseHeredocTerminator – Write \" <<'THE_END'; \" instead of \" <<'theEnd'; \"."
---

<p>Perl::Critic::Policy::ValuesAndExpressions::RequireUpperCaseHeredocTerminator – Write &quot; &lt;&lt;'THE_END'; &quot; instead of &quot; &lt;&lt;'theEnd'; &quot;.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>For legibility, HEREDOC terminators should be all UPPER CASE letters (and numbers), without any whitespace. Conway also recommends using a standard prefix like &quot;END_&quot; but this policy doesn't enforce that.</p>

<pre>  print &lt;&lt;'the End';  #not ok
  Hello World
  the End
  print &lt;&lt;'THE_END';  #ok
  Hello World
  THE_END
</pre> <h2>CONFIGURATION</h2>
<p>This Policy is not configurable except for the standard options.</p> <h2>SEE ALSO</h2>
<p>Perl::Critic::Policy::ValuesAndExpressions::RequireQuotedHeredocTerminator</p> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@imaginative-software.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-2011 Imaginative Software Systems. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
