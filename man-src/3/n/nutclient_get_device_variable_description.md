---
title: "nutclient_get_device_variable_description(3)"
name: "nutclient_get_device_variable_description"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nutclient_get_device_variable_description/"
description: "nutclient_get_device_variable_description – Variable related functions in Network UPS Tools high-level client access library"
---

<p>libnutclient_variables, nutclient_get_device_variables, nutclient_get_device_rw_variables, nutclient_has_device_variable, nutclient_get_device_variable_description, nutclient_get_device_variable_values, nutclient_set_device_variable_value, nutclient_set_device_variable_values - Variable related functions in Network UPS Tools high-level client access library</p> <h2>SYNOPSIS</h2>
<pre><code>        #include &lt;nutclient.h&gt;
        typedef void* NUTCLIENT_t;
        typedef char** strarr;
        strarr nutclient_get_device_variables(NUTCLIENT_t client,
                const char* dev);
        strarr nutclient_get_device_rw_variables(NUTCLIENT_t client,
                const char* dev);
        int nutclient_has_device_variable(NUTCLIENT_t client,
                const char* dev, const char* var);
        char* nutclient_get_device_variable_description(NUTCLIENT_t client,
                const char* dev, const char* var);
        strarr nutclient_get_device_variable_values(NUTCLIENT_t client,
                const char* dev, const char* var);
        void nutclient_set_device_variable_value(NUTCLIENT_t client,
                const char* dev, const char* var, const char* value);
        void nutclient_set_device_variable_values(NUTCLIENT_t client,
                const char* dev, const char* var, const strarr values);</code></pre><h2>DESCRIPTION</h2>
<p>These functions allow to manage variables of devices.</p>

<p>•The <b>nutclient_get_device_variables()</b> function retrieves the list of variables names for a device.</p><p>The returned strarr must be freed by <i>strarr_free</i> (see <b><a href="/docs/linux/man/3-libnutclient_general/">libnutclient_general</a></b>(3)).</p> 
<p>•The <b>nutclient_get_device_rw_variables</b> function retrieves the list of read-write variables names for a device.</p><p>The returned strarr must be freed by <i>strarr_free</i> (see <b><a href="/docs/linux/man/3-libnutclient_general/">libnutclient_general</a></b>(3)).</p> 
<p>•The <b>nutclient_has_device_variable</b> function tests if the specified variable is supported by the device.</p><p>Return <i>1</i> if supported and <i>0</i> if not.</p> 
<p>•The <b>nutclient_get_device_variable_description</b> function retrieves the variable description, if any.</p><p>The returned string must be freed by <b><a href="/docs/linux/man/3-free/">free</a></b>(3).</p> 
<p>•The <b>nutclient_get_device_variable_values</b> returns variable values (generally only one).</p><p>The returned strarr must be freed by <i>strarr_free</i> (see <b><a href="/docs/linux/man/3-libnutclient_general/">libnutclient_general</a></b>(3)).</p> 
<p>•The <b>nutclient_set_device_variable_value</b> intends to set the value of the specified variable.</p>

<p>•The <b>nutclient_set_device_variable_values</b> intends to set multiple values of the specified variable.</p>
<p>Common arguments:</p>

<p>•<i>dev</i> is the device name.</p>

<p>•<i>var</i> is the variable name.</p>

<p>•<i>value</i> is the variable value.</p>

<p>•<i>values</i> is the variable array of values.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libnutclient/">libnutclient</a></b>(3) <b><a href="/docs/linux/man/3-libnutclient_devices/">libnutclient_devices</a></b>(3) <b><a href="/docs/linux/man/3-libnutclient_general/">libnutclient_general</a></b>(3)</p>
