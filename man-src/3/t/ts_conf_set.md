---
title: "ts_conf_set(3)"
name: "ts_conf_set"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ts_conf_set/"
description: "ts_conf_set – write a new TSLIB_CONFFILE config file and reload it."
---

<p>ts_conf_set – write a new TSLIB_CONFFILE config file and reload it.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tslib.h&gt;
int ts_conf_set(struct ts_module_conf *conf);</code></pre><h2>DESCRIPTION</h2>
<p><b>ts_conf_set</b>() This function takes a pointer to a struct ts_module_conf. It reads data from all linked structs in the list (next and prev pointers) and writes a new TSLIB_CONFFILE. The first struct in the list (where prev is NULL) is the first line and so on. After writing, ts_reconfig() has to be called so the new modules and parameters are reloaded and applied to the currently running program.</p>
<p>The given set of ts_module_conf structs is freed and destroyed here. After calling ts_conf_set() one has to use ts_conf_get() again, for a different change.</p>

<pre>struct ts_module_conf {
	char *name;
	char *params;
	int raw;
	int nr;
	struct ts_module_conf *next;
	struct ts_module_conf *prev;
};</pre>
 <h2>RETURN VALUE</h2>
<p>This function returns zero on success and a negative integer on failure.</p>
 <h2>SEE ALSO</h2>
<p><b>ts_conf_get</b>(3), <b>ts_config</b>(3), <b>ts.conf</b>(5)</p>
