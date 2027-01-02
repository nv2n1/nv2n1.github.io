---
title: "ll2_new_context(3)"
name: "ll2_new_context"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ll2_new_context/"
description: "ll2_new_context – Allocates context which defines the lastlog2 environment."
---

<p>ll2_new_context – Allocates context which defines the lastlog2 environment.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lastlog2.h&gt;
*ll2_context * ll2_new_context(const char *db_path);</code></pre><h2>DESCRIPTION</h2>
<p>Defines lastlog2 context e.g. database file, which will be used for any other lastlog2 call. If <i>db_path</i> is NULL, the default path defined in <i>LL2_DEFAULT_DATABASE</i> will be taken.</p>
 <pre>const   char *db_path = &quot;/var/lib/lastlog/lastlog2.db&quot;;
ll2_context *context = ll2_new_context(db_path);</pre> <h2>RETURN VALUE</h2>
<p>Returns context which will be used for all other lastlog2 library calls. This context should be released with <i>ll2_unref_context</i> when it is not needed anymore. Returns NULL on an error.</p> <h2>AUTHORS</h2>
<p><i>Thorsten Kukuk</i> &lt;kukuk@suse.de&gt;</p> <h2>SEE ALSO</h2>
<p><b>lastlog2</b>(3), <b>ll2_unref_context</b>(3), <b>ll2_read_all</b>(3), <b>ll2_write_entry</b>(3), <b>ll2_read_entry</b>(3), <b>ll2_remove_entry</b>(3), <b>ll2_update_login_time</b>(3), <b>ll2_import_lastlog</b>(3)</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>liblastlog2</b> library is part of the util-linux package since version 2.40. It can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>
