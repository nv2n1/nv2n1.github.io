---
title: "POE::Resources(3)"
name: "poe-resources"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-resources/"
description: "POE::Resources – loader of POE resources"
---

<p>POE::Resources – loader of POE resources</p> <h2>SYNOPSIS</h2>
<pre><code>  # Intended for internal use by POE::Kernel.
  use POE::Resources;
  POE::Resources-&gt;load();</code></pre><h2>DESCRIPTION</h2>
<p>POE::Kernel is internally split into different resources that are separately managed by individual mix-in classes.</p>
<p>POE::Resources is designed as a high-level macro manager for POE::Resource classes. Currently it implements a single method, <b>load()</b>, which loads all the POE::Resource classes.</p> <h2>METHODS</h2>
<p>POE::Resources has a public interface, but it is intended to be used internally by POE::Kernel. Application programmers should never need to use POE::Resources directly.</p> <h3>load</h3>
<p>POE::Kernel calls <b>load()</b> to loads all the known POE::Resource modules.</p>
<p>Each resource may be handled by a pure perl module, or by an XS module. For each resource class, <b>load()</b> first tries to load the &quot;POE::XS::Resource::...&quot; version of the module. If that fails, <b>load()</b> falls back to &quot;POE::Resource::...&quot;.</p> <h2>SEE ALSO</h2>
<p>See &quot;Resources&quot; in POE::Kernel for public information about POE resources.</p>
<p>See POE::Resource for general discussion about resources and the classes that manage them.</p> <h2>AUTHORS &amp; LICENSING</h2>
<p>Please see POE for more information about its authors, contributors, and POE's licensing.</p>
