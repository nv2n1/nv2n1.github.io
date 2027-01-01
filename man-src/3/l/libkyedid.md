---
title: "libkyedid(3)"
name: "libkyedid"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libkyedid/"
description: "libkyedid – 获取显示器信息"
---

<p>kdk_edid_get_interface, kdk_edid_get_gamma, kdk_edid_get_size, kdk_edid_get_max_resolution, kdk_edid_get_model, kdk_edid_get_visible_area, kdk_edid_get_manufacturer, kdk_edid_get_week, kdk_edid_get_year, kdk_edid_get_primary, kdk_edid_get_resolution, kdk_edid_get_ratio, kdk_edid_get_character, kdk_edid_freeall - 获取显示器信息</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libkyedid.h&gt;
extern char** kdk_edid_get_interface();
extern float kdk_edid_get_gamma(char *name);
extern float kdk_edid_get_size(char *name);
extern char* kdk_edid_get_max_resolution(char *name);
extern char* kdk_edid_get_model(char *name);
extern char* kdk_edid_get_visible_area(char *name);
extern char* kdk_edid_get_manufacturer(char *name);
extern int kdk_edid_get_week(char *name);
extern int kdk_edid_get_year(char *name);
extern int kdk_edid_get_primary(char *name);
extern char* kdk_edid_get_resolution(char *name);
extern char* kdk_edid_get_ratio(char *name);
extern char* kdk_edid_get_character(char *name);
extern inline void kdk_edid_freeall(char **ptr);
Link with -lkyedid.</code></pre><h2>Detailed Description</h2>
<p>This library contains bluetooth information.</p> <h2>RETURN VALUE</h2>
<p>The return value is generally specific to the individual function called.</p> <h2>CONFORMING TO</h2>
<p>These functions are as per the withdrawn POSIX.1e draft specification. The following functions are Linux extensions: <b>kdk_edid_get_interface</b>(), <b>kdk_edid_get_gamma</b>(), <b>kdk_edid_get_size</b>(), <b>kdk_edid_get_max_resolution</b>(), <b>kdk_edid_get_model</b>(), <b>kdk_edid_get_visible_area</b>(), <b>kdk_edid_get_manufacturer</b>(), <b>kdk_edid_get_week</b>(), <b>kdk_edid_get_year</b>(), <b>kdk_edid_get_primary</b>(), <b>kdk_edid_get_resolution</b>(), <b>kdk_edid_get_ratio</b>(), <b>kdk_edid_get_character</b>() and <b>kdk_edid_freeall</b>().</p> <h2>SEE ALSO</h2>
<p><b>kdk_edid_get_interface</b>(3), <b>kdk_edid_get_gamma</b>(3), <b>kdk_edid_get_size</b>(3), <b>kdk_edid_get_max_resolution</b>(3), <b>kdk_edid_get_model</b>(3), <b>kdk_edid_get_visible_area</b>(3), <b>kdk_edid_get_manufacturer</b>(3), <b>kdk_edid_get_week</b>(3), <b>kdk_edid_get_year</b>(3), <b>kdk_edid_get_primary</b>(3), <b>kdk_edid_get_resolution</b>(3), <b>kdk_edid_get_ratio</b>(3), <b>kdk_edid_get_character</b>(3) and <b>kdk_edid_freeall</b>(3).</p>
