---
title: "csp_scp_keep_mode(1)"
name: "csp_scp_keep_mode"
section: "1"
letter: "c"
url: "/docs/linux/man/1-csp_scp_keep_mode/"
description: "csp_helper – A collection of caspar helper scripts"
---

<p>csp_helper – A collection of caspar helper scripts</p> <h2>SYNOPSIS</h2>
<pre><code>csp_install dir (directory) file (file)
csp_mkdircp dir (directory) file (file)
csp_scp_keep_mode h ([user@]host) dir (directory) file (file)
csp_sucp h ([user@]host) dir (directory) file (file)</code></pre><h2>DESCRIPTION</h2><p>The scripts <b>csp_install</b>, <b>csp_mkdircp</b>, <b>csp_scp_keep_mode</b> and <b>csp_sucp</b> are helpers for <b>caspar(7)</b>. These scripts typically are not invoked directly, but via a Makefile which uses <b>caspar</b>. See the notes on csp_PUSH in <b>caspar(7)</b> for information on how to link <b>csp_install</b>, <b>csp_scp_keep_mode</b> and <b>csp_sucp</b> to <b>caspar</b>.</p> <h2>install DESCRIPTION</h2><p><b>csp_install</b> creates the required directory (if needed) and installs the file, preserving timestamps. It uses <a href="/docs/linux/man/1-install/">install</a>(1).</p> <h2>install EXAMPLES</h2>
<pre> csp_INSTALL_OPTIONS='--owner=www-data --group=www-data' \
  csp_INSTALL_MODE=ugo=r \
  csp_install /srv/www index.html</pre>

<pre> csp_INSTALL_MODE=u=rwx,go= csp_install /usr/local/sbin mkpasswd</pre>
 <h2>install ENVIRONMENT</h2><p><b>csp_install</b> honors csp_INSTALL_OPTIONS and csp_INSTALL_MODE (default is u=rw,go=r).</p> <h2>mkdircp DESCRIPTION</h2><p><b>csp_mkdircp</b> calls <a href="/docs/linux/man/1-mkdir/">mkdir</a>(1) and <a href="/docs/linux/man/1-cp/">cp</a>(1). <b>csp_mkdircp</b> is used like csp_CP. use <b>csp_mkdircp</b> if you frequently have to bootstrap installation on a fresh system, on which needed directories don't exist yet. <b>csp_mkdircp</b> makes sure the target directory exists before calling <a href="/docs/linux/man/1-cp/">cp</a>(1), by calling mkdir -p first.</p> <h2>scp_keep_mode DESCRIPTION</h2><p><b>csp_scp_keep_mode</b> uses ssh to copy a file to a remote host, keeping its file permission mode. The trick used is a combination of <a href="/docs/linux/man/1-mktemp/">mktemp</a>(1) and <a href="/docs/linux/man/1-mv/">mv</a>(1). Useful if you'd like to be sure a file gets installed e.g. group writable, without fiddling with permission bits on the remote host.</p> <h2>scp_keep_mode EXAMPLE</h2>
<pre>  chmod g+w rc
  csp_scp_keep_mode root@gandalf /etc/uruk rc</pre>
 <h2>scp_keep_mode ENVIRONMENT</h2><p><b>csp_scp_keep_mode</b> honors csp_SSH (&quot;ssh&quot; by default).</p> <h2>sucp DESCRIPTION</h2><p><b>csp_sucp</b> calls <a href="/docs/linux/man/1-tar/">tar</a>(1) from within <a href="/docs/linux/man/1-sudo/">sudo</a>(1) from within <a href="/docs/linux/man/1-ssh/">ssh</a>(1). This allows one to copy files to accounts on hosts one can only reach by calling sudo on the ssh-reachable remote host.</p>
<p>Typically, one wants to install a root-owned file, but one does not want to allow access to the root-account directly from ssh. Typically sudo is used as an extra line of defense.</p>
<p>NB: if your sudo prompts for a password, be sure to have line</p>

<pre>  Defaults !tty_tickets</pre>
<p>in your sudoers file: we first call sudo -v, than we call sudo to write the data. Since we use ssh to get to the host, we'll use a different tty for both sudo calls.</p> <h2>sucp EXAMPLES</h2><p>Some examples:</p>

<pre>  csp_sucp rms@bilbo /etc fstab</pre>

<pre>  csp_sucp monty-python commit/ trailer.txt</pre>
 <h2>AUTHOR</h2><p>Joost van Baal-Ilić</p> <h2>SEE ALSO</h2><p><b>caspar(7)</b> The caspar homepage is at http://mdcc.cx/caspar/ .</p>
