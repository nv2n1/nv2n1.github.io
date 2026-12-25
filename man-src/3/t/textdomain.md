---
title: "textdomain(3)"
name: "textdomain"
section: "3"
letter: "t"
url: "/docs/linux/man/3-textdomain/"
description: "textdomain – set domain for future gettext() calls"
---

<p>textdomain – set domain for future gettext() calls</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libintl.h&gt;
char * textdomain (const char * domainname);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>textdomain</b> function sets or retrieves the current message domain.</p>
<p>A message domain is a set of translatable <i>msgid</i> messages. Usually, every software package has its own message domain. The domain name is used to determine the message catalog where a translation is looked up; it must be a non-empty string.</p>
<p>The current message domain is used by the <b>gettext</b>, <b>ngettext</b> functions, and by the <b>dgettext</b>, <b>dcgettext</b>, <b>dngettext</b> and <b>dcngettext</b> functions when called with a NULL domainname argument.</p>
<p>If <i>domainname</i> is not NULL, the current message domain is set to <i>domainname</i>. The string the function stores internally is a copy of the <i>domainname</i> argument.</p>
<p>If <i>domainname</i> is NULL, the function returns the current message domain.</p> <h2>RETURN VALUE</h2>
<p>If successful, the <b>textdomain</b> function returns the current message domain, after possibly changing it. The resulting string is valid until the next <b>textdomain</b> call and must not be modified or freed. If a memory allocation failure occurs, it sets <b>errno</b> to <b>ENOMEM</b> and returns NULL.</p> <h2>ERRORS</h2>
<p>The following error can occur, among others:</p>
<dl> 
<dt><b>ENOMEM</b></dt> 
<dd>Not enough memory available.</dd>
</dl> <h2>BUGS</h2>
<p>The return type ought to be <b>const char *</b>, but is <b>char *</b> to avoid warnings in C code predating ANSI C.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-gettext/">gettext</a></b>(3), <b><a href="/docs/linux/man/3-ngettext/">ngettext</a></b>(3), <b><a href="/docs/linux/man/3-bindtextdomain/">bindtextdomain</a></b>(3), <b><a href="/docs/linux/man/3-bind_textdomain_codeset/">bind_textdomain_codeset</a></b>(3)</p>
