---
title: "pam_systemd_home(8)"
name: "pam_systemd_home"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pam_systemd_home/"
description: "pam_systemd_home – Authenticate users and mount home directories via systemd-homed.service"
---

<p>pam_systemd_home – Authenticate users and mount home directories via systemd-homed.service</p> <h2>SYNOPSIS</h2>
<pre><code>pam_systemd_home.so</code></pre><h2>DESCRIPTION</h2>
<p><b>pam_systemd_home</b> ensures that home directories managed by <b>systemd-homed.service</b>(8) are automatically activated (mounted) on user login, and are deactivated (unmounted) when the last session of the user ends. For such users, it also provides authentication (when per-user disk encryption is used, the disk encryption key is derived from the authentication credential supplied at login time), account management (the <b>JSON user record</b>[1] embedded in the home store contains account details), and implements the updating of the encryption password (which is also used for user authentication).</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><i>suspend=</i></p>
<p>Takes a boolean argument. If true, the home directory of the user will be suspended automatically during system suspend; if false it will remain active. Automatic suspending of the home directory improves security substantially as secret key material is automatically removed from memory before the system is put to sleep and must be re-acquired (through user re-authentication) when coming back from suspend. It is recommended to set this parameter for all PAM applications that have support for automatically re-authenticating via PAM on system resume. If multiple sessions of the same user are open in parallel the user's home directory will be left unsuspended on system suspend as long as at least one of the sessions does not set this parameter to on. Defaults to off.</p><p>Note that TTY logins generally do not support re-authentication on system resume. Re-authentication on system resume is primarily a concept implementable in graphical environments, in the form of lock screens brought up automatically when the system goes to sleep. This means that if a user concurrently uses graphical login sessions that implement the required re-authentication mechanism and console logins that do not, the home directory is not locked during suspend, due to the logic explained above. That said, it is possible to set this field for TTY logins too, ignoring the fact that TTY logins actually do not support the re-authentication mechanism. In that case the TTY sessions will appear hung until the user logs in on another virtual terminal (regardless of whether via another TTY session or graphically) which will resume the home directory and unblock the original TTY session. (Do note that lack of screen locking on TTY sessions means even though the TTY session appears hung, keypresses can still be queued into it, and the existing screen contents be read without re-authentication; this limitation is unrelated to the home directory management <b>pam_systemd_home</b> and systemd-homed.service implement.)</p>
<p>Turning this option on by default is highly recommended for all sessions, but only if the service managing these sessions correctly implements the aforementioned re-authentication. Note that the re-authentication must take place from a component running outside of the user's context, so that it does not require access to the user's home directory for operation. Traditionally, most desktop environments do not implement screen locking this way, and need to be updated accordingly.</p>
<p>This setting may also be controlled via the <i>$SYSTEMD_HOME_SUSPEND</i> environment variable (see below), which <b>pam_systemd_home</b> reads during initialization and sets for sessions. If both the environment variable is set and the module parameter specified the latter takes precedence.</p>
<p>Added in version 245.</p> <p><i>debug</i>[=]</p>
<p>Takes an optional boolean argument. If yes or without the argument, the module will log debugging information as it operates.</p><p>Added in version 245.</p> <h2>HOME AREA SUPPORT</h2>
<p>Home directories managed by <b>systemd-homed.service</b>(8) support multiple home &quot;areas&quot;, which are additional secondary home directories of the user within the primary home directory. An example: at login time if a user &quot;lennart&quot; with a home directory of /home/lennart specifies &quot;lennart%versuch1&quot; as account name during login, then <b>pam_systemd_home</b> will execute a login into &quot;lennart&quot; but ensure that the <i>$HOME</i> variable is set to /home/lennart/Areas/versuch1 instead of the usual /home/lennart.</p>
<p>This is particularly useful when sharing the same home directory between multiple systems (for example between a host and a VM), with the desire to share the home directory to a large degree, but still have separate session configuration in place.</p>
<p>Note that the default area to log into can also be encoded in the user record, and it can be specified among <b><a href="/docs/linux/man/8-pam_systemd/">pam_systemd</a></b>(8) configuration parameters. However, an explicit area specified at login time (via the &quot;%&quot; described above) overrides any such default. Also note that simply suffixing an account with &quot;%&quot; at login time (i.e. specifying an empty area name) has the effect of ensuring a login into the primary home directory, overriding any default area configuration via the user record or PAM.</p>
<p>Note that not all login mechanisms are compatible with the &quot;%&quot; syntax at login time. Most notably <b>ssh</b>(8) is not.</p>
<p>Note that the area directory to log into must exist for the area specification to be respected. If an area is specified during login via the &quot;%&quot; logic (or the other mentioned mechanisms) and it does not actually exist the request will be ignored, and the user will log into the primary home directory instead.</p>
<p>Typically, in order to make use of the mechanism set up an area first, like this:</p>
 <pre>lennart@zeta$ mkdir -p ~/Areas
lennart@zeta$ cp -av /etc/skel ~/Areas/versuch1</pre> <p>This should be enough to log into the newly created area, either via a regular terminal (using &quot;lennart%versuch1&quot; when prompted for a user name), or via <b><a href="/docs/linux/man/1-run0/">run0</a></b>(1):</p>
 <pre>lennart@zeta$ run0 --area=versuch1</pre> <h2>MODULE TYPES PROVIDED</h2>
<p>The module implements all four PAM operations: <b>auth</b> (to allow authentication using the encrypted data), <b>account</b> (because users with systemd-homed.service user accounts are described in a <b>JSON user record</b>[1] and may be configured in more detail than in the traditional Linux user database), <b>session</b> (because user sessions must be tracked in order to implement automatic release when the last session of the user is gone), <b>password</b> (to change the encryption password — also used for user authentication — through PAM).</p> <h2>ENVIRONMENT</h2>
<p>The following environment variables are initialized by the module and available to the processes of the user's session:</p>
<p><i>$SYSTEMD_HOME=1</i></p>
<p>Indicates that the user's home directory is managed by systemd-homed.service.</p><p>Added in version 245.</p> <p><i>$SYSTEMD_HOME_SUSPEND=</i></p>
<p>Indicates whether the session has been registered with the suspend mechanism enabled or disabled (see above). The variable's value is either &quot;0&quot; or &quot;1&quot;. Note that the module both reads the variable when initializing, and sets it for sessions.</p><p>Added in version 246.</p> <h2>EXAMPLE</h2>
<p>Here's an example PAM configuration fragment that permits users managed by systemd-homed.service to log in:</p>
 <pre>#%PAM-1.0
    <b>-auth     [success=done authtok_err=bad perm_denied=bad maxtries=bad default=ignore] pam_systemd_home.so</b>
auth      sufficient pam_unix.so
auth      required   pam_deny.so
account   required   pam_nologin.so
<b>-account  [success=done authtok_expired=bad new_authtok_reqd=bad maxtries=bad acct_expired=bad default=ignore] pam_systemd_home.so</b>
account   required   pam_unix.so
<b>-password sufficient pam_systemd_home.so</b>
password  sufficient pam_unix.so sha512 shadow try_first_pass
password  required   pam_deny.so
-session  optional   pam_keyinit.so revoke
-session  optional   pam_loginuid.so
<b>-session  optional   pam_systemd_home.so</b>
-session  optional   pam_systemd.so
session   required   pam_unix.so</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>systemd-homed.service</b>(8), <b>homed.conf</b>(5), <b>homectl</b>(1), <b><a href="/docs/linux/man/8-pam_systemd/">pam_systemd</a></b>(8), <b><a href="/docs/linux/man/5-pam-conf/">pam.conf</a></b>(5), <b><a href="/docs/linux/man/5-pam-d/">pam.d</a></b>(5), <b><a href="/docs/linux/man/8-pam/">pam</a></b>(8)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>JSON user record</dd>
</dl>
<p>https://systemd.io/USER_RECORD/</p>
