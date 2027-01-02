---
title: "Xray::Scattering::None(3)"
name: "xray-scattering-none"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xray-scattering-none/"
description: "Xray::Scattering::None – Fallback methods for Xray::Scattering"
---

<p>Xray::Scattering::None – Fallback methods for Xray::Scattering</p> <h2>SYNOPSIS</h2>
<pre><code>  use Xray::Scattering;
  Xray::Scattering-&gt;load('None');
  $fnot = Xray::Scattering-&gt;get_f($symb, $d);</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a fallback subclass for the Xray::Scattering methods. It provides all the methods of the real subclasses, but returns fallback values.</p> <h2>METHODS</h2>
<dl> 
<dt>&quot;get_f&quot;</dt> 
<dd>Retruns 0.</dd> 
<dt>&quot;get_coefficients&quot;</dt> 
<dd>returns an array of 11 zeros.</dd> 
<dt>&quot;has&quot;</dt> 
<dd>Always returns the symbol itself.</dd>
</dl> <h2>AUTHOR</h2>
<pre>  Bruce Ravel, bravel AT bnl DOT gov
  http://cars9.uchicago.edu/~ravel/software/exafs/
</pre>
