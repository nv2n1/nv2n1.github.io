---
title: "lcp(1)"
name: "lcp"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lcp/"
description: "lcp – Secure remote file copy"
---

<p><code>lcp</code> – Secure remote file copy</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lcp</code></td> <td>[<code>-fvn</code>] [[<var>user</var>@]<var>host1</var>:]<var>file1</var> [[<var>user</var>@]<var>host2</var>:]<var>file2</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>lcp</code> is a program that securely copies files between two hosts on a network. This is intended as a secure replacement for <a href="/docs/linux/man/1-rcp/">rcp</a>(1). Note that both the source and the destination can be on remote machines.</p> <h2>OPTIONS</h2>
<p>Available options:</p>
<dl> 
<dt><code>--help</code></dt> 
<dd>Show summary of options.</dd> 
<dt><code>-f,</code> <code>--force</code></dt> 
<dd>Overwrite existing files.</dd> 
<dt><code>-v,</code> <code>--version</code></dt> 
<dd>Display commands before they are executed.</dd> 
<dt><code>-n,</code> <code>--dry-run</code></dt> 
<dd>Don't execute any commands. Implies -v.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><code>LSFTP_RSH</code></dt> 
<dd>The program to use for the SSH tunnel. If the variable is not set, lcp defaults to using lsh.</dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-lsh@gnu.org&gt;.</p> <h2>AUTHOR</h2>
<p>The lsh program suite is written mainly by Niels Möller &lt;nisse@lysator.liu.se&gt;. This man-page was written for the Debian GNU/Linux system by Charles Fry &lt;debian@frogcircus.org&gt;.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-rcp/">rcp</a>(1), <a href="/docs/linux/man/1-scp/">scp</a>(1), lsftp(1), lsh(1), lshd(8)</p>
