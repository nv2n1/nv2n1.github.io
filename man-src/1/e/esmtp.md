---

title: "esmtp(1)"
name: "esmtp"
section: "1"
letter: "e"
url: "/docs/linux/man/1-esmtp/"
description: "esmtp – libESMTP to Sendmail compatibility interface"
---

<p>esmtp – libESMTP to Sendmail compatibility interface</p>
 <h2>SYNOPSIS</h2>
<p>esmtp [flags] [address ...] sendmail [flags] [address ...]</p><p>mailq sendmail -bp</p><p>newaliases sendmail -bi</p><h2>DESCRIPTION</h2>
<p><b>Esmtp</b> is a send-only <b>sendmail</b> emulator for machines which normally retrieve their mail from a centralized mailhub using programs such as <b>fetchmail</b>.</p>
<p><b>Esmtp</b> does not attempt to provide all the functionality of <b>sendmail</b>: it is intended to be used by mail user agents as <b>mutt</b>.</p>
 <h2>OPTIONS</h2>
<p>Most <b>sendmail</b> options are irrelevant to <b>esmtp</b> . Those marked ``ignored'' or ``default'' have no effect on mail transfer. Those marked ``unsupported'' are fatal errors.</p>

<dl> 
<dt><b>-Ac</b> (ignored)</dt> 
<dd>Use submit.cf even if the operation mode does not indicate an initial mail submission.  </dd> 
<dt><b>-Am</b> (ignored)</dt> 
<dd>Use sendmail.cf even if the operation mode indicates an initial mail submission.  </dd> 
<dt><b>-B</b> <i>type</i></dt> 
<dd>Set the body type to <i>type</i>. Current legal values are 7BIT or 8BITMIME.  </dd> 
<dt><b>-ba</b> (unsupported)</dt> 
<dd>Go into ARPANET mode.  </dd> 
<dt><b>-bd</b> (unsupported)</dt> 
<dd>Run as a daemon.  </dd> 
<dt><b>-bD</b> (unsupported)</dt> 
<dd>Same as <b>-bd</b> except runs in foreground.  </dd> 
<dt><b>-bh</b> (unsupported)</dt> 
<dd>Print the persistent host status database.  </dd> 
<dt><b>-bH</b> (unsupported)</dt> 
<dd>Purge expired entries from the persistent host status database.  </dd> 
<dt><b>-bi</b> (ignored)</dt> 
<dd>Initialize the alias database.  </dd> 
<dt><b>-bm</b> (default)</dt> 
<dd>Deliver mail in the usual way.  </dd> 
<dt><b>-bp</b></dt> 
<dd>Print a listing of the queue(s).  </dd> 
<dt><b>-bP</b> (unsupported)</dt> 
<dd>Print number of entries in the queue(s); only available with shared memory support.  </dd> 
<dt><b>-bs</b> (unsupported)</dt> 
<dd>Use the SMTP protocol as described in RFC821 on standard input and output.  </dd> 
<dt><b>-bt</b> (unsupported)</dt> 
<dd>Run in address test mode.  </dd> 
<dt><b>-bv</b> (unsupported)</dt> 
<dd>Verify names only - do not try to collect or deliver a message.  </dd> 
<dt><b>-C</b> <i>file</i></dt> 
<dd>Use alternate configuration file.  </dd> 
<dt><b>-d</b> <i>X</i> (ignored)</dt> 
<dd>Set debugging value to <i>X</i>.  </dd> 
<dt><b>-F</b> <i>fullname</i></dt> 
<dd>Set the full name of the sender.  </dd> 
<dt><b>-f</b> <i>name</i></dt> 
<dd>Sets the name of the ``from'' person (i.e., the envelope sender of the mail). This address may also be used in the From: header if that header is missing during initial submission. The envelope sender address is used as the recipient for delivery status notifications and may also appear in a Return-Path: header. <p>This address is also used to select from different identities in the configuration file.</p> <p>If no envelope sender is specified in the command line then the default identity's address is used.</p>  </dd> 
<dt><b>-G</b> (ignored)</dt> 
<dd>Relay (gateway) submission of a message.  </dd> 
<dt><b>-h</b> <i>N</i> (ignored)</dt> 
<dd>Set the hop count to <i>N</i>.  </dd> 
<dt><b>-I</b> (ignored)</dt> 
<dd>Same as <b>-bi</b>.  </dd> 
<dt><b>-i</b> (ignored)</dt> 
<dd>Ignore dots alone on lines by themselves in incoming messages. This should be set if you are reading data from a file.  </dd> 
<dt><b>-L</b> <i>tag</i> (ignored)</dt> 
<dd>Set the identifier used in syslog messages to the supplied <i>tag</i>.  </dd> 
<dt><b>-N</b> <i>dsn</i></dt> 
<dd>Set delivery status notification conditions to <i>dsn</i>, which can be `never' for no notifications or a comma separated list of the values `failure' to be notified if delivery failed, `delay' to be notified if delivery is delayed, and `success' to be notified when the message is successfully delivered.  </dd> 
<dt><b>-n</b> (default)</dt> 
<dd>Don't do aliasing.  </dd> 
<dt><b>-O</b> <i>option</i>=<i>value</i> (ignored)</dt> 
<dd>Set option <i>option</i> to the specified <i>value</i>. This form uses long names.  </dd> 
<dt><b>-o</b> <i>x value</i> (ignored)</dt> 
<dd>Set option <i>x</i> to the specified <i>value</i>. This form uses single character names only.  </dd> 
<dt><b>-p</b> <i>protocol</i> (ignored)</dt> 
<dd>Set the name of the protocol used to receive the message.  </dd> 
<dt><b>-q</b>[<i>time</i>] (ignored)</dt> 
<dd>Process saved messages in the queue at given intervals.  </dd> 
<dt><b>-qp</b>[<i>time</i>] (ignored)</dt> 
<dd>Similar to <b>-q</b><i>time</i>, except that instead of periodically forking a child to process the queue, forks a single persistent child for each queue that alternates between processing the queue and sleeping.  </dd> 
<dt><b>-qf</b> (ignored)</dt> 
<dd>Process saved messages in the queue once and do not fork(), but run in the foreground.  </dd> 
<dt><b>-qG</b> <i>name</i> (ignored)</dt> 
<dd>Process jobs in queue group called <i>name</i> only.  </dd> 
<dt><b>-q</b>[<i>!</i>]<b>I</b> <i>substr</i> (ignored)</dt> 
<dd>Limit processed jobs to those containing <i>substr</i> as a substring of the queue id or not when <i>!</i> is specified.  </dd> 
<dt><b>-q</b>[<i>!</i>]<b>R</b> <i>substr</i> (ignored)</dt> 
<dd>Limit processed jobs to those containing <i>substr</i> as a substring of one of the recipients or not when <i>!</i> is specified.  </dd> 
<dt><b>-q</b>[<i>!</i>]<b>S</b> <i>substr</i> (ignored)</dt> 
<dd>Limit processed jobs to those containing <i>substr</i> as a substring of the sender or not when <i>!</i> is specified.  </dd> 
<dt><b>-R</b> <i>return</i></dt> 
<dd>Set the amount of the message to be returned if the message bounces. The <i>return</i> parameter can be `full' to return the entire message or `hdrs' to return only the headers. In the latter case also local bounces return only the headers.  </dd> 
<dt><b>-r</b> <i>name</i></dt> 
<dd>An alternate and obsolete form of the <b>-f</b> flag.  </dd> 
<dt><b>-t</b></dt> 
<dd>Read message for recipients. To:, Cc:, and Bcc: lines will be scanned for recipient addresses. The Bcc: line will be deleted before transmission.  </dd> 
<dt><b>-V</b> <i>envid</i></dt> 
<dd>Set the original envelope id.  </dd> 
<dt><b>-v</b></dt> 
<dd>Go into verbose mode.  </dd> 
<dt><b>-X</b> <i>logfile</i></dt> 
<dd>Log all traffic in and out of mailers in the indicated log file.  </dd> 
<dt><b>--</b></dt> 
<dd>Stop processing command flags and use the rest of the arguments as addresses.  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt> <br/> ~/.esmtprc</dt> 
<dd>User configuration file. Only read if no configuration file is specified on the command line.  </dd> 
<dt>/etc/esmtprc</dt> 
<dd>System configuration file. Only read if no configuration file is specified on the command line and there is no user configuration file.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-esmtprc/">esmtprc</a>(5), <a href="/docs/linux/man/1-fetchmail/">fetchmail</a>(1)</p>
 <h2>AUTHOR</h2>
<p>José Fonseca</p>
