---
title: "Perl::Critic::Theme(3)"
name: "perl-critic-theme"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-theme/"
description: "Perl::Critic::Theme – Construct thematic sets of policies."
---

<p>Perl::Critic::Theme – Construct thematic sets of policies.</p> <h2>DESCRIPTION</h2>
<p>This is a helper class for evaluating theme expressions into sets of Policy objects. There are no user-serviceable parts here.</p> <h2>INTERFACE SUPPORT</h2>
<p>This is considered to be a non-public class. Its interface is subject to change without notice.</p> <h2>METHODS</h2>
<dl> 
<dt>&quot;new( -rule =&gt; $rule_expression )&quot;</dt> 
<dd>Returns a reference to a new Perl::Critic::Theme object. &quot;-rule&quot; is a string expression that evaluates to true or false for each Policy.. See &quot;THEME RULES&quot; for more information.</dd> 
<dt>&quot;policy_is_thematic( -policy =&gt; $policy )&quot;</dt> 
<dd>Given a reference to a Perl::Critic::Policy object, this method returns evaluates the rule against the themes that are associated with the Policy. Returns 1 if the Policy satisfies the rule, 0 otherwise.</dd> 
<dt> rule() </dt> 
<dd>Returns the rule expression that was used to construct this Theme. The rule may have been translated into a normalized expression. See &quot;THEME RULES&quot; for more information.</dd>
</dl> <h3>THEME RULES</h3>
<p>A theme rule is a simple boolean expression, where the operands are the names of any of the themes associated with the Perl::Critic::Polices.</p>
<p>Theme names can be combined with logical operators to form arbitrarily complex expressions. Precedence is the same as normal mathematics, but you can use parentheses to enforce precedence as well. Supported operators are:</p>

<pre>   Operator    Altertative    Example
   ----------------------------------------------------------------
   &amp;&amp;          and            'pbp &amp;&amp; core'
   ||          or             'pbp || (bugs &amp;&amp; security)'
   !           not            'pbp &amp;&amp; ! (portability || complexity)
</pre>
<p>See &quot;CONFIGURATION&quot; in Perl::Critic for more information about customizing the themes for each Policy.</p> <h2>SUBROUTINES</h2>
<dl> 
<dt>cook_rule( $rule )</dt> 
<dd>Standardize a rule into almost executable Perl code. The &quot;almost&quot; comes from the fact that theme names are left as is.</dd>
</dl> <h2>CONSTANTS</h2>
<dl> 
<dt>$RULE_INVALID_CHARACTER_REGEX</dt> 
<dd>A regular expression that will return the first character in the matched expression that is not valid in a rule.</dd>
</dl> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@imaginative-software.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006-2023 Imaginative Software Systems</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
