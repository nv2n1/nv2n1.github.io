---
title: "urn-scheme(3)"
name: "urn-scheme"
section: "3"
letter: "u"
url: "/docs/linux/man/3-urn-scheme/"
description: "uri_urn – URI utilities, URN scheme"
---

<p>uri_urn – URI utilities, URN scheme</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require uri::urn ?1.0.4?</p><p>uri::urn::quote url</p><p>uri::urn::unquote url</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides two commands to quote and unquote the disallowed characters for url using the <i>urn</i> scheme, registers the scheme with the package <b>uri</b>, and provides internal helpers which will be automatically used by the commands <b>uri::split</b> and <b>uri::join</b> of package <b>uri</b> to handle urls using the <i>urn</i> scheme.</p> <h2>COMMANDS</h2>
<dl> 
<dt><b>uri::urn::quote</b> <i>url</i></dt> 
<dd>This command quotes the characters disallowed by the <i>urn</i> scheme (per RFC 2141 sec2.2) in the <i>url</i> and returns the modified url as its result.</dd> 
<dt><b>uri::urn::unquote</b> <i>url</i></dt> 
<dd>This commands performs the reverse of <b>::uri::urn::quote</b>. It takes an <i>urn</i> url, removes the quoting from all disallowed characters, and returns the modified urls as its result.</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>uri</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>rfc 2141, uri, url, urn</p> <h2>CATEGORY</h2>
<p>Networking</p>
