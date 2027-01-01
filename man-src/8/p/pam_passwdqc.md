---
title: "pam_passwdqc(8)"
name: "pam_passwdqc"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pam_passwdqc/"
description: "pam_passwdqc – Password quality-control PAM module"
---

<p><code>pam_passwdqc</code> – Password quality-control PAM module</p> <h2>SYNOPSIS</h2>
<pre><code>[service-name] module-type control-flag pam_passwdqc [options]</code></pre><h2>DESCRIPTION</h2>
<p>The <code>pam_passwdqc</code> module is a simple password strength checking module for PAM. In addition to checking regular passwords, it offers support for passphrases and can provide randomly generated ones.</p>
<p>The <code>pam_passwdqc</code> module provides functionality for only one PAM management group: password changing. In terms of the <var>module-type</var> parameter, this is the “<code>password</code>” feature.</p>
<p>The <code>pam_chauthtok</code>() service function may ask the user for a new password, and verify that it meets certain minimum standards. If the chosen password is unsatisfactory, the service function returns <code>PAM_AUTHTOK_ERR</code>.</p>
<p>The set of options that may be passed to the module is exactly the same as the set of options that may be specified in the configuration file (suggested location /etc/passwdqc.conf, to be specified in the <code>config=/etc/passwdqc.conf</code> option). These options are described in <a href="/docs/linux/man/5-passwdqc-conf/">passwdqc.conf</a>(5).</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-pam-conf/">pam.conf</a>(5), <a href="/docs/linux/man/5-passwdqc-conf/">passwdqc.conf</a>(5), <a href="/docs/linux/man/8-pam/">pam</a>(8).</p>
<p>https://www.openwall.com/passwdqc/</p> <h2>AUTHORS</h2>
<p>The <code>pam_passwdqc</code> module was written for Openwall GNU/*/Linux by Solar Designer ⟨solar at openwall.com⟩. This manual page was written for the FreeBSD Project by ThinkSec AS and NAI Labs, the Security Research Division of Network Associates, Inc. under DARPA/SPAWAR contract N66001-01-C-8035 (“CBOSS”), as part of the DARPA CHATS research program. It has since been revised, most importantly to refer to <a href="/docs/linux/man/5-passwdqc-conf/">passwdqc.conf</a>(5) instead of describing the options right on this page.</p>
