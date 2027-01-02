---
title: "Date::Simple::Fmt(3)"
name: "date-simple-fmt"
section: "3"
letter: "d"
url: "/docs/linux/man/3-date-simple-fmt/"
description: "Date::Simple::Fmt – Sub class of Date::Simple with per object level formatting for overloaded stringification."
---

<p>Date::Simple::Fmt – Sub class of Date::Simple with per object level formatting for overloaded stringification.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Date::Simple::Fmt;</code></pre><h2>DESCRIPTION</h2>
<p>This module changes the default stringification behaviour of Date::Simple objects to use the <b>format()</b> method instead. It also changes the behaviour of the constructor.</p>
<dl> 
<dt>Date::Simple::Fmt-&gt;new (FMT, [ARG, ...])</dt> 
 
<dt>date_fmt (FMT, [ARG, ...])</dt> 
<dd>Follows the same rules as for the equivelent method (new) and subroutine (date) in Date::Simple except that the first argument is expected to be the default format for the newly created object. It is this format that will be used when using overloaded stringification or when not providing a format argument to the <b>format()</b> method.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Date::Simple for full documentation.</p>
