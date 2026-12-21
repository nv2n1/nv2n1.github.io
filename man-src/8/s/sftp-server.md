---
title: "sftp-server(8)"
name: "sftp-server"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sftp-server/"
description: "sftp-server – OpenSSH SFTP server subsystem"
---

<p><code>sftp-server</code> – OpenSSH SFTP server subsystem</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>sftp-server</code></td> <td>[<code>-ehR</code>] [<code>-d</code> <var>start_directory</var>] [<code>-f</code> <var>log_facility</var>] [<code>-l</code> <var>log_level</var>] [<code>-P</code> <var>denied_requests</var>] [<code>-p</code> <var>allowed_requests</var>] [<code>-u</code> <var>umask</var>]</td> </tr>
</table><table> <tr> <td><code>sftp-server</code></td> <td><code>-Q</code> <var>protocol_feature</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>sftp-server</code> is a program that speaks the server side of SFTP protocol to stdout and expects client requests from stdin. <code>sftp-server</code> is not intended to be called directly, but from <a href="/docs/linux/man/8-sshd/">sshd</a>(8) using the <code>Subsystem</code> option.</p>
<p>Command-line flags to <code>sftp-server</code> should be specified in the <code>Subsystem</code> declaration. See <a href="/docs/linux/man/5-sshd_config/">sshd_config</a>(5) for more information.</p>
<p>Valid options are:</p>
<dl> 
<dt><code>-d</code> <var>start_directory</var></dt> 
<dd>Specifies an alternate starting directory for users. The pathname may contain the following tokens that are expanded at runtime: %% is replaced by a literal '%', %d is replaced by the home directory of the user being authenticated, and %u is replaced by the username of that user. The default is to use the user's home directory. This option is useful in conjunction with the <a href="/docs/linux/man/5-sshd_config/">sshd_config</a>(5) <code>ChrootDirectory</code> option.</dd> 
<dt><code>-e</code></dt> 
<dd>Causes <code>sftp-server</code> to print logging information to stderr instead of syslog for debugging.</dd> 
<dt><code>-f</code> <var>log_facility</var></dt> 
<dd>Specifies the facility code that is used when logging messages from <code>sftp-server</code>. The possible values are: DAEMON, USER, AUTH, LOCAL0, LOCAL1, LOCAL2, LOCAL3, LOCAL4, LOCAL5, LOCAL6, LOCAL7. The default is AUTH.</dd> 
<dt><code>-h</code></dt> 
<dd>Displays <code>sftp-server</code> usage information.</dd> 
<dt><code>-l</code> <var>log_level</var></dt> 
<dd>Specifies which messages will be logged by <code>sftp-server</code>. The possible values are: QUIET, FATAL, ERROR, INFO, VERBOSE, DEBUG, DEBUG1, DEBUG2, and DEBUG3. INFO and VERBOSE log transactions that <code>sftp-server</code> performs on behalf of the client. DEBUG and DEBUG1 are equivalent. DEBUG2 and DEBUG3 each specify higher levels of debugging output. The default is ERROR.</dd> 
<dt><code>-P</code> <var>denied_requests</var></dt> 
<dd>Specifies a comma-separated list of SFTP protocol requests that are banned by the server. <code>sftp-server</code> will reply to any denied request with a failure. The <code>-Q</code> flag can be used to determine the supported request types. If both denied and allowed lists are specified, then the denied list is applied before the allowed list. This flag, along with the <code>-p</code> flag, may be used to disable operations that are irrelevant or undesirable for the server. For example, a <code>sftp-server</code> that accepts connections from untrusted clients may wish to disable the “copy-data” or “users-groups-by-id” operations.</dd> 
<dt><code>-p</code> <var>allowed_requests</var></dt> 
<dd>Specifies a comma-separated list of SFTP protocol requests that are permitted by the server. All request types that are not on the allowed list will be logged and replied to with a failure message. <p>Care must be taken when using this feature to ensure that requests made implicitly by SFTP clients are permitted.</p> </dd> 
<dt><code>-Q</code> <var>protocol_feature</var></dt> 
<dd>Queries protocol features supported by <code>sftp-server</code>. At present the only feature that may be queried is “requests”, which may be used to deny or allow specific requests (flags <code>-P</code> and <code>-p</code> respectively).</dd> 
<dt><code>-R</code></dt> 
<dd>Places this instance of <code>sftp-server</code> into a read-only mode. Attempts to open files for writing, as well as other operations that change the state of the filesystem, will be denied.</dd> 
<dt><code>-u</code> <var>umask</var></dt> 
<dd>Sets an explicit <a href="/docs/linux/man/2-umask/">umask</a>(2) to be applied to newly-created files and directories, instead of the user's default mask.</dd>
</dl>
<p>On some systems, <code>sftp-server</code> must be able to access /dev/log for logging to work, and use of <code>sftp-server</code> in a chroot configuration therefore requires that syslogd(8) establish a logging socket inside the chroot directory.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-sftp/">sftp</a>(1), <a href="/docs/linux/man/1-ssh/">ssh</a>(1), <a href="/docs/linux/man/5-sshd_config/">sshd_config</a>(5), <a href="/docs/linux/man/8-sshd/">sshd</a>(8)</p>
<p><cite>T. Ylonen and S. Lehtinen, SSH File Transfer Protocol, draft-ietf-secsh-filexfer-02.txt, October 2001, work in progress material.</cite></p> <h2>HISTORY</h2>
<p><code>sftp-server</code> first appeared in OpenBSD 2.8.</p> <h2>AUTHORS</h2>
<p>Markus Friedl &lt;<a href="mailto:markus@openbsd.org">markus@openbsd.org</a>&gt;</p>
