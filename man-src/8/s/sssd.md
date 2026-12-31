---
title: "sssd(8)"
name: "sssd"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sssd/"
description: "sssd – System Security Services Daemon"
---

<p>sssd – System Security Services Daemon</p> <h2>SYNOPSIS</h2>
<pre><code>sssd [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>SSSD</b> provides a set of daemons to manage access to remote directories and authentication mechanisms. It provides an NSS and PAM interface toward the system and a pluggable backend system to connect to multiple different account sources as well as D-Bus interface. It is also the basis to provide client auditing and policy services for projects like FreeIPA. It provides a more robust database to store local users as well as extended user data.</p> <h2>OPTIONS</h2>
<p><b>-d</b>,<b>--debug-level</b> <i>LEVEL</i></p>
<p>SSSD supports two representations for specifying the debug level. The simplest is to specify a decimal value from 0-9, which represents enabling that level and all lower-level debug messages. The more comprehensive option is to specify a hexadecimal bitmask to enable or disable specific levels (such as if you wish to suppress a level).</p><p>Please note that each SSSD service logs into its own log file. Also please note that enabling “debug_level” in the “[sssd]” section only enables debugging just for the sssd process itself, not for the responder or provider processes. The “debug_level” parameter should be added to all sections that you wish to produce debug logs from.</p>
<p>In addition to changing the log level in the config file using the “debug_level” parameter, which is persistent, but requires SSSD restart, it is also possible to change the debug level on the fly using the <b><a href="/docs/linux/man/8-sss_debuglevel/">sss_debuglevel</a></b>(8) tool.</p>
<p>Currently supported debug levels:</p>
<p><i>0</i>, <i>0x0010</i>: Fatal failures. Anything that would prevent SSSD from starting up or causes it to cease running.</p>
<p><i>1</i>, <i>0x0020</i>: Critical failures. An error that doesn't kill SSSD, but one that indicates that at least one major feature is not going to work properly.</p>
<p><i>2</i>, <i>0x0040</i>: Serious failures. An error announcing that a particular request or operation has failed.</p>
<p><i>3</i>, <i>0x0080</i>: Minor failures. These are the errors that would percolate down to cause the operation failure of 2.</p>
<p><i>4</i>, <i>0x0100</i>: Configuration settings.</p>
<p><i>5</i>, <i>0x0200</i>: Function data.</p>
<p><i>6</i>, <i>0x0400</i>: Trace messages for operation functions.</p>
<p><i>7</i>, <i>0x1000</i>: Trace messages for internal control functions.</p>
<p><i>8</i>, <i>0x2000</i>: Contents of function-internal variables that may be interesting.</p>
<p><i>9</i>, <i>0x4000</i>: Extremely low-level tracing information.</p>
<p><i>9</i>, <i>0x20000</i>: Performance and statistical data, please note that due to the way requests are processed internally the logged execution time of a request might be longer than it actually was.</p>
<p><i>10</i>, <i>0x10000</i>: Even more low-level libldb tracing information. Almost never really required.</p>
<p>To log required bitmask debug levels, simply add their numbers together as shown in following examples:</p>
<p><i>Example</i>: To log fatal failures, critical failures, serious failures and function data use 0x0270.</p>
<p><i>Example</i>: To log fatal failures, configuration settings, function data, trace messages for internal control functions use 0x1310.</p>
<p><i>Note</i>: The bitmask format of debug levels was introduced in 1.7.0.</p>
<p><i>Default</i>: 0x0070 (i.e. fatal, critical and serious failures; corresponds to setting 2 in decimal notation)</p> <p><b>--debug-timestamps=</b><i>mode</i></p>
<p><i>1</i>: Add a timestamp to the debug messages</p><p><i>0</i>: Disable timestamp in the debug messages</p>
<p>Default: 1</p> <p><b>--debug-microseconds=</b><i>mode</i></p>
<p><i>1</i>: Add microseconds to the timestamp in debug messages</p><p><i>0</i>: Disable microseconds in timestamp</p>
<p>Default: 0</p> <p><b>--logger=</b><i>value</i></p>
<p>Location where SSSD will send log messages.</p><p><i>stderr</i>: Redirect debug messages to standard error output.</p>
<p><i>files</i>: Redirect debug messages to the log files. By default, the log files are stored in /var/log/sssd and there are separate log files for every SSSD service and domain.</p>
<p><i>journald</i>: Redirect debug messages to systemd-journald</p>
<p>Default: not set (fall back to journald if available, otherwise to stderr)</p> <p><b>-D</b>,<b>--daemon</b></p>
<p>Become a daemon after starting up.</p>
<p><b>-i</b>,<b>--interactive</b></p>
<p>Run in the foreground, don't become a daemon.</p>
<p><b>-c</b>,<b>--config</b></p>
<p>Specify a non-default config file. The default is /etc/sssd/sssd.conf. For reference on the config file syntax and options, consult the <b><a href="/docs/linux/man/5-sssd-conf/">sssd.conf</a></b>(5) manual page.</p>
<p><b>-?</b>,<b>--help</b></p>
<p>Display help message and exit.</p>
<p><b>--version</b></p>
<p>Print version number and exit.</p> <h2>SIGNALS</h2>
<p>SIGTERM/SIGINT</p>
<p>Informs the SSSD to gracefully terminate all of its child processes and then shut down the monitor.</p>
<p>SIGHUP</p>
<p>Tells the SSSD to stop writing to its current debug file descriptors and to close and reopen them. This is meant to facilitate log rolling with programs like logrotate.</p>
<p>SIGUSR1</p>
<p>Tells the SSSD to simulate offline operation for the duration of the “offline_timeout” parameter. This is useful for testing. The signal can be sent to either the sssd process or any sssd_be process directly.</p>
<p>SIGUSR2</p>
<p>Tells the SSSD to go online immediately. This is useful for testing. The signal can be sent to either the sssd process or any sssd_be process directly.</p>
<p>SIGRTMIN+1</p>
<p>Tells the SSSD to reschedule the periodic tasks. The internal watchdog sends this signal to the providers when a clock shift is detected although it can be sent to any sssd_be process directly.</p> <h2>EXIT STATUS</h2>
<p>0</p>
<p>SSSD was shutdown gracefully.</p>
<p>1</p>
<p>Bad configuration or command line option.</p>
<p>2</p>
<p>Memory allocation error.</p>
<p>6</p>
<p>SSSD is already running.</p>
<p>Other codes</p>
<p>Other codes denote different errors, most probably about missing required access rights. See SSSD and system logs for details.</p> <h2>NOTES</h2>
<p>If the environment variable SSS_NSS_USE_MEMCACHE is set to &quot;NO&quot;, client applications will not use the fast in-memory cache.</p>
<p>If the environment variable SSS_LOCKFREE is set to &quot;NO&quot;, requests from multiple threads of a single application will be serialized.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-sssd/">sssd</a></b>(8), <b><a href="/docs/linux/man/5-sssd-conf/">sssd.conf</a></b>(5), <b><a href="/docs/linux/man/5-sssd-ldap/">sssd-ldap</a></b>(5), <b>sssd-ldap-attributes</b>(5), <b><a href="/docs/linux/man/5-sssd-krb5/">sssd-krb5</a></b>(5), <b><a href="/docs/linux/man/5-sssd-simple/">sssd-simple</a></b>(5), <b><a href="/docs/linux/man/5-sssd-ipa/">sssd-ipa</a></b>(5), <b><a href="/docs/linux/man/5-sssd-ad/">sssd-ad</a></b>(5), <b>sssd-idp</b>(5), <b><a href="/docs/linux/man/5-sssd-sudo/">sssd-sudo</a></b>(5), <b>sssd-session-recording</b>(5), <b><a href="/docs/linux/man/8-sss_cache/">sss_cache</a></b>(8), <b><a href="/docs/linux/man/8-sss_debuglevel/">sss_debuglevel</a></b>(8), <b><a href="/docs/linux/man/8-sss_obfuscate/">sss_obfuscate</a></b>(8), <b><a href="/docs/linux/man/8-sss_seed/">sss_seed</a></b>(8), <b><a href="/docs/linux/man/8-sssd_krb5_locator_plugin/">sssd_krb5_locator_plugin</a></b>(8), <b><a href="/docs/linux/man/1-sss_ssh_authorizedkeys/">sss_ssh_authorizedkeys</a></b>(1), <b>sss_ssh_knownhosts</b>(1), <b><a href="/docs/linux/man/5-sssd-ifp/">sssd-ifp</a></b>(5), <b><a href="/docs/linux/man/8-pam_sss/">pam_sss</a></b>(8). <b><a href="/docs/linux/man/5-sss_rpcidmapd/">sss_rpcidmapd</a></b>(5) <b>sssd-systemtap</b>(5)</p> <h2>AUTHORS</h2>
<p><b>The SSSD upstream - https://github.com/SSSD/sssd/</b></p>
