---
title: "POE::Resource::Extrefs(3)"
name: "poe-resource-extrefs"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-resource-extrefs/"
description: "POE::Resource::Extrefs – internal reference counts manager for POE::Kernel"
---

<p>POE::Resource::Extrefs – internal reference counts manager for POE::Kernel</p> <h2>SYNOPSIS</h2>
<pre><code>There is no public API.</code></pre><h2>DESCRIPTION</h2>
<p>POE::Resource::Extrefs is a mix-in class for POE::Kernel. It provides the features to manage session reference counts, specifically the ones that applications may use. POE::Resource::Extrefs is used internally by POE::Kernel, so it has no public interface.</p> <h2>SEE ALSO</h2>
<p>See &quot;Public Reference Counters&quot; in POE::Kernel for the public extref API.</p>
<p>See &quot;Resources&quot; in POE::Kernel for public information about POE resources.</p>
<p>See POE::Resource for general discussion about resources and the classes that manage them.</p> <h2>BUGS</h2>
<p>Reference counters have no ownership information, so one entity's reference counts may conflict with another's. This is usually not a problem if all entities behave.</p> <h2>AUTHORS &amp; COPYRIGHTS</h2>
<p>Please see POE for more information about authors and contributors.</p>
