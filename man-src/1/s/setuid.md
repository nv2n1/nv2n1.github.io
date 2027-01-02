---
title: "setuid(1)"
name: "setuid"
section: "1"
letter: "s"
url: "/docs/linux/man/1-setuid/"
description: "setuid – run a command with a different uid."
---

<p>setuid – run a command with a different uid.</p> <h2>SYNOPSIS</h2>
<pre><code>setuid username|uid command [ args ]</code></pre><h2>DESCRIPTION</h2>
<p><i>Setuid</i> changes user id, then executes the specified <i>command</i>. Unlike some versions of <i><a href="/docs/linux/man/1-su/">su</a></i>(1), this program doesn't ever ask for a password when executed with effective uid=root. This program doesn't change the environment; it only changes the uid and then uses <i>execvp()</i> to find the <i>command</i> in the path, and execute it. (If the <i>command</i> is a script, <i>execvp()</i> passes the command name to <b>/bin/sh</b> for processing.)</p>
<p>For example,</p>
<p>setuid <i>some_user</i> $SHELL</p><p>can be used to start a shell running as another user.</p><p><i>Setuid</i> is useful inside scripts that are being run by a setuid-root user — such as a script invoked with <i>super</i>, so that the script can execute some commands using the uid of the original user, instead of root. This allows unsafe commands (such as editors and pagers) to be used in a non-root mode inside a super script. For example, an operator with permission to modify a certain <i>protected_file</i> could use a super command that simply does:</p> <pre>cp protected_file temp_file
setuid $ORIG_USER ${EDITOR:-/bin/vi} temp_file
cp temp_file protected_file</pre><p>(Note: don't use this example directly. If the <i>temp_file</i> can somehow be replaced by another user, as might be the case if it's kept in a temporary directory, there will be a race condition in the time between editing the temporary file and copying it back to the protected file.)</p><h2>AUTHOR</h2>
<p>Will Deich</p>
