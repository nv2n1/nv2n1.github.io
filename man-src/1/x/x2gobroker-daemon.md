---
title: "x2gobroker-daemon(1)"
name: "x2gobroker-daemon"
section: "1"
letter: "x"
url: "/docs/linux/man/1-x2gobroker-daemon/"
description: "x2gobroker{,-daemon,-ssh} – Session Broker for X2Go"
---

<p>x2gobroker{,-daemon,-ssh} – Session Broker for X2Go</p> <h2>SYNOPSIS</h2>
<p>x2gobroker [ options ]</p><p>x2gobroker-daemon [ options ]</p><p>x2gobroker-ssh [ options ]</p><h2>DESCRIPTION</h2>
<p><b>x2gobroker</b> (resp. <b>x2gobroker-daemon</b>) is a Python Tornado based implementation of the X2Go Session Broker API. <b>x2gobroker-ssh</b> is the same application but designed for usage via SSH (as a command line tool).</p>
<p>The HTTP(S) implementation of <b>x2gobroker</b> is normally executed either through the host's init system or via the WSGI module in your httpd server. The SSH implementation is executed by X2Go clients through SSH.</p>
<p>See the included README and TODO for further information on <b>x2gobroker</b>.</p> <h2>GENERAL OPTIONS</h2>
<p><b>x2gobroker{,-daemon,-ssh}</b> accepts the following common options:</p>
<dl> 
<dt><b>-M, --mode {HTTP|SSH}</b></dt> 
<dd>Set X2Go Session Broker into HTTP or SSH mode. If this option is omitted, then SSH is the default mode. If <b>x2gobroker-daemon</b> is used as executable name, then the default mode is HTTP(S).</dd> 
<dt><b>-C, --config FILENAME</b></dt> 
<dd>Specify an alternative configuration file name, default is: <i>/etc/x2go/x2gobroker.conf</i>.</dd> 
<dt><b>-d, --debug</b></dt> 
<dd>Enable debugging code. This also makes http's POST method available as GET method, which then allows it to test the broker API through a normal web browser.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Display a help with all available command line options and exit.</dd>
</dl> <h2>SSH MODE COMMAND LINE OPTIONS</h2>
<p><b>x2gobroker-ssh</b>, i.e., when run from the command line or via SSH, accepts/requires these additional options:</p>
<dl> 
<dt><b>--task {listsessions, selectsession, setpass, testcon}</b></dt> 
<dd>Specify the either of the known broker tasks (listsessions, selectsession, setpass, testcon). This parameter is compulsory, the command execution will fail if it is omitted.</dd> 
<dt><b>--user USERNAME</b></dt> 
<dd>If <b>x2gobroker</b> is run by the `magic' user (the x2gobroker account by default), then the x2gobroker is allowed to change its user context and do queries on behalf of the user specified with this parameter.</dd> 
<dt><b>--auth-cookie, --auth-id AUTHENTICATION_COOKIE</b></dt> 
<dd>It is possible to enforce a stronger authentication via an additional pre-shared authentication cookie. This authentication cookie must be stored in a client-side file so that X2Go Client can access it and then pass it on to the X2Go Session Broker (via the X2Go Client option --auth-id=&lt;fullpath-to-file&gt;) while authenticating against the broker. <p>The server-side cookie hash can be set in <i>/etc/x2go/x2gobroker.conf</i> (option: my-cookie). You have to set the option require-cookie-auth to true to enable the additional cookie comparison in the X2Go Session Broker.</p> </dd> 
<dt><b>--profile-id, --sid SESSION_PROFILE_ID</b></dt> 
<dd>For the <i>selectsession</i> task the session profile ID has to be given as an additional parameter.</dd> 
<dt><b>--backend BACKEND_NAME</b></dt> 
<dd>Query another than the default broker backend.</dd>
</dl> <h2>HTTP(S) DAEMON OPTIONS</h2>
<p><b>x2gobroker-daemon</b> in standalone HTTP(S) daemon mode accepts these additional options:</p>
<dl> 
<dt><b>-b, --bind ADDRESS:PORT</b></dt> 
<dd>The [address:]port that the Tornado http-engine will bind to (default: 127.0.0.1:8080).</dd> 
<dt><b>-D, --daemonize</b></dt> 
<dd>Fork this application to background and detach from the running terminal.</dd> 
<dt><b>-P, --pidfile</b></dt> 
<dd>Custom PID file location when daemonizing (default: <i>&lt;RUNDIR&gt;/x2gobroker/x2gobroker-daemon.pid</i>).</dd> 
<dt><b>-L, --logdir</b></dt> 
<dd>Directory where stdout/stderr will be redirected after having daemonized (default: <i>/var/log/x2gobroker/</i>).</dd> 
<dt><b>-D, --drop-privileges</b></dt> 
<dd>If started as root, drop privileges to uid X2GO_DAEMON_USER and gid X2GO_DAEMON_GROUP (as configured in <i>/etc/x2go/broker/defaults.conf</i> on systemd systems or <i>/etc/defaults/python-x2gobroker</i> on SystemV systems).</dd>
</dl> <h2>SECURITY NOTICE / DISCLAIMER</h2>
<p>Users are advised to not misinterpret X2Go Session Broker's capabilities as a security feature. Even when using X2Go Session Broker, it is still possible for users to locally configure an X2Go Client with any settings they want, and use that to connect. So if you're trying to keep users from running a certain application on the host, using X2Go Session Broker to &quot;lock&quot; the configuration is the *wrong* way. The users will still be able to run that application by creating their own, local configuration file and using that.</p>
<p>To keep users from running an application on the server, you have to use <i>filesystem permissions</i> on the X2Go Server. In the simplest case, this means setting chmod 750 or 550 on the particular application on the host, and making sure the users in question are not the owner and also not a member of the group specified for the application.</p> <h2>FILES</h2>
<p>/etc/x2go/x2gobroker.conf, /etc/x2go/broker/* (configuration files)</p>
<p>/etc/default/python-x2gobroker, /etc/default/x2gobroker-daemon (environment for X2Go Session Broker when run as a standalone daemon via SystemV or upstart)</p>
<p>/var/log/x2gobroker/* (log files of X2Go Session Broker)</p> <h2>SEE ALSO</h2>
<p><b>/usr/share/doc/x2gobroker</b></p> <h2>AUTHOR</h2>
<p>This manual has been written for the X2Go project by Mike Gabriel &lt;mike.gabriel@das-netzwerkteam.de&gt;.</p>
