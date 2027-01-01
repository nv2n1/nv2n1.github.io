---
title: "Perl::Critic::Policy::Variables::ProhibitEvilVariables(3)"
name: "perl-critic-policy-variables-prohibitevilvariables"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-variables-prohibitevilvariables/"
description: "Perl::Critic::Policy::Variables::ProhibitEvilVariables – Ban variables that aren't blessed by your shop."
---

<p>Perl::Critic::Policy::Variables::ProhibitEvilVariables – Ban variables that aren't blessed by your shop.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>Use this policy if you wish to prohibit the use of specific variables. These may be global variables warned against in &quot;perlvar&quot;, or just variables whose names you do not like.</p> <h2>CONFIGURATION</h2>
<p>The set of prohibited variables is configurable via the &quot;variables&quot; and &quot;variables_file&quot; options.</p>
<p>The value of &quot;variables&quot; should be a string of space-delimited, fully qualified variable names and/or regular expressions. An example of prohibiting two specific variables in a <i>.perlcriticrc</i> file:</p>

<pre>    [Variables::ProhibitEvilVariables]
    variables = $[ $^S $SIG{__DIE__}
</pre>
<p>If you prohibit an array or hash (e.g. @INC), use of elements of the array or hash will be prohibited as well. If you specify a subscripted variable (e.g. $SIG{__DIE__}), only the literal subscript specified will be detected. The above &lt;.perlcritic&gt; file, for example, will cause &quot;perlcritic (1)&quot; to detect &quot;$SIG{__DIE__} = \&amp;foo&quot;, but not</p>

<pre>    my $foo = '__DIE__';
    $SIG{$foo} = \&amp;foo;
</pre>
<p>Regular expressions are identified by values beginning and ending with slashes. Any variable with a name that matches &quot;m/pattern/sm&quot; will be forbidden. For example:</p>

<pre>    [Variables::ProhibitEvilVariables]
    variables = /acme/
</pre>
<p>would cause all variables that match &quot;m/acme/&quot; to be forbidden. If you want a case-blind check, you can use (?i: ... ). For example</p>

<pre>    [Variables::ProhibitEvilVariables]
    variables = /(?i:acme)/
</pre>
<p>forbids variables that match &quot;m/acme/smi&quot;.</p>
<p>In addition, you can override the default message (&quot;Prohibited variable &quot;<i>variable</i>&quot; used&quot;) with your own, in order to give suggestions for alternative action. To do so, put your message in curly braces after the variable name or regular expression. Like this:</p>

<pre>    [Variables::ProhibitEvilVariables]
    variables = $[ {Found use of $[. Program to base index 0 instead}
</pre>
<p>If your message contains curly braces, you can enclose it in parentheses, angle brackets, or square brackets instead.</p>
<p>Similarly, the &quot;variables_file&quot; option gives the name of a file containing specifications for prohibited variables. Only one variable specification is allowed per line and comments start with an octothorp and run to end of line; no curly braces are necessary for delimiting messages:</p>

<pre>    $[      # Prohibit the &quot;$[&quot; variable and use the default message.
    # Prohibit the &quot;$^S&quot; variable and give a replacement message.
    $^S     Having to think about $^S in exception handlers is just wrong
    # Use a regular expression.
    /acme/  No coyotes allowed.
</pre>
<p>By default, there are no prohibited variables, although I can think of a few that should be. See &quot;perldoc perlvar&quot; for a few suggestions.</p> <h2>RESTRICTIONS</h2>
<p>Variables of the form &quot;${^foo}&quot; are not recognized by PPI as of version 1.206. When PPI recognizes these, this policy will Just Work for them too.</p>
<p>Only direct references to prohibited variables and literal subscripts will be recognized. For example, if you prohibit $[, the first line in</p>

<pre> my $foo = \$[;
 $$foo = 1;
</pre>
<p>will be flagged as a violation, but not the second, even though the second, in fact, assigns to $[. Similarly, if you prohibit $SIG{__DIE__}, this policy will not recognize</p>

<pre> my $foo = '__DIE__';
 $SIG{$foo} = sub {warn 'I cannot die!'};
</pre>
<p>as an assignment to $SIG{__DIE__}.</p> <h2>NOTES</h2>
<p>This policy leans heavily on Perl::Critic::Policy::Modules::ProhibitEvilModules by Jeffrey Ryan Thalhammer.</p> <h2>AUTHOR</h2>
<p>Thomas R. Wyant, III <i>wyant at cpan dot org</i></p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2009-2011 Thomas R. Wyant, III</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
