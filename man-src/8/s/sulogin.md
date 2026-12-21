---
title: "sulogin(8)"
name: "sulogin"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sulogin/"
description: "sulogin – single-user login"
---

<p>sulogin – single-user login</p> <h2>SYNOPSIS</h2>
<pre><code>sulogin [options] [tty]</code></pre><h2>DESCRIPTION</h2>
<p><b>sulogin</b> is invoked by <b>init</b> when the system goes into single-user mode.</p>
<p>The user is prompted:</p>
<p>Give root password for system maintenance (or type Control-D for normal startup):</p>
<p>If the root account is locked and <b>--force</b> is specified, no password is required.</p>
<p><b>sulogin</b> will be connected to the current terminal, or to the optional <i>tty</i> device that can be specified on the command line (typically <i>/dev/console</i>).</p>
<p>When the user exits from the single-user shell, or presses control-D at the prompt, the system will continue to boot.</p> <h2>OPTIONS</h2>
<p><b>-e</b>, <b>--force</b></p>
<p>If the default method of obtaining the root password from the system via <b><a href="/docs/linux/man/3-getpwnam/">getpwnam</a></b>(3) fails, then examine <i>/etc/passwd</i> and <i>/etc/shadow</i> to get the password. If these files are damaged or nonexistent, or when root account is locked by '!' or '*' at the begin of the password then <b>sulogin</b> will <b>start a root shell without asking for a password</b>.</p><p>Only use the <b>-e</b> option if you are sure the console is physically protected against unauthorized access.</p> <p><b>-p</b>, <b>--login-shell</b></p>
<p>Specifying this option causes <b>sulogin</b> to start the shell process as a login shell.</p>
<p><b>-t</b>, <b>--timeout</b> <i>seconds</i></p>
<p>Specify the maximum amount of time to wait for user input. By default, <b>sulogin</b> will wait forever.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display help text and exit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Display version and exit.</p> <h2>ENVIRONMENT</h2>
<p><b>sulogin</b> looks for the environment variable <b>SUSHELL</b> or <b>sushell</b> to determine what shell to start. If the environment variable is not set, it will try to execute root’s shell from <i>/etc/passwd</i>. If that fails, it will fall back to <i>/bin/sh</i>.</p> <h2>AUTHORS</h2>
<p><b>sulogin</b> was written by Miquel van Smoorenburg for sysvinit and later ported to util-linux by Dave Reisner and Karel Zak.</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>sulogin</b> command is part of the util-linux package which can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>
