---
title: "econf_set_conf_dirs(3)"
name: "econf_set_conf_dirs"
section: "3"
letter: "e"
url: "/docs/linux/man/3-econf_set_conf_dirs/"
description: "econf_set_conf_dirs – sets the list of configuration directory post-fixes"
---

<p>econf_set_conf_dirs – sets the list of configuration directory post-fixes</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libeconf.h&gt;
econf_err econf_set_conf_dirs(const char **dir_postfix_list);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>econf_set_conf_dirs</b>() function sets a list of directory structures (with order) which describes the directories in which the files have to be parsed.</p>

<p>The argument <i>dir_postfix_list</i> is an array of null-terminated strings, terminated by a <b>NULL</b> pointer.</p>

<p>E.G. with the given list: {&quot;/conf.d/&quot;, &quot;.d/&quot;, &quot;/&quot;, NULL} files in following directories will be parsed: &lt;default_dirs&gt;/&lt;project_name&gt;.&lt;suffix&gt;.d/ &lt;default_dirs&gt;/&lt;project_name&gt;/conf.d/, &lt;default_dirs&gt;/&lt;project_name&gt;.d/, &lt;default_dirs&gt;/&lt;project_name&gt;/. The entry &lt;default_dirs&gt;/&lt;project_name&gt;.&lt;suffix&gt;.d/ will be added automatically.</p>
 <h2>RETURN VALUE</h2>
<p>On success, <b>econf_set_conf_dirs</b>() returns <b>ECONF_SUCCESS</b>.</p>

<p>On failure, an error code of type <b>econf_err</b> is returned.</p>
 <h2>ERRORS</h2>
<p><b>ECONF_NOMEM</b></p>
<p><br/> Out of memory.</p>  <h2>SEE ALSO</h2>
<p><b>libeconf</b>(3), <b>econf_readConfig</b>(3), <b>econf_errString</b>(3).</p>
