---
title: "gtoken(3)"
name: "gtoken"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gtoken/"
description: "SASL::XGoogleToken – Implementation of SASL NTLM mechanism for Tcl"
---

<p>SASL::XGoogleToken – Implementation of SASL NTLM mechanism for Tcl</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require SASL::XGoogleToken ?1.0.2?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides the XGoogleToken authentication mechanism for the Simple Authentication and Security Layer (SASL).</p>
<p>Please read the documentation for package <b>sasl</b> for details.</p> <h2>TLS SECURITY CONSIDERATIONS</h2>
<p>This package uses the <b>TLS</b> package to handle the security for <b>https</b> urls and other socket connections.</p>
<p>Policy decisions like the set of protocols to support and what ciphers to use are not the responsibility of <b>TLS</b>, nor of this package itself however. Such decisions are the responsibility of whichever application is using the package, and are likely influenced by the set of servers the application will talk to as well.</p>
<p>For example, in light of the recent <i>POODLE attack</i> [http://googleonlinesecurity.blogspot.co.uk/2014/10/this-poodle-bites-exploiting-ssl-30.html] discovered by Google many servers will disable support for the SSLv3 protocol. To handle this change the applications using <b>TLS</b> must be patched, and not this package, nor <b>TLS</b> itself. Such a patch may be as simple as generally activating <b>tls1</b> support, as shown in the example below.</p> <pre>    package require tls
    tls::init -tls1 1 ;# forcibly activate support for the TLS1 protocol
    ... your own application code ...
</pre> <h2>AUTHORS</h2>
<p>Pat Thoyts</p> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>sasl</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>SASL, XGoogleToken, authentication</p> <h2>CATEGORY</h2>
<p>Networking</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2006, Pat Thoyts &lt;patthoyts@users.sourceforge.net&gt;
</pre>
