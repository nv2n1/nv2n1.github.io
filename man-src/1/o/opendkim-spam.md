---
title: "opendkim-spam(1)"
name: "opendkim-spam"
section: "1"
letter: "o"
url: "/docs/linux/man/1-opendkim-spam/"
description: "opendkim-spam – DKIM filter spam correlation tool"
---

<p><b>opendkim-spam</b> - DKIM filter spam correlation tool</p> <h2>SYNOPSIS</h2>
<pre><code>opendkim-spam [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>opendkim-spam</b> accepts a regular format message (RFC5322) on standard input and uses it to update a local SQL database being updated by <i>opendkim(8)</i> with an indiciation that a user believes the input message is spam or otherwise abusive. This feedback is important input toward developing DKIM-based domain reputation systems.</p>
<p>The tool is intended to be used directly from within shell-based mail readers such as <i><a href="/docs/linux/man/1-alpine/">alpine</a>(1)</i> or <i><a href="/docs/linux/man/1-mutt/">mutt</a>(1)</i> using a &quot;pipe&quot; command, which feeds the message being read to the specified program.</p>
<p>This tool is experimental. If the experiment proves useful, the feedback could be used as an input stream to a larger-scale collaborative feedback system that can be used to identify sources of signed mail that have good reputations.</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>-b backend</i></dt> 
<dd>Specifies the style of backend database in use. The default is &quot;yes&quot;.</dd> 
<dt><i>-c file</i></dt> 
<dd>Names a configuration file from which operating parameters will be read. The configuration file contains entries of the form &quot;key value&quot;, one per line. Empty lines or lines beginning with a hash (&quot;#&quot;) character are ignored. Command line equivalents for the configuration file are available as runtime overrides. The default configuration file location is <i>/etc/opendkim-spam.conf.</i> See the CONFIGURATION FILE section for a list of known values.</dd> 
<dt><i>-f</i></dt> 
<dd>Run in the foreground rather than executing as a background process. Intended mainly for debugging.</dd> 
<dt><i>-d name</i></dt> 
<dd>Indicates the name of the database to be accessed. The default is &quot;opendkim&quot;.</dd> 
<dt><i>-h host</i></dt> 
<dd>Specifies the host where the database server is running. The default is &quot;localhost&quot;.</dd> 
<dt><i>-o file</i></dt> 
<dd>Writes an update record to an OpenDKIM statistics file rather than directly to a database. There is no default. Note that if this option is used, all database-specific options are ignored.</dd> 
<dt><i>-p password</i></dt> 
<dd>Specifies the password to be used when authenticating to the database. The default is &quot;opendkim&quot;.</dd> 
<dt><i>-P port</i></dt> 
<dd>Specifies the port number where the database server is listening. The default depends on which backend is in use.</dd> 
<dt><i>-r reporter</i></dt> 
<dd>Provides the name of the site reporting the spam. If not provided, an attempt will be made to extract this information from the topmost Received header field from the input message.</dd> 
<dt><i>-s column</i></dt> 
<dd>Names the database column whose value should be incremented as a result of this user action. The default is &quot;spam&quot;.</dd> 
<dt><i>-u user</i></dt> 
<dd>Identifies the database user to be used when connecting to the database. The default is &quot;opendkim&quot;.</dd> 
<dt><i>-v</i></dt> 
<dd>Requests verbose output. Can be specified multiple times for more and more information.</dd> 
<dt><i>-V</i></dt> 
<dd>Print version number and exit.</dd>
</dl> <h2>CONFIGURATION FILE</h2>
<p>The configuration file used by <b>opendkim-spam(1)</b> is expected to be a text file. Empty lines or lines starting with a hash (&quot;#&quot;) character are ignored. All other lines should consist of a parameter name followed by one or more whitespace characters, then followed by its intended value.</p>
<p>Parameters generally match command line options (specified above), but when present the command line options override the configuration file options. The list of configuration file parameters and their command line equivalents are as follows; see above for descriptions:</p>
<dl> 
<dt><i>Background</i></dt> 
<dd>-f (opposite meaning)</dd> 
<dt><i>DatabaseBackend</i></dt> 
<dd>-b</dd> 
<dt><i>DatabaseName</i></dt> 
<dd>-d</dd> 
<dt><i>DatabaseHost</i></dt> 
<dd>-h</dd> 
<dt><i>DatabasePassword</i></dt> 
<dd>-p</dd> 
<dt><i>DatabasePort</i></dt> 
<dd>-P</dd> 
<dt><i>DatabaseSpamColumn</i></dt> 
<dd>-s</dd> 
<dt><i>DatabaseUser</i></dt> 
<dd>-u</dd> 
<dt><i>ReporterID</i></dt> 
<dd>-r</dd> 
<dt><i>SkipReceived</i></dt> 
<dd>An integer that defines a number of Received fields that should be skipped while searching for the one that was also seen by <b>opendkim(8)</b> so that this command refers to the same Received field. Defaults to 0.</dd> 
<dt><i>StatisticsFile</i></dt> 
<dd>-o</dd>
</dl> <h2>NOTES</h2>
<p>It is possible to compile this application without SQL support, in which case only the <i>StatisticsFile</i> setting has any meaning (and, in fact, it is required in that case).</p> <h2>VERSION</h2>
<p>This man page covers the version of <i>opendkim-spam</i> that shipped with version 2.11.0 of <i>OpenDKIM.</i></p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2011, 2012, The Trusted Domain Project. All rights reserved.</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-alpine/">alpine</a>(1),</i> <i><a href="/docs/linux/man/1-mutt/">mutt</a>(1),</i> <i>opendkim(8)</i></p>
<p>RFC6376 - DomainKeys Identified Mail</p>
