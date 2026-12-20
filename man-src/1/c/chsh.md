---
title: "chsh(1)"
name: "chsh"
section: "1"
letter: "c"
url: "/docs/linux/man/1-chsh/"
description: "chsh – change login shell"
---

<p>chsh – change login shell</p> <h2>SYNOPSIS</h2>
<pre><code>chsh [options] [LOGIN]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>chsh</b> command changes the user login shell. This determines the name of the user's initial login command. A normal user may only change the login shell for her own account; the superuser may change the login shell for any account.</p> <h2>OPTIONS</h2>
<p>The options which apply to the <b>chsh</b> command are:</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display help message and exit.</p>
<p><b>-R</b>, <b>--root</b> <i>CHROOT_DIR</i></p>
<p>Apply changes in the <i>CHROOT_DIR</i> directory and use the configuration files from the <i>CHROOT_DIR</i> directory. Only absolute paths are supported. No SELINUX support.</p>
<p><b>-s</b>, <b>--shell</b> <i>SHELL</i></p>
<p>The name of the user's new login shell. Setting this field to blank causes the system to select the default login shell.</p>
<p>If the <b>-s</b> option is not selected, <b>chsh</b> operates in an interactive fashion, prompting the user with the current login shell. Enter the new value to change the shell, or leave the line blank to use the current one. The current shell is displayed between a pair of <i>[ ]</i> marks.</p> <h2>NOTE</h2>
<p>The only restriction placed on the login shell is that the command name must be listed in /etc/shells.</p>
<p>If the invoker is the superuser any value may be added regardless what is defined in the configuration files. An account with a restricted login shell may not change her login shell. For this reason, placing /bin/rsh in /etc/shells is discouraged since accidentally changing to a restricted shell would prevent the user from ever changing her login shell back to its original value.</p> <h2>FILES</h2>
<p>/etc/passwd</p>
<p>User account information.</p>
<p>/etc/shells</p>
<p>List of valid login shells.</p>
<p>/etc/login.defs</p>
<p>Shadow password suite configuration.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-chfn/">chfn</a></b>(1), <b>login.defs</b>(5), <b><a href="/docs/linux/man/5-passwd/">passwd</a></b>(5).</p>
