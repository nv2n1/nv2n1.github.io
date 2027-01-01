---
title: "remctl_result_free(3)"
name: "remctl_result_free"
section: "3"
letter: "r"
url: "/docs/linux/man/3-remctl_result_free/"
description: "remctl, remctl_result_free – Simple remctl call to a remote server"
---

<p>remctl, remctl_result_free – Simple remctl call to a remote server</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;remctl.h&gt;
struct remctl_result *
remctl(const char *host, unsigned short port,
const char *principal, const char **command);
void remctl_result_free(struct remctl_result *result);</code></pre><h2>DESCRIPTION</h2>
<p><b>remctl()</b> provides a simplified client API for the remctl protocol. Given the host, port, service principal for authentication, and command to run, it opens a connection to the remote system, sends the command via the remctl protocol, reads the results, closes the connection, and returns the result as a remctl_result struct.</p>
<p><i>host</i> is a hostname or IP address and must be non-NULL. <i>port</i> is the port to connect to; if 0, the library first attempts to connect to the registered port of 4373 and then tries the legacy port of 4444 if that fails. Future versions of the library will drop this fallback to 4444. <i>principal</i> is the service principal to use for authentication; if NULL, &quot;host/<i>host</i>&quot; is used, with the realm determined by domain-realm mapping. <i>command</i> is the command to run as a NULL-terminated array of NUL-terminated strings.</p>
<p>If no principal is specified and the default is used, the underlying GSS-API library may canonicalize <i>host</i> via DNS before determining the service principal, depending on your library configuration. Specifying a principal disables this behavior.</p>
<p>The remctl protocol uses Kerberos via GSS-API for authentication. The underlying GSS-API library will use the default ticket cache for authentication, so to successfully use <b>remctl()</b>, the caller should already have Kerberos tickets for an appropriate realm stored in its default ticket cache. The environment variable KRB5CCNAME can be used to control which ticket cache is used. If the client needs to control which ticket cache is used without changing the environment, use the full client API along with <b><a href="/docs/linux/man/3-remctl_set_ccache/">remctl_set_ccache</a></b>(3).</p>
<p><b>remctl()</b> returns a newly allocated remctl_result struct, which has the following members:</p>

<pre>    struct remctl_result {
        char *error;                /* remctl error if non-NULL. */
        char *stdout_buf;           /* Standard output. */
        size_t stdout_len;          /* Length of standard output. */
        char *stderr_buf;           /* Standard error. */
        size_t stderr_len;          /* Length of standard error. */
        int status;                 /* Exit status of remote command. */
    };
</pre>
<p>If error is non-NULL, a protocol error occurred and the command was not successfully completed. Otherwise, standard output from the command will be stored in stdout_buf with the length in stdout_len, standard error from the command will be stored in stderr_buf with the length in stderr_len, and status will hold the exit status of the command. Following the standard Unix convention, a 0 status should normally be considered success and any non-zero status should normally be considered failure, although a given command may have its own exit status conventions.</p>
<p><b>remctl_result_free()</b> frees the remctl_result struct when the calling program is through with it.</p>
<p>If you want more control over the steps of the protocol, issue multiple commands on the same connection, control the ticket cache or source IP, set a timeout on replies, or send data as part of the command that contains NULs, use the full API described in <b><a href="/docs/linux/man/3-remctl_new/">remctl_new</a></b>(3), <b><a href="/docs/linux/man/3-remctl_open/">remctl_open</a></b>(3), <b>remctl_commandv</b>(3), and <b><a href="/docs/linux/man/3-remctl_output/">remctl_output</a></b>(3).</p> <h2>RETURN VALUE</h2>
<p><b>remctl()</b> returns NULL on failure to allocate a new remctl_result struct or on failure to allocate space to store an error message. Otherwise, it returns a newly allocated remctl_result struct with either an error message in the error field or the results of the command filled out as described above. If <b>remctl()</b> returns NULL, errno will be set to an appropriate error code (generally ENOMEM).</p> <h2>COMPATIBILITY</h2>
<p>This interface has been provided by the remctl client library since its initial release in version 2.0.</p>
<p>The default port was changed to the IANA-registered port of 4373 in version 2.11.</p>
<p>Support for IPv6 was added in version 2.4.</p> <h2>CAVEATS</h2>
<p>If the <i>principal</i> argument to <b>remctl()</b> is NULL, most GSS-API libraries will canonicalize the <i>host</i> using DNS before deriving the principal name from it. This means that when connecting to a remctl server via a CNAME, <b>remctl()</b> will normally authenticate using a principal based on the canonical name of the host instead of the specified <i>host</i> parameter. This behavior may cause problems if two consecutive DNS lookups of <i>host</i> may return two different results, such as with some DNS-based load-balancing systems.</p>
<p>The canonicalization behavior is controlled by the GSS-API library; with the MIT Kerberos GSS-API library, canonicalization can be disabled by setting &quot;rdns&quot; to false in the [libdefaults] section of <i>krb5.conf</i>. It can also be disabled by passing an explicit Kerberos principal name via the <i>principal</i> argument, which will then be used without changes. If canonicalization is desired, the caller may wish to canonicalize <i>host</i> before calling <b>remctl()</b> to avoid problems with multiple DNS calls returning different results.</p>
<p>The default behavior, when a port of 0 is given, of trying 4373 and falling back to 4444 will be removed in a future version of this library in favor of using the &quot;remctl&quot; service in <i>/etc/services</i> if set and then falling back on only 4373. 4444 was the poorly-chosen original remctl port and should be phased out.</p> <h2>NOTES</h2>
<p>The remctl port number, 4373, was derived by tracing the diagonals of a QWERTY keyboard up from the letters &quot;remc&quot; to the number row.</p> <h2>AUTHOR</h2>
<p>Russ Allbery &lt;eagle@eyrie.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2007-2009, 2014 The Board of Trustees of the Leland Stanford Junior University</p>
<p>Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved. This file is offered as-is, without any warranty.</p>
<p>SPDX-License-Identifier: FSFAP</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-remctl_new/">remctl_new</a></b>(3), <b><a href="/docs/linux/man/3-remctl_open/">remctl_open</a></b>(3), <b><a href="/docs/linux/man/3-remctl_command/">remctl_command</a></b>(3), <b>remctl_commandv</b>(3), <b><a href="/docs/linux/man/3-remctl_output/">remctl_output</a></b>(3), <b><a href="/docs/linux/man/3-remctl_close/">remctl_close</a></b>(3)</p>
<p>The current version of the remctl library and complete details of the remctl protocol are available from its web page at &lt;https://www.eyrie.org/~eagle/software/remctl/&gt;.</p>
