---
title: "ll2_update_login_time(3)"
name: "ll2_update_login_time"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ll2_update_login_time/"
description: "ll2_update_login_time – Writes a *new* entry with updated login time."
---

<p>ll2_update_login_time – Writes a *new* entry with updated login time.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lastlog2.h&gt;
int ll2_update_login_time (struct ll2_context *context, const char *user, int64_t ll_time, char **error);</code></pre><h2>DESCRIPTION</h2>
<p>Writes a <b>new</b> entry to database, defined in <i>context</i>, for user <i>user</i>. Time is set by <i>ll_time</i> whereas the other values are taken from an already existing entry. If <i>context</i> is NULL, the default database, defined in <i>LL2_DEFAULT_DATABASE</i>, will be taken.</p>
 <pre>char    *error = NULL;
const   char *user = &quot;root&quot;;
int64_t login_time = time(0); // Get the system time;
int ret = ll2_update_login_time (NULL, user, login_time, &amp;error);</pre> <h2>RETURN VALUE</h2>
<p>Returns 0 on success, -ENOMEM or -1 on other failure. <i>error</i> contains an error string if the return value is -1. <i>error</i> is not guaranteed to contain an error string, could also be NULL. <i>error</i> should be freed by the caller.</p> <h2>AUTHORS</h2>
<p><i>Thorsten Kukuk</i> &lt;kukuk@suse.de&gt;</p> <h2>SEE ALSO</h2>
<p><b>lastlog2</b>(3), <b>ll2_new_context</b>(3), <b>ll2_unref_context</b>(3), <b>ll2_read_all</b>(3), <b>ll2_write_entry</b>(3), <b>ll2_read_entry</b>(3), <b>ll2_remove_entry</b>(3), <b>ll2_rename_user</b>(3), <b>ll2_import_lastlog</b>(3)</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>liblastlog2</b> library is part of the util-linux package since version 2.40. It can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>
