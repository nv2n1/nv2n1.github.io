---
title: "Unix::Processors::Info(3)"
name: "unix-processors-info"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unix-processors-info/"
description: "Unix::Processors::Info – Interface to processor (CPU) information"
---

<p>Unix::Processors::Info – Interface to processor (CPU) information</p> <h2>SYNOPSIS</h2>
<pre><code>  use Unix::Processors;
  ...
  $aproc = $proc-&gt;processors[0];
      print ($aproc-&gt;id, $aproc-&gt;state, $aproc-&gt;clock);
  }</code></pre><h2>DESCRIPTION</h2>
<p>This package provides access to per-processor (CPU) information from the operating system in a OS independent manner.</p>
<dl> 
<dt>id</dt> 
<dd>Return the cpu number of this processor.</dd> 
<dt>clock</dt> 
<dd>Return the clock frequency in MHz.</dd> 
<dt>state</dt> 
<dd>Return the cpu state as &quot;online&quot;, &quot;offline&quot;, or &quot;poweroff&quot;.</dd> 
<dt>type</dt> 
<dd>Return the cpu type.</dd>
</dl> <h2>DISTRIBUTION</h2>
<p>The latest version is available from CPAN and from &lt;http://www.veripool.org/&gt;.</p>
<p>Copyright 1999-2017 by Wilson Snyder. This package is free software; you can redistribute it and/or modify it under the terms of either the GNU Lesser General Public License Version 3 or the Perl Artistic License Version 2.0.</p> <h2>AUTHORS</h2>
<p>Wilson Snyder &lt;wsnyder@wsnyder.org&gt;</p> <h2>SEE ALSO</h2>
<p>Unix::Processors</p>
