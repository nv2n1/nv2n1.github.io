---
title: "ll2_unref_context(3)"
name: "ll2_unref_context"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ll2_unref_context/"
description: "ll2_unref_context – Frees lastlog2 context."
---

<p>ll2_unref_context – Frees lastlog2 context.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lastlog2.h&gt;
*context * ll2_unref_context(ll2_context *context);</code></pre><h2>DESCRIPTION</h2>
<p>Frees lastlog2 context, which has been allocated by <i>ll2_new_context</i>.</p>
 <pre>const   char *db_path = &quot;/var/lib/lastlog/lastlog2.db&quot;;
ll2_context *context = ll2_new_context(db_path);
/* other lastlog2 calls..... */
ll2_unref_context(context);</pre> <h2>AUTHORS</h2>
<p><i>Thorsten Kukuk</i> &lt;kukuk@suse.de&gt;</p> <h2>SEE ALSO</h2>
<p><b>lastlog2</b>(3), <b>ll2_new_context</b>(3), <b>ll2_read_all</b>(3), <b>ll2_write_entry</b>(3), <b>ll2_read_entry</b>(3), <b>ll2_remove_entry</b>(3), <b>ll2_update_login_time</b>(3), <b>ll2_import_lastlog</b>(3)</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>liblastlog2</b> library is part of the util-linux package since version 2.40. It can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>
