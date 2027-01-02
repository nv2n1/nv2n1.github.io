---
title: "dvtm-editor(1)"
name: "dvtm-editor"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dvtm-editor/"
description: "dvtm-editor – make a text editor act as a filter"
---

<p><code>dvtm-editor</code> – make a text editor act as a filter</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>dvtm-editor</code></td> <td>ARGS...</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>dvtm-editor</code> is a file buffering utility used by the dvtm(1) terminal multiplexer to implement its copy mode. It reads the standard input and saves it to a temporary file, then opens an editor according to the ENVIRONMENT VARIABLES.</p>
<p>If the invoked editor terminates with a non-zero exit status or the file modification time remains unchanged, <code>dvtm-editor</code> does not output anything. Otherwise, it outputs the content of the modified temporary file to stdout.</p>
<p>All command line arguments are forwarded verbatim. dvtm(1) uses this to adjust the initial view port by passing <b>+n</b>, meaning the start of line <b>n</b> should be displayed.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p><code>dvtm-editor</code> will try to find the user editor by checking these variables in order:</p>
<dl> 
<dt><code>DVTM_EDITOR</code></dt> 
<dd>Permitting to invoke an editor specific to dvtm, or set particular flags.</dd> 
<dt><code>VISUAL</code>, <code>EDITOR</code></dt> 
<dd>Falling back to global defaults: <code>VISUAL</code> and <code>EDITOR</code>.</dd>
</dl>
<p>If no editor is found, <a href="/docs/linux/man/1-vi/">vi</a>(1) is used.</p> <h2>FILES</h2>
<p>The temporary files are created according to the template: /tmp/dvtm-editor.XXXXXX.</p>
<p>/dev/tty is opened to obtain a controlling tty which is used for the standard input/output streams of the invoked editor.</p> <h2>NOTES</h2>
<p>Using vis(1) as editor is particularly convenient because <code>:wq!</code> in visual mode will reduce the file to the currently active selection(s).</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-vi/">vi</a>(1), dvtm(1), dvtm-pager(1)</p> <h2>AUTHOR</h2>
<p>dvtm is written by Marc André Tanner &lt;<a href="mailto:mat">mat</a> <a href="mailto:at">at</a> <a href="mailto:brain-dump.org">brain-dump.org</a>&gt;</p>
