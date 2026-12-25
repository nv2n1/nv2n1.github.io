---
title: "sd_journal_get_catalog_for_message_id(3)"
name: "sd_journal_get_catalog_for_message_id"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_journal_get_catalog_for_message_id/"
description: "sd_journal_get_catalog, sd_journal_get_catalog_for_message_id – Retrieve message catalog entry"
---

<p>sd_journal_get_catalog, sd_journal_get_catalog_for_message_id – Retrieve message catalog entry</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-journal.h&gt;
int
    sd_journal_get_catalog(sd_journal *j,
    char **ret);
int
    sd_journal_get_catalog_for_message_id(sd_id128_t id,
    char **ret);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_journal_get_catalog()</b> retrieves a message catalog entry for the current journal entry. This will look up an entry in the message catalog by using the &quot;MESSAGE_ID=&quot; field of the current journal entry. Before returning the entry all journal field names in the catalog entry text enclosed in &quot;@&quot; will be replaced by the respective field values of the current entry. If a field name referenced in the message catalog entry does not exist, in the current journal entry, the &quot;@&quot; will be removed, but the field name otherwise left untouched.</p>
<p><b>sd_journal_get_catalog_for_message_id()</b> works similar to <b>sd_journal_get_catalog()</b> but the entry is looked up by the specified message ID (no open journal context is necessary for this), and no field substitution is performed.</p>
<p>For more information about the journal message catalog please refer to the <b>Journal Message Catalogs</b>[1] documentation page.</p> <h2>RETURN VALUE</h2>
<p><b>sd_journal_get_catalog()</b> and <b>sd_journal_get_catalog_for_message_id()</b> return 0 on success or a negative errno-style error code. If no matching message catalog entry is found, -ENOENT is returned.</p>
<p>On successful return, <i>ret</i> points to a new string, which must be freed with <b><a href="/docs/linux/man/3-free/">free</a></b>(3).</p> <h2>NOTES</h2>
<p>Function <b>sd_journal_get_catalog()</b> is thread-agnostic and only a single thread may operate on a given object at any given time. Multiple independent objects may be used from different threads in parallel.</p>
<p>Function <b>sd_journal_get_catalog_for_message_id()</b> is thread-safe and may be called from multiple threads in parallel.</p>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p> <h2>HISTORY</h2>
<p><b>sd_journal_get_catalog()</b> and <b>sd_journal_get_catalog_for_message_id()</b> were added in version 196.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/7-systemd-journal-fields/">systemd.journal-fields</a></b>(7), <b><a href="/docs/linux/man/3-sd-journal/">sd-journal</a></b>(3), <b><a href="/docs/linux/man/3-sd_journal_open/">sd_journal_open</a></b>(3), <b><a href="/docs/linux/man/3-sd_journal_next/">sd_journal_next</a></b>(3), <b><a href="/docs/linux/man/3-sd_journal_get_data/">sd_journal_get_data</a></b>(3), <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Journal Message Catalogs</dd>
</dl>
<p>https://systemd.io/CATALOG</p>
