---
title: "calife(1)"
name: "calife"
section: "1"
letter: "c"
url: "/docs/linux/man/1-calife/"
description: "calife – becomes root (or another user) legally."
---

<p><code>calife</code> – becomes root (or another user) legally.</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>calife</code></td> <td>[<var>-</var>] [<var>login</var>] <p>or</p> </td> </tr>
</table><table> <tr> <td><code>...</code></td> <td>[<var>-</var>] [<var>login</var>] for some sites (check with your administrator).</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>Calife</code> requests <var>user's own</var> password for becoming <var>login</var> (or <var>root</var>, if no login is provided), and switches to that user and group ID after verifying proper rights to do so. A shell is then executed. If <code>calife</code> is executed by root, no password is requested and a shell with the appropriate user ID is executed.</p>
<p>The invoked shell is the user's own except when a shell is specified in the configuration file <code>calife.auth</code>.</p>
<p>If <code>``-''</code> is specified on the command line, user's profile files are read as if it was a login shell.</p>
<p>This is <code>not</code> the traditional behavior of <code>su</code>.</p>
<p>Only users specified in <code>calife.auth</code> can use <code>calife</code> to become another one with this method.</p>
<p>You can specify in the <code>calife.auth</code> file the list of logins allowed for users when using <code>calife</code>. See calife.auth(5) for more details.</p>
<p><code>calife.auth</code> is installed as <var>/etc/calife.auth</var>.</p> <h2>FILES</h2>
<dl> 
<dt>/etc/calife.auth</dt> 
<dd>List of users authorized to use <code>calife</code> and the users they can become.</dd> 
<dt>/etc/calife.out</dt> 
<dd>This script is executed just after getting out of <code>calife</code>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-su/">su</a>(1), calife.auth(5), <a href="/docs/linux/man/5-group/">group</a>(5), <a href="/docs/linux/man/7-environ/">environ</a>(7)</p> <h2>ENVIRONMENT</h2>
<p>The original environment is kept. This is <code>not</code> a security problem as you have to be yourself at login (i.e. it does not have the same security implications as in <a href="/docs/linux/man/1-su/">su</a>(1) ).</p>
<p>Environment variables used by <code>calife</code>:</p>
<dl> 
<dt><code>HOME</code></dt> 
<dd>Default home directory of real user ID.</dd> 
<dt><code>PATH</code></dt> 
<dd>Default search path of real user ID unless modified as specified above.</dd> 
<dt><code>TERM</code></dt> 
<dd>Provides terminal type which may be retained for the substituted user ID.</dd> 
<dt><code>USER</code></dt> 
<dd>The user ID is always the effective ID (the target user ID) after an <code>su</code> unless the user ID is 0 (root).</dd>
</dl> <h2>BUGS</h2>
<p>The MD5-based <a href="/docs/linux/man/3-crypt/">crypt</a>(3) function is slower and probably stronger than the DES-based one but it is usable only among FreeBSD 2.0+ systems.</p> <h2>HISTORY</h2>
<p>A <code>calife</code> command appeared in DG/UX, written for Antenne 2 in 1991. It has evolved considerably since this period with more OS support, user lists handling and improved logging.</p>
<p>PAM support was introduced in 2005 to port it to MacOS X variants (Panther and up).</p> <h2>AUTHOR</h2>
<p>Ollivier Robert &lt;roberto@keltia.freenix.fr&gt;</p>
