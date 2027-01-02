---
title: "lastlog2(3)"
name: "lastlog2"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lastlog2/"
description: "lastlog2 – Y2038 safe version of lastlog library."
---

<p>lastlog2 – Y2038 safe version of lastlog library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lastlog2.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>lastlog2</b> reports the last login of a given user or of all users who did ever login on a system.</p>
<p>It’s using sqlite3 as database backend. Data is only collected via a PAM module, so that all tools can make use of it, without modifying existing packages. The output is as compatible as possible with the old lastlog implementation. By default the database will be written as <i>/var/lib/lastlog/lastlog2.db</i>. The size of the database depends on the amount of users, not how big the biggest UID is.</p> <h2>AUTHORS</h2>
<p><i>Thorsten Kukuk</i> &lt;kukuk@suse.de&gt;</p> <h2>SEE ALSO</h2>
<p><b>lastlog2</b>(3), <b>ll2_new_context</b>(3), <b>ll2_unref_context</b>(3), <b>ll2_write_entry</b>(3), <b>ll2_read_all</b>(3), <b>ll2_read_entry</b>(3), <b>ll2_update_login_time</b>(3), <b>ll2_remove_entry</b>(3), <b>ll2_rename_user</b>(3), <b>ll2_import_lastlog</b>(3)</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>liblastlog2</b> library is part of the util-linux package since version 2.40. It can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>
