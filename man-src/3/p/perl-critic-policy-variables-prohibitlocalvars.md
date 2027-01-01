---
title: "Perl::Critic::Policy::Variables::ProhibitLocalVars(3)"
name: "perl-critic-policy-variables-prohibitlocalvars"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-variables-prohibitlocalvars/"
description: "Perl::Critic::Policy::Variables::ProhibitLocalVars – Use \"my\" instead of \"local\", except when you have to."
---

<p>Perl::Critic::Policy::Variables::ProhibitLocalVars – Use &quot;my&quot; instead of &quot;local&quot;, except when you have to.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>Since Perl 5, there are very few reasons to declare &quot;local&quot; variables. The most common exceptions are Perl's magical global variables. If you do need to modify one of those global variables, you should localize it first. You should also use the English module to give those variables more meaningful names.</p>

<pre>    local $foo;   #not ok
    my $foo;      #ok
    use English qw(-no_match_vars);
    local $INPUT_RECORD_SEPARATOR    #ok
    local $RS                        #ok
    local $/;                        #not ok
</pre> <h2>CONFIGURATION</h2>
<p>This Policy is not configurable except for the standard options.</p> <h2>NOTES</h2>
<p>If an external module uses package variables as its interface, then using &quot;local&quot; is actually a pretty sensible thing to do. So Perl::Critic will not complain if you &quot;local&quot;-ize variables with a fully qualified name such as $Some::Package::foo. However, if you're in a position to dictate the module's interface, I strongly suggest using accessor methods instead.</p> <h2>SEE ALSO</h2>
<p>Perl::Critic::Policy::Variables::ProhibitPunctuationVars</p> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@imaginative-software.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-2011 Imaginative Software Systems. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
