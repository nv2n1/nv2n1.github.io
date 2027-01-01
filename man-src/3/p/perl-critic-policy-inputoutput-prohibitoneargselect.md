---
title: "Perl::Critic::Policy::InputOutput::ProhibitOneArgSelect(3)"
name: "perl-critic-policy-inputoutput-prohibitoneargselect"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-inputoutput-prohibitoneargselect/"
description: "Perl::Critic::Policy::InputOutput::ProhibitOneArgSelect – Never write \"select($fh)\"."
---

<p>Perl::Critic::Policy::InputOutput::ProhibitOneArgSelect – Never write &quot;select($fh)&quot;.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>Conway discourages the use of a raw select() when setting autoflushes. We'll extend that further by simply prohibiting the one-argument form of select() entirely; if you really need it you should know when/where/why that is. For performing autoflushes, Conway recommends the use of &quot;IO::Handle&quot; instead.</p>

<pre>  select((select($fh), $|=1)[0]);     # not ok
  select $fh;                         # not ok
   use IO::Handle;
   $fh-&gt;autoflush();                   # ok
   *STDOUT-&gt;autoflush();               # ok
</pre> <h2>CONFIGURATION</h2>
<p>This Policy is not configurable except for the standard options.</p> <h2>SEE ALSO</h2>
<p>IO::Handle.</p> <h2>AUTHOR</h2>
<p>Graham TerMarsch &lt;graham@howlingfrog.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-2011 Graham TerMarsch. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
