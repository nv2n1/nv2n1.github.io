---
title: "tipstack(3)"
name: "tipstack"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tipstack/"
description: "tipstack – Stacked tooltips"
---

<p>tipstack – Stacked tooltips</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5</p><p>package require msgcat 1.3</p><p>package require tooltip ?1.7?</p><p>package require tipstack ?1.0.1?</p><p>::tipstack::push widget ?-index index? text</p><p>::tipstack::pop widget ?-index index?</p><p>::tipstack::clear widget ?-index index?</p><p>::tipstack::def widget text ...</p><p>::tipstack::defsub base widget text ...</p><p>::tipstack::clearsub base</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package extends the functionality of package <b>tooltip</b>. It provides a dynamic stack of tip texts per widget. This enables dynamic transient changes to the tips, for example to temporarily replace a standard explanation of a field with an error message.</p> <h2>COMMANDS</h2>
<dl> 
<dt><b>::tipstack::push</b> <i>widget</i> ?<b>-index</b> <i>index</i>? <i>text</i></dt> 
<dd>Push a new <i>text</i> to the tooltip for the <i>widget</i>. In case of a list widget use</dd>
</dl> <pre>-index ...</pre> <dl> 
<dt>to</dt> 
<dd>tooltip for. <p>The result of the command is the empty string</p> </dd>
</dl>
<dl> 
<dt><b>::tipstack::pop</b> <i>widget</i> ?<b>-index</b> <i>index</i>?</dt> 
<dd>Pop the current tooltip for the <i>widget</i> from the stack and restore the previous text. This is a no-operation if this would leave an empty stack behind. In other words, the baseline tooltip text cannot be popped of. In case of a list widget use</dd>
</dl> <pre>-index ...</pre> <dl> 
<dt>to</dt> 
<dd>tooltip for. <p>The result of the command is the empty string</p> </dd>
</dl>
<dl> 
<dt><b>::tipstack::clear</b> <i>widget</i> ?<b>-index</b> <i>index</i>?</dt> 
<dd>Clear the stack for the <i>widget</i> and restore back to the baseline. In case of a list widget use</dd>
</dl> <pre>-index ...</pre> <dl> 
<dt>to</dt> 
<dd>tooltip for. <p>The result of the command is the empty string</p> </dd>
</dl>
<dl> 
<dt><b>::tipstack::def</b> <i>widget</i> <i>text</i> ...</dt> 
<dd>Perform multiple pushes for a number of independent <i>widget</i>s in a single call. This command cannot be used for list widgets, as it does not allow the passing of the necessary index information. Use with menus is not possible either. <p>The result of the command is the empty string</p> </dd> 
<dt><b>::tipstack::defsub</b> <i>base</i> <i>widget</i> <i>text</i> ...</dt> 
<dd>This command is a variant of <b>::tipstack::def</b> where all the widgets to push to are subwidgets of the <i>base</i>. This is good for mega-widgets. <p>Note that either each <i>widget</i> has to be specified with a proper leading dot (<b>.</b>), or the <i>base</i> has to be specigfied with a trailing dot.</p> <p>The result of the command is the empty string</p> </dd> 
<dt><b>::tipstack::clearsub</b> <i>base</i></dt> 
<dd>This command is a variant of <b>::tipstack::clear</b> which clears all child widgets of the <i>base</i> text was pushed to. Use with menus is not possible. <p>The result of the command is the empty string</p> </dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>tooltip</i> of the <i>Tklib Trackers</i> [http://core.tcl.tk/tklib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p> <h2>KEYWORDS</h2>
<p>balloon, help, hover, tipstack</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2003 ActiveState Corp
</pre>
