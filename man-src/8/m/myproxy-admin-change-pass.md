---
title: "myproxy-admin-change-pass(8)"
name: "myproxy-admin-change-pass"
section: "8"
letter: "m"
url: "/docs/linux/man/8-myproxy-admin-change-pass/"
description: "myproxy-admin-change-pass – change credential passphrase"
---

<p>myproxy-admin-change-pass – change credential passphrase</p> <h2>SYNOPSIS</h2>
<pre><code>myproxy-admin-change-pass [ options ]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>myproxy-admin-change-pass</b> command changes the passphrase used to encrypt a credential in the MyProxy repository. The command first prompts for the current passphrase for the credential, then prompts twice for the new passphrase. If an empty passphrase is given, the credential will not be encrypted. It accesses the repository directly and must be run on the machine where the <b><a href="/docs/linux/man/8-myproxy-server/">myproxy-server</a></b>(8) is installed from the account that owns the repository.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Displays command usage text and exits.</dd> 
<dt><b>-u</b></dt> 
<dd>Displays command usage text and exits.</dd> 
<dt><b>-s</b><i> dir</i></dt> 
<dd>Specifies the location of the credential storage directory. The directory must be accessible only by the user running the <b>myproxy-server</b> process for security reasons. Default: /var/lib/myproxy or /var/myproxy or $GLOBUS_LOCATION/var/myproxy</dd> 
<dt><b>-l</b><i> username</i></dt> 
<dd>Specifies the MyProxy account under which the credential should be stored.</dd> 
<dt><b>-k</b><i> name</i></dt> 
<dd>Specifies the credential name.</dd> 
<dt><b>-S, --stdin_pass</b></dt> 
<dd>By default, the command prompts for a passphrase and reads the passphrase from the active tty. When running the command non-interactively, there may be no associated tty. Specifying this option tells the command to read passphrases from standard input without prompts or confirmation.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>0 on success, &gt;0 on error</p> <h2>AUTHORS</h2>
<p>See <b>http://grid.ncsa.illinois.edu/myproxy/about</b> for the list of MyProxy authors.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-myproxy-change-pass-phrase/">myproxy-change-pass-phrase</a></b>(1), <b><a href="/docs/linux/man/1-myproxy-destroy/">myproxy-destroy</a></b>(1), <b><a href="/docs/linux/man/1-myproxy-info/">myproxy-info</a></b>(1), <b><a href="/docs/linux/man/1-myproxy-init/">myproxy-init</a></b>(1), <b><a href="/docs/linux/man/1-myproxy-logon/">myproxy-logon</a></b>(1), <b><a href="/docs/linux/man/1-myproxy-retrieve/">myproxy-retrieve</a></b>(1), <b><a href="/docs/linux/man/1-myproxy-store/">myproxy-store</a></b>(1), <b><a href="/docs/linux/man/5-myproxy-server-config/">myproxy-server.config</a></b>(5), <b><a href="/docs/linux/man/8-myproxy-admin-adduser/">myproxy-admin-adduser</a></b>(8), <b><a href="/docs/linux/man/8-myproxy-admin-load-credential/">myproxy-admin-load-credential</a></b>(8), <b><a href="/docs/linux/man/8-myproxy-admin-query/">myproxy-admin-query</a></b>(8), <b><a href="/docs/linux/man/8-myproxy-server/">myproxy-server</a></b>(8)</p>
