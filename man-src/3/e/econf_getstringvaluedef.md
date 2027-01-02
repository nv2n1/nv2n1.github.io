---
title: "econf_getStringValueDef(3)"
name: "econf_getstringvaluedef"
section: "3"
letter: "e"
url: "/docs/linux/man/3-econf_getstringvaluedef/"
description: "econf_get<type>ValueDef – evaluate value for a given group and key, returning a default if not found"
---

<p>econf_get&lt;type&gt;ValueDef – evaluate value for a given group and key, returning a default if not found</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libeconf.h&gt;
econf_err econf_getBoolValueDef(econf_file *kf, const char *group, const char *key, bool *result, bool def);
econf_err econf_getDoubleValueDef(econf_file *kf, const char *group, const char *key, double *result, double def);
econf_err econf_getFloatValueDef(econf_file *kf, const char *group, const char *key, float *result, float def);
econf_err econf_getIntValueDef(econf_file *kf, const char *group, const char *key, int32_t *result, int32_t def);
econf_err econf_getInt64ValueDef(econf_file *kf, const char *group, const char *key, int64_t *result, int64_t def);
econf_err econf_getStringValueDef(econf_file *kf, const char *group, const char *key, char **result, const char *def);
econf_err econf_getUInt64ValueDef(econf_file *kf, const char *group, const char *key, uint64_t *result, uint64_t def);
econf_err econf_getUIntValueDef(econf_file *kf, const char *group, const char *key, uint32_t *result, uint32_t def);</code></pre><h2>DESCRIPTION</h2>
<p>These functions evaluate the value for a specific <i>group</i> and <i>key</i> in the given econf_file structure <i>kf</i>. If the key exists, the value is parsed and stored in <i>result</i>. If the key is not found, the default value specified by <i>def</i> is stored in <i>result</i>.</p>

<p>The <i>group</i> parameter specifies the section name in the configuration file. If <i>group</i> is <b>NULL</b>, the key is looked up in the upper part of the file without any group declaration. The <i>key</i> parameter specifies the name of the entry to retrieve.</p>

<p>For <b>econf_getStringValueDef</b>, memory is allocated for the result string (even if the default value is used). This memory should be freed by the caller using <b><a href="/docs/linux/man/3-free/">free</a></b>(3).</p>

<p>For <b>econf_getBoolValue</b>(), the function parses common boolean strings (such as &quot;true&quot;, &quot;yes&quot;, &quot;1&quot;, &quot;false&quot;, &quot;no&quot;, &quot;0&quot;) irrespective of case.</p>

<p>These functions are essentially wrappers around the standard <b>econf_get*Value</b> functions, providing a convenient way to handle missing keys without checking return codes manually for <b>ECONF_NOKEY</b>.</p>
 <h2>RETURN VALUE</h2>
<p>If the key is found and parsed successfully, the function returns <b>ECONF_SUCCESS</b>.</p>

<p>If the key is not found, the function sets <i>result</i> to <i>def</i> and returns <b>ECONF_NOKEY</b>.</p>

<p>If an error occurs (e.g., the value cannot be parsed, or invalid arguments), an error code is returned. See <b>econf_errString</b>(3) for converting error codes to strings.</p>
 <h2>ERRORS</h2>
<p><b>ECONF_KEY_HAS_NULL_VALUE</b></p>
<p><br/> Given key has NULL value.</p> <p><b>ECONF_NOMEM</b></p>
<p><br/> Memory allocation failed (specifically applicable to <b>econf_getStringValueDef</b>).</p> <p><b>ECONF_VALUE_CONVERSION_ERROR</b></p>
<p><br/> Value cannot be converted.</p> <p><b>ECONF_NOKEY</b></p>
<p><br/> The specified <i>key</i> could not be found within the group.</p> <p><b>ECONF_ARGUMENT_IS_NULL_VALUE</b></p>
<p><br/> Given argument is NULL.</p> <p><b>ECONF_PARSE_ERROR</b></p>
<p><br/> Parse error. (specifically applicable to <b>econf_getBooleanValueDef</b>).</p> <p><b>ECONF_ERROR</b></p>
<p><br/> General error.</p>  <h2>SEE ALSO</h2>
<p><b>libeconf</b>(3), <b>econf_getValue</b>(3), <b>econf_setValue</b>(3), <b>econf_errString</b>(3).</p>
