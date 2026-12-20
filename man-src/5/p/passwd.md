---
title: "passwd(5)"
name: "passwd"
section: "5"
letter: "p"
url: "/docs/linux/man/5-passwd/"
description: "passwd – the password file"
---

<p>passwd &#8211; the password file</p> <h2>DESCRIPTION</h2>
<p>/etc/passwd contains one line for each user account, with seven fields delimited by colons (&#8220;:&#8221;). These fields are:</p>

<p>&#8226;login name</p>

<p>&#8226;optional encrypted password</p>

<p>&#8226;numerical user ID</p>

<p>&#8226;numerical group ID</p>

<p>&#8226;user name or comment field</p>

<p>&#8226;user home directory</p>

<p>&#8226;optional user command interpreter</p>
<p>If the <i>password</i> field is a lower-case &#8220;x&#8221;, then the encrypted password is actually stored in the <b><a href="/docs/linux/man/5-shadow/">shadow</a></b>(5) file instead; there <i>must</i> be a corresponding line in the /etc/shadow file, or else the user account is invalid.</p>
<p>The encrypted <i>password</i> field may be empty, in which case no password is required to authenticate as the specified login name. However, some applications which read the /etc/passwd file may decide not to permit <i>any</i> access at all if the <i>password</i> field is blank.</p>
<p>A <i>password</i> field which starts with an exclamation mark means that the password is locked. The remaining characters on the line represent the <i>password</i> field before the password was locked.</p>
<p>Refer to <b><a href="/docs/linux/man/3-crypt/">crypt</a></b>(3) for details on how this string is interpreted.</p>
<p>If the password field contains some string that is not a valid result of <b><a href="/docs/linux/man/3-crypt/">crypt</a></b>(3), for instance ! or *, the user will not be able to use a unix password to log in (but the user may log in the system by other means).</p>
<p>The comment field, also known as the gecos field, is used by various system utilities, such as <b><a href="/docs/linux/man/1-finger/">finger</a></b>(1). The use of an ampersand here will be replaced by the capitalised login name when the field is used or displayed by such system utilities.</p>
<p>The home directory field provides the name of the initial working directory. The <b>login</b> program uses this information to set the value of the <b>$HOME</b> environmental variable.</p>
<p>The command interpreter field provides the name of the user's command language interpreter, or the name of the initial program to execute. The <b>login</b> program uses this information to set the value of the <b>$SHELL</b> environmental variable. If this field is empty, it defaults to the value /bin/sh.</p> <h2>FILES</h2>
<p>/etc/passwd</p>
<p>User account information.</p>
<p>/etc/shadow</p>
<p>Optional encrypted password file.</p>
<p>/etc/passwd-</p>
<p>Backup file for /etc/passwd.
<p>Note that this file is used by the tools of the shadow toolsuite, but not by all user and password management tools.</p>
</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-crypt/">crypt</a></b>(3), <b><a href="/docs/linux/man/1-getent/">getent</a></b>(1), <b><a href="/docs/linux/man/3-getpwnam/">getpwnam</a></b>(3), <b><a href="/docs/linux/man/1-login/">login</a></b>(1), <b><a href="/docs/linux/man/1-passwd/">passwd</a></b>(1), <b><a href="/docs/linux/man/8-pwck/">pwck</a></b>(8), <b><a href="/docs/linux/man/8-pwconv/">pwconv</a></b>(8), <b><a href="/docs/linux/man/8-pwunconv/">pwunconv</a></b>(8), <b><a href="/docs/linux/man/5-shadow/">shadow</a></b>(5), <b><a href="/docs/linux/man/1-su/">su</a></b>(1), <b><a href="/docs/linux/man/8-sulogin/">sulogin</a></b>(8).</p>
