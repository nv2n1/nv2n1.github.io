---

title: "ykpamcfg(1)"
name: "ykpamcfg"
section: "1"
letter: "y"
url: "/docs/linux/man/1-ykpamcfg/"
description: "ykpamcfg – Manage user settings for the Yubico PAM module"
---

<p>ykpamcfg – Manage user settings for the Yubico PAM module</p> <h2>SYNOPSIS</h2>
<pre><code>ykpamcfg [-1 | -2] [-A] [-p] [-i] [-v] [-V] [-h]</code></pre><h2>OPTIONS</h2>
<p><b>-1</b></p>
<p>Use slot 1. This is the default.</p>
<p><b>-2</b></p>
<p>Use slot 2.</p>
<p><b>-A</b> <i>action</i></p>
<p>Choose action to perform. See ACTIONS below.</p>
<p><b>-p</b> <i>path</i></p>
<p>Specify output file, default is ~/.yubico/challenge.</p>
<p><b>-i</b> <i>iterations</i></p>
<p>Number of iterations to use for PBKDF2 of expected response.</p>
<p><b>-v</b></p>
<p>Enable verbose mode.</p>
<p><b>-V</b></p>
<p>Display version and exit.</p>
<p><b>-h</b></p>
<p>Display help and exit.</p> <h2>ACTIONS</h2> <h3>add_hmac_chalresp</h3>
<p>The PAM module can utilize the HMAC-SHA1 Challenge-response (C/R) mode found in YubiKeys starting with version 2.2 for <b>offline authentication</b>. This action creates the initial state information with the C/R to be issued at the next logon.</p>
<p>The utility currently outputs the state information to a file in the current user’s home directory (~/.yubico/challenge-123456 for a YubiKey with serial number API readout enabled, and ~/.yubico/challenge for one without).</p>
<p>The PAM module supports a system-wide directory for these state files (in case the user’s home directories are encrypted), but in a system-wide directory, the <i>challenge</i> part should be replaced with the username. Example: /var/yubico/challenges/alice-123456</p>
<p>To use the system-wide mode, you currently have to move the generated state files manually and configure the PAM module accordingly.</p> <h2>EXAMPLES</h2>
<p>First, program a YubiKey for challenge-response on slot 2:</p>
 <pre>$ ykpersonalize -2 -ochal-resp -ochal-hmac -ohmac-lt64 -oserial-api-visible
...
Commit? (y/n) [n]: y</pre> <p>Now, set the current user to require this YubiKey for logon:</p>
 <pre>$ ykpamcfg -2 -v
...
Stored initial challenge and expected response in '/home/alice/.yubico/challenge-123456'.</pre> <p>Then, configure authentication with PAM for example like this (<i>make a backup first</i>):</p>
<p><i>/etc/pam.d/common-auth</i> (from Ubuntu 10.10):</p>
 <pre>auth  required        pam_unix.so nullok_secure try_first_pass
auth  [success=1 new_authtok_reqd=ok ignore=ignore default=die] pam_yubico.so mode=challenge-response
auth  requisite       pam_deny.so
auth  required        pam_permit.so
auth  optional        pam_ecryptfs.so unwrap</pre> <h2>BUGS</h2>
<p>Report ykpamcfg bugs in the issue tracker: https://github.com/Yubico/yubico-pam/issues</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-pam_yubico/">pam_yubico</a></b>(8)</p>
<p>The yubico-pam home page: https://developers.yubico.com/yubico-pam/</p>
<p>YubiKeys can be obtained from Yubico: http://www.yubico.com/</p>
