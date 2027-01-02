---
title: "econf_errString(3)"
name: "econf_errstring"
section: "3"
letter: "e"
url: "/docs/linux/man/3-econf_errstring/"
description: "econf_errString – convert an econf_err type to a string"
---

<p>econf_errString – convert an econf_err type to a string</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libeconf.h&gt;
const char *econf_errString(const econf_err error);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>econf_errString</b>() function converts an <b>econf_err</b> error code (returned by other libeconf functions) into a human-readable string description.</p>
 <h2>RETURN VALUE</h2>
<p>The <b>econf_errString</b>() function returns a pointer to a string describing the error. The returned string is statically allocated and must not be freed by the application.</p>
 <h2>SEE ALSO</h2>
<p><b>libeconf</b>(3), <b>econf_errLocation</b>(3)</p>
