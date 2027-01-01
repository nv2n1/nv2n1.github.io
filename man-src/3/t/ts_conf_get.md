---
title: "ts_conf_get(3)"
name: "ts_conf_get"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ts_conf_get/"
description: "ts_conf_get – get a pointer to struct ts_module_conf holding data from the TSLIB_CONFFILE file."
---

<p>ts_conf_get – get a pointer to struct ts_module_conf holding data from the TSLIB_CONFFILE file.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tslib.h&gt;
struct ts_module_conf *ts_conf_get(struct tsdev *ts);</code></pre><h2>DESCRIPTION</h2>
<p><b>ts_conf_get</b>() This function returns a pointer to a struct ts_module_conf that is part of a list of modules listed in the TSLIB_CONFFILE configuration file. ts_conf_get() actually reads TSLIB_CONFFILE. One struct represents one line in the file. They get allocated for the user here:</p>

<pre>struct ts_module_conf {
	char *name;
	char *params;
	int raw;
	int nr;
	struct ts_module_conf *next;
	struct ts_module_conf *prev;
};</pre>
 <h2>RETURN VALUE</h2>
<p>This function returns a pointer to a struct ts_module_conf.</p>
 <h2>SEE ALSO</h2>
<p><b>ts_conf_set</b>(3), <b>ts.conf</b>(5)</p>
