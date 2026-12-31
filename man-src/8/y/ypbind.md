---
title: "ypbind(8)"
name: "ypbind"
section: "8"
letter: "y"
url: "/docs/linux/man/8-ypbind/"
description: "ypbind – NIS binding process"
---

<p>ypbind – NIS binding process</p> <h2>SYNOPSIS</h2>
<p>ypbind [-c] [-d | -debug] [-verbose] [-n | -forground] [-broadcast] [-broken-server] [-ypset] [-ypsetme] [-no-ping] [-f configfile] [-local-only] [-ping-interval ping-interval] [-p port]</p><p>ypbind --version</p><h2>DESCRIPTION</h2>
<p><b>ypbind</b> finds the server for NIS domains and maintains the NIS binding information. The client (normally the NIS routines in the standard C library) could get the information over RPC from <b>ypbind</b> or read the binding files. The binding files resides in the directory /var/yp/binding and are conventionally named <b>[domainname].[version]</b>. The supported versions are 1, 2 and 3. There could be several such files since it is possible for an NIS client to be bound to more than one domain.</p>
<p>After a binding has been established, <b>ypbind</b> will send YPPROC_DOMAIN requests to the current NIS server at 5 minutes intervals. If it doesn't get an response or the NIS server reports that he doesn't have this domain any longer, <b>ypbind</b> will search for a new NIS server. You could tell <b>ypbind</b> to use network broadcasts to find a new server, what is insecure, or you could give it a list of known secure servers. In this case <b>ypbind</b> will send a ping to all servers in the order in which they are listed in the config file and use the first one which answers.</p>
<p>Unless the option <b>-debug</b> is used, ypbind detaches itself from the controlling terminal and puts itself into background. <b>ypbind</b> uses <b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3) for logging errors and warnings. At startup or when receiving signal SIGHUP, <b>ypbind</b> parses the file /etc/yp.conf and tries to use the entries for its initial binding.</p>
<p>A broadcast entry in the configuration file will overwrite a ypserver/server entry and a ypserver/server entry broadcast. If all given server are down, <b>ypbind</b> will <b>not</b> switch to use broadcast. <b>ypbind</b> will try at first /etc/hosts and then <b>DNS</b> for resolving the hosts names from /etc/yp.conf. If <b>ypbind</b> couldn't reconfigure the search order, it will use only <b>DNS</b>. If <b>DNS</b> isn't available, you could only use IP-addresses in /etc/hosts. <b>ypbind</b> could only reconfigure the search order with glibc 2.x. If the <b>-broadcast</b> option is specified, <b>ypbind</b> will ignore the configuration file. If the file does not exist or if there are no valid entries, <b>ypbind</b> exit.</p> <h2>OPTIONS</h2>
<p><b>-broadcast</b></p>
<p>Send a broadcast to request the information needed to bind to a specific NIS server. With this option, /etc/yp.conf will be ignored.</p>
<p><b>-ypset</b></p>
<p>Allow <b>root</b> from any remote machine to change the binding for a domain via the <b><a href="/docs/linux/man/8-ypset/">ypset</a></b>(8) command. By default, no one can change the binding. This option is really insecure. If you change a binding for a domain, all the current known servers for this domain will be forgotten. If the new server goes down, <b>ypbind</b> will use the old searchlist.</p>
<p><b>-ypsetme</b></p>
<p>The same as <b>-ypset</b>, but only <b>root</b> on the local machine is allowed to change the binding. Such requests are only allowed from <b>loopback</b>.</p>
<p><b>-c</b></p>
<p><b>ypbind</b> only checks if the config file has syntax errors and exits.</p>
<p><b>-d</b>, <b>-debug</b></p>
<p>starts <b>ypbind</b> in debug mode. <b>ypbind</b> will not put itself into background, and error messages and debug output are written to standard error.</p>
<p><b>-n</b>, <b>-foreground</b></p>
<p><b>ypbind</b> will not put itself into backgroun.</p>
<p><b>-v</b>, <b>-verbose</b></p>
<p>Causes <b>ypbind</b> to <a href="/docs/linux/man/2-syslog/">syslog</a>(2) any and all changes in the server its bound to.</p>
<p><b>-broken-server</b></p>
<p>Lets <b>ypbind</b> accept answers from servers running on an illegal port number. This should usually be avoided, but is required by some <b><a href="/docs/linux/man/8-ypserv/">ypserv</a></b>(8) versions.</p>
<p><b>-no-ping</b></p>
<p><b>ypbind</b> will not check if the binding is alive. This option is for use with dialup connections to prevent <b>ypbind</b> from keeping the connection unnecessarily open or causing auto-dials.</p>
<p><b>-f</b> configfile</p>
<p><b>ypbind</b> will use <b>configfile</b> and not /etc/yp.conf</p>
<p><b>-local-only</b></p>
<p><b>ypbind</b> will only bind to the loopback device and is not reachable from a remote network.</p>
<p><b>-i</b>, <b>-ping-interval</b> ping-interval</p>
<p>The default value for <b>ypbind</b> to check, if a NIS server is still reachable, is 20 seconds. With this options another frequency in seconds can be specified.</p>
<p><b>-p</b> port</p>
<p>The privileged port number that <b>ypbind</b> should use to bind itself.</p>
<p><b>--version</b></p>
<p>Prints the version number</p> <h2>FILES</h2>
<p>/etc/yp.conf</p>
<p>configuration file.</p>
<p>/var/yp/binding/[domainname].[version]</p>
<p>binding file containing information about each NIS domain.</p>
<p>/var/run/ypbind.pid</p>
<p>contains the process id of the currently running <b>ypbind</b> master process.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3), <b><a href="/docs/linux/man/1-domainname/">domainname</a></b>(1), <b><a href="/docs/linux/man/5-yp-conf/">yp.conf</a></b>(5), <b>ypdomainname</b>(8), <b><a href="/docs/linux/man/1-ypwhich/">ypwhich</a></b>(1), <b><a href="/docs/linux/man/8-ypserv/">ypserv</a></b>(8), <b><a href="/docs/linux/man/8-ypset/">ypset</a></b>(8)</p> <h2>AUTHOR</h2>
<p><b>ypbind-mt</b> was written by Thorsten Kukuk &lt;kukuk@thkukuk.de&gt;.</p>
