---
title: "audit_get_features(3)"
name: "audit_get_features"
section: "3"
letter: "a"
url: "/docs/linux/man/3-audit_get_features/"
description: "audit_get_features, audit_set_feature – query or change kernel audit features"
---

<p>audit_get_features, audit_set_feature – query or change kernel audit features</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libaudit.h&gt;</code></pre><p>uint32_t audit_get_features(void); int audit_set_feature(int fd, unsigned feature, unsigned value, unsigned lock);"</p><h2>DESCRIPTION</h2>
<p><b>audit_get_features</b>() returns a bitmap describing which kernel audit features are supported. The bitmap is cached internally and retrieved from the kernel on the first call.</p>
<p><b>audit_set_feature</b>() changes a feature bit for the kernel using the descriptor <i>fd</i> which must be an open audit netlink socket. <i>feature</i> selects the bit to modify. If <i>value</i> is nonzero the feature is enabled, otherwise it is disabled. If <i>lock</i> is nonzero the feature setting is locked until reboot.</p>
<p>The feature bits currently defined are:</p>
<dl> 
<dt><b>AUDIT_FEATURE_BITMAP_BACKLOG_LIMIT</b></dt> 
<dd>Kernel supports changing the backlog queue depth.</dd> 
<dt><b>AUDIT_FEATURE_BITMAP_BACKLOG_WAIT_TIME</b></dt> 
<dd>Kernel supports delaying syscalls when the queue is full.</dd> 
<dt><b>AUDIT_FEATURE_BITMAP_EXECUTABLE_PATH</b></dt> 
<dd>Kernel will include the executable path on EXECVE records.</dd> 
<dt><b>AUDIT_FEATURE_BITMAP_EXCLUDE_EXTEND</b></dt> 
<dd>Exclude rules may be used with more fields than just message type.</dd> 
<dt><b>AUDIT_FEATURE_BITMAP_SESSIONID_FILTER</b></dt> 
<dd>Session identifier filtering is supported.</dd> 
<dt><b>AUDIT_FEATURE_BITMAP_LOST_RESET</b></dt> 
<dd>Allows resetting the lost event counter.</dd> 
<dt><b>AUDIT_FEATURE_BITMAP_FILTER_FS</b></dt> 
<dd>Kernel supports file system field filtering.</dd>
</dl> <h2>RETURN VALUE</h2>
<p><b>audit_get_features</b> returns the feature bitmap or 0 if feature queries are unsupported. <b>audit_set_feature</b> returns &lt;= 0 on error, otherwise it is the netlink sequence id number.</p> <h2>SEE ALSO</h2>
<p><b>audit_request_features</b>(3), <b>audit_reset_lost</b>(3), <b><a href="/docs/linux/man/3-audit_open/">audit_open</a></b>(3).</p> <h2>AUTHOR</h2>
<p>Steve Grubb</p>
