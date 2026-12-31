---
title: "mod-active(8)"
name: "mod-active"
section: "8"
letter: "m"
url: "/docs/linux/man/8-mod-active/"
description: "mod-active – Batch processing of newsgroups creation and removal commands"
---

<p>mod-active – Batch processing of newsgroups creation and removal commands</p> <h2>SYNOPSIS</h2>
<pre><code>mod-active [ctlinnd-command-file ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>mod-active</b> is a Perl script that updates the <i>active</i> file based on its input lines of <b>ctlinnd</b> &quot;newgroup&quot;, &quot;rmgroup&quot; and &quot;changegroup&quot; commands. It pauses the server briefly while the existing <i>active</i> file is read and rewritten, which not only keeps <b>innd</b> from updating the <i>active</i> file but also locks against other instances of <b>mod-active</b>.</p>
<p>The script must be run as the news user.</p>
<p>The input to <b>mod-active</b> can come either from one or more <i>ctlinnd-command-file</i> files named on the command line, or from the standard input. Typically its input is the output from the <b>docheckgroups</b> or <b>actsync</b> commands. Every line which contains the string &quot;ctlinnd newgroup&quot;, &quot;ctlinnd rmgroup&quot;, or &quot;ctlinnd changegroup&quot;, optionally preceded by whitespace and/or the path to <b>ctlinnd</b>, is noted for the update. Redundant commands, such as a newgroup directive for a group that already exists, are silently ignored. All other lines in the input are also silently ignored. After the new <i>active</i> file has been generated, the existing one is renamed to <i>active.old</i> and the new one is moved into place. The script then displays the differences between the two files. Any groups that were added to the <i>active</i> file are also added to the <i>active.times</i> file with the string &quot;checkgroups-update&quot;.</p>
<p>Please note that no syntax checking is performed on group names by <b>mod-active</b>.</p> <h2>BUGS</h2>
<p>Though <b>innd</b> is paused while <b>mod-active</b> works, it is not inconceivable that there could be a conflict if something else tries to update the <i>active</i> file during the relatively short time that <b>mod-active</b> is working. The two most realistic ways for this to happen are either by an administrator concurrently doing a manual <b>ctlinnd</b> command, or by <b>innd</b> receiving a control message, then <b>mod-active</b> pausing the server, then the control message handler script that <b>innd</b> forked running its own <b>ctlinnd</b> command while <b>mod-active</b> is working. Note that such scenarios are <i>very</i> unlikely to happen.</p> <h2>HISTORY</h2>
<p>Written by David C Lawrence &lt;tale@isc.org&gt; for InterNetNews. Converted to POD by Julien Elie.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-active/">active</a>(5), <a href="/docs/linux/man/5-active-times/">active.times</a>(5), <a href="/docs/linux/man/8-actsync/">actsync</a>(8), <a href="/docs/linux/man/8-ctlinnd/">ctlinnd</a>(8), <a href="/docs/linux/man/8-docheckgroups/">docheckgroups</a>(8), <a href="/docs/linux/man/8-innd/">innd</a>(8).</p>
