---
title: "opendmarc(8)"
name: "opendmarc"
section: "8"
letter: "o"
url: "/docs/linux/man/8-opendmarc/"
description: "opendmarc – DMARC email policy filter for MTAs"
---

<p><b>opendmarc</b> - DMARC email policy filter for MTAs</p> <h2>SYNOPSIS</h2>
<pre><code>opendmarc [-A] [-c configfile] [-f] [-l] [-n] [-p socketspec] [-P pidfile] [-t file[,file[...]]] [-u userid[:group]] [-v] [-V]</code></pre><h2>DESCRIPTION</h2>
<p><b>opendmarc</b> implements the proposed <b>DMARC</b> specification for authentication of message and reporting of observed traffic.</p>
<p><b>opendmarc</b> uses the <i>milter</i> interface, originally distributed as part of version 8.11 of <b>sendmail(8),</b> to provide a DMARC processing service for mail transiting a milter-aware MTA.</p>
<p>Most, if not all, of the command line options listed below can also be set using a configuration file. See the <i>-c</i> option for details.</p>
<p><b>opendmarc</b> relies on addition of Authentication-Results fields by upstream filters on trusted hosts to collect input to the DMARC algorithm. It does not itself do DKIM or SPF evaluation.</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>-A</i></dt> 
<dd>Automatically re-start on failures. Use with caution; if the filter fails instantly after it starts, this can cause a tight <i><a href="/docs/linux/man/2-fork/">fork</a>(2)</i> loop. This can be mitigated using some values in the configuration file to limit restarting. See <i>opendmarc.conf(5).</i></dd> 
<dt><i>-c configfile</i></dt> 
<dd>Read the named configuration file. See the <i>opendmarc.conf(5)</i> man page for details. Values in the configuration file are overridden when their equivalents are provided on the command line until a configuration reload occurs. The OPERATION section describes how reloads are triggered. The default is to read a configuration file from <i>/etc/opendmarc.conf</i> if one exists, or otherwise to apply defaults to all values.</dd> 
<dt><i>-f</i></dt> 
<dd>Normally <i>opendmarc</i> forks and exits immediately, leaving the service running in the background. This flag suppresses that behaviour so that it runs in the foreground.</dd> 
<dt><i>-l</i></dt> 
<dd>Log via calls to <i><a href="/docs/linux/man/3-syslog/">syslog</a>(3)</i> any interesting activity.</dd> 
<dt><i>-n</i></dt> 
<dd>Parse the configuration file and command line arguments, reporting any errors found, and then exit. The exit value will be 0 if the filter would start up without complaint, or non-zero otherwise.</dd> 
<dt><i>-p socketspec</i></dt> 
<dd>Specifies the socket that should be established by the filter to receive connections from <i>sendmail(8)</i> in order to provide service. <i>socketspec</i> is in one of two forms: <i>local:path</i> which creates a UNIX domain socket at the specified <i>path,</i> or <i>inet:port[@host]</i> or <i>inet6:port[@host]</i> which creates a TCP socket on the specified <i>port</i> within the specified protocol family. If the <i>host</i> is not given as either a hostname or an IP address, the socket will be listening on all interfaces. If neither socket type is specified, <i>local</i> is assumed, meaning the parameter is interpreted as a path at which the socket should be created. If an IP address is used, it must be enclosed in square brackets. This parameter is mandatory.</dd> 
<dt><i>-P pidfile</i></dt> 
<dd>Specifies a file into which the filter should write its process ID at startup.</dd> 
<dt><i>-t file[,file[,...]]</i></dt> 
<dd>Reads email messages from the named files and processes them as if they were received by the filter. The service is not started, and actions normally sent back to the MTA will instead be printed on standard output.</dd> 
<dt><i>-u userid[:group]</i></dt> 
<dd>Attempts to be come the specified <i>userid</i> before starting operations. The process will be assigned all of the groups and primary group ID of the named <i>userid</i> unless an alternate <i>group</i> is specified. See the FILE PERMISSIONS section for more information.</dd> 
<dt><i>-v</i></dt> 
<dd>Increase verbose output during test mode (see <i>-t</i> above). May be specified more than once to request increasing amounts of output.</dd> 
<dt><i>-V</i></dt> 
<dd>Print the version number and supported canonicalization and signature algorithms, and then exit without doing anything else.</dd>
</dl> <h2>SIGNALS</h2>
<p>Upon receiving SIGUSR1, if the filter was started with a configuration file, it will be re-read and the new values used. Note that any command line overrides provided at startup time will be lost when this is done. Also, the following configuration file values (and their corresponding command line items, if any) are not reloaded through this process: AutoRestart (-A), AutoRestartCount, AutoRestartRate, Background, MilterDebug, PidFile (-P), Socket (-p), UMask, UserID (-u). The filter does not automatically check the configuration file for changes and reload.</p> <h2>VERSION</h2>
<p>This man page covers version 1.4.2 of <i>opendmarc.</i></p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2012, The Trusted Domain Project. All rights reserved.</p> <h2>SEE ALSO</h2>
<p><i>opendmarc.conf(5), sendmail(8)</i></p>
<p>Sendmail Operations Guide</p>
<p>RFC4408 - Sender Policy Framework</p>
<p>RFC5321 - Simple Mail Transfer Protocol</p>
<p>RFC5322 - Internet Messages</p>
<p>RFC5451 - Message Header Field for Indicating Message Authentication Status</p>
<p>RFC6376 - DomainKeys Identified Mail</p>
<p>RFC6591 - Authentication Failure Reporting Using the Abuse Reporting Format</p>
