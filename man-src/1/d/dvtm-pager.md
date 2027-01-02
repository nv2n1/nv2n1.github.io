---
title: "dvtm-pager(1)"
name: "dvtm-pager"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dvtm-pager/"
description: "dvtm-pager – select appropriate pager for dvtm"
---

<p><code>dvtm-pager</code> – select appropriate pager for dvtm</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>dvtm-pager</code></td> <td>ARGS...</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>dvtm-pager</code> is an utility used by the dvtm(1) terminal multiplexer to display its scrollback history using a suitable pager.</p>
<p>The invoked pager is expected to display the data sent to its standard input. The data stream might contain ANSI color escape sequence. All command line arguments are forwarded verbatim. dvtm(1) uses this to adjust the initial view port by passing <b>+n</b>, meaning the start of line <b>n</b> should be displayed.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p><code>dvtm-pager</code> will try to find the preferred pager by checking these variables in order:</p>
<dl> 
<dt><code>DVTM_PAGER</code></dt> 
<dd>Permitting to invoke a pager specific to dvtm, or set particular flags such as <code>-R</code> for <a href="/docs/linux/man/1-less/">less</a>(1).</dd> 
<dt><code>PAGER</code></dt> 
<dd>Falling back to the default pager.</dd>
</dl>
<p>If none of these variables are set, <a href="/docs/linux/man/1-less/">less</a>(1) is used.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-less/">less</a>(1), dvtm(1), dvtm-editor(1)</p> <h2>AUTHOR</h2>
<p>dvtm is written by Marc André Tanner &lt;<a href="mailto:mat">mat</a> <a href="mailto:at">at</a> <a href="mailto:brain-dump.org">brain-dump.org</a>&gt;</p>
