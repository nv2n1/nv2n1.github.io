---
title: "pam_matrix(8)"
name: "pam_matrix"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pam_matrix/"
description: "pam_matrix – A PAM test module to retrieve module-specific PAM items"
---

<p>pam_matrix – A PAM test module to retrieve module-specific PAM items</p> <h2>SYNOPSIS</h2>
<pre><code>pam_matrix.so [...]</code></pre><h2>DESCRIPTION</h2>
<p>Testing PAM application often requires to set up an authentication backend with as little effort as possible. The <b>pam_matrix</b> module allows one to authenticate against a key-value text file, provided by an option or with an environment variable.</p> <h2>IMPORTANT</h2>
<p>pam_matrix is a <b>test tool</b>. It should be considered completely insecure and never used outside test environments! As you’ll see when reading description of the options and actions, many of them don’t make any sense in the real world and were added just to make tests possible.</p> <h2>PASSWORD DATABASE</h2>
<p>The pam_matrix module authenticates user against a plain-text CSV file. The format of the file is as follows:</p>
 <pre>username:password:allowed_service</pre> <p>Example: User bob allowed to authenticate with the service sshd</p>
 <pre>bob:secret:sshd</pre> <h2>OPTIONS</h2>
<p>•<b>passdb=/path/to/file</b> - the patch to the password database. If the database is not provided with this module option, pam_matrix.so reads the PAM_MATRIX_PASSWD environment variable and tries to load the file from there. If that fails as well, PAM_AUTHINFO_UNAVAIL is returned.</p>

<p>•<b>echo</b> - if this option is provided, pam_matrix.so will ask for password using PAM_PROMPT_ECHO_ON, that is, the password will be echoed back to user. This option was added to make it possible to test conversation functions better.</p>

<p>•<b>verbose</b> - if this option is provided, pam_matrix.so will display a PAM_TEXT_INFO message when authentication succeeds and a PAM_ERROR_MSG when authentication fails. This option was added to make it possible to test conversation functions better.</p> <h2>MODULE TYPES PROVIDED</h2>
<p>All module types (<b>account</b>, <b>auth</b>, <b>password</b> and <b>session</b>) are supported.</p>
<p>The <b>auth</b> module searches for the user in the passdb file and compares the provided password with the one in the passdb file.</p>
<p>The <b>password</b> module is able to update the password in the passdb file.</p>
<p>The <b>access</b> module compares the service name the PAM conversation was invoked with the allowed service for the user as set in the passdb file.</p>
<p>The <b>session</b> module sets the HOMEDIR PAM environment variable to &quot;/home/%u&quot; where %u stands for the user who opens the session. The variable is unset on session close.</p> <h2>EXAMPLE</h2> <pre>auth        required    pam_matrix.so passdb=/tmp/passdb verbose
account     required    pam_matrix.so passdb=/tmp/passdb verbose
password    required    pam_matrix.so passdb=/tmp/passdb verbose
session     required    pam_matrix.so passdb=/tmp/passdb verbose</pre>
