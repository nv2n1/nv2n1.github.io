---
title: "aa_query_label(2)"
name: "aa_query_label"
section: "2"
letter: "a"
url: "/docs/linux/man/2-aa_query_label/"
description: "aa_query_label – query access permission associated with a label"
---

<p>aa_query_label – query access permission associated with a label</p>
<p>aa_query_file_path, aa_query_file_path_len - query access permissions of a file path</p>
<p>aa_query_link_path, aa_query_link_path_len - query access permissions of a link path</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/apparmor.h&gt;
int aa_query_label(uint32_t mask, char *query, size_t size, int *allowed, int *audited);
int aa_query_file_path(uint32_t mask, const char *label, size_t label_len, const char *path, int *allowed, int *audited);
int aa_query_file_path_len(uint32_t mask, const char *label, size_t label_len, const char *path, size_t path_len, int *allowed, int *audited);
int aa_query_link_path(const char *label, const char *target, const char *link, int *allowed, int *audited);
int aa_query_link_path_len(const char *label, size_t label_len, const char *target, size_t target_len, const char *link, size_t link_len, int *allowed, int *audited);</code></pre><p>Link with -lapparmor when compiling.</p><h2>DESCRIPTION</h2>
<p>The <b>aa_query_label</b> function fetches the current permissions granted by the specified <i>label</i> in the <i>query</i> string.</p>
<p>The query is a raw binary formatted query, containing the label and permission query to make. The returned <i>allowed</i> and <i>audited</i> values are interpreted boolean values, simply stating whether the query is allowed and if it is audited.</p>
<p>The mask of the query string is a bit mask of permissions to query and is class type dependent (see <b>AA_CLASS_xxx</b> entries in <i>sys/apparmor.h</i>).</p>
<p>The format of the query string is also dependent on the <b>AA_CLASS</b> and as such the <b>aa_query_xxx</b> helper functions should usually be used instead of directly using <b>aa_query_label</b>. If directly using the interface the <i>query</i> string is required to have a header of <b>AA_QUERY_CMD_LABEL_SIZE</b> that will be used by <b>aa_query_label</b>.</p>
<p>The <b>aa_query_file_path</b> and <b>aa_query_file_path_len</b> functions are helper function that assemble a properly formatted file path query for the <b>aa_query_label</b> function. The <i>label</i> is a valid apparmor label as returned by <i>aa_splitcon</i> with <i>label_len</i> being the length of the <i>label</i>. The <i>path</i> is any valid filesystem path to query permissions for. For the <b>aa_query_file_path_len</b> variant the <i>path_len</i> parameter specifies the number of bytes in the <i>path</i> to use as part of the query.</p>
<p>The <b>aa_query_link_path</b> and <b>aa_query_link_path_len</b> functions are helper functions that assemble a properly formatted link path query for the <b>aa_query_label</b> function. The <i>link_len</i> and <i>target_len</i> parameters specify the number of bytes in the <i>link</i> and <i>target</i> to use as part of the query.</p> <h2>RETURN VALUE</h2>
<p>On success 0 is returned, and the <i>allowed</i> and <i>audited</i> parameters contain a boolean value of 0 not allowed/audited or 1 allowed/audited. On error, -1 is returned, and <b><a href="/docs/linux/man/3-errno/">errno</a></b>(3) is set appropriately.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>The requested <i>mask</i> is empty. <p>The <i>size</i> of the query is less than the query <b>AA_QUERY_CMD_LABEL_SIZE</b></p> <p>The apparmor kernel module is not loaded or the kernel interface access interface is not available</p> </dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Insufficient memory was available.</dd> 
<dt><b>EACCES</b></dt> 
<dd>Access to the specified <i>label</i> or query interface was denied.</dd> 
<dt><b>ENOENT</b></dt> 
<dd>The specified <i>label</i> does not exist or is not visible.</dd> 
<dt><b>ERANGE</b></dt> 
<dd>The confinement data is too large to fit in the supplied buffer.</dd>
</dl> <h2>NOTES</h2>
<p>The label permissions returned are only valid for the time of the query and can change at any point in the future.</p> <h2>BUGS</h2>
<p>None known. If you find any, please report them at &lt;https://gitlab.com/apparmor/apparmor/-/issues&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-apparmor/">apparmor</a></b>(7), <b><a href="/docs/linux/man/5-apparmor-d/">apparmor.d</a></b>(5), <b><a href="/docs/linux/man/8-apparmor_parser/">apparmor_parser</a></b>(8), <b>aa_getcon</b>(2), <b>aa_splitcon</b>(3) and &lt;https://wiki.apparmor.net&gt;.</p>
