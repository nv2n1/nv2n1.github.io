---
title: "ipager(3)"
name: "ipager"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ipager/"
description: "term::interact::pager – Terminal widget, paging"
---

<p>term::interact::pager – Terminal widget, paging</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require term::interact::pager ?0.2?</p><p>term::interact::pager object text ?options...?</p><p>object interact</p><p>object done</p><p>object clear</p><p>object text text</p><p>object configure</p><p>object configure option</p><p>object configure option value...</p><p>object cget option</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides a class for the creation of a simple paging text display.</p> <h2>CLASS API</h2>
<p>The package exports a single command, the class command, enabling the creation of pager instances. Its API is:</p>
<dl> 
<dt><b>term::interact::pager</b> <i>object</i> <i>text</i> ?<i>options</i>...?</dt> 
<dd>This command creates a new pager object with the name <i>object</i>, initializes it, and returns the fully qualified name of the object command as its result. <p>The argument is the text to show, possibly followed by configuration options and their values. The options are explained in the section <b>Configuration</b>.</p> </dd>
</dl> <h2>OBJECT API</h2>
<p>The objects created by the class command provide the methods listed below:</p>
<dl> 
<dt><i>object</i> <b>interact</b></dt> 
<dd>Show the pager in the screen at the configured location and start interacting with it. This opens its own event loop for the processing of incoming characters. The method returns when the interaction has completed. See section <b>Interaction</b> for a description of the possible interaction.</dd> 
<dt><i>object</i> <b>done</b></dt> 
<dd>This method can be used by user supplied actions to terminate the interaction with the object.</dd> 
<dt><i>object</i> <b>clear</b></dt> 
<dd>This method can be used by user supplied actions to remove the pager from the terminal.</dd> 
<dt><i>object</i> <b>text</b> <i>text</i></dt> 
<dd>This method can be used to change the text shown by the pager. The pager will reset the dispay to show the first line of the text at the top.</dd> 
<dt><i>object</i> <b>configure</b></dt> 
 
<dt><i>object</i> <b>configure</b> <i>option</i></dt> 
 
<dt><i>object</i> <b>configure</b> <i>option</i> <i>value</i>...</dt> 
 
<dt><i>object</i> <b>cget</b> <i>option</i></dt> 
<dd>Standard methods to retrieve and configure the options of the pager.</dd>
</dl> <h2>CONFIGURATION</h2>
<p>A pager instance recognizes the following options:</p>
<dl> 
<dt><b>-in</b> chan</dt> 
<dd>Specifies the channel to read character sequences from. Defaults to <b>stdin</b>.</dd> 
<dt><b>-out</b> chan</dt> 
<dd>Specifies the channel to write the pager contents to. Defaults to <b>stdout</b>.</dd> 
<dt><b>-column</b> int</dt> 
<dd>Specifies the column of the terminal where the left margin of the pager display should appear. Defaults to 0, i.e. the left-most column.</dd> 
<dt><b>-line</b> int</dt> 
<dd>Specifies the line of the terminal where the top margin of the pager display should appear. Defaults to 0, i.e. the top-most line.</dd> 
<dt><b>-height</b> int</dt> 
<dd>Specifies the number of lines of text to show at most in the display. Defaults to 25.</dd> 
<dt><b>-actions</b> dict</dt> 
<dd>Specifies a dictionary containing additional actions, using character sequences as keys. Note that these sequences cannot override the hardwired sequences described in section <b>Interaction</b>.</dd>
</dl> <h2>INTERACTION</h2>
<p>A pager object recognizes the control sequences listed below and acts as described. The user can supply more control sequences to act on via the configuration, but is not able to overide these defaults.</p>
<dl> 
<dt>Cursor Up</dt> 
<dd>The text is scrolled down a single line, making one more line visible at the top. The pager will not react if the first line of the text is already shown.</dd> 
<dt>Cursor Down</dt> 
<dd>The text is scrolled up a single line, making one more line visible at the bottom. The pager will not react if the last line of the text is already shown.</dd> 
<dt>Page Up</dt> 
<dd>The text is scrolled down a page. The pager will not react if the first line of the text is already shown.</dd> 
<dt>Page Down</dt> 
<dd>The text is scrolled up a page. The pager will not react if the last line of the text is already shown.</dd> 
<dt>Enter/Return</dt> 
<dd>The interaction with the object is terminated.</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>term</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>control, pager, terminal, text display</p> <h2>CATEGORY</h2>
<p>Terminal control</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2006 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
