---
title: "pam_google_authenticator(8)"
name: "pam_google_authenticator"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pam_google_authenticator/"
description: "pam_google_authenticator – PAM module for Google two-factor authentication"
---

<p>pam_google_authenticator – PAM module for Google two-factor authentication</p> <h2>SYNOPSIS</h2>
<pre><code>pam_google_authenticator.so [secret=file] [authtok_prompt=prompt] [user=username] [no_strict_owner] [allowed_perm=0nnn] [debug] [try_first_pass|use_first_pass|forward_pass] [noskewadj] [no_increment_hotp] [nullok] [echo_verification_code]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>pam_google_authenticator</b> module is designed to protect user authentication with a second factor, either time-based (TOTP) or counter-based (HOTP). Prior logging in, the user will be asked for both its password and a one-time code. Such one-time codes can be generated with the Google Authenticator application, installed on the user's Android device. To respectively generate and verify those one-time codes, a secret key (randomly generated) must be shared between the device on which one-time codes are generated and the system on which this PAM module is enabled.</p>
<p>Depending on its configuration (see <i>options</i> section), this module requires that a secret file is manually set up for each account on the system. This secret file holds the secret key and user-specific options (see <b>google-authenticator</b>(1)). Unless the <b>nullok</b> option is used, authentication tries will be rejected if such secret file doesn't exist. Alternatively, a system administrator may create those secret files on behalf of the users and then communicates to them the secret keys.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>secret=<i>file</i></b></dt> 
<dd>Specify a non-standard file location for the secret file.</dd>
</dl> <p>By default, the PAM module looks for the secret file in the .google_authenticator<i> file within the home of the user</i> <i>logging in.</i> <i>This option overrides this location.</i></p>
<p>The provided location may include the following short-hands:</p>
<dl> 
<dt>•</dt> 
<dd><b>${USER}</b> that will be interpreted as the username.</dd> 
<dt>•</dt> 
<dd><b>${HOME}</b> and <b>~</b> that will be interpreted as the user's home directory.</dd>
</dl> <dl> 
<dt><b>authtok_prompt=<i>prompt</i></b></dt> 
<dd>Override default token prompt.</dd>
</dl> <p>Note that if spaces are present in the provided prompt, the whole argument must be wrapped in square brackets.</p> <dl> 
<dt><b>user=<i>username</i></b></dt> 
<dd>Switch to a hard-coded user prior to doing any file operation.</dd>
</dl>

<dl> 
<dt><b>no_strict_owner</b></dt> 
<dd>Disable the check against the secret file's owner.</dd>
</dl> <p>By default, the secret file must be owned by the user logging in. This option disables this check.</p> <dl> 
<dt><b>allowed_perm=<i>0nnn</i></b></dt> 
<dd>Override checked permissions of the secret file.</dd>
</dl> <p>By default, the secret file must be readable only by its owner (ie. mode <i>0600</i>). This option allows a different mode to be specified for this file.</p> <dl> 
<dt><b>debug</b></dt> 
<dd>Enable more verbose log messages in syslog.</dd>
</dl>

<dl> 
<dt><b>try_first_pass|use_first_pass|forward_pass</b></dt> 
<dd>Stacking options for this PAM module.</dd>
</dl> <p>Because some PAM clients cannot prompt the user for more than just the password, the following stacking options may be used:</p>
<dl> 
<dt>•</dt> 
<dd><b>try_first_pass</b>: before prompting the user for the one-time code, this module first tries the previous stacked module's password in case that satisfies this module as well.</dd> 
<dt>•</dt> 
<dd><b>use_first_pass</b>: force this module to use a previous stacked modules password. With this option, this module will never prompt the user for the one-time code. Thus, if no valid one-time code is available, the user will be denied access.</dd> 
<dt>•</dt> 
<dd><b>forward_pass</b>: query the user for both the system password and the verification code in a single prompt. The system password is then forwarded to the next PAM module, which will have to be configured with either the <b>use_first_pass</b> option, or the <b>try_first_pass</b> option.</dd>
</dl> <dl> 
<dt><b>noskewadj</b></dt> 
<dd>Don't adjust time skew automatically.</dd>
</dl> <p>By default, the PAM module makes an attempt to compensate for time skew between the server and the device on which one-time passcodes are generated. This option disable this behavior.</p>
<p>Note that this option is only relevant for time-based (TOTP) mode.</p> <dl> 
<dt><b>no_increment_hotp</b></dt> 
<dd>Don't increment the counter for failed attempts.</dd>
</dl> <p>In some circonstance, failed passwords still get an OTP prompt. This option disables counter incrementation is such situations.</p>
<p>Note that this option is only relevant for counter-based (HOTP) mode.</p> <dl> 
<dt><b>nullok</b></dt> 
<dd>Allow users to log in without OTP, if they haven't set up OTP yet.</dd>
</dl> <p>During the initial roll-out process, all users may not have created a secret key yet. This option allows them to log in, even if the secret file doesn't exist.</p> <dl> 
<dt><b>echo_verification_code</b></dt> 
<dd>Echo the verification code when it is entered by the user.</dd>
</dl>
 <h2>MODULE TYPE PROVIDED</h2>
<p>Only the <b>auth</b> module type is provided.</p> <h2>RETURN VALUES</h2>
<dl> 
<dt><b>PAM_SUCCESS</b></dt> 
<dd>Either the provided one-time code is correct or is a valid emergency code.</dd>
</dl>

<dl> 
<dt><b>PAM_IGNORE</b></dt> 
<dd>This module is ignored.</dd>
</dl>

<dl> 
<dt><b>PAM_AUTH_ERR</b></dt> 
<dd>The provided one-time code isn't correct and isn't a valid emergency code, or an error was encountered.</dd>
</dl>
 <h2>EXAMPLES</h2>
<p>The following lines may be used to enable this PAM module:</p>
<dl> 
<dt>•</dt> 
<dd>auth required pam_google_authenticator.so no_increment_hotp<b></b> <b># Make sure the counter (for HOTP mode) isn't incremented for failed</b> <b>attempts.</b></dd> 
<dt>•</dt> 
<dd>auth required pam_google_authenticator.so nullok<b> # Allow</b> <b>users to log in if their secret files don't exist</b></dd> 
<dt>•</dt> 
<dd>auth required pam_google_authenticator.so secret=/var/unencrypted-home/${USER}/.google_authenticator<b></b> <b># Store secret files in a specific location</b></dd> 
<dt>•</dt> 
<dd>auth required pam_google_authenticator.so [authtok_prompt=Your secret token: ]<b></b> <b># Use a specific prompt</b></dd> 
<dt>•</dt> 
<dd>auth required pam_google_authenticator.so noskewadj<b> #</b> <b>Don't compensate time skew automatically</b></dd>
</dl> <h2>SECURITY NOTES</h2>
<p>For highest security, make sure that both password and one-time code are being requested even if password and/or one-time code are incorrect. This means that <i>at least</i> the first of pam_unix.so<i> (or</i> <i>whatever other module is used to verify passwords) and</i> <i>pam_google_authenticator.so</i> should be set as <b>required</b>, not <b>requisite</b>.</p> <h2>SEE ALSO</h2>
<p><b>google-authenticator</b>(1).</p>
<p>The Google Authenticator source code and all documentation may be downloaded from &lt;https://github.com/google/google-authenticator-libpam&gt;.</p>
