---
title: "mini18n_set_locale(3)"
name: "mini18n_set_locale"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mini18n_set_locale/"
description: "mini18n_set_locale, mini18n_set_domain – load translations"
---

<p>mini18n_set_locale, mini18n_set_domain – load translations</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;mini18n.h&gt;
int mini18n_set_locale(const char * filepath);
int mini18n_set_domain(const char * dirpath);</code></pre><h2>DESCRIPTION</h2>
<p><b>mini18n_set_locale()</b> loads a translation from the specified <i>filepath</i>.</p>
<p><b>mini18n_set_domain()</b> loads a translation matching the system language. The translation file is searched in the directory specified by <i>dirpath</i>. If <i>dirpath</i> is NULL, the translation is searched in the current directory.</p>
 <h2>RETURN VALUE</h2>
<p>These functions return 0 if successful and -1 otherwise.</p>
