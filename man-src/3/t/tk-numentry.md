---
title: "Tk::NumEntry(3)"
name: "tk-numentry"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-numentry/"
description: "Tk::NumEntry – A numeric Entry widget with inc. & dec. Buttons"
---

<p>Tk::NumEntry – A numeric Entry widget with inc. &amp; dec. Buttons</p> <h2>SYNOPSIS</h2>
<pre><code>use Tk::NumEntry;
$parent-&gt;NumEntry(?-option=&gt;value, ...?);</code></pre><h2>DESCRIPTION</h2>
<p><b>Tk::NumEntry</b> defines a widget for entering integer numbers. The widget also contains buttons for increment and decrement.</p>
<p><b>Tk::NumEntry</b> supports all the options and methods that the plain NumEntry widget provides (see Tk::NumEntryPlain), plus the following options</p> <h2>STANDARD OPTIONS</h2>
<p>Besides the standard options of the Entry widget NumEntry supports:</p>
<p><b>-orient</b> <b>-repeatdelay</b> <b>-repeatinterval</b></p>
<p>The <b>-orient</b> option specifies the packing order of the increment and decrement buttons. This option can only be set at creation time.</p> <h2>WIDGET-SPECIFIC OPTIONS</h2>
<dl> 
<dt>Name: <b>buttons</b></dt> 
 
<dt>Class: <b>Buttons</b></dt> 
 
<dt>Switch: <b>-buttons</b></dt> 
 
<dt>Fallback:		<b>1</b></dt> 
<dd>Boolean that defines if the inc and dec buttons are visible.</dd> 
<dt>Switch: <b>-readonly</b></dt> 
 
<dt>Fallback:		<b>0</b></dt> 
<dd>If <b>-readonly</b> is set to a true value, then the value can only be changed by pressing the increment/decrement buttons. This option can only be set at creation time.</dd>
</dl> <h2>WIDGET METHODS</h2>
<p>Subclasses of NumEntry may override the following methods to use different widgets for the composition of the NumEntry. These are: NumEntryPlainWidget (usually &quot;NumEntryPlain&quot;), FireButtonWidget (usually &quot;FireButton&quot;, IncFireButtonWidget and DecFireButtonWidget. FireButtonWidget is used if IncFireButtonWidget or DecFireButtonWidget are not defined.</p> <h2>AUTHOR</h2>
<p>Graham Barr &lt;<i>gbarr@pobox.com</i>&gt;</p>
<p>Current maintainer is Slaven Rezic &lt;<i>slaven@rezic.de</i>&gt;.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>I would to thank Achim Bohnet &lt;<i>ach@mpe.mpg.de</i>&gt; for all the feedback and testing. And for the splitting of the original Tk::NumEntry into Tk::FireButton, Tk::NumEntryPlain and Tk::NumEntry</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1997-1998 Graham Barr. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>Except the typo's, they blong to Achim :-)</p>
