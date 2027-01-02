---
title: "oidc-agent(1)"
name: "oidc-agent"
section: "1"
letter: "o"
url: "/docs/linux/man/1-oidc-agent/"
description: "oidc-agent – OIDC token agent"
---

<p>oidc-agent – OIDC token agent</p> <h2>SYNOPSIS</h2>
<pre><code>oidc-agent [OPTION...]</code></pre><h2>DESCRIPTION</h2>
<p>oidc-agent <b>--</b> An agent to manage oidc token</p>
<dl> 
 
<dd>General:</dd>
</dl>
<dl> 
<dt><b>--always-allow-idtoken</b> Always allow id-token requests without manual</dt> 
<dd>approval by the user.</dd> 
<dt><b>-a</b>, <b>--socket-path</b>=<i>PATH</i>, <b>--bind_address</b>=<i>PATH</i></dt> 
<dd>Create the UNIX-domain used for communicating with the agent at this PATH. The default is '$TMPDIR/oidc-XXXXXX/oidc-agent.&lt;ppid&gt;'. Use 'XXXXXX' as the last six characters of a directory in the path to substitute them with random characters.</dd> 
<dt><b>-c</b>, <b>--confirm</b></dt> 
<dd>Requires user confirmation when an application requests an access token for any loaded configuration</dd> 
<dt><b>--json</b></dt> 
<dd>Print agent socket and pid as JSON instead of bash.</dd> 
<dt><b>-k</b>, <b>--kill</b></dt> 
<dd>Kill the current agent (given by the OIDCD_PID environment variable)</dd> 
<dt><b>--no-autoload</b></dt> 
<dd>Disables the autoload feature: A token request cannot load the needed configuration. You have to do it with oidc-add.</dd> 
<dt><b>--no-autoreauthenticate</b>, <b>--no-auto-reauthenticate</b></dt> 
<dd>Disables the automatic re-authentication feature: If a refresh token expired the re-atuhentiacte is not started automatically; you have to do it manually.</dd> 
<dt><b>--no-scheme</b></dt> 
<dd>This option applies only when the authorization code flow is used. oidc-agent will not use a custom uri scheme redirect.</dd> 
<dt><b>--no-webserver</b></dt> 
<dd>This option applies only when the authorization code flow is used. oidc-agent will not start a webserver. Redirection to oidc-gen through a custom uri scheme redirect uri and 'manual' redirect is possible.</dd> 
<dt><b>--pw-store</b>[=<i>TIME</i>]</dt> 
<dd>Keeps the encryption passwords for all loaded account configurations encrypted in memory for TIME seconds. Can be overwritten for a specific configuration with oidc-add. Default value for TIME: Forever</dd> 
<dt><b>--quiet</b></dt> 
<dd>Disable informational messages to stdout.</dd> 
<dt><b>--seccomp</b></dt> 
<dd>Enables seccomp system call filtering; allowing only predefined system calls.</dd> 
<dt><b>-t</b>, <b>--lifetime</b>=<i>TIME</i></dt> 
<dd>Sets a default value in seconds for the maximum lifetime of account configurations added to the agent. A lifetime specified for an account configuration with oidc-add overwrites this default value. Without this option the default maximum lifetime is forever.</dd> 
<dt><b>--with-group</b>[=<i>GROUP_NAME</i>]</dt> 
<dd>This option allows that applications running under another user can access the agent. The user running the other application and the user running the agent have to be in the specified group. If no GROUP_NAME is specified the default is 'oidc-agent'.</dd>
<dd>Verbosity:</dd></dl>
<dl> 
<dt><b>-d</b>, <b>--console</b></dt> 
<dd>Runs oidc-agent on the console, without daemonizing.</dd> 
<dt><b>-g</b>, <b>--debug</b></dt> 
<dd>Sets the log level to DEBUG.</dd> 
<dt><b>--log-stderr</b></dt> 
<dd>Additionally prints log messages to stderr.</dd> 
<dt><b>--status</b></dt> 
<dd>Connects to the currently running agent and prints status information about it.</dd>
<dd>Help:</dd></dl>
<dl> 
<dt>-?, <b>--help</b></dt> 
<dd>Give this help list</dd> 
<dt><b>--usage</b></dt> 
<dd>Give a short usage message</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print program version</dd>
</dl>
<p>Mandatory or optional arguments to long options are also mandatory or optional for any corresponding short options.</p> <h2>FILES</h2>
<p>$TMPDIR/oidc-XXXXXX/oidc-agent.&lt;ppid&gt;</p>
<p>UNIX-domain sockets used to contain the connection to the agent.</p> <h2>EXAMPLES</h2>
<pre>oidc-agent</pre>
<p>Starts oidc-agent and prints the commands needed for setting the required environment variables.</p>

<pre>eval `oidc-agent`</pre>
<p>Starts oidc-agent and sets the required environment variables (only for this shell).</p>

<pre>oidc-agent &gt; ~/tmp/oidc-agent.env</pre>
<p>Starts oidc-agent and exports the needed shell commands to ~/tmp/oidc-agent.env Can be used to persist the agent.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;https://github.com/indigo-dc/oidc-agent/issues&gt; <br/> Subscribe to our mailing list to receive important updates about oidc-agent: &lt;https://www.lists.kit.edu/sympa/subscribe/oidc-agent-user&gt;.</p> <h2>SEE ALSO</h2>
<p>oidc-gen(1), oidc-add(1), oidc-token(1), oidc-keychain(1)</p>
<p>Low-traffic mailing list with updates such as critical security incidents and new releases: https://www.lists.kit.edu/sympa/subscribe/oidc-agent-user</p>
<p>Full documentation can be found at https://indigo-dc.gitbooks.io/oidc-agent/user/oidc-agent</p>
