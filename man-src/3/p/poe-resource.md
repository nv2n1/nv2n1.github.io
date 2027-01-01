---
title: "POE::Resource(3)"
name: "poe-resource"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-resource/"
description: "POE::Resource – internal resource managers for POE::Kernel"
---

<p>POE::Resource – internal resource managers for POE::Kernel</p> <h2>SYNOPSIS</h2>
<pre><code>Varies, although most POE::Resource subclasses do not have public APIs.</code></pre><h2>DESCRIPTION</h2>
<p>POE manages several types of information internally. Its Resource classes are mix-ins designed to manage those types of information behind tidy, mostly private interfaces. This was done to facilitate testing and a conversion to C without the need to port POE::Kernel all at once.</p>
<p>POE::Resource subclasses are generally different from one another, but there are some similarities to note.</p>
<p>Every resource should have an initializer and finalizer method. Initializers set up initial data and link resources into POE::Kernel. Finalizers clean up any remaining data and verify that each resource subsystem was left in a consistent state.</p>
<p>One common theme in resource implementations is that they don't need to perform much error checking, if any. Resource methods are used internally by POE::Kernel and/or POE::API classes, so it's up to them to ensure correct usage.</p>
<p>Resource methods follow the naming convention _data_???_activity, where ??? is an abbreviation for the type of resource it belongs to:</p>

<pre>  POE::Resource::Events      _data_ev_initialize
  POE::Resource::FileHandles _data_handle_initialize
  POE::Resource::Signals     _data_sig_initialize
</pre>
<p>Finalizer methods end in &quot;_finalize&quot;.</p>

<pre>  _data_ev_finalize
  _data_handle_finalize
  _data_sig_finalize
</pre>
<p>Finalizers return true if a resource shut down cleanly, or false if there were inconsistencies or leaks during end-of-run checking. The t/res/*.t tests rely on these return values.</p> <h2>SEE ALSO</h2>
<p>POE::Resource::Aliases, POE::Resource::Events, POE::Resource::Extrefs, POE::Resource::FileHandles, POE::Resource::SIDs, POE::Resource::Sessions, POE::Resource::Signals</p>
<p>Also see &quot;Resources&quot; in POE::Kernel for public information about POE resources.</p> <h2>BUGS</h2>
<p>None known.</p> <h2>AUTHORS &amp; LICENSING</h2>
<p>Please see POE for more information about its authors, contributors, and licensing.</p>
