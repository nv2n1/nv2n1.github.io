---
title: "ident(3)"
name: "ident"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ident/"
description: "ident – Ident protocol client"
---

<p>ident – Ident protocol client</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require ident ?0.44?</p><p>::ident::query socket ?callback?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>ident</b> package provides a client implementation of the ident protocol as defined in RFC 1413 (<i>http://www.rfc-editor.org/rfc/rfc1413.txt</i>).</p>
<dl> 
<dt><b>::ident::query</b> <i>socket</i> ?<i>callback</i>?</dt> 
<dd>This command queries the ident daemon on the remote side of the given socket, and returns the result of the query as a dictionary. Interpreting the dictionary as list the first key will always be <b>resp-type</b>, and can have one of the values <b>USERID</b>, <b>ERROR</b>, and <b>FATAL</b>. These <i>response types</i> have the following meanings:</dd>
</dl> <dl> 
<dt>USERID</dt> 
<dd>This indicates a successful response. Two more keys and associated values are returned, <b>opsys</b>, and <b>user-id</b>.</dd> 
<dt>ERROR</dt> 
<dd>This means the ident server has returned an error. A second key named <b>error</b> is present whose value contains the <b>error-type</b> field from the server response.</dd> 
<dt>FATAL</dt> 
<dd>Fatal errors happen when no ident server is listening on the remote side, or when the ident server gives a response that does not conform to the RFC. A detailed error message is returned under the <b>error</b> key.</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>ident</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>ident, identification, rfc 1413</p> <h2>CATEGORY</h2>
<p>Networking</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2004 Reinhard Max &lt;max@tclers.tk&gt;
</pre>
