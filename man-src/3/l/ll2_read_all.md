---
title: "ll2_read_all(3)"
name: "ll2_read_all"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ll2_read_all/"
description: "ll2_read_all – Reads all entries from database and calls the callback function for each entry."
---

<p>ll2_read_all – Reads all entries from database and calls the callback function for each entry.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lastlog2.h&gt; int ll2_read_all (struct ll2_context *context, int (*callback)(const char *user, int64_t ll_time, const char *tty, const char *rhost, const char *pam_service, const char *cb_error), char **error);</code></pre><h2>DESCRIPTION</h2>
<p>Reads all entries from database, defined in <i>context</i>, and calls callback function <i>callback</i> for each entry. If <i>context</i> is NULL, the default database, defined in <i>LL2_DEFAULT_DATABASE</i>, will be taken.</p>
 <pre>char  *error = NULL;
const char *user = &quot;root&quot;;
static int
callback (const char *res_user, int64_t ll_time, const char *res_tty,
          const char *res_rhost, const char *res_service, const char *cb_error)
{
   /* returning != 0 if no further entry has to be handled by the callback */
   return 0;
}
int ret = ll2_read_all (NULL, callback, &amp;error);</pre> <h2>RETURN VALUE</h2>
<p>Returns 0 on success, -ENOMEM or -1 on other failure. <i>error</i> contains an error string if the return value is -1. <i>error</i> is not guaranteed to contain an error string, could also be NULL. <i>error</i> should be freed by the caller. If lastlog2 database does not exist at all, the errno ENOENT is set and can be checked.</p> <h2>AUTHORS</h2>
<p><i>Thorsten Kukuk</i> &lt;kukuk@suse.de&gt;</p> <h2>SEE ALSO</h2>
<p><b>lastlog2</b>(3), <b>ll2_new_context</b>(3), <b>ll2_unref_context</b>(3), <b>ll2_write_entry</b>(3), <b>ll2_read_entry</b>(3), <b>ll2_update_login_time</b>(3), <b>ll2_remove_entry</b>(3), <b>ll2_rename_user</b>(3), <b>ll2_import_lastlog</b>(3)</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>liblastlog2</b> library is part of the util-linux package since version 2.40. It can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>
