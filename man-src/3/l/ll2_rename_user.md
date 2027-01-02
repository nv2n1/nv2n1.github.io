---
title: "ll2_rename_user(3)"
name: "ll2_rename_user"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ll2_rename_user/"
description: "ll2_rename_user – Renames a user entry."
---

<p>ll2_rename_user – Renames a user entry.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lastlog2.h&gt;
int ll2_rename_user (struct ll2_context *context, const char *user, const char *newname, char **error);</code></pre><h2>DESCRIPTION</h2>
<p>Changes user name from <i>user</i> to <i>newname</i> of one entry in database, which is defined by <i>context</i>. All other entries with the user <i>user</i> will be deleted. If <i>context</i> is NULL, the default database, defined in <i>LL2_DEFAULT_DATABASE</i>, will be taken.</p>
 <pre>char    *error = NULL;
const   char *user = &quot;root&quot;;
const   char *new_user = &quot;notroot&quot;;
int ret = ll2_rename_user (NULL, user, new_user, &amp;error);</pre> <h2>RETURN VALUE</h2>
<p>Returns 0 on success, -ENOMEM or -1 on other failure. <i>error</i> contains an error string if the return value is -1. <i>error</i> is not guaranteed to contain an error string, could also be NULL. <i>error</i> should be freed by the caller.</p> <h2>AUTHORS</h2>
<p><i>Thorsten Kukuk</i> &lt;kukuk@suse.de&gt;</p> <h2>SEE ALSO</h2>
<p><b>lastlog2</b>(3), <b>ll2_new_context</b>(3), <b>ll2_unref_context</b>(3), <b>ll2_read_all</b>(3), <b>ll2_write_entry</b>(3), <b>ll2_read_entry</b>(3), <b>ll2_remove_entry</b>(3), <b>ll2_update_login_time</b>(3), <b>ll2_import_lastlog</b>(3)</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>liblastlog2</b> library is part of the util-linux package since version 2.40. It can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>
