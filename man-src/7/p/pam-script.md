---
title: "pam-script(7)"
name: "pam-script"
section: "7"
letter: "p"
url: "/docs/linux/man/7-pam-script/"
description: "pam-script – a PAM module that can invoke scripts within the PAM stack."
---

<p>pam-script – a PAM module that can invoke scripts within the PAM stack.</p>
 <h2>SYNOPSIS</h2>
<pre><code>pam-script.so [onerr=(success|fail)][dir=/some/path/]</code></pre><h2>DESCRIPTION</h2>
<p><b>pam-script</b> allows you to execute scripts during authorization, passwd changes, and on session opening or closing.</p>

<p>Such scripts can perform necessary tasks or influence the outcome of the PAM stack. For example, if the following entry was included in <i>pam.conf</i> <br/> sshd	auth	required	pam_script</p>
<p>then if the script, <i>pam_script_auth</i>, exits with a non-zero value this would cause the user to be denied SSH access to the machine.</p>
 <h2>OPTIONS</h2>
<p>A summary of options is included below.</p>
<dl> 
<dt><b>onerr=(success|fail)</b></dt> 
<dd>the default behavior if the module can not find or execute the script. The default is to fail if the option is not given.</dd> 
<dt><b>dir=/some/path/</b></dt> 
<dd>where to find the pam-scripts to invoke for each of the various module-types as described below. The default is dir=/usr/share/libpam-script if not given. <p>List of scripts</p> </dd> 
<dt><b>pam_script_auth</b></dt> 
<dd>Executed under <i>auth</i> which handles the authentication stage of establishing the user via some challenge-response (i.e. username/password)</dd> 
<dt><b>pam_script_acct</b></dt> 
<dd>invoked under <i>account</i> module-type for non-authentication based account management.</dd> 
<dt><b>pam_script_passwd</b></dt> 
<dd>invoked under <i>passwd</i> for changing the password tokens.</dd> 
<dt><b>pam_script_ses_open</b></dt> 
<dd>invoked when a <i>session</i> is first opened.</dd> 
<dt><b>pam_script_ses_close</b></dt> 
<dd>run after a <i>session</i> is first closed. <p>All the scripts will be passed several environment variables: PAM_USER, PAM_RUSER, PAM_RHOST, PAM_SERVICE, PAM_AUTHTOK, PAM_TTY, and PAM_TYPE referring to the module-type. The pam_script.so arguments in the pam.conf will be passed on the command line, which can be used to modify the script behavior.</p>  </dd>
</dl> <h2>FILES</h2>
<p><b>/usr/lib/aarch64-linux-gnu/security/pam_script.so</b> - the PAM module <br/> <b>/usr/share/libpam-script</b> - where the scripts should be placed by default</p>
 <h2>VERSION</h2>
<p>pam-script 1.1.8</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-pam/">PAM</a></b>(7) and the PAM &quot;The System Administrators' Guide&quot;</p> <h2>AUTHOR</h2>
<pre>pam-script was written by Jeroen Nijhof &lt;jeroen@jeroennijhof.nl&gt;
with some additions and modifications by R.K. Owen, Ph.D. &lt;rkowen@nersc.gov&gt;.</pre>
<pre>This manual page was written by R.K. Owen &lt;rkowen@nersc.gov&gt;,
for the Debian project (but may be used by others).</pre>
