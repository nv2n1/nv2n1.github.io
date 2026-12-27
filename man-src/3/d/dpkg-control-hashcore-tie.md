---
title: "Dpkg::Control::HashCore::Tie(3)"
name: "dpkg-control-hashcore-tie"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dpkg-control-hashcore-tie/"
description: "Dpkg::Control::HashCore::Tie – ties a Dpkg::Control::Hash object"
---

<p>Dpkg::Control::HashCore::Tie – ties a Dpkg::Control::Hash object</p> <h2>DESCRIPTION</h2>
<p>This module provides a class that is used to tie a hash. It implements hash-like functions by normalizing the name of fields received in keys (using <b>Dpkg::Control::Fields::field_capitalize()</b>). It also stores the order in which fields have been added in order to be able to dump them in the same order. But the order information is stored in a parent object of type Dpkg::Control.</p>
<p><b>Note</b>: This is a private module, its API can change at any time.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>Dpkg::Control::Hash-&gt;new($parent)</dt> 
<dd>Return a reference to a tied hash implementing storage of simple &quot;field: value&quot; mapping as used in many Debian-specific files.</dd>
</dl> <h2>CHANGES</h2> <h3>Version 0.xx</h3>
<p>This is a private module.</p>
