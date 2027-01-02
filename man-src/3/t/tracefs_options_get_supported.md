---
title: "tracefs_options_get_supported(3)"
name: "tracefs_options_get_supported"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tracefs_options_get_supported/"
description: "tracefs_options_get_supported, tracefs_option_is_supported, tracefs_options_get_enabled, tracefs_option_is_enabled, tracefs_option_mask_is_set, tracefs_option_id – Get and check ftrace options."
---

<p>tracefs_options_get_supported, tracefs_option_is_supported, tracefs_options_get_enabled, tracefs_option_is_enabled, tracefs_option_mask_is_set, tracefs_option_id – Get and check ftrace options.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tracefs.h&gt;
const struct tracefs_options_mask *tracefs_options_get_supported(struct tracefs_instance *instance);
bool tracefs_option_is_supported(struct tracefs_instance *instance, enum tracefs_option_id id);
const struct tracefs_options_mask *tracefs_options_get_enabled(struct tracefs_instance *instance);
bool tracefs_option_is_enabled(struct tracefs_instance *instance, enum tracefs_option_id id);
bool tracefs_option_mask_is_set(const struct tracefs_options_mask options, enum tracefs_option_id id);
enum tracefs_option_id *tracefs_option_id(const char *name);</code></pre><h2>DESCRIPTION</h2>
<p>This set of APIs can be used to get and check current ftrace options. Supported ftrace options may depend on the kernel version and the kernel configuration.</p>
<p>The <b>tracefs_options_get_supported()</b> function gets all ftrace options supported by the system in the given <i>instance</i>. If <i>instance</i> is NULL, supported options of the top trace instance are returned. The set of supported options is the same in all created trace instances, but may be different than the top trace instance.</p>
<p>The *tracefs_option_is_supported()/ function checks if the option with given <i>id</i> is supported by the system in the given <i>instance</i>. If <i>instance</i> is NULL, the top trace instance is used. If an option is supported at the top trace instance, it it may not be supported in a created trace instance.</p>
<p>The <b>tracefs_options_get_enabled()</b> function gets all ftrace options, currently enabled in the given <i>instance</i>. If <i>instance</i> is NULL, enabled options of the top trace instance are returned.</p>
<p>The <b>tracefs_option_is_enabled()</b> function checks if the option with given <i>id</i> is enabled in the given <i>instance</i>. If <i>instance</i> is NULL, the top trace instance is used.</p>
<p>The <b>tracefs_option_mask_is_set()</b> function checks if the bit, corresponding to the option with <i>id</i> is set in the <i>options</i> bitmask returned from <b>tracefs_option_get_enabled()</b> and <b>tracefs_option_is_supported()</b>.</p>
<p>The <b>tracefs_option_id()</b> converts an option <i>name</i> into its corresponding id, if it is found. This allows to find the option <i>id</i> to use in the other functions if only the <i>name</i> is known.</p> <h2>RETURN VALUE</h2>
<p>The <b>tracefs_options_get_supported()</b> and <b>tracefs_options_get_enabled()</b> functions, on success, return a pointer to the bitmask within the instance, or a global bitmask for the top level, or NULL in case of an error. As the returned bitmask is part of the instance structure (or a global variable) and must not be freed or modified.</p>
<p>The <b>tracefs_option_is_supported()</b> and <b>tracefs_option_is_enabled()</b> functions return true if the option in supported / enabled, or false otherwise.</p>
<p>The <b>tracefs_option_mask_is_set()</b> returns true if the corresponding option is set in the mask or false otherwise.</p>
<p>The <b>tracefs_option_id()</b> returns the corresponding id defined by <b>tracefs_options</b>(3) from the given <i>name</i>. If the <i>name</i> can not be found, then TRACEFS_OPTION_INVALID is returned.</p> <h2>EXAMPLE</h2> <pre>#include &lt;tracefs.h&gt;
...
const struct tracefs_options_mask *options;
...
options = tracefs_options_get_supported(NULL);
if (!options) {
        /* Failed to get supported options */
} else {
        ...
}
...
options = tracefs_options_get_enabled(NULL);
if (!options) {
        /* Failed to get options, enabled in the top instance */
} else {
        ...
}
if (tracefs_options_mask_is_set(options, TRACEFS_OPTION_LATENCY_FORMAT)) {
        ...
}
...
if (tracefs_option_is_supported(NULL, TRACEFS_OPTION_LATENCY_FORMAT)) {
        /* Latency format option is supprted */
}
...
if (tracefs_option_is_enabled(NULL, TRACEFS_OPTION_STACKTRACE)) {
        /* Stacktrace option is enabled in the top instance */
}</pre> <h2>FILES</h2> <pre><b>tracefs.h</b>
        Header file to include in order to have access to the library APIs.
<b>-ltracefs</b>
        Linker switch to add when building a program that uses the library.</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libtracefs/">libtracefs</a></b>(3), <b>libtraceevent</b>(3), <b><a href="/docs/linux/man/1-trace-cmd/">trace-cmd</a></b>(1)</p> <h2>AUTHOR</h2> <pre><b>Steven Rostedt</b> &lt;<b>rostedt@goodmis.org</b>[1]&gt;
<b>Tzvetomir Stoyanov</b> &lt;<b>tz.stoyanov@gmail.com</b>[2]&gt;</pre> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;<b>linux-trace-devel@vger.kernel.org</b>[3]&gt;</p> <h2>LICENSE</h2>
<p>libtracefs is Free Software licensed under the GNU LGPL 2.1</p> <h2>RESOURCES</h2>
<p><b>https://git.kernel.org/pub/scm/libs/libtrace/libtracefs.git/</b></p> <h2>COPYING</h2>
<p>Copyright (C) 2020 VMware, Inc. Free use of this software is granted under the terms of the GNU Public License (GPL).</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>rostedt@goodmis.org</dd>
</dl>
<p>mailto:rostedt@goodmis.org</p>
<dl> 
<dt> 2.</dt> 
<dd>tz.stoyanov@gmail.com</dd>
</dl>
<p>mailto:tz.stoyanov@gmail.com</p>
<dl> 
<dt> 3.</dt> 
<dd>linux-trace-devel@vger.kernel.org</dd>
</dl>
<p>mailto:linux-trace-devel@vger.kernel.org</p>
