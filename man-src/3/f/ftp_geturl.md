---
title: "ftp_geturl(3)"
name: "ftp_geturl"
section: "3"
letter: "f"
url: "/docs/linux/man/3-ftp_geturl/"
description: "ftp::geturl – Uri handler for ftp urls"
---

<p>ftp::geturl – Uri handler for ftp urls</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require ftp::geturl ?0.2.3?</p><p>::ftp::geturl url</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides a command which wraps around the client side of the <i>ftp</i> protocol provided by package <b>ftp</b> to allow the retrieval of urls using the <i>ftp</i> schema.</p> <h2>API</h2>
<dl> 
<dt><b>::ftp::geturl</b> <i>url</i></dt> 
<dd>This command can be used by the generic command <b>::uri::geturl</b> (See package <b>uri</b>) to retrieve the contents of ftp urls. Internally it uses the commands of the package <b>ftp</b> to fulfill the request. <p>The contents of a <i>ftp</i> url are defined as follows:</p> </dd>
</dl> <dl> 
<dt><i>file</i></dt> 
<dd>The contents of the specified file itself.</dd> 
<dt><i>directory</i></dt> 
<dd>A listing of the contents of the directory in key value notation where the file name is the key and its attributes the associated value.</dd> 
<dt><i>link</i></dt> 
<dd>The attributes of the link, including the path it refers to.</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>ftp</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>SEE ALSO</h2>
<p>ftpd, mime, pop3, smtp</p> <h2>KEYWORDS</h2>
<p>ftp, internet, net, rfc 959</p> <h2>CATEGORY</h2>
<p>Networking</p>
