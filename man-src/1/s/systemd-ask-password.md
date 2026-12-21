---

title: "systemd-ask-password(1)"
name: "systemd-ask-password"
section: "1"
letter: "s"
url: "/docs/linux/man/1-systemd-ask-password/"
description: "systemd-ask-password – Query the user for a system password"
---

<p>systemd-ask-password – Query the user for a system password</p> <h2>SYNOPSIS</h2>
<pre><code>systemd-ask-password [OPTIONS...] [MESSAGE]</code></pre><h2>DESCRIPTION</h2>
<p><b>systemd-ask-password</b> may be used to query a password or passphrase interactively from the user, using a question prompt specified on the command line. When run from a TTY it will query a password on the TTY and print it to standard output. When run with no TTY or with <b>--no-tty</b> it will use a system-wide or per-user agent-based query mechanism, which allows active users to respond via several agents, listed below.</p>
<p>The purpose of this tool is to query system-wide or per-user passwords — the former includes passwords possibly not associated to a specific user account. Examples include: unlocking encrypted hard disks when they are plugged in or at boot, entering an SSL certificate passphrase for web and VPN servers.</p>
<p>Existing system-level agents are:</p>

<p>•A boot-time password agent asking the user for passwords using <b><a href="/docs/linux/man/8-plymouth/">plymouth</a></b>(8),</p>

<p>•A boot-time password agent querying the user directly on the console — <b>systemd-ask-password-console.service</b>(8),</p>

<p>•An agent requesting password input via a <b><a href="/docs/linux/man/1-wall/">wall</a></b>(1) message — <b>systemd-ask-password-wall.service</b>(8),</p>

<p>•A TTY agent that is temporarily spawned during <b><a href="/docs/linux/man/1-systemctl/">systemctl</a></b>(1) invocations,</p>

<p>•A command line agent which can be started temporarily to process queued password requests — <b>systemd-tty-ask-password-agent --query</b>.</p>
<p>Answering system-wide password queries is a privileged operation, hence all the agents listed above (except for the last one), run as privileged system services. The last one also needs elevated privileges, so should be run through <b><a href="/docs/linux/man/1-run0/">run0</a></b>(1) or similar.</p>
<p>Additional password agents may be implemented according to the <b>systemd Password Agent Specification</b>[1].</p>
<p>If a password is queried on a TTY, the user may press TAB to hide the asterisks normally shown for each character typed. Pressing Backspace as first key achieves the same effect.</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><b>--icon=</b></p>
<p>Specify an icon name alongside the password query, which may be used in all agents supporting graphical display. The icon name should follow the <b>XDG Icon Naming Specification</b>[2].</p>
<p><b>--id=</b></p>
<p>Specify an identifier for this password query. This identifier is freely choosable and allows recognition of queries by involved agents. It should include the subsystem doing the query and the specific object the query is done for. Example: &quot;--id=cryptsetup:/dev/sda5&quot;.</p><p>Added in version 227.</p> <p><b>--keyname=</b></p>
<p>Configure a kernel keyring key name to use as cache for the password. If set, then the tool will try to push any collected passwords into the kernel keyring of the root user, as a key of the specified name. If combined with <b>--accept-cached</b>, it will also try to retrieve such cached passwords from the key in the kernel keyring instead of querying the user right away. By using this option, the kernel keyring may be used as effective cache to avoid repeatedly asking users for passwords, if there are multiple objects that may be unlocked with the same password. The cached key will have a timeout of 2.5min set, after which it will be purged from the kernel keyring. Note that it is possible to cache multiple passwords under the same keyname, in which case they will be stored as <b>NUL</b>-separated list of passwords. Use <b><a href="/docs/linux/man/1-keyctl/">keyctl</a></b>(1) to access the cached key via the kernel keyring directly. Example: &quot;--keyname=cryptsetup&quot;</p><p>Added in version 227.</p> <p><b>--credential=</b></p>
<p>Configure a credential to read the password from – if it exists. This may be used in conjunction with the <i>ImportCredential=</i>, <i>LoadCredential=</i> and <i>SetCredential=</i> settings in unit files. See <b>systemd.exec</b>(5) for details. If not specified, defaults to &quot;password&quot;. This option has no effect if no credentials directory is passed to the program (i.e. <i>$CREDENTIALS_DIRECTORY</i> is not set) or if the no credential of the specified name exists.</p><p>Added in version 249.</p> <p><b>--timeout=</b></p>
<p>Specify the query timeout in seconds. Defaults to 90s. A timeout of 0 waits indefinitely.</p>
<p><b>--echo=yes|no|masked</b></p>
<p>Controls whether to echo user input. Takes a boolean or the special string &quot;masked&quot;, the default being the latter. If enabled the typed characters are echoed literally, which is useful for prompting for usernames and other non-protected data. If disabled the typed characters are not echoed in any form, the user will not get feedback on their input. If set to &quot;masked&quot;, an asterisk (&quot;*&quot;) is echoed for each character typed. In this mode, if the user hits the tabulator key (&quot;↹&quot;), echo is turned off. (Alternatively, if the user hits the backspace key (&quot;⌫&quot;) while no data has been entered otherwise, echo is turned off, too).</p><p>Added in version 249.</p> <p><b>--echo</b>, <b>-e</b></p>
<p>Equivalent to <b>--echo=yes</b>, see above.</p><p>Added in version 217.</p> <p><b>--emoji=yes|no|auto</b></p>
<p>Controls whether or not to prefix the query with a lock and key emoji (🔐), if the TTY settings permit this. The default is &quot;auto&quot;, which defaults to &quot;yes&quot;, unless <b>--echo=yes</b> is given.</p><p>Added in version 249.</p> <p><b>--no-tty</b></p>
<p>Never ask for password on current TTY even if one is available. Always use agent system.</p>
<p><b>--accept-cached</b></p>
<p>If passed, accept cached passwords, i.e. passwords previously entered.</p>
<p><b>--multiple</b></p>
<p>When used in conjunction with <b>--accept-cached</b> accept multiple passwords. This will output one password per line.</p>
<p><b>--no-output</b></p>
<p>Do not print passwords to standard output. This is useful if you want to store a password in kernel keyring with <b>--keyname=</b> but do not want it to show up on screen or in logs.</p><p>Added in version 230.</p> <p><b>-n</b></p>
<p>By default, when the acquired password is written to standard output it is suffixed by a newline character. This may be turned off with the <b>-n</b> switch, similarly to the switch of the same name of the <b><a href="/docs/linux/man/1-echo/">echo</a></b>(1) command.</p><p>Added in version 249.</p> <p><b>--user</b>, <b>--system</b></p>
<p>Controls whether to query the system-wide or the per-user password agents. By default if invoked privileged the system-wide agents are queried, otherwise the per-user ones. These options allow one to override this automatic behaviour.</p><p>Added in version 257.</p> <p><b>-h</b>, <b>--help</b></p>
<p>Print a short help text and exit.</p> <h2>EXIT STATUS</h2>
<p>On success, 0 is returned, a non-zero failure code otherwise.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>systemd-ask-password-console.service</b>(8), <b><a href="/docs/linux/man/1-systemd-tty-ask-password-agent/">systemd-tty-ask-password-agent</a></b>(1), <b><a href="/docs/linux/man/1-keyctl/">keyctl</a></b>(1), <b><a href="/docs/linux/man/8-plymouth/">plymouth</a></b>(8), <b><a href="/docs/linux/man/1-wall/">wall</a></b>(1)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>systemd Password Agent Specification</dd>
</dl>
<p>https://systemd.io/PASSWORD_AGENTS/</p>
<dl> 
<dt> 2.</dt> 
<dd>XDG Icon Naming Specification</dd>
</dl>
<p>https://standards.freedesktop.org/icon-naming-spec/icon-naming-spec-latest.html</p>
