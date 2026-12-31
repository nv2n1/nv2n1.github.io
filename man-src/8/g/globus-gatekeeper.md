---
title: "globus-gatekeeper(8)"
name: "globus-gatekeeper"
section: "8"
letter: "g"
url: "/docs/linux/man/8-globus-gatekeeper/"
description: "globus-gatekeeper – Authorize and execute a grid service on behalf of a user"
---

<p>globus-gatekeeper – Authorize and execute a grid service on behalf of a user</p> <h2>SYNOPSIS</h2>
<p>globus-gatekeeper [-help]</p><p>globus-gatekeeper -conf PARAMETER_FILE [-test] [-d | -debug] [-inetd | -f] [-p PORT | -port PORT] [-l LOGFILE | -logfile LOGFILE] [-lf LOG_FACILITY] [-acctfile ACCTFILE] [-e LIBEXECDIR] [-launch_method { fork_and_exit | fork_and_wait | dont_fork }] [-grid_services SERVICEDIR] [-globusid GLOBUSID] [-gridmap GRIDMAP] [-x509_cert_dir TRUSTED_CERT_DIR] [-x509_cert_file TRUSTED_CERT_FILE] [-x509_user_cert CERT_PATH] [-x509_user_key KEY_PATH] [-x509_user_proxy PROXY_PATH] [-k] [-globuskmap KMAP] [-pidfile PIDFILE]</p><h2>DESCRIPTION</h2>
<p>The <b>globus-gatekeeper</b> program is a meta-server similar to <b>inetd</b> or*xinetd* that starts other services after authenticating a TCP connection using GSSAPI and mapping the client’s credential to a local account.</p>
<p>The most common use for the <b>globus-gatekeeper</b> program is to start instances of the <b><a href="/docs/linux/man/8-globus-job-manager/">globus-job-manager</a></b>(8) service. A single <b>globus-gatekeeper</b> deployment can handle multiple different service configurations by having entries in the /etc/grid-services/ directory.</p>
<p>Typically, users interact with the <b>globus-gatekeeper</b> program via client applications such as <b><a href="/docs/linux/man/1-globusrun/">globusrun</a></b>(1), <b><a href="/docs/linux/man/1-globus-job-submit/">globus-job-submit</a></b>(1), or tools such as CoG jglobus or Condor-G.</p>
<p>The full set of command-line options to <b>globus-gatekeeper</b> consists of:</p>
<p><b>-help</b></p>
<p>Display a help message to standard error and exit</p>
<p><b>-conf </b><b></b><i>PARAMETER_FILE</i></p>
<p>Load configuration parameters from <i>PARAMETER_FILE</i>. The parameters in that file are treated as additional command-line options.</p>
<p><b>-test</b></p>
<p>Parse the configuration file and print out the POSIX user id of the <b>globus-gatekeeper</b> process, service home directory, service execution directory, and X.509 subject name and then exits.</p>
<p><b>-d, -debug</b></p>
<p>Run the <b>globus-gatekeeper</b> process in the foreground.</p>
<p><b>-inetd</b></p>
<p>Flag to indicate that the <b>globus-gatekeeper</b> process was started via <b>inetd</b> or a similar super-server. If this flag is set and the <b>globus-gatekeeper</b> was not started via inetd, a warning will be printed in the gatekeeper log.</p>
<p><b>-f</b></p>
<p>Flag to indicate that the <b>globus-gatekeeper</b> process should run in the foreground. This flag has no effect when the <b>globus-gatekeeper</b> is started via inetd.</p>
<p><b>-p </b><b></b><i>PORT</i><b>, -port </b><b></b><i>PORT</i></p>
<p>Listen for connections on the TCP/IP port <i>PORT</i>. This option has no effect if the <b>globus-gatekeeper</b> is started via inetd or a similar service. If not specified and the gatekeeper is running as root, the default of 2119 is used. Otherwise, the gatekeeper defaults to an ephemeral port.</p>
<p><b>-home </b><b></b><i>PATH</i></p>
<p>Sets the gatekeeper deployment directory to <i>PATH</i>. This is used to interpret relative paths for accounting files, libexecdir, certificate paths, and also to set the GLOBUS_LOCATION environment variable in the service environment. If not specified, the gatekeeper looks for service executables in /usr/sbin, configuration in /etc, and writes logs and accounting files to /var/log.</p>
<p><b>-l </b><b></b><i>LOGFILE</i><b>, -logfile </b><b></b><i>LOGFILE</i></p>
<p>Write log entries to <i>LOGFILE</i>. If <i>LOGFILE</i> is equal to logoff or LOGOFF, then logging will be disabled, both to file and to syslog.</p>
<p><b>-lf </b><b></b><i>LOG_FACILITY</i></p>
<p>Open syslog using the <i>LOG_FACILITY</i>. If not specified, LOG_DAEMON will be used as the default when using syslog.</p>
<p><b>&lt;option&gt;-acctfile </b><b></b><i>ACCTFILE</i><b>&lt;/option&gt;</b></p>
<p>Set the path to write accounting records to <i>ACCTFILE</i>. If not set, records will be written to the log file.</p>
<p><b>-e </b><b></b><i>LIBEXECDIR</i></p>
<p>Look for service executables in <i>LIBEXECDIR</i>. If not specified, the sbin subdirectory of the parameter to <i>-home</i> is used, or /usr/sbin if that is not set.</p>
<p><b>-launch_method </b><b>fork_and_exit</b><b> | </b><b>fork_and_wait</b><b> | </b><b>dont_fork</b></p>
<p>Determine how to launch services. The method may be either fork_and_exit (the service runs completely independently of the gatekeeper, which exits after creating the new service process), fork_and_wait (the service is run in a separate process from the gatekeeper but the gatekeeper does not exit until the service terminates), or dont_fork, where the gatekeeper process becomes the service process via the <b>exec</b>() system call.</p>
<p><b>-grid_services </b><b></b><i>SERVICEDIR</i></p>
<p>Look for service descriptions in <i>SERVICEDIR</i>.</p>
<p><b>-globusid </b><b></b><i>GLOBUSID</i></p>
<p>Sets the GLOBUSID environment variable to <i>GLOBUSID</i>. This variable is used to construct the gatekeeper contact string if it can not be parsed from the service credential.</p>
<p><b>-gridmap </b><b></b><i>GRIDMAP</i></p>
<p>Use the file at <i>GRIDMAP</i> to map GSSAPI names to POSIX user names.</p>
<p><b>-x509_cert_dir </b><b></b><i>TRUSTED_CERT_DIR</i></p>
<p>Use the directory <i>TRUSTED_CERT_DIR</i> to locate trusted CA X.509 certificates. The gatekeeper sets the environment variable X509_CERT_DIR to this value.</p>
<p><b>-x509_user_cert </b><b></b><i>CERT_PATH</i></p>
<p>Read the service X.509 certificate from <i>CERT_PATH</i>. The gatekeeper sets the X509_USER_CERT environment variable to this value.</p>
<p><b>-x509_user_key </b><b></b><i>KEY_PATH</i></p>
<p>Read the private key for the service from <i>KEY_PATH</i>. The gatekeeper sets the X509_USER_KEY environment variable to this value.</p>
<p><b>-x509_user_proxy </b><b></b><i>PROXY_PATH</i></p>
<p>Read the X.509 proxy certificate from <i>PROXY_PATH</i>. The gatekeeper sets the X509_USER_PROXY environment variable to this value.</p>
<p><b>-k</b></p>
<p>Use the &lt;command&gt;globus-k5&lt;/command&gt; command to acquire Kerberos 5 credentials before starting the service.</p>
<p><b>-globuskmap </b><b></b><i>KMAP</i></p>
<p>Use <i>KMAP</i> as the path to the Grid credential to kerberos initialization mapping file.</p>
<p><b>-pidfile </b><b></b><i>PIDFILE</i></p>
<p>Write the process id of the <b>globus-gatekeeper</b> to the file named by <i>PIDFILE</i>.</p> <h2>ENVIRONMENT</h2>
<p>The following environment variables affect the execution of <b>globus-gatekeeper</b>:</p>
<p><b>X509_CERT_DIR</b></p>
<p>Directory containing X.509 trust anchors and signing policy files.</p>
<p><b>X509_USER_PROXY</b></p>
<p>Path to file containing an X.509 proxy.</p>
<p><b>X509_USER_CERT</b></p>
<p>Path to file containing an X.509 user certificate.</p>
<p><b>X509_USER_KEY</b></p>
<p>Path to file containing an X.509 user key.</p>
<p><b>GLOBUS_LOCATION</b></p>
<p>Default path to gatekeeper service files.</p> <h2>FILES</h2>
<p>The following files affect the execution of <b>globus-gatekeeper</b>:</p>
<p><b>/etc/grid-services/</b><b></b><i>SERVICENAME</i></p>
<p>Service configuration for <i>SERVICENAME</i>.</p>
<p><b>/etc/grid-security/grid-mapfile</b></p>
<p>Default file mapping Grid identities to POSIX identities.</p>
<p><b>/etc/globuskmap</b></p>
<p>Default file mapping Grid identities to Kerberos 5 principals.</p>
<p><b>/etc/globus-nologin</b></p>
<p>File to disable the <b>globus-gatekeeper</b> program.</p>
<p><b>/var/log/globus-gatekeeper.log</b></p>
<p>Default gatekeeper log.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-globus-k5/">globus-k5</a></b>(8), <b><a href="/docs/linux/man/1-globusrun/">globusrun</a></b>(1), <b><a href="/docs/linux/man/8-globus-job-manager/">globus-job-manager</a></b>(8)</p> <h2>AUTHOR</h2>
<p>Copyright © 1999-2016 University of Chicago</p>
