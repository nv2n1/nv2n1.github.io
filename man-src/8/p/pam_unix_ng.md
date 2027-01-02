---
title: "pam_unix_ng(8)"
name: "pam_unix_ng"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pam_unix_ng/"
description: "pam_unix_ng – PAM module for traditional password authentication"
---

<p>pam_unix_ng – PAM module for traditional password authentication</p> <h2>SYNOPSIS</h2>
<pre><code>pam_unix_ng.so [...]</code></pre><h2>DESCRIPTION</h2>
<p>This is a standard UNIX authentication PAM module which delegates tasks requiring access to /etc/shadow to <b>pwaccessd</b>(8), which allows one to use this module in environments without setuid binaries. If pwaccessd is not running, it tries at first to start it via D-Bus. If this fails, it tries to read the local files as fallback itself.</p> <h2>OPTIONS</h2>
<p>debug</p>
<p>Print debug information via <b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3).</p>
<p>quiet</p>
<p>Avoid all messages except errors.</p>
<p>nullok</p>
<p>The default action of this module is to not permit the user access to a service if their official password is blank. The <b>nullok</b> argument overrides this default.</p><p>If the application sets the <i>PAM_DISALLOW_NULL_AUTHTOK</i> flag, <b>nullok</b> is ignored in the auth module type.</p> <p>try_first_pass</p>
<p>The module first attempts to use the password from the previously stacked modules to see if it is also suitable for this module before prompting the user to enter their password again.</p>
<p>use_first_pass</p>
<p>The module only attempts to use the password from the previously stacked modules and never prompts the user for input. If no password is available or the password does not match, the user is denied access.</p>
<p>use_authtok</p>
<p>When a password is changed, the module will set the new password to the one provided by a previously stacked <b>password</b> module.</p>
<p>authtok_type=type</p>
<p>The default action is for the module to use the following prompts when requesting passwords: &quot;New UNIX password: &quot; and &quot;Retype UNIX password: &quot;. The example word <i>UNIX</i> can be replaced with this option, by default it is empty.</p>
<p>minlen=&lt;number&gt;</p>
<p>Minimal length of new password. The default is 8 characters.</p>
<p>crypt_prefix=&lt;prefix&gt;</p>
<p>Prefix of the hash algorithm to use. See <b><a href="/docs/linux/man/5-crypt/">crypt</a></b>(5) for valid values.</p>
<p>crypt_count=&lt;number&gt;</p>
<p>This option controls the processing cost of the hash. See <b><a href="/docs/linux/man/5-crypt/">crypt</a></b>(5) for valid values.</p>
<p>fail_delay=&lt;milliseconds&gt;</p>
<p>The module requests by default a delay of 2000 milliseconds should the authentication as a whole fail. This argument can be used to adjust the delay or disable it (fail_delay=0).</p> <h2>MODULE TYPES PROVIDED</h2>
<p>All module types (<b>account</b>, <b>auth</b>, <b>password</b>, <b>session</b>) are provided.</p> <h2>RETURN VALUES</h2>
<p>PAM_SUCCESS</p>
<p>Everything was successful.</p>
<p>PAM_SERVICE_ERR</p>
<p>Internal service module error.</p>
<p>PAM_USER_UNKNOWN</p>
<p>User not known.</p>
<p>PAM_IGNORE</p>
<p>Returned by service types which do nothing.</p> <h2>NOTES</h2>
<p>The <b><a href="/docs/linux/man/5-shadow/">shadow</a></b>(5) Minimum Password Age field (sp_min) get's ignored if <b>pam_unix_ng.so</b> cannot connect with <b>pwaccessd</b>(8).</p> <h2>EXAMPLES</h2>
<p>An example for a full /etc/pam.d/login:</p>
 <pre>	account   required   pam_unix_ng.so
	auth      required   pam_unix_ng.so
	password  requisite  pam_pwquality.so
	password  requisite  pam_pwhistory.so use_authtok
	password  required   pam_unix_ng.so   use_authtok
	session   optional   pam_wtmpdb.so
	session   optional   pam_lastlog2.so
	session   required   pam_unix_ng.so
      </pre> <p>In this case <b><a href="/docs/linux/man/1-login/">login</a></b>(1) verifies the password and that the account is not expired, logs login and logout time to <b>syslog</b>(8) and makes sure, that the password has some kind of quality and the last 10 passwords cannot be reused.</p> <h2>SEE ALSO</h2>
<p><b>pwaccessd</b>(8), <b><a href="/docs/linux/man/5-pam-conf/">pam.conf</a></b>(5), <b><a href="/docs/linux/man/5-pam-d/">pam.d</a></b>(5), <b><a href="/docs/linux/man/8-pam/">pam</a></b>(8)</p> <h2>AUTHOR</h2>
<p>pam_unix_ng was written by Thorsten Kukuk &lt;kukuk@suse.com&gt;.</p>
