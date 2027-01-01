---
title: "pmiSetVolumeSize(3)"
name: "pmisetvolumesize"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmisetvolumesize/"
description: "pmiSetVolumeSize – configure automatic data volume rotation for a LOGIMPORT archive"
---

<p><b>pmiSetVolumeSize</b> - configure automatic data volume rotation for a LOGIMPORT archive</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b> <br/> #include &lt;pcp/import.h&gt;</p>
<p>int pmiSetVolumeSize(size_t <i>max_bytes</i>, void (*<i>on_rotate</i>)(const char *));</p>
<p>cc ... -lpcp_import -lpcp</p> <h2>DESCRIPTION</h2>
<p>As part of the Performance Co-Pilot Log Import API (see <b><a href="/docs/linux/man/3-logimport/">LOGIMPORT</a></b>(3)), <b>pmiSetVolumeSize</b> configures automatic data volume rotation for the archive associated with the current context.</p>
<p>After each successful call to <b>pmiHighResWrite</b>(3) or <b><a href="/docs/linux/man/3-pmiwrite/">pmiWrite</a></b>(3), if the current data volume file size meets or exceeds <i>max_bytes</i>, the library closes the current data volume, opens the next numbered volume, and writes a new volume label. Volume files are named <i>archive</i><b>.0</b><i>,</i> <i>archive</i><b>.1</b><i>,</i> and so on, where <i>archive</i> is the base path given to <b><a href="/docs/linux/man/3-pmistart/">pmiStart</a></b>(3). The <i>.meta</i> and <i>.index</i> files are shared across all volumes and remain open throughout.</p>
<p>If <i>on_rotate</i> is not NULL, it is called immediately after the old volume is closed and before the function returns. The single argument is the full path of the just-closed volume file (e.g. <i>myarchive.0</i>). The caller may use this callback to compress the completed volume or perform any other post-rotation work. The callback is invoked synchronously; long-running operations should be deferred to a child process.</p>
<p>Passing <i>max_bytes</i> as zero disables volume rotation (the default).</p>
<p><b>pmiSetVolumeSize</b> interacts with the existing <b>PCP_LOGIMPORT_MAXLOGSZ</b> environment variable: both mechanisms trigger <b>newvolume</b>() independently, so if both are active the smaller threshold governs.</p> <h2>EXAMPLE</h2>
<p>The following fragment opens a PCP archive, configures 100 MB volume rotation, and compresses each completed volume:</p>

<pre><b>static void</b>
<b>on_vol(const char *path)</b>
<b>{</b>
<b>    char cmd[MAXPATHLEN + 32];</b>
<b>    pmsprintf(cmd, sizeof(cmd), &quot;xz %s &amp;&quot;, path);</b>
<b>    system(cmd);</b>
<b>}</b>
<b>pmiStart(&quot;myarchive&quot;, 0);</b>
<b>pmiSetVolumeSize(100 * 1024 * 1024, on_vol);</b>
</pre> <h2>DIAGNOSTICS</h2>
<p><b>pmiSetVolumeSize</b> returns zero on success. If there is no current context, <b>PM_ERR_NOCONTEXT</b> is returned. If <i>max_bytes</i> is greater than zero but does not exceed the on-disk label size for the configured archive version (124 bytes for v2, 800 bytes for v3), <b>PM_ERR_CONV</b> is returned. A threshold at or below the label size would cause the new volume's label to immediately exceed the threshold on every write, triggering a rotation cascade.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-logimport/">LOGIMPORT</a></b>(3), <b><a href="/docs/linux/man/3-pmiend/">pmiEnd</a></b>(3), <b><a href="/docs/linux/man/3-pmierrstr/">pmiErrStr</a></b>(3), <b>pmiHighResWrite</b>(3), <b><a href="/docs/linux/man/3-pmistart/">pmiStart</a></b>(3), <b><a href="/docs/linux/man/3-pmiwrite/">pmiWrite</a></b>(3) and <b><a href="/docs/linux/man/1-pmlogcheck/">pmlogcheck</a></b>(1).</p>
