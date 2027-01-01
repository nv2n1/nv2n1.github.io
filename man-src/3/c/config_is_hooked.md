---
title: "config_is_hooked(3)"
name: "config_is_hooked"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config_is_hooked/"
description: "config_is_hooked – Tells if a config section has custom hooks. Allegro game programming library."
---

<p>config_is_hooked – Tells if a config section has custom hooks. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int config_is_hooked(const char *section);</code></pre><h2>DESCRIPTION</h2>
<p>Returns TRUE if the specified config section has been hooked. Example:</p>

<pre>   if (config_is_hooked(&quot;high_scores&quot;)) {
      hook_config_section(&quot;high_scores, NULL, NULL, NULL);
   }</pre>
 <h2>SEE ALSO</h2>
<p><b>hook_config_section</b>(3alleg4)</p>
