---

title: "condor_fetchlog(1)"
name: "condor_fetchlog"
section: "1"
letter: "c"
url: "/docs/linux/man/1-condor_fetchlog/"
description: "Retrieve a daemon's log file that is located on another computer"
---

<p>condor_fetchlog – HTCondor Manual</p>
<p>Retrieve a daemon's log file that is located on another computer</p>

 <h2>SYNOPSIS</h2>
<p>condor_fetchlog [-help | -version ]</p><p>condor_fetchlog [-pool centralmanagerhostname[:portnumber]] [-master | -startd | -schedd | -collector | -negotiator | -kbdd ] machine-name subsystem[.extension]</p><h2>DESCRIPTION</h2>
<p><i>condor_fetchlog</i> contacts HTCondor running on the machine specified by <i>machine-name</i>, and asks it to return a log file from that machine. Which log file is determined from the <i>subsystem[.extension]</i> argument. The log file is printed to standard output. This command eliminates the need to remotely log in to a machine in order to retrieve a daemon's log file.</p>
<p>For security purposes of authentication and authorization, this command requires <b>ADMINISTRATOR</b> level of access.</p>
<p>The <i>subsystem[.extension]</i> argument is utilized to construct the log file's name. Without an optional <i>.extension</i>, the value of the configuration variable named <i>subsystem</i> _LOG defines the log file's name. When specified, the <i>.extension</i> is appended to this value.</p>
<p>The <i>subsystem</i> argument is any value <b>$(SUBSYSTEM)</b> that has a defined configuration variable of <b>$(SUBSYSTEM)_LOG</b>, or any of</p> <ul> <li><b>NEGOTIATOR_MATCH</b></li> <li>HISTORY &lt;href=&quot;../admin-manual/configuration/global.html#HISTORY&quot;&gt;</li> <li>STARTD_HISTORY &lt;href=&quot;../admin-manual/configuration/startd.html#STARTD_HISTORY&quot;&gt;</li>
</ul><p>A value for the optional <i>.extension</i> to the <i>subsystem</i> argument is typically one of the three strings:</p> <dl> 
<dt>1.</dt> 
<dd><b>.old</b></dd> 
<dt>2.</dt> 
<dd><b>.slot&lt;X&gt;</b></dd> 
<dt>3.</dt> 
<dd><b>.slot&lt;X&gt;.old</b></dd>
</dl><p>Within these strings, &lt;X&gt; is substituted with the slot number.</p>
<p>A <i>subsystem</i> argument of STARTD_HISTORY &lt;href=&quot;../admin-manual/configuration/startd.html#STARTD_HISTORY&quot;&gt; fetches all <i>condor_startd</i> history by concatenating all instances of log files resulting from rotation.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-help</b></dt> 
<dd>Display usage information</dd> 
<dt><b>-version</b></dt> 
<dd>Display version information</dd> 
<dt><b>-pool</b> <i>centralmanagerhostname[:portnumber]</i></dt> 
<dd>Specify a pool by giving the central manager's host name and an optional port number</dd> 
<dt><b>-master</b></dt> 
<dd>Send the command to the <i>condor_master</i> daemon (default)</dd> 
<dt><b>-startd</b></dt> 
<dd>Send the command to the <i>condor_startd</i> daemon</dd> 
<dt><b>-schedd</b></dt> 
<dd>Send the command to the <i>condor_schedd</i> daemon</dd> 
<dt><b>-collector</b></dt> 
<dd>Send the command to the <i>condor_collector</i> daemon</dd> 
<dt><b>-kbdd</b></dt> 
<dd>Send the command to the <i>condor_kbdd</i> daemon</dd>
</dl>
<h2>EXAMPLES</h2>
<p>To get the <i>condor_negotiator</i> daemon's log from a host named <b>head.example.com</b> from within the current pool:</p> 
<pre>$ condor_fetchlog head.example.com NEGOTIATOR
</pre>
<p>To get the <i>condor_startd</i> daemon's log from a host named <b>execute.example.com</b> from within the current pool:</p> 
<pre>$ condor_fetchlog execute.example.com STARTD
</pre>
<p>This command requested the <i>condor_startd</i> daemon's log from the <i>condor_master</i>. If the <i>condor_master</i> has crashed or is unresponsive, ask another daemon running on that computer to return the log. For example, ask the <i>condor_startd</i> daemon to return the <i>condor_master</i> 's log:</p> 
<pre>$ condor_fetchlog -startd execute.example.com MASTER
</pre>
<h2>EXIT STATUS</h2>
<p><i>condor_fetchlog</i> will exit with a status value of 0 (zero) upon success, and it will exit with the value 1 (one) upon failure.</p> <h2>Author</h2>
<p>HTCondor Team</p> <h2>Copyright</h2>
<p>1990-2026, Center for High Throughput Computing, Computer Sciences Department, University of Wisconsin-Madison, Madison, WI, US. Licensed under the Apache License, Version 2.0.</p>
