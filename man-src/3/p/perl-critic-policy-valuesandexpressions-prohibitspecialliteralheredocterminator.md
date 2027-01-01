---
title: "Perl::Critic::Policy::ValuesAndExpressions::ProhibitSpecialLiteralHeredocTerminator(3)"
name: "perl-critic-policy-valuesandexpressions-prohibitspecialliteralheredocterminator"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-valuesandexpressions-prohibitspecialliteralheredocterminator/"
description: "Perl::Critic::Policy::ValuesAndExpressions::ProhibitSpecialLiteralHeredocTerminator – Don't write \" print <<'__END__' \"."
---

<p>Perl::Critic::Policy::ValuesAndExpressions::ProhibitSpecialLiteralHeredocTerminator – Don't write &quot; print &lt;&lt;'__END__' &quot;.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>Using one of Perl's special literals as a HEREDOC terminator could be confusing to tools that try to parse perl.</p>

<pre>    print &lt;&lt;'__END__';           #not ok
    Hello world
    __END__
    print &lt;&lt;'__END_OF_WORLD__';  #ok
    Goodbye world!
    __END_OF_WORLD__
</pre>
<p>The special literals that this policy prohibits are:</p>
<dl> 
<dt>__END__</dt> 
 
<dt>__DATA__</dt> 
 
<dt>__PACKAGE__</dt> 
 
<dt>__FILE__</dt> 
 
<dt>__LINE__</dt> 

</dl> <h2>CONFIGURATION</h2>
<p>This Policy is not configurable except for the standard options.</p> <h2>SEE ALSO</h2>
<p>Perl::Critic::Policy::ValuesAndExpressions::RequireUpperCaseHeredocTerminator</p>
<p>Perl::Critic::Policy::ValuesAndExpressions::RequireQuotedHeredocTerminator</p> <h2>AUTHOR</h2>
<p>Kyle Hasselbacher &lt;kyle@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2009-2011 Kyle Hasselbacher.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
