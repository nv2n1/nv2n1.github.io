---
title: "Perl::Critic::Policy::InputOutput::ProhibitJoinedReadline(3)"
name: "perl-critic-policy-inputoutput-prohibitjoinedreadline"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-inputoutput-prohibitjoinedreadline/"
description: "Perl::Critic::Policy::InputOutput::ProhibitJoinedReadline – Use \"local $/ = undef\" or Path::Tiny instead of joined readline."
---

<p>Perl::Critic::Policy::InputOutput::ProhibitJoinedReadline – Use &quot;local $/ = undef&quot; or Path::Tiny instead of joined readline.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>It's really easy to slurp a whole filehandle in at once with &quot;join q{}, &lt;$fh&quot;&gt;, but that's inefficient -- Perl goes to the trouble of splitting the file into lines only to have that work thrown away.</p>
<p>To save performance, either slurp the filehandle without splitting like so:</p>

<pre>  do { local $/ = undef; &lt;$fh&gt; }
</pre>
<p>or use Path::Tiny, which is even faster.</p>
<p><b>Note</b> that if the &quot;ProhibitPunctuationVars&quot; policy is also in effect, it will complain about the use of $/ in the line above. In that case, write this instead:</p>

<pre>  use English '-no_match_vars';
  do { local $INPUT_RECORD_SEPARATOR = undef; &lt;$fh&gt; };
</pre> <h2>CONFIGURATION</h2>
<p>This Policy is not configurable except for the standard options.</p> <h2>CAVEATS</h2>
<p>Due to a bug in the current version of PPI (v1.119_03) and earlier, the readline operator is often misinterpreted as less-than and greater-than operators after a comma. Therefore, this policy only works well on the empty filehandle, &quot;&lt;&gt;&quot;. When PPI is fixed, this should just start working.</p> <h2>CREDITS</h2>
<p>Initial development of this policy was supported by a grant from the Perl Foundation.</p> <h2>AUTHOR</h2>
<p>Chris Dolan &lt;cdolan@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2007-2021 Chris Dolan. Many rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module</p>
