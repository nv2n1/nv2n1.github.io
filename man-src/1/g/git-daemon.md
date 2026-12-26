---

title: "git-daemon(1)"
name: "git-daemon"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-daemon/"
description: "git-daemon – A really simple server for Git repositories"
---

<p>git-daemon – A really simple server for Git repositories</p> <h2>SYNOPSIS</h2>
<pre><code>git daemon [--verbose] [--syslog] [--export-all]
           [--timeout=&lt;n&gt;] [--init-timeout=&lt;n&gt;] [--max-connections=&lt;n&gt;]
           [--strict-paths] [--base-path=&lt;path&gt;] [--base-path-relaxed]
           [--user-path | --user-path=&lt;path&gt;]
           [--interpolated-path=&lt;pathtemplate&gt;]
           [--reuseaddr] [--detach] [--pid-file=&lt;file&gt;]
           [--enable=&lt;service&gt;] [--disable=&lt;service&gt;]
           [--allow-override=&lt;service&gt;] [--forbid-override=&lt;service&gt;]
           [--access-hook=&lt;path&gt;] [--[no-]informative-errors]
           [--inetd |
             [--listen=&lt;host-or-ipaddr&gt;] [--port=&lt;n&gt;]
             [--user=&lt;user&gt; [--group=&lt;group&gt;]]]
           [--log-destination=(stderr|syslog|none)]
           [&lt;directory&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p>A really simple TCP Git daemon that normally listens on port &quot;DEFAULT_GIT_PORT&quot; aka 9418. It waits for a connection asking for a service, and will serve that service if it is enabled.</p>
<p>It verifies that the directory has the magic file &quot;git-daemon-export-ok&quot;, and it will refuse to export any Git directory that hasn’t explicitly been marked for export this way (unless the <b>--export-all</b> parameter is specified). If you pass some directory paths as <b>git</b> <b>daemon</b> arguments, the offers are limited to repositories within those directories.</p>
<p>By default, only <b>upload-pack</b> service is enabled, which serves <b>git</b> <b>fetch-pack</b> and <b>git</b> <b>ls-remote</b> clients, which are invoked from <b>git</b> <b>fetch</b>, <b>git</b> <b>pull</b>, and <b>git</b> <b>clone</b>.</p>
<p>This is ideally suited for read-only updates, i.e., pulling from Git repositories.</p>
<p>An <b>upload-archive</b> also exists to serve <b>git</b> <b>archive</b>.</p> <h2>OPTIONS</h2>
<p><b>--strict-paths</b></p>
<p>Match paths exactly (i.e. don’t allow &quot;/foo/repo&quot; when the real path is &quot;/foo/repo.git&quot; or &quot;/foo/repo/.git&quot;) and don’t do user-relative paths. <b>git</b> <b>daemon</b> will refuse to start when this option is enabled and no directory arguments are provided.</p>
<p><b>--base-path=</b><i>&lt;path&gt;</i></p>
<p>Remap all the path requests as relative to the given path. This is sort of &quot;Git root&quot; - if you run <b>git</b> <b>daemon</b> with <b>--base-path=/srv/git</b> on <b>example.com</b>, then if you later try to pull from <b>git://example.com/hello.git</b>, <b>git</b> <b>daemon</b> will interpret the path as <b>/srv/git/hello.git</b>.</p>
<p><b>--base-path-relaxed</b></p>
<p>If <b>--base-path</b> is enabled and repo lookup fails, with this option <b>git</b> <b>daemon</b> will attempt to lookup without prefixing the base path. This is useful for switching to <b>--base-path</b> usage, while still allowing the old paths.</p>
<p><b>--interpolated-path=</b><i>&lt;pathtemplate&gt;</i></p>
<p>To support virtual hosting, an interpolated path template can be used to dynamically construct alternate paths. The template supports <b>%H</b> for the target hostname as supplied by the client but converted to all lowercase, <b>%CH</b> for the canonical hostname, <b>%IP</b> for the server’s IP address, <b>%P</b> for the port number, and <b>%D</b> for the absolute path of the named repository. After interpolation, the path is validated against the directory list.</p>
<p><b>--export-all</b></p>
<p>Allow pulling from all directories that look like Git repositories (have the <i>objects</i> and <i>refs</i> subdirectories), even if they do not have the <b>git-daemon-export-ok</b> file.</p>
<p><b>--inetd</b></p>
<p>Have the server run as an inetd service. Implies <b>--syslog</b> (may be overridden with <b>--log-destination=</b>). Incompatible with <b>--detach</b>, <b>--port</b>, <b>--listen</b>, <b>--user</b> and <b>--group</b> options.</p>
<p><b>--listen=</b><i>&lt;host-or-ipaddr&gt;</i></p>
<p>Listen on a specific IP address or hostname. IP addresses can be either an IPv4 address or an IPv6 address if supported. If IPv6 is not supported, then <b>--listen=</b><i>&lt;hostname&gt;</i> is also not supported and <b>--listen</b> must be given an IPv4 address. Can be given more than once. Incompatible with <b>--inetd</b> option.</p>
<p><b>--port=</b><i>&lt;n&gt;</i></p>
<p>Listen on an alternative port. Incompatible with <b>--inetd</b> option.</p>
<p><b>--init-timeout=</b><i>&lt;n&gt;</i></p>
<p>Timeout (in seconds) between the moment the connection is established and the client request is received (typically a rather low value, since that should be basically immediate).</p>
<p><b>--timeout=</b><i>&lt;n&gt;</i></p>
<p>Timeout (in seconds) for specific client sub-requests. This includes the time it takes for the server to process the sub-request and the time spent waiting for the next client’s request.</p>
<p><b>--max-connections=</b><i>&lt;n&gt;</i></p>
<p>Maximum number of concurrent clients, defaults to 32. Set it to zero for no limit.</p>
<p><b>--syslog</b></p>
<p>Short for <b>--log-destination=syslog</b>.</p>
<p><b>--log-destination=</b><i>&lt;destination&gt;</i></p>
<p>Send log messages to the specified destination. Note that this option does not imply <b>--verbose</b>, thus by default only error conditions will be logged. The <i>&lt;destination&gt;</i> must be one of:</p><p><b>stderr</b></p>
<p>Write to standard error. Note that if <b>--detach</b> is specified, the process disconnects from the real standard error, making this destination effectively equivalent to <b>none</b>.</p>
<p><b>syslog</b></p>
<p>Write to syslog, using the <b>git-daemon</b> identifier.</p>
<p><b>none</b></p>
<p>Disable all logging.</p>
<p>The default destination is <b>syslog</b> if <b>--inetd</b> or <b>--detach</b> is specified, otherwise <b>stderr</b>.</p> <p><b>--user-path</b>, <b>--user-path=</b><i>&lt;path&gt;</i></p>
<p>Allow ~user notation to be used in requests. When specified with no parameter, a request to git://host/~alice/foo is taken as a request to access <i>foo</i> repository in the home directory of user <b>alice</b>. If <b>--user-path=</b><i>&lt;path&gt;</i> is specified, the same request is taken as a request to access <i>&lt;path&gt;</i><b>/foo</b> repository in the home directory of user <b>alice</b>.</p>
<p><b>--verbose</b></p>
<p>Log details about the incoming connections and requested files.</p>
<p><b>--reuseaddr</b></p>
<p>Use <b>SO_REUSEADDR</b> when binding the listening socket. This allows the server to restart without waiting for old connections to time out.</p>
<p><b>--detach</b></p>
<p>Detach from the shell. Implies <b>--syslog</b>.</p>
<p><b>--pid-file=</b><i>&lt;file&gt;</i></p>
<p>Save the process id in <i>&lt;file&gt;</i>. Ignored when the daemon is run under <b>--inetd</b>.</p>
<p><b>--user=</b><i>&lt;user&gt;</i>, <b>--group=</b><i>&lt;group&gt;</i></p>
<p>Change daemon’s uid and gid before entering the service loop. When only <b>--user</b> is given without <b>--group</b>, the primary group ID for the user is used. The values of the option are given to <b>getpwnam</b>(<b>3</b>) and <b>getgrnam</b>(<b>3</b>) and numeric IDs are not supported.</p><p>Giving these options is an error when used with <b>--inetd</b>; use the facility of inet daemon to achieve the same before spawning <b>git</b> <b>daemon</b> if needed.</p>
<p>Like many programs that switch user id, the daemon does not reset environment variables such as <b>HOME</b> when it runs git programs, e.g. <b>upload-pack</b> and <b>receive-pack</b>. When using this option, you may also want to set and export <b>HOME</b> to point at the home directory of <i>&lt;user&gt;</i> before starting the daemon, and make sure any Git configuration files in that directory are readable by <i>&lt;user&gt;</i>.</p> <p><b>--enable=</b><i>&lt;service&gt;</i>, <b>--disable=</b><i>&lt;service&gt;</i></p>
<p>Enable/disable the service site-wide per default. Note that a service disabled site-wide can still be enabled per repository if it is marked overridable and the repository enables the service with a configuration item.</p>
<p><b>--allow-override=</b><i>&lt;service&gt;</i>, <b>--forbid-override=</b><i>&lt;service&gt;</i></p>
<p>Allow/forbid overriding the site-wide default with per repository configuration. By default, all the services may be overridden.</p>
<p><b>--informative-errors</b>, <b>--no-informative-errors</b></p>
<p>When informative errors are turned on, git-daemon will report more verbose errors to the client, differentiating conditions like &quot;no such repository&quot; from &quot;repository not exported&quot;. This is more convenient for clients, but may leak information about the existence of unexported repositories. When informative errors are not enabled, all errors report &quot;access denied&quot; to the client. The default is <b>--no-informative-errors</b>.</p>
<p><b>--access-hook=</b><i>&lt;path&gt;</i></p>
<p>Every time a client connects, first run an external command specified by the &lt;path&gt; with service name (e.g. &quot;upload-pack&quot;), path to the repository, hostname (<b>%H</b>), canonical hostname (<b>%CH</b>), IP address (<b>%IP</b>), and TCP port (<b>%P</b>) as its command-line arguments. The external command can decide to decline the service by exiting with a non-zero status (or to allow it by exiting with a zero status). It can also look at the $REMOTE_ADDR and <b>$REMOTE_PORT</b> environment variables to learn about the requestor when making this decision.</p><p>The external command can optionally write a single line to its standard output to be sent to the requestor as an error message when it declines the service.</p> <p><i>&lt;directory&gt;</i></p>
<p>The remaining arguments provide a list of directories. If any directories are specified, then the <b>git-daemon</b> process will serve a requested directory only if it is contained in one of these directories. If <b>--strict-paths</b> is specified, then the requested directory must match one of these directories exactly.</p> <h2>SERVICES</h2>
<p>These services can be globally enabled/disabled using the command-line options of this command. If finer-grained control is desired (e.g. to allow <b>git</b> <b>archive</b> to be run against only in a few selected repositories the daemon serves), the per-repository configuration file can be used to enable or disable them.</p>
<p>upload-pack</p>
<p>This serves <b>git</b> <b>fetch-pack</b> and <b>git</b> <b>ls-remote</b> clients. It is enabled by default, but a repository can disable it by setting <b>daemon.uploadpack</b> configuration item to <b>false</b>.</p>
<p>upload-archive</p>
<p>This serves <b>git</b> <b>archive</b> <b>--remote</b>. It is disabled by default, but a repository can enable it by setting <b>daemon.uploadarch</b> configuration item to <b>true</b>.</p>
<p>receive-pack</p>
<p>This serves <b>git</b> <b>send-pack</b> clients, allowing anonymous push. It is disabled by default, as there is <i>no</i> authentication in the protocol (in other words, anybody can push anything into the repository, including removal of refs). This is solely meant for a closed LAN setting where everybody is friendly. This service can be enabled by setting <b>daemon.receivepack</b> configuration item to <b>true</b>.</p> <h2>EXAMPLES</h2>
<p>We assume the following in /etc/services</p>  <pre>$ grep 9418 /etc/services
git             9418/tcp                # Git Version Control System</pre>  <p><i>git daemon</i> as inetd server</p>
<p>To set up <i>git daemon</i> as an inetd service that handles any repository within <b>/pub/foo</b> or <b>/pub/bar</b>, place an entry like the following into <b>/etc/inetd</b> all on one line:</p> <pre>        git stream tcp nowait nobody  /usr/bin/git
                git daemon --inetd --verbose --export-all
                /pub/foo /pub/bar</pre>  <p><i>git daemon</i> as inetd server for virtual hosts</p>
<p>To set up <i>git daemon</i> as an inetd service that handles repositories for different virtual hosts, <b>www.example.com</b> and <b>www.example.org</b>, place an entry like the following into <b>/etc/inetd</b> all on one line:</p> <pre>        git stream tcp nowait nobody /usr/bin/git
                git daemon --inetd --verbose --export-all
                --interpolated-path=/pub/%H%D
                /pub/www.example.org/software
                /pub/www.example.com/software
                /software</pre> <p>In this example, the root-level directory <b>/pub</b> will contain a subdirectory for each virtual host name supported. Further, both hosts advertise repositories simply as <b>git://www.example.com/software/repo.git</b>. For pre-1.4.0 clients, a symlink from <b>/software</b> into the appropriate default repository could be made as well.</p> <p><i>git daemon</i> as regular daemon for virtual hosts</p>
<p>To set up <b>git</b> <b>daemon</b> as a regular, non-inetd service that handles repositories for multiple virtual hosts based on their IP addresses, start the daemon like this:</p> <pre>        git daemon --verbose --export-all
                --interpolated-path=/pub/%IP/%D
                /pub/192.168.1.200/software
                /pub/10.10.220.23/software</pre> <p>In this example, the root-level directory <b>/pub</b> will contain a subdirectory for each virtual host IP address supported. Repositories can still be accessed by hostname though, assuming they correspond to these IP addresses.</p> <p>selectively enable/disable services per repository</p>
<p>To enable <b>git</b> <b>archive</b> <b>--remote</b> and disable <b>git</b> <b>fetch</b> against a repository, have the following in the configuration file in the repository (that is the file <i>config</i> next to <b>HEAD</b>, <i>refs</i> and <i>objects</i>).</p> <pre>        [daemon]
                uploadpack = false
                uploadarch = true</pre>  <h2>ENVIRONMENT</h2>
<p><b>git</b> <b>daemon</b> will set <b>REMOTE_ADDR</b> to the IP address of the client that connected to it, if the IP address is available. <b>REMOTE_ADDR</b> will be available in the environment of hooks called when services are performed.</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
