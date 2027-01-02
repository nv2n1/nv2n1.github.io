---
title: "econf_mergeFiles(3)"
name: "econf_mergefiles"
section: "3"
letter: "e"
url: "/docs/linux/man/3-econf_mergefiles/"
description: "econf_mergeFiles – Merge two libeconf file objects"
---

<p>econf_mergeFiles – Merge two libeconf file objects</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libeconf.h&gt;
econf_err econf_mergeFiles(econf_file ** result_file, econf_file * usr_file, econf_file * etc_file);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>econf_mergeFiles</b> function merges the content of two <b>econf_file</b> objects, <i>usr_file</i> and <i>etc_file</i>, into a new <b>econf_file</b> object pointed to by <i>result_file</i>.</p>

<p>The merge process typically treats <i>usr_file</i> as the base configuration (e.g., vendor defaults found in /usr) and <i>etc_file</i> as the overlay configuration (e.g., administrator changes found in /etc). Entries in <i>etc_file</i> with the same group and key as in <i>usr_file</i> will override the values from <i>usr_file</i> in the resulting object.</p>

<p>Comment and delimiter tag will be taken from <i>usr_file</i>. This can be changed by calling the functions <b>econf_set_comment_tag</b> and <b>econf_set_delimiter_tag</b>.</p>

<p>The newly created object in <i>result_file</i> must be freed by the user using <b>econf_free</b>. The original <i>usr_file</i> and <i>etc_file</i> objects remain unchanged and must be freed separately.</p>
 <h2>RETURN VALUE</h2>
<p>On failure, an error code (of type <b>econf_err</b>) is returned.</p>
 <h2>ERRORS</h2>
<p><b>ECONF_NOMEM</b></p>
<p><br/> Insufficient memory to allocate the new <b>econf_file</b> object.</p> <p><b>ECONF_ARGUMENT_IS_NULL_VALUE</b></p>
<p><br/> One of the input parameters <i>usr_file</i> or <i>etc_file</i> is NULL, or <i>result_file</i> is NULL.</p> <p><b>ECONF_ERROR</b></p>
<p><br/> General internal error during the merge process.</p> <h2>EXAMPLE</h2> <pre>      econf_file *key_file_1 = NULL, *key_file_2 = NULL, *merged_file = NULL;
      econf_err error;
      /* Load two configuration files */
      econf_readFile(&amp;key_file_1, &quot;/usr/etc/test.conf&quot;, &quot;=&quot;, &quot;#&quot;);
      econf_readFile(&amp;key_file_2, &quot;/etc/test.conf&quot;, &quot;=&quot;, &quot;#&quot;);
      /* Merge them, with key_file_2 overriding key_file_1 */
      error = econf_mergeFiles(&amp;merged_file, key_file_1, key_file_2);
      if (error != ECONF_SUCCESS) {
          fprintf(stderr, &quot;Merge failed: %s\n&quot;, econf_errString(error));
      }
      /* Clean up */
      econf_free(key_file_1);
      econf_free(key_file_2);
      econf_free(merged_file);
</pre>  <h2>SEE ALSO</h2>
<p><b>libeconf</b>(3), <b>econf_readFile</b>(3), <b>econf_free</b>(3), <b>econf_errString</b>(3).</p>
