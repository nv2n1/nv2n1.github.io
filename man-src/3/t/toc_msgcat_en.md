---
title: "toc_msgcat_en(3)"
name: "toc_msgcat_en"
section: "3"
letter: "t"
url: "/docs/linux/man/3-toc_msgcat_en/"
description: "doctools::msgcat::toc::en – Message catalog for the doctoc parser (EN)"
---

<p>doctools::msgcat::toc::en – Message catalog for the doctoc parser (EN)</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require msgcat</p><p>package require doctools::msgcat::toc::en ?0.1?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The package <b>doctools::msgcat::toc::en</b> is a support module providing the EN (english) language message catalog for the doctoc parser in the doctools system version 2. As such it is an internal package a regular user (developer) should not be in direct contact with.</p>
<p>If you are such please go the documentation of either</p>
<dl> 
<dt>[1]</dt> 
<dd><b>doctools::doc</b>,</dd> 
<dt>[2]</dt> 
<dd><b>doctools::toc</b>, or</dd> 
<dt>[3]</dt> 
<dd><b>doctools::idx</b></dd>
</dl>
<p>Within the system architecture this package resides under the package <b>doctools::msgcat</b> providing the general message catalog management within the system. <i>Note</i> that there is <i>no</i> explicit dependency between the manager and catalog packages. The catalog is a plugin which is selected and loaded dynamically.</p> <h2>API</h2>
<p>This package has no exported API.</p> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>doctools</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>EN, catalog package, doctoc, doctools, i18n, internationalization, l10n, localization, message catalog, message package</p> <h2>CATEGORY</h2>
<p>Documentation tools</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2009 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
