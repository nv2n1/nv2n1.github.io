---
title: "Date::Simple::D8(3)"
name: "date-simple-d8"
section: "3"
letter: "d"
url: "/docs/linux/man/3-date-simple-d8/"
description: "Date::Simple::D8 – Sub class of Date::Simple with eight digit date style formatting as default."
---

<p>Date::Simple::D8 – Sub class of Date::Simple with eight digit date style formatting as default.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Date::Simple::D8;</code></pre><h2>DESCRIPTION</h2>
<p>This module changes the default stringification behaviour of Date::Simple objects to use the <b>as_d8()</b> method instead.</p>
<dl> 
<dt>Date::Simple::D8-&gt;new ([ARG, ...])</dt> 
 
<dt>date_d8 ([ARG, ...])</dt> 
<dd>Identical to Date::Simple except that uses the D8 style formatting ('%Y%m%d') for overloaded stringification or when not providing a format argument to the <b>format()</b> method.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Date::Simple for full documentation.</p>
