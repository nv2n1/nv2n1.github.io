---
title: "Dpkg::Gettext(3)"
name: "dpkg-gettext"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dpkg-gettext/"
description: "Dpkg::Gettext – convenience wrapper around Locale::gettext"
---

<p>Dpkg::Gettext – convenience wrapper around Locale::gettext</p> <h2>DESCRIPTION</h2>
<p>The Dpkg::Gettext module is a convenience wrapper over the Locale::gettext module, to guarantee we always have working gettext functions, and to add some commonly used aliases.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt>DPKG_NLS</dt> 
<dd>When set to 0, this environment variable will disable the National Language Support in all Dpkg modules.</dd>
</dl> <h2>VARIABLES</h2>
<dl> 
<dt>$Dpkg::Gettext::DEFAULT_TEXT_DOMAIN</dt> 
<dd>Specifies the default text domain name to be used with the short function aliases. This is intended to be used by the Dpkg modules, so that they can produce localized messages even when the calling program has set the current domain with <b>textdomain()</b>. If you would like to use the aliases for your own modules, you might want to set this variable to undef, or to another domain, but then the Dpkg modules will not produce localized messages.</dd>
</dl> <h2>FUNCTIONS</h2>
<dl> 
<dt>$domain = textdomain($new_domain)</dt> 
<dd>Compatibility <b>textdomain()</b> fallback when Locale::gettext is not available. <p>If $new_domain is not undef, it will set the current domain to $new_domain. Returns the current domain, after possibly changing it.</p> </dd> 
<dt>$trans = gettext($msgid)</dt> 
<dd>Compatibility <b>gettext()</b> fallback when Locale::gettext is not available. <p>Returns $msgid.</p> </dd> 
<dt>$trans = ngettext($msgid, $msgid_plural, $n)</dt> 
<dd>Compatibility <b>ngettext()</b> fallback when Locale::gettext is not available. <p>Returns $msgid if $n is 1 or $msgid_plural otherwise.</p> </dd> 
<dt>$trans = g_($msgid)</dt> 
<dd>Calls <b>dgettext()</b> on the $msgid and returns its translation for the current locale. If <b>dgettext()</b> is not available, simply returns $msgid.</dd> 
<dt>$trans = C_($msgctxt, $msgid)</dt> 
<dd>Calls <b>dgettext()</b> on the $msgid and returns its translation for the specific $msgctxt supplied. If <b>dgettext()</b> is not available, simply returns $msgid.</dd> 
<dt>$trans = P_($msgid, $msgid_plural, $n)</dt> 
<dd>Calls <b>dngettext()</b>, returning the correct translation for the plural form dependent on $n. If <b>dngettext()</b> is not available, returns $msgid if $n is 1 or $msgid_plural otherwise.</dd> 
<dt>$msgid = N_($msgid)</dt> 
<dd>A pseudo function that servers as a marker for automated extraction of messages, but does not call <b>gettext()</b>. The run-time translation is done at a different place in the code.</dd>
</dl> <h2>CHANGES</h2> <h3>Version 2.01 (dpkg 1.21.10)</h3>
<p>New function: <b>gettext()</b>.</p> <h3>Version 2.00 (dpkg 1.20.0)</h3>
<p>Remove function: <b>_g()</b>.</p> <h3>Version 1.03 (dpkg 1.19.0)</h3>
<p>New envvar: Add support for new <b>DPKG_NLS</b> environment variable.</p> <h3>Version 1.02 (dpkg 1.18.3)</h3>
<p>New function: <b>N_()</b>.</p> <h3>Version 1.01 (dpkg 1.18.0)</h3>
<p>Now the short aliases (g_ and P_) will call domain aware functions with $DEFAULT_TEXT_DOMAIN.</p>
<p>New functions: <b>g_()</b>, <b>C_()</b>.</p>
<p>Deprecated function: <b>_g()</b>.</p> <h3>Version 1.00 (dpkg 1.15.6)</h3>
<p>Mark the module as public.</p>
