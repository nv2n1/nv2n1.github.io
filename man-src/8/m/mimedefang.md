---
title: "mimedefang(8)"
name: "mimedefang"
section: "8"
letter: "m"
url: "/docs/linux/man/8-mimedefang/"
description: "mimedefang – Sendmail MIME mail filter"
---

<p>mimedefang – Sendmail MIME mail filter</p> <h2>SYNOPSIS</h2>
<p>mimedefang prcap</p><p>mimedefang -p connection -m mx_socket_name -U user [options]</p><h2>DESCRIPTION</h2>
<p><b>mimedefang</b> is a filter built around Sendmail 8.11's <i>milter</i> API for mail filters. It collects each incoming message and runs a filter on the message. This is useful for deleting attachments which may be a security risk on poorly-designed systems like Microsoft Windows.</p>
<p><b>mimedefang</b> does not actually run the Perl filter; instead, it communicates with <b><a href="/docs/linux/man/8-mimedefang-multiplexor/">mimedefang-multiplexor</a></b>(8), which manages a pool of persistent Perl processes. See the <b>mimedefang-multiplexor</b> man page for additional information.</p>
 <h2>OPTIONS</h2>
<p>If you invoke <b>mimedefang</b> with the single argument <b>prcap</b>, it prints information about the version of Milter it is linked against and exits. Otherwise, you should invoke <b>mimedefang</b> as shown in the second line of the SYNOPSIS.</p>

<dl> 
<dt><b>-U <i>user</i></b></dt> 
<dd>Runs <b>mimedefang</b> as <i>user</i> rather than <i>root</i>. The <i>user</i> argument must match the argument to <b>mimedefang-multiplexor</b>'s <b>-U</b> option as well.  </dd> 
<dt><b>-y</b></dt> 
<dd>If the <b>-y</b> command-line option is given, MIMEDefang will call smfi_setsymlist to set the list of macros it wants. <i>This function</i> <i>leaked memory in versions of Sendmail prior to 8.14.4</i> so by default we do not call it. If you are running an older version of sendmail, you should explicitly set the list of macros you want in the Sendmail configuration file.  </dd> 
<dt><b>-z <i>spooldir</i></b></dt> 
<dd>Set the spool directory to <i>spooldir</i>. If this option is omitted, the spool directory defaults to /var/spool/MIMEDefang.  </dd> 
<dt><b>-p <i>connection</i></b></dt> 
<dd>The <b>-p</b> switch is required and specifies the <i>milter</i> connection type. Typically, you should run <b>mimedefang</b> on the same computer as <b>sendmail</b>. Therefore, you should use a UNIX-domain socket for the connection type. The suggested value for the <b>-p</b> switch is <b>mimedefang.sock</b> under the spool directory.  </dd> 
<dt><b>-m <i>mx_socket_name</i></b></dt> 
<dd>Specifies the socket for communicating with <b><a href="/docs/linux/man/8-mimedefang-multiplexor/">mimedefang-multiplexor</a></b>(8). The <i>mx_socket_name</i> specifies the path of the UNIX-domain socket. See <b><a href="/docs/linux/man/8-mimedefang-multiplexor/">mimedefang-multiplexor</a></b>(8) for details.  </dd> 
<dt><b>-b <i>backlog</i></b></dt> 
<dd>Sets the &quot;backlog&quot; argument to the <b><a href="/docs/linux/man/2-listen/">listen</a></b>(2) system call to <i>backlog</i>. If this option is omitted, then the operating-system default backlog is used.  </dd> 
<dt><b>-G</b></dt> 
<dd>Normally, <b>mimedefang</b> uses a umask of 077 when creating the milter socket and files. If you would like the socket to be readable and writeable by the group and files to be group-readable, supply the <b>-G</b> option. This causes the umask to be 007 whenever UNIX-domain sockets are created and 027 whenever files are created. <i>Note</i>: if your milter library is too old to have the smfi_opensocket() function, the <b>-G</b> option causes <b>mimedefang</b> to use a umask of 007 throughout its execution. <p>Note that by default, /var/spool/MIMEDefang is created with mode 0700. If you use the <b>-G</b> option, you probably should change the mode to 0750.</p>  </dd> 
<dt><b>-d</b></dt> 
<dd>The <b>-d</b> switch causes <b>mimedefang</b> <i>not</i> to delete the temporary spool files it creates for incoming messages. This is for debugging purposes only and should <i>never</i> be used on a production mail server.  </dd> 
<dt><b>-r</b></dt> 
<dd>Causes <b>mimedefang</b> to perform a relay check before processing any messages. It calls into a user-supplied Perl function called <b>filter_relay</b> with the IP address and host name of the sending relay. (See <b><a href="/docs/linux/man/5-mimedefang-filter/">mimedefang-filter</a></b>(5) for details.)  </dd> 
<dt><b>-H</b></dt> 
<dd>Causes <b>mimedefang</b> to perform a HELO check before processing any messages. It calls into a user-supplied Perl function called <b>filter_helo</b> with the IP address and host name of the sending relay, and the HELO argument. (See <b><a href="/docs/linux/man/5-mimedefang-filter/">mimedefang-filter</a></b>(5) for details.)   </dd> 
<dt><b>-s</b></dt> 
<dd>Causes <b>mimedefang</b> to perform a sender check before processing the message body. It calls into a user-supplied Perl function called <b>filter_sender</b> with the envelope address of the sender. (See <b><a href="/docs/linux/man/5-mimedefang-filter/">mimedefang-filter</a></b>(5) for details.)  </dd> 
<dt><b>-t</b></dt> 
<dd>Causes <b>mimedefang</b> to perform recipient checks before processing the message body. It calls into a user-supplied Perl function called <b>filter_recipient</b> with the envelope address of each recipient. (See <b><a href="/docs/linux/man/5-mimedefang-filter/">mimedefang-filter</a></b>(5) for details.)  </dd> 
<dt><b>-q</b></dt> 
<dd>Permits the multiplexor to queue new connections. See the section QUEUEING REQUESTS in the mimedefang-multiplexor man page. Note that this option and the <b>-R</b> option are mutually-exclusive. If you supply <b>-q</b>, then <b>-R</b> is ignored.  </dd> 
<dt><b>-k</b></dt> 
<dd>Causes <b>mimedefang</b> <i>not</i> to delete working directories if a filter fails. This lets you obtain the message which caused the filter to fail and determine what went wrong. <b>mimedefang</b> logs the directory containing the failed message using syslog.  </dd> 
<dt><b>-P <i>fileName</i></b></dt> 
<dd>Causes <b>mimedefang</b> to write its process-ID (after becoming a daemon) to the specified file. The file will be owned by root.  </dd> 
<dt><b>-o <i>fileName</i></b></dt> 
<dd>Causes mimedefang to use <i>fileName</i> as a lock file to avoid multiple instances from running. If you supply <b>-P</b> but not <b>-o</b>, then mimedefang constructs a lock file by appending &quot;.lock&quot; to the pid file. However, this is less secure than having a root-owned pid file in a root-owned directory and a lock file writable by the user named by the <b>-U</b> option. (The lock file must be writable by the <b>-U</b> user.)  </dd> 
<dt><b>-R <i>num</i></b></dt> 
<dd>Normally, <b>mimedefang</b> tempfails a new SMTP connection if there are no free workers. Supplying the <b>-R</b> <i>num</i> option makes <b>mimedefang</b> tempfail new connections if there are fewer than <i>num</i> free workers, <i>unless</i> the connection is from the local host. This allows you to favour connections from localhost so your clientmqueue doesn't build up. Note that supplying <b>-R 0</b> is subtly different from omitting the option; in this case, <b>mimedefang</b> permits new connections from localhost to queue, but not connections from other hosts (unless you also supply the <b>-q</b> option.) <p>The purpose of the <b>-R</b> option is to reserve resources for clientmqueue runs. Otherwise, on a very busy mail server, clientmqueue runs can starve for a long time, leading to delays for locally-generated or streamed mail. We recommend using a small number for <i>num</i>; probably no more than 3 or 10% of the total number of workers (whichever is smaller.)</p> <p>Note that this option and the <b>-q</b> option are mutually-exclusive. If you supply <b>-q</b>, then <b>-R</b> is ignored.</p>  </dd> 
<dt><b>-C</b></dt> 
<dd>Conserve file descriptors by opening and closing disk files more often. (Disk files are never held open across Milter callbacks.) While this shortens the length of time a file descriptor is open, it also leaves more opportunities for the open to fail. We do not recommend the use of this flag except on very busy systems that exhibit failures due to a shortage of file descriptors.  </dd> 
<dt><b>-T</b></dt> 
<dd>Causes <b>mimedefang</b> to log the run-time of the Perl filter using syslog.  </dd> 
<dt><b>-x <i>string</i></b></dt> 
<dd>Add <i>string</i> as the content of the X-Scanned-By: header. If you set <i>string</i> to the empty string (i.e. -x &quot;&quot;), then no X-Scanned-By: header will be added.  </dd> 
<dt><b>-X</b></dt> 
<dd>Do not add an X-Scanned-By: header. Specifying -X is equivalent to specifying -x &quot;&quot;.  </dd> 
<dt><b>-D</b></dt> 
<dd>Do not fork into the background and become a daemon. Instead, stay in the foreground. Useful mainly for debugging or if you have a supervisory process managing <b>mimedefang</b>.  </dd> 
<dt><b>-M</b></dt> 
<dd>This option is obsolete; it is accepted for backward-compatibility, but is ignored.  </dd> 
<dt><b>-N</b></dt> 
<dd>Normally, <b>mimedefang</b> sees all envelope recipients, even ones that Sendmail knows to be invalid. If you don't want Sendmail to perform a milter callback for recipients it knows to be invalid, invoke <b>mimedefang</b> with the -N flag. <i>Please note that this</i> <i>flag only works with Sendmail and Milter 8.14.0 and newer. It has</i> <i>no effect if you're running an older version of Sendmail or Milter.</i>  </dd> 
<dt>-S <i>facility</i></dt> 
<dd>Specifies the syslog facility for log messages. The default is <i>mail</i>. See <b><a href="/docs/linux/man/3-openlog/">openlog</a></b>(3) for a list of valid facilities. You can use either the short name (&quot;mail&quot;) or long name (&quot;LOG_MAIL&quot;) for the facility name.  </dd> 
<dt>-a <i>macro</i></dt> 
<dd>Pass the value of the specified Sendmail macro through to the Perl filter. You can repeat the -a option to write more macros than the built-in defaults. Note that in addition to asking <b>mimedefang</b> to pass the macro value to the filter, you must configure Sendmail to pass the macro through to <b>mimedefang</b> using the confMILTER_MACROS_ENVFROM definition in Sendmail's m4 configuration file.  </dd> 
<dt><b>-c</b></dt> 
<dd>Strip &quot;bare&quot; carriage-returns (CR) characters from the message body. A bare CR should never appear in an e-mail message. Older versions of <b>mimedefang</b> used to strip them out automatically, but now they are left in by default. The <b>-c</b> option enables the older behavior.</dd> 
<dt><b>-h</b></dt> 
<dd>Print usage information and exit.  </dd>
</dl> <h2>OPERATION</h2>
<p>When <b>mimedefang</b> starts, it connects to <b>sendmail</b> using the <i>milter</i> API. (See the Sendmail 8.11 documentation.) For each incoming message, <b>mimedefang</b> creates a temporary directory and saves information in the directory. At various phases during the SMTP conversation, <b>mimedefang</b> communicates with <b>mimedefang-multiplexor</b> to perform various operations. <b>mimedefang-multiplexor</b> manages a pool of persistent Perl processes that actually perform the mail scanning operations.</p>

<p>When a Perl process scans an e-mail, the temporary spool directory contains certain files; details of the communication protocol between <b>mimedefang</b> and the Perl script are in <b><a href="/docs/linux/man/7-mimedefang-protocol/">mimedefang-protocol</a></b>(7).</p>
 <h2>WARNINGS</h2>
<p><b>mimedefang</b> does violence to the flow of e-mail. The Perl filter is quite picky and assumes that MIME e-mail messages are well-formed. While I have tried to make the script safe, I take <i>no responsibility</i> for lost or mangled e-mail messages or any security holes this script may introduce.</p>
 <h2>AUTHOR</h2>
<p><b>mimedefang</b> was written by Dianne Skoll &lt;dfs@roaringpenguin.com&gt;. The <b>mimedefang</b> home page is <i>http://www.mimedefang.org/</i>.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-mimedefang-pl/">mimedefang.pl</a>(8), <a href="/docs/linux/man/5-mimedefang-filter/">mimedefang-filter</a>(5), <a href="/docs/linux/man/8-mimedefang-multiplexor/">mimedefang-multiplexor</a>(8), <a href="/docs/linux/man/7-mimedefang-protocol/">mimedefang-protocol</a>(7), mimedefang-release(8)</p>
