---
title: "Perl::Critic::Policy::ValuesAndExpressions::RequireInterpolationOfMetachars(3)"
name: "perl-critic-policy-valuesandexpressions-requireinterpolationofmetachars"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-valuesandexpressions-requireinterpolationofmetachars/"
description: "Perl::Critic::Policy::ValuesAndExpressions::RequireInterpolationOfMetachars – Warns that you might have used single quotes when you really wanted double-quotes."
---

<p>Perl::Critic::Policy::ValuesAndExpressions::RequireInterpolationOfMetachars – Warns that you might have used single quotes when you really wanted double-quotes.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>This policy warns you if you use single-quotes or &quot;q//&quot; with a string that has unescaped metacharacters that may need interpolation. Its hard to know for sure if a string really should be interpolated without looking into the symbol table. This policy just makes an educated guess by looking for metacharacters and sigils which usually indicate that the string should be interpolated.</p> <h3>Exceptions</h3>
<ul> <li>Variable names to &quot;use vars&quot;:  <pre>    use vars '$x';          # ok
    use vars ('$y', '$z');  # ok
    use vars qw&lt; $a $b &gt;;   # ok
    </pre> </li> <li>Things that look like e-mail addresses:  <pre>    print 'john@foo.com';           # ok
    $address = 'suzy.bar@baz.net';  # ok
    </pre> </li>
</ul> <h2>CONFIGURATION</h2>
<p>The &quot;rcs_keywords&quot; option allows you to stop this policy from complaining about things that look like RCS variables, for example, in deriving values for $VERSION variables.</p>
<p>For example, if you've got code like</p>

<pre>    our ($VERSION) = (q&lt;$Revision$&gt; =~ m/(\d+)/mx);
</pre>
<p>You can specify</p>

<pre>    [ValuesAndExpressions::RequireInterpolationOfMetachars]
    rcs_keywords = Revision
</pre>
<p>in your <i>.perlcriticrc</i> to provide an exemption.</p> <h2>NOTES</h2>
<p>Perl's own &quot;warnings&quot; pragma also warns you about this.</p> <h2>SEE ALSO</h2>
<p>Perl::Critic::Policy::ValuesAndExpressions::ProhibitInterpolationOfLiterals</p> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@imaginative-software.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-2023 Imaginative Software Systems.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
