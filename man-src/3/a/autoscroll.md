---
title: "autoscroll(3)"
name: "autoscroll"
section: "3"
letter: "a"
url: "/docs/linux/man/3-autoscroll/"
description: "autoscroll – Provides for a scrollbar to automatically mapped and unmapped as needed"
---

<p>autoscroll – Provides for a scrollbar to automatically mapped and unmapped as needed</p> <h2>SYNOPSIS</h2>
<p>package require Tcl</p><p>package require autoscroll ?1.1?</p><p>::autoscroll::autoscroll scrollbar</p><p>::autoscroll::unautoscroll scrollbar</p><p>::autoscroll::wrap</p><p>::autoscroll::unwrap</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package allows scrollbars to be mapped and unmapped as needed depending on the size and content of the scrollbars scrolled widget. The scrollbar must be managed by either pack or grid, other geometry managers are not supported.</p>
<p>When managed by pack, any geometry changes made in the scrollbars parent between the time a scrollbar is unmapped, and when it is mapped will be lost. It is an error to destroy any of the scrollbars siblings while the scrollbar is unmapped. When managed by grid, if anything becomes gridded in the same row and column the scrollbar occupied it will be replaced by the scrollbar when remapped.</p>
<p>This package may be used on any scrollbar-like widget as long as it supports the <b>set</b> subcommand in the same style as scrollbar. If the <b>set</b> subcommand is not used then this package will have no effect.</p>
<dl> 
<dt><b>::autoscroll::autoscroll</b> <i>scrollbar</i></dt> 
<dd>Arranges for the already existing scrollbar <b>scrollbar</b> to be mapped and unmapped as needed.</dd> 
<dt><b>::autoscroll::unautoscroll</b> <i>scrollbar</i></dt> 
<dd>Returns the named scrollbar to its original static state.</dd> 
<dt><b>::autoscroll::wrap</b></dt> 
<dd>Arranges for all scrollbars created after this command is run to be automatically mapped and unmapped as needed.</dd> 
<dt><b>::autoscroll::unwrap</b></dt> 
<dd>Turns off the automatic autoscrolling of all new scrollbars. Does not effect existing scrollbars</dd>
</dl>
 <pre>text .t -yscrollcommand &quot;.scrolly set&quot;
scrollbar .scrolly -orient v -command &quot;.t yview&quot;
pack .scrolly -side right -fill y
pack .t -side left -fill both -expand 1
::autoscroll::autoscroll .scrolly
</pre> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>autoscroll</i> of the <i>Tklib Trackers</i> [http://core.tcl.tk/tklib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p> <h2>KEYWORDS</h2>
<p>scroll, scrollbar</p>
