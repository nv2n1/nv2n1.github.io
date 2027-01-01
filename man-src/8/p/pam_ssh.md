---
title: "pam_ssh(8)"
name: "pam_ssh"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pam_ssh/"
description: "pam_ssh – authentication and session management with SSH private keys"
---

<p><code>pam_ssh</code> – authentication and session management with SSH private keys</p> <h2>SYNOPSIS</h2>
<pre><code>[service-name] module-type control-flag pam_ssh [options]</code></pre><h2>DESCRIPTION</h2>
<p>The SSH authentication service module for PAM, <code>pam_ssh</code> provides functionality for two PAM categories: authentication and session management. In terms of the <var>module-type</var> parameter, they are the “<code>auth</code>” and “<code>session</code>” features. It also provides null functions for the remaining categories.</p> <h3>SSH Authentication Module</h3>
<p>The SSH authentication component verifies the identity of a user by prompting the user for a passphrase and verifying that it can decrypt at least one of the user's SSH login (or authentication) keys using that passphrase.</p>
<p>The user's SSH login keys must be either located or symbolically linked into the per-user dedicated folder ~/.ssh/login-keys.d/ in the user's home directory.</p>
<p>The following options may be passed to the authentication module:</p>
<dl> 
<dt><code>debug</code></dt> 
<dd><a href="/docs/linux/man/3-syslog/">syslog</a>(3) debugging information at <code>LOG_DEBUG</code> level.</dd> 
<dt><code>use_first_pass</code></dt> 
<dd>If the authentication module is not the first in the stack, and a previous module obtained the user's password, that password is used to decrypt the user's SSH login keys. If this fails, then the authentication module returns failure without prompting the user for a passphrase.</dd> 
<dt><code>try_first_pass</code></dt> 
<dd>Similar to the <code>use_first_pass</code> option, except that if the previously obtained password fails to decrypt any of the SSH login keys, then the user is prompted for an SSH passphrase.</dd> 
<dt><code>nullok</code></dt> 
<dd>Allow SSH keys with no passphrase.</dd>
</dl>
<p>If neither <code>use_first_pass</code> nor <code>try_first_pass</code> is specified, <code>pam_ssh</code> will unconditionally ask for an SSH passphrase.</p>
<p>The now deprecated name <code>allow_blank_passphrase</code> for <code>nullok</code> is kept for compatibility reasons.</p> <h3>SSH Session Management Module</h3>
<p>The SSH session management component initiates sessions by launching an SSH agent, passing it any user's SSH login keys successfully decrypted during the authentication phase and any additional user SSH session keys successfully decrypted, and sets dedicated environment variables accordingly; the environment variable TMPDIR, which can be set through the pam_tmpdir module for instance, is also honoured by being passed to the SSH agent.</p>
<p>The SSH session management component terminates the session by killing the previously launched SSH agent by sending it a <code>SIGTERM</code>.</p>
<p>The traditional SSH keys ~/.ssh/id_rsa, ~/.ssh/id_dsa, ~/.ssh/id_ecdsa, and ~/.ssh/id_ed25519 are considered as the default SSH session keys. Nonetheless, extra user SSH session keys can be either located or symbolically linked into the per-user dedicated folder ~/.ssh/session-keys.d/ in the user's home directory.</p>
<p>Provided that they have been successfully decrypted, the SSH session management passes to the launched SSH agent first the session SSH keys in lexical order, second the login SSH keys in lexical order, and finally the traditional SSH keys in the reverse order cited above. Since the SSH agent keeps in its memory for each passed key its first position (but its last comment), each SSH key rank can be easily overwritten with an appropriate symbolic link placed in ~/.ssh/session-keys.d/ or ~/.ssh/login-keys.d/; this is especially true for the traditional SSH keys. The involved lexical order is performed against the SSH key file basenames (according to the C/POSIX locale character collation rules). Because actually their basenames are passed as comments, their effective order might be easily checked with an appropriate SSH agent helper as ssh-add(3). As final remark, keep in mind that the SSH agent may place itself SSH keys with protocol 1 before SSH keys with protocol 2.</p>
<p>The following option may be passed to the session management module:</p>
<dl> 
<dt><code>debug</code></dt> 
<dd><a href="/docs/linux/man/3-syslog/">syslog</a>(3) debugging information at <code>LOG_DEBUG</code> level.</dd>
</dl> <h2>INFORMATION LEAKS</h2>
<p>Be careful with the using the <code>try_first_pass</code> option when <code>pam_ssh</code> is the first authentication module because it will then leak information about existing users without login keys: such users will not be asked for a specific SSH passphrase, whereas non-existing users and existing users with login keys will be asked for a passphrase.</p> <h2>FILES</h2>
<dl> 
<dt>~/.ssh/</dt> 
<dd>This directory is the default per-user location for all user-specific SSH configuration and SSH authentication information as expected by SSH and its friends.  </dd> 
<dt>~/.ssh/id_rsa</dt> <dd style="width: auto;"> </dd> 
<dt>~/.ssh/id_dsa</dt> <dd style="width: auto;"> </dd> 
<dt>~/.ssh/id_ecdsa</dt> <dd style="width: auto;"> </dd> 
<dt>~/.ssh/id_ed25519</dt> 
<dd>Contains the traditional private key for authentication. These files contain sensitive data and should be readable by the user but not accessible by others: any traditional private key file that is accessible by others is simply ignored. While the SSH authentication component ignores the traditional private keys, the SSH session management component passes any successfully decrypted traditional key to the launched SSH agent.  </dd> 
<dt>~/.ssh/login-keys.d/</dt> 
<dd>This directory is the dedicated per-user location for files or symbolic links to files that contains SSH private keys considered by the SSH authentication component. <code>pam_ssh</code> ignores any private key file that is accessible by others or that possesses .disabled or .frozen as suffix. Each login key successfully decrypted is passed by the SSH session management component to the launched SSH agent.  </dd> 
<dt>~/.ssh/session-keys.d/</dt> 
<dd>This directory is the dedicated per-user location for files or symbolic links to files that contains (extra) SSH private keys considered only by the SSH session management component. <code>pam_ssh</code> ignores any private key file that is accessible by others or that possesses .disabled or .frozen as suffix. Each session key successfully decrypted is passed to the launched SSH agent.  </dd> 
<dt>/var/log/auth.log</dt> 
<dd>Usual log file for <a href="/docs/linux/man/3-syslog/">syslog</a>(3).  </dd> 
<dt>/usr/share/pam-configs/ssh</dt> 
<dd><code>pam_ssh</code> Debian package supplied authentication profile as managed by <a href="/docs/linux/man/8-pam-auth-update/">pam-auth-update</a>(8).</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-ssh/">ssh</a>(1), <a href="/docs/linux/man/1-ssh-agent/">ssh-agent</a>(1), <a href="/docs/linux/man/1-ssh-add/">ssh-add</a>(1), <a href="/docs/linux/man/1-ssh-keygen/">ssh-keygen</a>(1), <a href="/docs/linux/man/3-syslog/">syslog</a>(3), <a href="/docs/linux/man/5-pam-conf/">pam.conf</a>(5), <a href="/docs/linux/man/5-pam-d/">pam.d</a>(5), <a href="/docs/linux/man/8-pam/">pam</a>(8), <a href="/docs/linux/man/8-pam-auth-update/">pam-auth-update</a>(8), pam_tmp</p> <h2>AUTHORS</h2>
<p>Andrew J. Korty &lt;ajk@iu.edu&gt; wrote <code>pam_ssh</code>. Dag-Erling Smorgrav wrote the original OpenPAM support code. Mark R V Murray wrote the original version of this manual page. Jens Peter Secher introduced the login-key concept. Refreshed for Debian by Jerome Benoit &lt;calculus@rezozer.net&gt;. <code>pam_ssh</code> is currently maintained by Wolfgang Rosenauer.</p>
