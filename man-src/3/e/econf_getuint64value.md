---
title: "econf_getUInt64Value(3)"
name: "econf_getuint64value"
section: "3"
letter: "e"
url: "/docs/linux/man/3-econf_getuint64value/"
description: "econf_get<type>Value – retrieve a value from an econf configuration file"
---

<p>econf_get&lt;type&gt;Value – retrieve a value from an econf configuration file</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libeconf.h&gt;
econf_err econf_getIntValue(econf_file *kf, const char *group, const char *key, int *result);
econf_err econf_getInt64Value(econf_file *kf, const char *group, const char *key, int64_t *result);
econf_err econf_getUIntValue(econf_file *kf, const char *group, const char *key, unsigned int *result);
econf_err econf_getUInt64Value(econf_file *kf, const char *group, const char *key, uint64_t *result);
econf_err econf_getFloatValue(econf_file *kf, const char *group, const char *key, float *result);
econf_err econf_getDoubleValue(econf_file *kf, const char *group, const char *key, double *result);
econf_err econf_getStringValue(econf_file *kf, const char *group, const char *key, char **result);
econf_err econf_getBoolValue(econf_file *kf, const char *group, const char *key, bool *result);</code></pre><h2>DESCRIPTION</h2>
<p>These functions retrieve a value associated with a specific <i>group</i> and <i>key</i> from the parsed configuration file object pointed to by <i>kf</i>.</p>

<p>The <i>group</i> parameter specifies the section name in the configuration file. If <i>group</i> is <b>NULL</b>, the key is looked up in the upper part of the file without any group declaration. The <i>key</i> parameter specifies the name of the entry to retrieve.</p>

<p>Upon success, the retrieved value is converted to the appropriate data type and stored in the memory location pointed to by <i>result</i>. <br/> <i>result</i> is undefined if an error has occurred.</p>

<p>For <b>econf_getStringValue</b>(), memory is dynamically allocated for the stored string. It is the responsibility of the caller to free this memory using <b><a href="/docs/linux/man/3-free/">free</a></b>(3) when it is no longer needed. <br/> <i>result</i> is NULL if an error has occurred.</p>

<p>For <b>econf_getBoolValue</b>(), the function parses common boolean strings (such as &quot;true&quot;, &quot;yes&quot;, &quot;1&quot;, &quot;false&quot;, &quot;no&quot;, &quot;0&quot;) irrespective of case.</p>
 <h2>RETURN VALUE</h2>
<p>If the function succeeds, it returns <b>ECONF_SUCCESS</b>.</p>

<p>On failure, a non-zero error code of type <b>econf_err</b> is returned.</p>
 <h2>ERRORS</h2>
<p><b>ECONF_KEY_HAS_NULL_VALUE</b></p>
<p><br/> Given key has NULL value.</p> <p><b>ECONF_NOMEM</b></p>
<p><br/> Memory allocation failed (specifically applicable to <b>econf_getStringValue</b>).</p> <p><b>ECONF_VALUE_CONVERSION_ERROR</b></p>
<p><br/> Value cannot be converted.</p> <p><b>ECONF_NOKEY</b></p>
<p><br/> The specified <i>key</i> could not be found within the group.</p> <p><b>ECONF_ARGUMENT_IS_NULL_VALUE</b></p>
<p><br/> Given argument is NULL.</p> <p><b>ECONF_PARSE_ERROR</b></p>
<p><br/> Parse error. (specifically applicable to <b>econf_getBooleanValue</b>).</p> <p><b>ECONF_ERROR</b></p>
<p><br/> General error.</p>  <h2>SEE ALSO</h2>
<p><b>libeconf</b>(3), <b>econf_free</b>(3), <b>econf_errString</b>(3).</p>
