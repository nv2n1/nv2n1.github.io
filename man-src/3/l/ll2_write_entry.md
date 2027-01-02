---
title: "ll2_write_entry(3)"
name: "ll2_write_entry"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ll2_write_entry/"
description: "ll2_write_entry – Writes a new entry into the database."
---

<p>ll2_write_entry – Writes a new entry into the database.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lastlog2.h&gt;
int ll2_write_entry (struct ll2_context *context, const char *user, int64_t ll_time, const char *tty, const char *rhost, const char *pam_service, char **error);</code></pre><h2>DESCRIPTION</h2>
<p>Writes a new entry into database, which is defined in <i>context</i>. If <i>context</i> is NULL, the default database, defined in <i>LL2_DEFAULT_DATABASE</i>, will be taken.</p>
 <pre>time_t login_time = time(0); // Get the system time
char   *error = NULL;
const  char *user = &quot;root&quot;;
int ret = ll2_write_entry (NULL, user, login_time, &quot;pts/0&quot;,
                            &quot;192.168.122.1&quot;, NULL, &amp;error);</pre> <p><i>pam_service</i> is the service or instance name which has generated the entry (optional).</p> <h2>RETURN VALUE</h2>
<p>Returns 0 on success, -ENOMEM or -1 on other failure. <i>error</i> contains an error string if the return value is -1. <i>error</i> is not guaranteed to contain an error string, could also be NULL. <i>error</i> should be freed by the caller.</p> <h2>AUTHORS</h2>
<p><i>Thorsten Kukuk</i> &lt;kukuk@suse.de&gt;</p> <h2>SEE ALSO</h2>
<p><b>lastlog2</b>(3), <b>ll2_new_context</b>(3), <b>ll2_unref_context</b>(3), <b>ll2_read_all</b>(3), <b>ll2_read_entry</b>(3), <b>ll2_update_login_time</b>(3), <b>ll2_remove_entry</b>(3), <b>ll2_rename_user</b>(3), <b>ll2_import_lastlog</b>(3)</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>liblastlog2</b> library is part of the util-linux package since version 2.40. It can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>
