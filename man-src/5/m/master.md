---
title: "master(5)"
name: "master"
section: "5"
letter: "m"
url: "/docs/linux/man/5-master/"
description: "master – Postfix master process configuration file format"
---

<p>master – Postfix master process configuration file format</p> <h2>DESCRIPTION</h2><p>The Postfix mail system is implemented by small number of (mostly) client commands that are invoked by users, and by a larger number of services that run in the background.</p>
<p>Postfix services are implemented by daemon processes. These run in the background, started on-demand by the <b><a href="/docs/linux/man/8-master/">master</a></b>(8) process. The master.cf configuration file defines how a client program connects to a service, and what daemon program runs when a service is requested. Most daemon processes are short-lived and terminate voluntarily after serving <b>max_use</b> clients, or after inactivity for <b>max_idle</b> or more units of time.</p>
<p>All daemons specified here must speak a Postfix-internal protocol. In order to execute non-Postfix software use the <b><a href="/docs/linux/man/8-local/">local</a></b>(8), <b><a href="/docs/linux/man/8-pipe/">pipe</a></b>(8) or <b><a href="/docs/linux/man/8-spawn/">spawn</a></b>(8) services, or execute the software with <b>inetd</b>(8) or equivalent.</p>
<p>After changing master.cf you must execute &quot;<b>postfix reload</b>&quot; to reload the configuration.</p> <h2>SYNTAX</h2>
<pre></pre>
<p>The general format of the master.cf file is as follows:</p>
<ul> <li>Empty lines and whitespace-only lines are ignored, as are lines whose first non-whitespace character is a `#'.</li> <li>A logical line starts with non-whitespace text. A line that starts with whitespace continues a logical line.</li> <li>Each logical line defines a single Postfix service. Each service is identified by its name and type as described below. When multiple lines specify the same service name and type, only the last one is remembered. Otherwise, the order of master.cf service definitions does not matter.</li>
</ul>
<p>Each logical line consists of eight fields separated by whitespace. These are described below in the order as they appear in the master.cf file.</p>
<p>Where applicable a field of &quot;-&quot; requests that the built-in default value be used. For boolean fields specify &quot;y&quot; or &quot;n&quot; to override the default value.</p>
<dl> 
<dt><b>Service name</b></dt> 
<dd>The service name syntax depends on the service type as described next.</dd> 
<dt><b>Service type</b></dt> 
<dd>Specify one of the following service types:</dd>
</dl> <dl> 
<dt><b>inet</b></dt> 
<dd>The service listens on a TCP/IP socket and is accessible via the network. <p>The service name is specified as <i>host:port</i>, denoting the host and port on which new connections should be accepted. The host part (and colon) may be omitted. Either host or port may be given in symbolic form (see <b><a href="/docs/linux/man/5-hosts/">hosts</a></b>(5) or <b><a href="/docs/linux/man/5-services/">services</a></b>(5)) or in numeric form (IP address or port number). Host information may be enclosed inside &quot;[]&quot;; this form is necessary only with IPv6 addresses.</p> <p>Examples: a service named <b>127.0.0.1:smtp</b> or <b>::1:smtp</b> receives mail via the loopback interface only; and a service named <b>10025</b> accepts connections on TCP port 10025 via all interfaces configured with the <b>inet_interfaces</b> parameter.</p>  <p>Note: with Postfix version 2.2 and later specify &quot;<b>inet_interfaces = loopback-only</b>&quot; in main.cf, instead of hard-coding loopback IP address information in master.cf or in main.cf.</p> </dd> 
<dt><b>unix</b></dt> 
<dd>The service listens on a UNIX-domain stream socket and is accessible for local clients only. <p>The service name is a pathname relative to the Postfix queue directory (pathname controlled with the <b>queue_directory</b> configuration parameter in main.cf).</p> <p>On Solaris 8 and earlier systems the <b>unix</b> type is implemented with streams sockets.</p> </dd> 
<dt><b>unix-dgram</b></dt> 
<dd>The service listens on a UNIX-domain datagram socket and is accessible for local clients only. <p>The service name is a pathname relative to the Postfix queue directory (pathname controlled with the <b>queue_directory</b> configuration parameter in main.cf).</p> </dd> 
<dt><b>fifo</b> (obsolete)</dt> 
<dd>The service listens on a FIFO (named pipe) and is accessible for local clients only. <p>The service name is a pathname relative to the Postfix queue directory (pathname controlled with the <b>queue_directory</b> configuration parameter in main.cf).</p> </dd> 
<dt><b>pass</b></dt> 
<dd>The service listens on a UNIX-domain stream socket, and is accessible to local clients only. It receives one open connection (file descriptor passing) per connection request. <p>The service name is a pathname relative to the Postfix queue directory (pathname controlled with the <b>queue_directory</b> configuration parameter in main.cf).</p> <p>On Solaris 8 and earlier systems the <b>pass</b> type is implemented with streams sockets.</p> <p>This feature is available as of Postfix version 2.5.</p> </dd>
</dl> <dl> 
<dt><b>Private (default: y)</b></dt> 
<dd>Whether a service is internal to Postfix (pathname starts with <b>private/</b>), or exposed through Postfix command-line tools (pathname starts with <b>public/</b>). Internet (type <b>inet</b>) services can't be private.</dd> 
<dt><b>Unprivileged (default: y)</b></dt> 
<dd>Whether the service runs with root privileges or as the owner of the Postfix system (the owner name is controlled by the <b>mail_owner</b> configuration variable in the main.cf file). <p>The <b><a href="/docs/linux/man/8-local/">local</a></b>(8), <b><a href="/docs/linux/man/8-pipe/">pipe</a></b>(8), <b><a href="/docs/linux/man/8-spawn/">spawn</a></b>(8), and <b><a href="/docs/linux/man/8-virtual/">virtual</a></b>(8) daemons require privileges.</p> </dd> 
<dt><b>Chroot (default: Postfix &gt;= 3.0: n, Postfix &lt; 3.0: y)</b></dt> 
<dd>Whether or not the service runs chrooted to the mail queue directory (pathname is controlled by the <b>queue_directory</b> configuration variable in the main.cf file). <p>Chroot should not be used with the <b><a href="/docs/linux/man/8-local/">local</a></b>(8), <b><a href="/docs/linux/man/8-pipe/">pipe</a></b>(8), <b><a href="/docs/linux/man/8-spawn/">spawn</a></b>(8), and <b><a href="/docs/linux/man/8-virtual/">virtual</a></b>(8) daemons. Although the <b><a href="/docs/linux/man/8-proxymap/">proxymap</a></b>(8) server can run chrooted, doing so defeats most of the purpose of having that service in the first place.</p> <p>The files in the examples/chroot-setup subdirectory of the Postfix source show how to set up a Postfix chroot environment on a variety of systems. See also BASIC_CONFIGURATION_README for issues related to running daemons chrooted.</p> </dd> 
<dt><b>Wake up time (default: 0)</b></dt> 
<dd>Automatically wake up the named service after the specified number of seconds. The wake up is implemented by connecting to the service and sending a wake up request. A ? at the end of the wake-up time field requests that no wake up events be sent before the first time a service is used. Specify 0 for no automatic wake up. <p>The <b><a href="/docs/linux/man/8-pickup/">pickup</a></b>(8), <b><a href="/docs/linux/man/8-qmgr/">qmgr</a></b>(8) and <b><a href="/docs/linux/man/8-flush/">flush</a></b>(8) daemons require a wake up timer.</p> </dd> 
<dt><b>Process limit (default: $default_process_limit)</b></dt> 
<dd>The maximum number of processes that may execute this service simultaneously. Specify 0 for no process count limit. <p>NOTE: Some Postfix services must be configured as a single-process service (for example, <b><a href="/docs/linux/man/8-qmgr/">qmgr</a></b>(8)) and some services must be configured with no process limit (for example, <b><a href="/docs/linux/man/8-cleanup/">cleanup</a></b>(8)). These limits must not be changed.</p> </dd> 
<dt><b>Command name + arguments</b></dt> 
<dd>The command to be executed. Characters that are special to the shell such as &quot;&gt;&quot; or &quot;|&quot; have no special meaning here, and quotes cannot be used to protect arguments containing whitespace. To protect whitespace, use &quot;{&quot; and &quot;}&quot; as described below. <p>The command name is relative to the Postfix daemon directory (pathname is controlled by the <b>daemon_directory</b> configuration variable).</p> <p>The command argument syntax for specific commands is specified in the respective daemon manual page.</p> <p>The following command-line options have the same effect for all daemon programs:</p> </dd>
</dl> <dl> 
<dt><b>-D</b></dt> 
<dd>Run the daemon under control by the command specified with the <b>debugger_command</b> variable in the main.cf configuration file. See DEBUG_README for hints and tips.</dd> 
<dt><b>-o { </b><i>name</i> = <i>value</i><b> }</b> (long form, Postfix &gt;= 3.0)</dt> 
<dd>Override the named main.cf configuration parameter. The parameter value can refer to other parameters as <i>$name</i> etc., just like in main.cf. See <b><a href="/docs/linux/man/5-postconf/">postconf</a></b>(5) for syntax. <p>The &quot;long form&quot; supports whitespace in parameter values. Whitespace after the outer &quot;{&quot;, around &quot;=&quot;, and before the outer &quot;}&quot; is ignored. Example:</p>  <pre>/etc/postfix/master.cf:
    submission inet .... smtpd
        -o { smtpd_xxx_yyy = text with whitespace... }</pre> <p>NOTE: Over-zealous use of parameter overrides makes the Postfix configuration hard to understand and maintain. At a certain point, it might be easier to configure multiple instances of Postfix, instead of configuring multiple personalities via master.cf.</p> </dd> 
<dt><b>-o </b><i>name</i>=<i>value</i> (short form)</dt> 
<dd>Override the named main.cf configuration parameter. The parameter value can refer to other parameters as <i>$name</i> etc., just like in main.cf. See <b><a href="/docs/linux/man/5-postconf/">postconf</a></b>(5) for syntax. <p>The &quot;short form&quot; does not support whitespace around the &quot;=&quot; or in parameter values. To specify a parameter value that contains whitespace, use the long form described above, or use commas instead of spaces if the parameter supports that, or specify the value in main.cf. Example:</p>  <pre>/etc/postfix/master.cf:
    submission inet .... smtpd
        -o smtpd_xxx_yyy=$submission_xxx_yyy

/etc/postfix/main.cf
    submission_xxx_yyy = text with whitespace...</pre> <p>NOTE: Over-zealous use of parameter overrides makes the Postfix configuration hard to understand and maintain. At a certain point, it might be easier to configure multiple instances of Postfix, instead of configuring multiple personalities via master.cf.</p> </dd> 
<dt><b>-v</b></dt> 
<dd>Increase the verbose logging level. Specify multiple <b>-v</b> options to make a Postfix daemon process increasingly verbose.</dd> 
<dt><b>Command-line arguments that start with {</b></dt> 
 
<dt><b>Command-line arguments that contain whitespace</b></dt> 
 
<dt><b>Command-line arguments that must be empty</b></dt> 
<dd>Specify &quot;{&quot; and &quot;}&quot; around such arguments (Postfix 3.0 and later). The outer &quot;{&quot; and &quot;}&quot; will be removed, together with any leading or trailing whitespace in the remaining text.</dd>
</dl> <h2>SEE ALSO</h2>
<pre>master(8), process manager
postconf(5), configuration parameters</pre> <h2>README FILES</h2>
<pre></pre>
<p>Use &quot;<b>postconf readme_directory</b>&quot; or &quot;<b>postconf html_directory</b>&quot; to locate this information.</p>
<pre>BASIC_CONFIGURATION_README, basic configuration
DEBUG_README, Postfix debugging</pre> <h2>LICENSE</h2>
<pre></pre>
<p>The Secure Mailer license must be distributed with this software.</p> <h2>AUTHOR(S)</h2>
<pre>Initial version by
Magnus Baeck
Lund Institute of Technology
Sweden
Wietse Venema
IBM T.J. Watson Research
P.O. Box 704
Yorktown Heights, NY 10598, USA
Wietse Venema
Google, Inc.
111 8th Avenue
New York, NY 10011, USA</pre>
