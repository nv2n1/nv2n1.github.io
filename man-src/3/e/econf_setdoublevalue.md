---
title: "econf_setDoubleValue(3)"
name: "econf_setdoublevalue"
section: "3"
letter: "e"
url: "/docs/linux/man/3-econf_setdoublevalue/"
description: "econf_set<type>Value – set a value for a key in a configuration file object"
---

<p>econf_set&lt;type&gt;Value – set a value for a key in a configuration file object</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libeconf.h&gt;
econf_err econf_setBoolValue(econf_file *kf, const char *group, const char *key, bool value);
econf_err econf_setDoubleValue(econf_file *kf, const char *group, const char *key, double value);
econf_err econf_setFloatValue(econf_file *kf, const char *group, const char *key, float value);
econf_err econf_setIntValue(econf_file *kf, const char *group, const char *key, int value);
econf_err econf_setInt64Value(econf_file *kf, const char *group, const char *key, int64_t value);
econf_err econf_setUInt64Value(econf_file *kf, const char *group, const char *key, uint64_t value);
econf_err econf_setStringValue(econf_file *kf, const char *group, const char *key, const char *value);
econf_err econf_setValue(econf_file *kf, const char *group, const char *key, const char *value);</code></pre><h2>DESCRIPTION</h2>
<p>These functions set the value of a key in the given configuration file object <i>kf</i>. The key is specified by <i>group</i> and <i>key</i>. If <i>group</i> is <b>NULL</b>, the key is considered to belong to none group.</p>

<p>If the key already exists, its value is updated. If the key or the group does not exist, it is created.</p>

<p>The typed function <b>econf_setBoolValue</b> converts the given <i>value</i> into a string representation before storing it.</p>
 <h2>RETURN VALUE</h2>
<p>Upon successful completion, these functions return <b>ECONF_SUCCESS</b>.</p>

<p>On error, a non-zero error code is returned (see the section called “ERRORS”).</p>
 <h2>ERRORS</h2>
<p>ECONF_NOMEM</p>
<p><br/> Insufficient memory to allocate the new entry or group.</p> 
<p>ECONF_FILE_LIST_IS_NULL</p>
<p><br/> Conf file list is NULL.</p> 
<p>ECONF_EMPTYKEY</p>
<p><br/> Key is NULL or has empty value.</p> 
<p>ECONF_NOKEY</p>
<p><br/> Key not found.</p> 
<p>ECONF_WRONG_BOOLEAN_VALUE</p>
<p><br/> Wrong boolean value (1/0 true/false yes/no).</p>  <h2>SEE ALSO</h2>
<p><b>libeconf</b>(3), <b>econf_errString</b>(3).</p>
