---
title: "oidentd(8)"
name: "oidentd"
section: "8"
letter: "o"
url: "/docs/linux/man/8-oidentd/"
description: "oidentd – flexible, RFC 1413 compliant Ident daemon with NAT support"
---

<p>oidentd – flexible, RFC 1413 compliant Ident daemon with NAT support</p> <h2>SYNOPSIS</h2>
<pre><code>oidentd [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p><b>oidentd</b> implements the Identification Protocol as described in RFC 1413. By default, <b>oidentd</b> replies with the username of the owner of connections. This behavior can be altered in <b><a href="/docs/linux/man/5-oidentd-conf/">oidentd.conf</a></b>(5) and by using the options specified in this document.</p> <h2>OPTIONS</h2>
<p><b>-a, --address</b>=<i>ADDRESS</i></p>
<p>Bind to the specified address. This option causes <b>oidentd</b> to listen for incoming connections only on the specified address or addresses instead of on all interfaces. This option may be specified more than once to configure multiple addresses.</p>
<p><b>-c, --charset</b>=<i>CHARSET</i></p>
<p>Inform clients that Ident replies use the specified character set as defined in RFC 1340 or its successors. The default is not to send a character set to clients.</p>
<p><b>-C, --config</b>=<i>FILE</i></p>
<p>Use the specified system-wide configuration file. If this option is not given, <b>oidentd</b> defaults to <b>/etc/oidentd.conf</b>. The format of the system-wide configuration file is described in <b><a href="/docs/linux/man/5-oidentd-conf/">oidentd.conf</a></b>(5).</p>
<p><b>-d, --debug</b></p>
<p>Show debug messages, including detailed lookup information that may be useful for diagnosing issues with failed lookups. This option is only available if <b>oidentd</b> was compiled with debugging support.</p>
<p><b>-e, --error</b></p>
<p>Hide error messages, returning <b>UNKNOWN-ERROR</b> for all errors. This includes the <b>NO-USER</b>, <b>HIDDEN-USER</b> and <b>INVALID-PORT</b> errors. This option may be used to conceal the fact that <b>oidentd</b> is hiding Ident responses for a user.</p>
<p><b>-f, --forward</b>=[<i>PORT</i>]</p>
<p>Forward requests for hosts masquerading through the server <b>oidentd</b> is running on to the host that established the corresponding connection. The target host must be running <b>oidentd</b> with the <b>--proxy</b> option, or some Ident server returning static responses regardless of the query. If no port is specified, the default Ident port (113) is used. If forwarding fails, <b>oidentd</b> falls back to the response specified in <b><a href="/docs/linux/man/5-oidentd_masq-conf/">oidentd_masq.conf</a></b>(5). This option implies <b>--masquerade</b>. The <b>--masquerade-first</b> option can be used to forward queries only if no response was specified in <b><a href="/docs/linux/man/5-oidentd_masq-conf/">oidentd_masq.conf</a></b>(5).</p>
<p><b>-g, --group</b>=<i>GROUP|GID</i></p>
<p>Run as the specified group or GID. If this option is not given, <b>oidentd</b> falls back to running as &quot;oidentd&quot;, &quot;nobody&quot;, &quot;nogroup&quot; or GID 65534, in this order. On systems that require <b>oidentd</b> to run as the superuser, a warning is shown and the group is not changed automatically.</p>
<p><b>-h, --help</b></p>
<p>Print a summary of options and exit.</p>
<p><b>-i, --foreground</b></p>
<p>Do not fork to background. This option may be useful for debugging, or for running <b>oidentd</b> from a service manager like <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1) with <b>Type=simple</b>.</p>
<p><b>-I, --stdio</b></p>
<p>Read a single Ident query from standard input, write the response to standard output, then exit. This option may be useful for debugging, or when running <b>oidentd</b> from a listener daemon such as <b><a href="/docs/linux/man/8-xinetd/">xinetd</a></b>(8).</p>
<p><b>-l, --limit</b>=<i>MAX</i></p>
<p>Limit the maximum number of concurrent connections to the specified value. Further connections beyond this limit will be closed immediately without spawning a new process. If this option is not specified, no limit is enforced.</p>
<p><b>-m, --masquerade</b></p>
<p>Enable support for NAT connections, allowing Ident lookups intended for hosts masquerading through the server running <b>oidentd</b>. Ident responses for NAT connections can be configured in the <b><a href="/docs/linux/man/5-oidentd_masq-conf/">oidentd_masq.conf</a></b>(5) configuration file.</p>
<p><b>-M, --masquerade-first</b></p>
<p>If an entry matching the target host exists in the <b><a href="/docs/linux/man/5-oidentd_masq-conf/">oidentd_masq.conf</a></b>(5) configuration file, return the configured Ident response instead of forwarding the query. With this option, queries are forwarded only if no static response has been configured. If this option is not specified, the default behavior of <b>--forward</b> is to forward queries before checking the <b><a href="/docs/linux/man/5-oidentd_masq-conf/">oidentd_masq.conf</a></b>(5) file. This option implies <b>--forward</b> and <b>--masquerade</b>.</p>
<p><b>-o, --other</b>=[<i>OS</i>]</p>
<p>Set an alternative operating system string to send alongside Ident responses. Note that some clients may interpret queries as having failed when an unknown operating system is returned. If this option is not specified, the value <b>UNIX</b> is used. If this option is specified without an argument, <b>OTHER</b> is returned.</p>
<p><b>-p, --port</b>=<i>PORT</i></p>
<p>Listen on the specified port instead of port 113.</p>
<p><b>-P, --proxy</b>=<i>ORIGIN</i></p>
<p>Allow the specified host to forward queries to this instance using the <b>--forward</b> option. If <b>--reply</b> is not specified, this option must be enabled for <b>oidentd</b> to correctly handle forwarded connections.</p>
<p><b>-q, --quiet</b></p>
<p>Suppress normal logging, showing only critical messages.</p>
<p><b>-r, --reply</b>=<i>REPLY</i></p>
<p>When a lookup fails, send the specified Ident response as if it had succeeded.</p>
<p><b>-R, --reply-all</b>=<i>REPLY</i></p>
<p>Send the specified reply in response to all well-formed queries. When this option is used, the configuration files are not read and connection lookups are never performed. Privileged initialization is not performed on systems that would otherwise require it, so unprivileged users can run oidentd with this option as long as they have permission to bind the requested port.</p>
<p><b>-S, --nosyslog</b></p>
<p>Log messages to the standard error stream, even if it is not a terminal. If standard error is a terminal, messages are written to it by default.</p>
<p><b>-t, --timeout</b>=<i>SECONDS</i></p>
<p>Close connections if no Ident query is received within the specified number of seconds. By default, connections are closed after 30 seconds.</p>
<p><b>-u, --user</b>=<i>USER|UID</i></p>
<p>Run as the specified user or UID. If this option is not given, <b>oidentd</b> falls back to running as &quot;oidentd&quot;, &quot;nobody&quot; or UID 65534, in this order. On systems that require <b>oidentd</b> to run as the superuser, a warning is shown and the user is not changed automatically.</p>
<p><b>-v, --version</b></p>
<p>Print version and build information and exit.</p> <h2>FILES</h2>
<p><b>/etc/oidentd.conf</b></p>
<p>System-wide configuration file; see <b><a href="/docs/linux/man/5-oidentd-conf/">oidentd.conf</a></b>(5).</p>
<p><b>~/.config/oidentd.conf</b>, <b>~/.oidentd.conf</b></p>
<p>User configuration files; see <b><a href="/docs/linux/man/5-oidentd-conf/">oidentd.conf</a></b>(5).</p>
<p><b>/etc/oidentd_masq.conf</b></p>
<p>Masquerading configuration file; see <b><a href="/docs/linux/man/5-oidentd_masq-conf/">oidentd_masq.conf</a></b>(5).</p> <h2>AUTHOR</h2>
<p><i>Janik Rabe</i> &lt;info@janikrabe.com&gt;</p>
<p><i></i> &lt;https://janikrabe.com&gt;</p>
<p>Originally written by Ryan McCabe.</p> <h2>BUGS</h2>
<p>Please report any bugs to <i>Janik Rabe</i> &lt;info@janikrabe.com&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-oidentd-conf/">oidentd.conf</a></b>(5) <b><a href="/docs/linux/man/5-oidentd_masq-conf/">oidentd_masq.conf</a></b>(5)</p>
