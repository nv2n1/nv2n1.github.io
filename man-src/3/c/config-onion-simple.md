---
title: "Config::Onion::Simple(3)"
name: "config-onion-simple"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-onion-simple/"
description: "Config::Onion::Simple – Simple interface to a Config::Onion singleton"
---

<p>Config::Onion::Simple – Simple interface to a Config::Onion singleton</p> <h2>VERSION</h2>
<p>version 1.007</p> <h2>SYNOPSIS</h2>
<pre><code>  use Config::Onion::Simple qw( cfg cfg_obj );
  cfg_obj-&gt;load('myapp');
  my $setting = cfg-&gt;{setting};</code></pre><h2>DESCRIPTION</h2>
<p>It is often useful for a single master configuration to be shared across multiple modules in an application. Config::Onion::Simple provides an interface to do this without requiring any of those modules to know about each other.</p> <h2>EXPORTABLE FUNCTIONS</h2>
<p>Config::Onion::Simple exports nothing by default. The following functions are exported only on request.</p> <h3>cfg</h3>
<p>Returns a reference to the complete configuration hash managed by the Config::Onion singleton. This hash should be treated as read-only, as any changes will be lost if the configuration is altered using the underlying Config::Onion instance's methods.</p>
<p>Calling &quot;cfg&quot; is equivalent to calling &quot;cfg_obj-&gt;get&quot;.</p> <h3>cfg_obj</h3>
<p>Returns a reference to the Config::Onion singleton. Use this object's methods to make any changes to the configuration.</p> <h2>SEE ALSO</h2>
<p>Config::Onion</p> <h2>AUTHOR</h2>
<p>Dave Sherohman &lt;dsheroh@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by Lund University Library.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
