---
title: "Perl::Critic::Policy::Community::WarningsSwitch(3)"
name: "perl-critic-policy-community-warningsswitch"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-community-warningsswitch/"
description: "Perl::Critic::Policy::Community::WarningsSwitch – Scripts should not use the -w switch on the shebang line"
---

<p>Perl::Critic::Policy::Community::WarningsSwitch – Scripts should not use the -w switch on the shebang line</p> <h2>DESCRIPTION</h2>
<p>The &quot;-w&quot; switch enables warnings globally in a perl program, including for any modules that did not explicitly enable or disable any warnings. The &quot;-W&quot; switch enables warnings even for modules that explicitly disabled them. The primary issue with this is enabling warnings for code that you did not write. Some of these modules may not be designed to run with warnings enabled, but still work fine. Instead, use warnings within your own code only.</p>

<pre>  #!/usr/bin/perl -w # not ok
  #!/usr/bin/perl -W # not ok
  use warnings;      # ok
</pre> <h2>AFFILIATION</h2>
<p>This policy is part of Perl::Critic::Community.</p> <h2>CONFIGURATION</h2>
<p>This policy is not configurable except for the standard options.</p> <h2>AUTHOR</h2>
<p>Dan Book, &quot;dbook@cpan.org&quot;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2015, Dan Book.</p>
<p>This library is free software; you may redistribute it and/or modify it under the terms of the Artistic License version 2.0.</p> <h2>SEE ALSO</h2>
<p>Perl::Critic, warnings</p>
