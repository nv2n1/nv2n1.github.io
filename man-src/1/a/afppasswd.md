---

title: "afppasswd(1)"
name: "afppasswd"
section: "1"
letter: "a"
url: "/docs/linux/man/1-afppasswd/"
description: "afppasswd – AFP password maintenance utility"
---

<p>afppasswd – AFP password maintenance utility</p> <h2>Synopsis</h2>
<p>afppasswd [-cfnr] [-a username] [-p path] [-u minimum uid] [-w password string]</p><p>afppasswd [-r]</p><h2>Description</h2>
<p><b>afppasswd</b> creates and maintains the credential file used by the SRP (“Secure Remote Password”) UAM and, with <b>-r</b>, the legacy <i>afppasswd</i> file used by the “Randnum exchange” and “2-Way Randnum exchange” UAMs.</p>
<p>By default <b>afppasswd</b> operates in <b>SRP mode</b> and stores per-user salts and verifiers in the SRP verifier file (default <i>afppasswd.srp</i> under the netatalk configuration directory, or whatever is configured via the “<b>srp passwd file</b>” option in <b>afp.conf</b>(5)). Pass <b>-r</b> to operate on the legacy Randnum file (default <i>afppasswd</i> under the netatalk configuration directory, or as configured via the “<b>passwd file</b>” option) instead.</p>
<p>There are two invocation styles:</p>
<dl> 
<dt>•</dt> 
<dd><i>As root</i>, <b>afppasswd</b> manages credentials for any system user. The user is named with <b>-a</b> <i>username</i> (which both adds new entries and updates existing ones), or the entire file is initialized at once with <b>-c</b>.</dd> 
<dt>•</dt> 
<dd><i>As a regular user</i>, <b>afppasswd</b> takes no positional arguments and changes the calling user’s own AFP password: for SRP by default and for the legacy RandNum UAM with <b>-r</b>.</dd>
</dl>
<p>The named user must already exist as a local system user.</p> <p><i></i><b>NOTE:</b><i></i><b> The legacy Randnum and 2-Way Randnum UAMs only provide</b> <b>weak password protection and are discouraged. They should only be enabled</b> <b>to support very old AFP clients that cannot use SRP, DHX, or DHX2.</b> <b>Randnum requires a file named </b><i>afppasswd.key</i><b> at the same path as the</b> <b></b><i>afppasswd</i><b> file. The key file contains a hex-encoded 8-byte DES key that</b> <b>Randnum uses to encrypt the stored password. </b><b>afppasswd -r -c</b><b> creates</b> <b>this key file if it is missing and validates an existing one. Randnum</b> <b>password updates refuse to proceed unless the key file is present and valid.</b> <b>The Randnum UAM logs a warning at startup when the key file is missing or</b> <b>invalid, but authentication and password changes still fail until it is fixed.</b></p> <p>The key file must contain exactly 16 hexadecimal characters, such as 0123456789ABCDEF, with an optional trailing newline. Generate a fresh random key for each server instead of reusing this example value.</p> <h2>Examples</h2>
<p>Administrator initializing the SRP verifier file and adding a new user:</p>
<dl> 
 
<dd> <pre>example% sudo afppasswd -c
example% sudo afppasswd -a newuser
Enter NEW AFP password: (hidden)
Enter NEW AFP password again: (hidden)
afppasswd: updated SRP verifier.
</pre> </dd>
</dl>
<p>Administrator updating an existing user’s SRP password:</p>
<dl> 
 
<dd> <pre>example% sudo afppasswd -a someuser
</pre> </dd>
</dl>
<p>Local user changing their own SRP password:</p>
<dl> 
 
<dd> <pre>example% afppasswd
</pre> </dd>
</dl>
<p>Administrator managing the legacy Randnum file at a non-default path:</p>
<dl> 
 
<dd> <pre>example% sudo afppasswd -r -c -p /usr/local/etc/afppasswd
example% sudo afppasswd -r -a olduser -p /usr/local/etc/afppasswd
Enter NEW AFP password: (hidden)
Enter NEW AFP password again: (hidden)
afppasswd: updated Randnum password.
</pre> </dd>
</dl> <h2>Options</h2>
<p><b>-a</b> <i>username</i></p> <p>Add or update the named user. Required when an administrator operates on a specific user. Non-root invocations always operate on the calling user and do not accept this option.</p> <p><b>-c</b></p> <p>Create and initialize the password/verifier file. Existing entries are populated as placeholders for every local system user with a uid at or above the <b>-u</b> threshold; passwords still need to be set individually with <b>-a</b>. With <b>-r</b>, also create or validate the companion <i>afppasswd.key</i> file for the Randnum UAM.</p> <p><b>-f</b></p> <p>Force the action. With <b>-c</b>, allows overwriting an existing password/verifier file.</p> <p><b>-r</b></p> <p>Operate on the legacy Randnum <i>afppasswd</i> file instead of the SRP verifier file. Affects which file is read or created and which default path is used when <b>-p</b> is not given.</p> <p><b>-p</b> <i>path</i></p> <p>Override the default path of the password/verifier file. The default is the SRP verifier file in SRP mode and the Randnum <i>afppasswd</i> file with <b>-r</b>; both defaults can also be configured globally in <b>afp.conf</b>(5) via “<b>srp passwd file</b>” and “<b>passwd file</b>” respectively.</p> <p><b>-n</b></p> <p>If cracklib support is built into <i>netatalk</i>, this option disables password strength validation for this invocation.</p> <p><b>-u</b> <i>minimum uid</i></p> <p>The minimum <i>user id</i> (uid) that <b>afppasswd</b> considers when <b>-c</b> walks the local user database to populate the file. Defaults to 100.</p> <p><b>-w</b> <i>password string</i></p> <p>Use <i>string</i> as the password instead of typing it interactively. Use this option only when absolutely necessary, since the password may remain in the terminal history in plain text.</p> <h2>Files</h2>
<p><i>afppasswd.srp</i></p> <p>Default SRP verifier file, located under the netatalk configuration directory. One line per user, formatted as <i>username:hex_salt:hex_verifier</i>. Override with <b>-p</b> or with the “<b>srp passwd file</b>” option in <b>afp.conf</b>(5).</p> <p><i>afppasswd</i></p> <p>Default legacy Randnum file, located under the netatalk configuration directory. Used only with <b>-r</b>. Override with <b>-p</b> or with the “<b>passwd file</b>” option in <b>afp.conf</b>(5).</p> <p><i>afppasswd.key</i></p> <p>Companion key file for the legacy Randnum file. It must contain exactly 16 hexadecimal characters with an optional trailing newline.</p> <h2>See Also</h2>
<p><a href="/docs/linux/man/8-afpd/">afpd</a>(8), afp.conf(5)</p> <h2>Author</h2>
<p>Contributors to the Netatalk Project (https://netatalk.io/contributors)</p>
