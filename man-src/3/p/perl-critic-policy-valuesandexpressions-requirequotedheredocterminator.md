---
title: "Perl::Critic::Policy::ValuesAndExpressions::RequireQuotedHeredocTerminator(3)"
name: "perl-critic-policy-valuesandexpressions-requirequotedheredocterminator"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-valuesandexpressions-requirequotedheredocterminator/"
description: "Perl::Critic::Policy::ValuesAndExpressions::RequireQuotedHeredocTerminator – Write \" print <<'THE_END' \" or \" print <<\"THE_END\" \"."
---

<p>Perl::Critic::Policy::ValuesAndExpressions::RequireQuotedHeredocTerminator – Write &quot; print &lt;&lt;'THE_END' &quot; or &quot; print &lt;&lt;&quot;THE_END&quot; &quot;.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>Putting single or double-quotes around your HEREDOC terminator make it obvious to the reader whether the content is going to be interpolated or not.</p>

<pre>    print &lt;&lt;END_MESSAGE;    #not ok
    Hello World
    END_MESSAGE
    print &lt;&lt;'END_MESSAGE';  #ok
    Hello World
    END_MESSAGE
    print &lt;&lt;&quot;END_MESSAGE&quot;;  #ok
    $greeting
    END_MESSAGE
</pre> <h2>CONFIGURATION</h2>
<p>This Policy is not configurable except for the standard options.</p> <h2>SEE ALSO</h2>
<p>Perl::Critic::Policy::ValuesAndExpressions::RequireUpperCaseHeredocTerminator</p> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@imaginative-software.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-2011 Imaginative Software Systems. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
