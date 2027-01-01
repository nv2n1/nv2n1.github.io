---
title: "Perl::Critic::Policy::InputOutput::ProhibitExplicitStdin(3)"
name: "perl-critic-policy-inputoutput-prohibitexplicitstdin"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-inputoutput-prohibitexplicitstdin/"
description: "Perl::Critic::Policy::InputOutput::ProhibitExplicitStdin – Use \"<>\" or \"<ARGV>\" or a prompting module instead of \"<STDIN>\"."
---

<p>Perl::Critic::Policy::InputOutput::ProhibitExplicitStdin – Use &quot;&lt;&gt;&quot; or &quot;&lt;ARGV&gt;&quot; or a prompting module instead of &quot;&lt;STDIN&gt;&quot;.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>Perl has a useful magic filehandle called *ARGV that checks the command line and if there are any arguments, opens and reads those as files. If there are no arguments, *ARGV behaves like *STDIN instead. This behavior is almost always what you want if you want to create a program that reads from &quot;STDIN&quot;. This is often written in one of the following two equivalent forms:</p>

<pre>  while (&lt;ARGV&gt;) {
    # ... do something with each input line ...
  }
  # or, equivalently:
  while (&lt;&gt;) {
    # ... do something with each input line ...
  }
</pre>
<p>If you want to prompt for user input, try special purpose modules like IO::Prompt.</p> <h2>CONFIGURATION</h2>
<p>This Policy is not configurable except for the standard options.</p> <h2>CAVEATS</h2>
<p>Due to a bug in the current version of PPI (v1.119_03) and earlier, the readline operator is often misinterpreted as less-than and greater-than operators after a comma. Therefore, this policy misses important cases like</p>

<pre>  my $content = join '', &lt;STDIN&gt;;
</pre>
<p>because it interprets that line as the nonsensical statement:</p>

<pre>  my $content = join '', &lt; STDIN &gt;;
</pre>
<p>When that PPI bug is fixed, this policy should start catching those violations automatically.</p> <h2>CREDITS</h2>
<p>Initial development of this policy was supported by a grant from the Perl Foundation.</p> <h2>AUTHOR</h2>
<p>Chris Dolan &lt;cdolan@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2007-2023 Chris Dolan</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module</p>
