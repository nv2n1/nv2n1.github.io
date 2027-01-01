---
title: "llapi_changelog_clear(3)"
name: "llapi_changelog_clear"
section: "3"
letter: "l"
url: "/docs/linux/man/3-llapi_changelog_clear/"
description: "llapi_changelog_clear – Clear changelog records for a changelog consumer"
---

<p>llapi_changelog_clear – Clear changelog records for a changelog consumer</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lustre/lustreapi.h&gt;
int llapi_changelog_clear(const char *mdtname, const char *idstr,
                          long long endrec);</code></pre><h2>DESCRIPTION</h2>
<p>The function <b>llapi_changelog_clear()</b> indicates that changelog records previous to <i>endrec</i> are no longer of interest to a particular consumer <i>idstr</i> , potentially allowing the MDT <i>mdtname</i> (e.g: &quot;lustrefs-MDT0000&quot;) to free up disk space by freeing old records if no other changelog consumers still need to process them.</p>
<p>An <i>endrec</i> of 0 indicates the current last record.</p>
<p>Changelog consumers must be registered on the MDT node using: <br/> <b>lctl --device </b><i>MDT_NAME</i><b> changelog_register</b></p> <h2>RETURN VALUES</h2>
<p>Return the file descriptor on success or a negative errno value on failure.</p> <h2>ERRORS</h2>
<dl> 
<dt><small>-EINVAL</small></dt> 
<dd>One or more invalid arguments are given.</dd> 
<dt><small>-ENOENT</small></dt> 
<dd>MDT's changelog char device or changelog user not found.</dd> 
<dt><small>-ENOPERM</small></dt> 
<dd>Not enough permissions to open the changelog char device. By default, the device is only accessible to the root user.</dd>
</dl> <h2>EXAMPLE</h2>
<p>To clear the changelog for a specific consumer ID:</p>
<pre>        char *mdtname = &quot;testfs-MDT0000&quot;;
        char *idstr = &quot;cl2-dirwatch&quot;;
        long long end_record = 12345678;
        rc = llapi_changelog_clear(mdtname, idstr, end_record);
</pre> <h2>AVAILABILITY</h2>
<p><b>llapi_changelog_clear()</b> is part of the <b>lustre</b>(7) user application interface library since release 2.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>lfs-changelog_clear</b>(1), <b>llapi_changelog_get_fd</b>(3), <b>llapi_changelog_in_buf</b>(3), <b>llapi_changelog_recv</b>(3), <b>llapi_changelog_start</b>(3), <b>llapi_changelog_start_user</b>(3), <b>lustreapi</b>(7), <b>lctl-changelog_register</b>(8)</p>
