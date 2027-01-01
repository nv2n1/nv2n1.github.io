---
title: "ntp_time(3)"
name: "ntp_time"
section: "3"
letter: "n"
url: "/docs/linux/man/3-ntp_time/"
description: "ntp_time – Tcl Time Service Client"
---

<p>ntp_time – Tcl Time Service Client</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require time ?1.2.2?</p><p>::time::gettime ?options? timeserver ?port?</p><p>::time::getsntp ?options? timeserver ?port?</p><p>::time::configure ?options?</p><p>::time::cget name</p><p>::time::unixtime token</p><p>::time::status token</p><p>::time::error token</p><p>::time::reset token ?reason?</p><p>::time::wait token</p><p>::time::cleanup token</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package implements a client for the RFC 868 TIME protocol (<i>http://www.rfc-editor.org/rfc/rfc868.txt</i>) and also a minimal client for the RFC 2030 Simple Network Time Protocol (<i>http://www.rfc-editor.org/rfc/rfc2030.txt</i>). RFC 868 returns the time in seconds since 1 January 1900 to either tcp or udp clients. RFC 2030 also gives this time but also provides a fractional part which is not used in this client.</p> <h2>COMMANDS</h2>
<dl> 
<dt><b>::time::gettime</b> ?<i>options</i>? <i>timeserver</i> ?<i>port</i>?</dt> 
<dd>Get the time from <i>timeserver</i>. You may specify any of the options listed for the <b>configure</b> command here. This command returns a token which must then be used with the remaining commands in this package. Once you have finished, you should use <b>cleanup</b> to release all resources. The default port is <b>37</b>.</dd> 
<dt><b>::time::getsntp</b> ?<i>options</i>? <i>timeserver</i> ?<i>port</i>?</dt> 
<dd>Get the time from an SNTP server. This accepts exactly the same arguments as <b>::time::gettime</b> except that the default port is <b>123</b>. The result is a token as per <b>::time::gettime</b> and should be handled in the same way. <p>Note that it is unlikely that any SNTP server will reply using tcp so you will require the <b>tcludp</b> or the <b>ceptcl</b> package. If a suitable package can be loaded then the udp protocol will be used by default.</p> </dd> 
<dt><b>::time::configure</b> ?<i>options</i>?</dt> 
<dd>Called with no arguments this command returns all the current configuration options and values. Otherwise it should be called with pairs of option name and value.</dd>
</dl> <dl> 
<dt><b>-protocol</b> <i>number</i></dt> 
<dd>Set the default network protocol. This defaults to udp if the tcludp package is available. Otherwise it will use tcp.</dd> 
<dt><b>-port</b> <i>number</i></dt> 
<dd>Set the default port to use. RFC 868 uses port <b>37</b>, RFC 2030 uses port <b>123</b>.</dd> 
<dt><b>-timeout</b> <i>number</i></dt> 
<dd>Set the default timeout value in milliseconds. The default is 10 seconds.</dd> 
<dt><b>-command</b> <i>number</i></dt> 
<dd>Set a command procedure to be run when a reply is received. The procedure is called with the time token appended to the argument list.</dd> 
<dt><b>-loglevel</b> <i>number</i></dt> 
<dd>Set the logging level. The default is 'warning'.</dd>
</dl> <dl> 
<dt><b>::time::cget</b> <i>name</i></dt> 
<dd>Get the current value for the named configuration option.</dd> 
<dt><b>::time::unixtime</b> <i>token</i></dt> 
<dd>Format the returned time for the unix epoch. RFC 868 time defines time 0 as 1 Jan 1900, while unix time defines time 0 as 1 Jan 1970. This command converts the reply to unix time.</dd> 
<dt><b>::time::status</b> <i>token</i></dt> 
<dd>Returns the status flag. For a successfully completed query this will be <i>ok</i>. May be <i>error</i> or <i>timeout</i> or <i>eof</i>. See also <b>::time::error</b></dd> 
<dt><b>::time::error</b> <i>token</i></dt> 
<dd>Returns the error message provided for requests whose status is <i>error</i>. If there is no error message then an empty string is returned.</dd> 
<dt><b>::time::reset</b> <i>token</i> <i>?reason?</i></dt> 
<dd>Reset or cancel the query optionally specfying the reason to record for the <b>error</b> command.</dd> 
<dt><b>::time::wait</b> <i>token</i></dt> 
<dd>Wait for a query to complete and return the status upon completion.</dd> 
<dt><b>::time::cleanup</b> <i>token</i></dt> 
<dd>Remove all state variables associated with the request.</dd>
</dl>
 <pre>% set tok [::time::gettime ntp2a.mcc.ac.uk]
% set t [::time::unixtime $tok]
% ::time::cleanup $tok
</pre> <pre>% set tok [::time::getsntp pool.ntp.org]
% set t [::time::unixtime $tok]
% ::time::cleanup $tok
</pre> <pre>proc on_time {token} {
   if {[time::status $token] eq &quot;ok&quot;} {
      puts [clock format [time::unixtime $token]]
   } else {
      puts [time::error $token]
   }
   time::cleanup $token
}
time::getsntp -command on_time pool.ntp.org
</pre> <h2>AUTHORS</h2>
<p>Pat Thoyts</p> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>ntp</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>SEE ALSO</h2>
<p>ntp</p> <h2>KEYWORDS</h2>
<p>NTP, SNTP, rfc 2030, rfc 868, time</p> <h2>CATEGORY</h2>
<p>Networking</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2002, Pat Thoyts &lt;patthoyts@users.sourceforge.net&gt;
</pre>
