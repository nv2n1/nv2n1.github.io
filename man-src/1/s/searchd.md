---
title: "searchd(1)"
name: "searchd"
section: "1"
letter: "s"
url: "/docs/linux/man/1-searchd/"
description: "searchd – Sphinxsearch network daemon."
---

<p>searchd – Sphinxsearch network daemon.</p> <h2>SYNOPSIS</h2>
<p>searchd [--config CONFIGFILE] [--cpustats] [--iostats] [--index INDEX] [--port PORT]</p><p>searchd --status [--config CONFIGFILE] [--pidfile PIDFILE]</p><p>searchd --stop [--config CONFIGFILE] [--pidfile PIDFILE]</p><h2>DESCRIPTION</h2>
<p>Sphinx is a collection of programs that aim to provide high quality fulltext search.</p>
<p>Searchd is the second of the two principle tools as part of Sphinx. <b>searchd</b> is the part of the system which actually handles searches; it functions as a server and is responsible for receiving queries, processing them and returning a dataset back to the different APIs for client applications.</p>
<p>Unlike <b>indexer</b>, <b>searchd</b> is not designed to be run either from a regular script or command-line calling, but instead either as a daemon to be called from <i>init.d</i> (on Unix/Linux type systems) or to be called as a service (on Windows-type systems). so not all of the command line options will always apply, and so will be build-dependent.</p> <h2>OPTIONS</h2>
<p>These programs follow the usual GNU command line syntax, with long options starting with two dashes (`-').</p>
<p>The options available to searchd on all builds are:</p>
<p><b>--config</b><i>CONFIGFILE</i>, <b>-c</b><i>CONFIGFILE</i></p>
<p>Tell <b>searchd</b> to use the given file as its configuration, just as with <b>indexer</b>.</p>
<p><b>--console</b></p>
<p>Force <b>searchd</b> into console mode; typically it will be running as a conventional server application, and will aim to dump information into the log files (as specified in sphinx.conf). Sometimes though, when debugging issues in the configuration or the daemon itself, or trying to diagnose hard-to-track-down problems, it may be easier to force it to dump information directly to the console/command line from which it is being called. Running in console mode also means that the process will not be forked (so searches are done in sequence) and logs will not be written to. (It should be noted that console mode is not the intended method for running searchd.)</p><p>You can invoke it as such:</p>
 <pre>$ searchd --config /home/myuser/sphinx.conf --console</pre> <p><b>--cpustats</b></p>
<p>Used to provide actual CPU time report (in addition to wall time) in both query log file (for every given query) and status report (aggregated). It depends on <i>clock_gettime()</i> system call and might therefore be unavailable on certain systems.</p><p>You might start searchd thus:</p>
 <pre>$ searchd --config /home/myuser/sphinx.conf --cpustats</pre> <p><b>--help</b>, <b>-h</b>, <b>--?</b>, <b>-?</b></p>
<p>List all of the parameters that can be called in your particular build of <b>searchd</b>.</p>
<p><b>--index</b> <i>INDEX</i>, <b>-i</b> <i>INDEX</i></p>
<p>Serve only the specified index. Like <b>--port</b>, this is usually for debugging purposes; more long-term changes would generally be applied to the configuration file itself.</p><p>Usage example:</p>
 <pre>$ searchd --index myindex</pre> <p><b>--iostats</b></p>
<p>Used in conjuction with the logging options (the <b>query_log</b> will need to have been activated in sphinx.conf) to provide more detailed information on a per-query basis as to the input/output operations carried out in the course of that query, with a slight performance hit and of course bigger logs. Further details are available under the query log format section.</p><p>You might start searchd thus:</p>
 <pre>$ searchd --config /home/myuser/sphinx.conf --iostats</pre> <p><b>--listen</b>, <b>-l</b> <i>( address &quot;:&quot; port | port | path ) [ &quot;:&quot; protocol ]</i></p>
<p>Works as <b>--port</b>, but allow you to specify not only the port, but full path, as IP address and port, or Unix-domain socket path, that <b>searchd</b> will listen on. Otherwords, you can specify either an IP address (or hostname) and port number, or just a port number, or Unix socket path. If you specify port number but not the address, searchd will listen on all network interfaces. Unix path is identified by a leading slash. As the last param you can also specify a protocol handler (listener) to be used for connections on this socket. Supported protocol values are 'sphinx' (Sphinx 0.9.x API protocol) and 'mysql41' (MySQL protocol used since 4.1 upto at least 5.1).</p>
<p><b>--logdebug, --logdebugv, --logdebugvv</b></p>
<p>Enable additional debug output in the daemon log. Should only be needed rarely, to assist with debugging issues that could not be easily reproduced on request. <b>--logdebug</b> causes daemon to fire general debug messages. <b>--logdebugv</b> and <b>--logdebugvv</b> points to 'verbose' and 'very verbose' debug info. The last could really flood your logfile.</p>
<p><b>--nodetach</b></p>
<p>Do not 'daemonize', or, do not detach into background. Apart debug purposes, this switch is useful when you manage sphinx with upstart init daemon. In this case actual 'daemonizing' will be done by upstart itself, and also all tasks like starting, stopping, reloading the config and respawning on crash will be done by the system, not the sphinx.</p>
<p><b>--pidfile</b> <i>PIDFILE</i></p>
<p>Explicitly state a PID file, where the process information is stored regarding <b>searchd</b>, used for inter-process communications (for example, <b>indexer</b> will need to know the PID to contact <b>searchd</b> for rotating indexes). Normally, <b>searchd</b> would use a PID if running in regular mode (i.e. not with <b>--console</b>), but it is possible that you will be running it in console mode whilst the index is being updated and rotated, for which a PID file will be needed.</p><p>Example:</p>
 <pre>$ searchd --config /home/myuser/sphinx.conf --pidfile /home/myuser/sphinx.pid</pre> <p><b>--replay-flags</b> <i>OPTIONS</i></p>
<p>Specify a list of extra binary log replay options. The supported options are:</p>
<p>•<b>accept-desc-timestamp</b>, ignore descending transaction timestamps and replay such transactions anyway (the default behavior is to exit with an error).</p>
<p>Example:</p>
 <pre>$ searchd --replay-flags=accept-desc-timestamp</pre> <p><b>--port</b> <i>PORT</i>, <b>-p</b> <i>PORT</i></p>
<p>Specify the <i>port</i> that <b>searchd</b> should listen on, usually for debugging purposes. This will usually default to <b>9312</b>, but sometimes you need to run it on a different port. Specifying it on the command line will override anything specified in the configuration file. The valid range is 0 to 65535, but ports numbered 1024 and below usually require a privileged account in order to run. Look also the <b>--listen</b> option, it will give you more possibilities to tune here.</p><p>An example of usage:</p>
 <pre>$ searchd --port 9313</pre> <p><b>--safetrace</b></p>
<p>Forces <b>searchd</b> to only use system backtrace() call in crash reports. In certain (rare) scenarios, this might be a &quot;safer&quot; way to get that report. This is a debugging option.</p>
<p><b>--status</b></p>
<p>Query running <b>searchd</b> instance status, using the connection details from the (optionally) provided configuration file. It will try to connect to the running instance using the first configured UNIX socket or TCP port. On success, it will query for a number of status and performance counter values and print them. You can use <i>Status()</i> API call to access the very same counters from your application.</p><p>Examples:</p>
 <pre>$ searchd --status
$ searchd --config /home/myuser/sphinx.conf --status</pre> <p><b>--stop</b></p>
<p>Asynchronously stop <b>searchd</b>, using the details of the PID file as specified in the sphinx.conf file, so you may also need to confirm to <b>searchd</b> which configuration file to use with the <b>--config</b> option. NB, calling <b>--stop</b> will also make sure any changes applied to the indexes with <i>UpdateAttributes()</i> will be applied to the index files themselves.</p><p>Example:</p>
 <pre>$ searchd --config /home/myuser/sphinx.conf --stop</pre> <p><b>--stopwait</b></p>
<p>Synchronously stop <b>searchd</b>. <b>--stop</b> essentially tells the running instance to exit (by sending it a <i>SIGTERM</i>) and then immediately returns. <b>--stopwait</b> will also attempt to wait until the running <b>searchd</b> instance actually finishes the shutdown (eg. saves all the pending attribute changes) and exits.</p><p>Example:</p>
 <pre>$ searchd --config /home/myuser/sphinx.conf --stopwait</pre> <p>Possible exit codes are as follows:</p>

<p>•0 on success;</p>

<p>•1 if connection to running <b>searchd</b> daemon failed;</p>

<p>•2 if daemon reported an error during shutdown;</p>

<p>•3 if daemon crashed during shutdown</p> <p><b>--strip-path</b></p>
<p>Strip the path names from all the file names referenced from the index (<i>stopwords</i>, <i>wordforms</i>, <i>exceptions</i>, etc). This is useful for picking up indexes built on another machine with possibly different path layouts.</p> <h2>SIGNALS</h2>
<p>Last but not least, as every other daemon, <b>searchd</b> supports a number of signals.</p>
<p>SIGTERM</p>
<p>Initiates a clean shutdown. New queries will not be handled; but queries that are already started will not be forcibly interrupted.</p>
<p>SIGHUP</p>
<p>Initiates index rotation. Depending on the value of <b>seamless_rotate</b> setting, new queries might be shortly stalled; clients will receive temporary errors.</p>
<p>SIGUSR1</p>
<p>Forces reopen of searchd log and query log files, letting you implement log file rotation.</p> <h2>AUTHOR</h2>
<p>Andrey Aksenoff (shodan@sphinxsearch.com). This manual page is written by Alexey Vinogradov (klirichek@sphinxsearch.com), using the one written by Christian Hofstaedtler ch+debian-packages@zeha.at for the <b>Debian</b> system (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 any later version published by the Free Software Foundation.</p>
<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.</p> <h2>SEE ALSO</h2>
<p><b>indexer</b>(1), <b>search</b>(1), <b>indextool</b>(1)</p>
<p>Sphinx and it's programs are documented fully by the <i>Sphinx reference manual</i> available in /usr/share/doc/sphinxsearch.</p>
