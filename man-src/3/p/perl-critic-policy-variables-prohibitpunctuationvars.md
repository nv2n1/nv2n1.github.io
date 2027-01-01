---
title: "Perl::Critic::Policy::Variables::ProhibitPunctuationVars(3)"
name: "perl-critic-policy-variables-prohibitpunctuationvars"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-variables-prohibitpunctuationvars/"
description: "Perl::Critic::Policy::Variables::ProhibitPunctuationVars – Write \"$EVAL_ERROR\" instead of \"$@\"."
---

<p>Perl::Critic::Policy::Variables::ProhibitPunctuationVars – Write &quot;$EVAL_ERROR&quot; instead of &quot;$@&quot;.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>Perl's vocabulary of punctuation variables such as $!, $., and $^ are perhaps the leading cause of its reputation as inscrutable line noise. The simple alternative is to use the English module to give them clear names.</p>

<pre>  $| = undef;                      #not ok
  use English qw(-no_match_vars);
  local $OUTPUT_AUTOFLUSH = undef; #ok
</pre> <h2>CONFIGURATION</h2>
<p>The scratch variables $_ and @_ are very common and are pretty well understood, so they are exempt from this policy. The same goes for the less-frequently-used default filehandle &quot;_&quot; used by <b>stat()</b>. All the regexp capture variables ($1, $2, ...) are exempt too. $] is exempt because there is no English equivalent and Module::CoreList is based upon it.</p>
<p>You can add more exceptions to your configuration. In your perlcriticrc file, add a block like this:</p>

<pre>  [Variables::ProhibitPunctuationVars]
  allow = $@ $!
</pre>
<p>The &quot;allow&quot; property should be a whitespace-delimited list of punctuation variables.</p>
<p>Other configuration options control the parsing of interpolated strings in the search for forbidden variables. They have no effect on detecting punctuation variables outside of interpolated strings.</p>

<pre>  [Variables::ProhibitPunctuationVars]
  string_mode = thorough
</pre>
<p>The option &quot;string_mode&quot; controls whether and how interpolated strings are searched for punctuation variables. Setting &quot;string_mode = thorough&quot;, the default, checks for special cases that may look like punctuation variables but aren't, for example $#foo, an array index count; $$bar, a scalar dereference; or $::baz, a global symbol.</p>
<p>Setting &quot;string_mode = disable&quot; causes all interpolated strings to be ignored entirely.</p>
<p>Setting &quot;string_mode = simple&quot; uses a simple regular expression to find matches. In this mode, the magic variables $$, &quot;$'&quot;, $# and $: are ignored within interpolated strings due to the high risk of false positives. Simple mode is retained from an earlier draft of the interpolated- strings code. Its use is only recommended as a workaround if bugs appear in thorough mode.</p>
<p>The &quot;string_mode&quot; option will go away when the parsing of interpolated strings is implemented in PPI. See &quot;CAVEATS&quot; below.</p> <h2>BUGS</h2>
<p>Punctuation variables that confuse PPI's document parsing may not be detected correctly or at all, and may prevent detection of subsequent ones. In particular, $&quot; is known to cause difficulties in interpolated strings.</p> <h2>CAVEATS</h2>
<p>ProhibitPunctuationVars relies exclusively on PPI to find punctuation variables in code, but does all the parsing itself for interpolated strings. When, at some point, this functionality is transferred to PPI, ProhibitPunctuationVars will cease doing the interpolating and the &quot;string_mode&quot; option will go away.</p> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@imaginative-software.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-2023 Imaginative Software Systems</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
