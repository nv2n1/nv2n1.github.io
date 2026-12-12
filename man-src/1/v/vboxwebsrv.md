---

title: "vboxwebsrv(1)"
name: "vboxwebsrv"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vboxwebsrv/"
description: "vboxwebsrv – x86 virtualization solution"
---

<p> vboxwebsrv &#8211; x86 virtualization solution </p>
<h2>SYNOPSIS</h2>
<p> <code>vboxwebsrv</code> [<i>options</i>]</p>
<h2>DESCRIPTION</h2>
<p> Oracle VM VirtualBox web service (C) 2007-2019 Oracle Corporation All rights reserved. </p>
<p> Supported options (default values in brackets): <code>--help</code>, <code>-h</code>: Print this help message and exit. <code>--background</code>, <code>-b</code>: Run in background (daemon mode). <code>--host</code>, <code>-H</code>: The host to bind to (localhost). <code>--port</code>, <code>-p</code>: The port to bind to (18083). <code>--ssl</code>, <code>-s</code>: Enable SSL/TLS encryption. <code>--keyfile</code>, <code>-K</code>: Server key and certificate file, PEM format (&quot;&quot;). <code>--passwordfile</code>, <code>-a</code>: File name for password to server key (&quot;&quot;). <code>--cacert</code>, <code>-c</code>: CA certificate file, PEM format (&quot;&quot;). <code>--capath</code>, <code>-C</code>: CA certificate path (&quot;&quot;). <code>--dhfile</code>, <code>-D</code>: DH file name or DH key length in bits (&quot;&quot;). <code>--randfile</code>, <code>-r</code>: File containing seed for random number generator (&quot;&quot;). <code>--timeout</code>, <code>-t</code>: Session timeout in seconds; 0 = disable timeouts (300). <code>--check-interval</code>, <code>-i</code>: Frequency of timeout checks in seconds (5). <code>--threads</code>, <code>-T</code>: Maximum number of worker threads to run in parallel (100). <code>--keepalive</code>, <code>-k</code>: Maximum number of requests before a socket will be closed (100). <code>--authentication</code>, <code>-A</code>: Authentication method for the webservice (&quot;&quot;). <code>--verbose</code>, <code>-v</code>: Be verbose. <code>--pidfile</code>, <code>-P</code>: Name of the PID file which is created when the daemon was started. <code>--logfile</code>, <code>-F</code>: Name of file to write log to (no file). <code>--logrotate</code>, <code>-R</code>: Number of log files (0 disables log rotation). <code>--logsize</code>, <code>-S</code>: Maximum size of a log file to trigger rotation (bytes). <code>--loginterval</code>, <code>-I</code>: Maximum time interval to trigger log rotation (seconds). </p>
