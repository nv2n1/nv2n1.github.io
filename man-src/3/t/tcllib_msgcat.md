---
title: "tcllib_msgcat(3)"
name: "tcllib_msgcat"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcllib_msgcat/"
description: "doctools::msgcat – Message catalog management for the various document parsers"
---

<p>doctools::msgcat – Message catalog management for the various document parsers</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require msgcat</p><p>package require doctools::msgcat ?0.2?</p><p>::doctools::msgcat::init prefix</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The package <b>doctools::msgcat</b> is a support module handling the selection of message catalogs for the various document processing packages in the doctools system version 2. As such it is an internal package a regular user (developer) should not be in direct contact with.</p>
<p>If you are such please go the documentation of either</p>
<dl> 
<dt>[1]</dt> 
<dd><b>doctools::doc</b>,</dd> 
<dt>[2]</dt> 
<dd><b>doctools::toc</b>, or</dd> 
<dt>[3]</dt> 
<dd><b>doctools::idx</b></dd>
</dl>
<p>Within the system architecture this package resides under the various parser packages, and is shared by them. Underneath it, but not explicit dependencies, are the packages providing the message catalogs for the various languages.</p> <h2>API</h2>
<dl> 
<dt><b>::doctools::msgcat::init</b> <i>prefix</i></dt> 
<dd>The command locates and loads the message catalogs for all the languages returned by <b>msgcat::mcpreferences</b>, provided that they could be found. It returns an integer number describing how many packages were found and loaded. <p>The names of the packages the command will look for have the form &quot;doctools::msgcat::<i>prefix</i>::<b>langcode</b>&quot;, with <i>prefix</i> the argument to the command, and the <b>langcode</b> supplied by the result of <b>msgcat::mcpreferences</b>.</p> </dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>doctools</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>catalog package, docidx, doctoc, doctools, i18n, internationalization, l10n, localization, message catalog, message package</p> <h2>CATEGORY</h2>
<p>Documentation tools</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2009 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
