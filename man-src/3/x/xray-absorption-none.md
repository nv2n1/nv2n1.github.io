---
title: "Xray::Absorption::None(3)"
name: "xray-absorption-none"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xray-absorption-none/"
description: "Xray::Absorption::None – Fallback methods for Xray::Absorption"
---

<p>Xray::Absorption::None – Fallback methods for Xray::Absorption</p> <h2>SYNOPSIS</h2>
<pre><code>   use Xray::Absorption;
   Xray::Absorption -&gt; load("none");</code></pre><p>See the documentation for Xray::Absorption for details.</p><h2>DESCRIPTION</h2>
<p>This module is inherited by the Xray::Absorption module and provides access to the data contained in the 1999 Elam tables of line and edge energies by inheriting that module. The cross_section method is overloaded and always returns 0 regardless of what mode is selected.</p>
<p>This rather strange functionality is a crude hack to benefit the ATP mechanism used by Atoms and related programs.</p> <h2>EDGE AND LINE ENERGIES</h2>
<p>See Xray::Absorption::Elam.</p> <h2>AUTHOR</h2>
<pre>  Bruce Ravel, bruce@phys.washington.edu
  http://feff.phys.washington.edu/~ravel/
</pre>
