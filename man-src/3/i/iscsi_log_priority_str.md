---
title: "iscsi_log_priority_str(3)"
name: "iscsi_log_priority_str"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iscsi_log_priority_str/"
description: "iscsi_log_priority_str – Convert log priority to string."
---

<p>iscsi_log_priority_str – Convert log priority to string.</p> <h2>SYNOPSIS</h2>
<pre><code>const char * iscsi_log_priority_str (int priority);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>priority</dt> 
<dd>int. Log priority.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Convert log priority to string (const char *).</p> <h2>RETURN</h2>
<p>const char *. Please don't free returned pointer. Valid string are:</p>
<p>* &quot;ERROR&quot; for LIBISCSI_LOG_PRIORITY_ERROR</p>
<p>* &quot;WARN&quot; for LIBISCSI_LOG_PRIORITY_WARNING</p>
<p>* &quot;INFO&quot; for LIBISCSI_LOG_PRIORITY_INFO</p>
<p>* &quot;DEBUG&quot; for LIBISCSI_LOG_PRIORITY_DEBUG</p>
<p>* &quot;Invalid argument&quot; for invalid log priority.</p>
