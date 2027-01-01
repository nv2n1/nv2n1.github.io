---
title: "Perl::Critic::Policy::InputOutput::RequireBracedFileHandleWithPrint(3)"
name: "perl-critic-policy-inputoutput-requirebracedfilehandlewithprint"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-inputoutput-requirebracedfilehandlewithprint/"
description: "Perl::Critic::Policy::InputOutput::RequireBracedFileHandleWithPrint – Write \"print {$FH} $foo, $bar;\" instead of \"print $FH $foo, $bar;\"."
---

<p>Perl::Critic::Policy::InputOutput::RequireBracedFileHandleWithPrint – Write &quot;print {$FH} $foo, $bar;&quot; instead of &quot;print $FH $foo, $bar;&quot;.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>The &quot;print&quot; and &quot;printf&quot; functions have a unique syntax that supports an optional file handle argument. Conway suggests wrapping this argument in braces to make it visually stand out from the other arguments. When you put braces around any of the special package-level file handles like &quot;STDOUT&quot;, &quot;STDERR&quot;, and &quot;DATA&quot;, you must add the '*' sigil or else it won't compile under use strict 'subs'.</p>

<pre>  print $FH   &quot;Mary had a little lamb\n&quot;;  #not ok
  print {$FH} &quot;Mary had a little lamb\n&quot;;  #ok
  print   STDERR   $foo, $bar, $baz;  #not ok
  print  {STDERR}  $foo, $bar, $baz;  #won't compile under 'strict'
  print {*STDERR}  $foo, $bar, $baz;  #perfect!
</pre> <h2>CONFIGURATION</h2>
<p>This Policy is not configurable except for the standard options.</p> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@imaginative-software.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-2011 Imaginative Software Systems. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
