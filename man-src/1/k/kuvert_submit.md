---
title: "kuvert_submit(1)"
name: "kuvert_submit"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kuvert_submit/"
description: "kuvert_submit – MTA wrapper for mail submission to kuvert(1)"
---

<p>kuvert_submit – MTA wrapper for mail submission to kuvert(1)</p> <h2>SYNOPSIS</h2>
<pre><code>kuvert_submit [sendmail-options] [recipients...]</code></pre><h2>DESCRIPTION</h2>
<p>Kuvert_submit submits an email either directly to <b>sendmail</b>(8) or enqueues it for <b>kuvert</b>(1) for further processing. kuvert_submit should be called by your MUA instead of your usual MTA to enable kuvert to intercept and process the outgoing mails. Please see your MUA's documentation about how to override the MTA to be used.</p>
<p>Kuvert_submit transparently invokes &quot;/usr/sbin/sendmail&quot; directly if it cannot find a ~/.kuvert configuration file, or if the -bv option is given. Otherwise, it enqueues the email in the queue directory specified in the configuration file. If that fails or if the configuration file is invalid, kuvert_submit prints an error message to STDERR and terminates with exit code 1. On successful submission, kuvert_submit terminates with exit code 0.</p>
<p>Kuvert_submit also logs messages to syslog with the facility &quot;mail&quot;.</p> <h2>OPTIONS</h2>
<p>If it runs the MTA directly then kuvert_submit passes all options through to /usr/sbin/sendmail. Otherwise, it ignores all options except -f and -t (and -bv which triggers a direct sendmail pass-through).</p>
<dl> 
<dt>-f &lt;emailaddress&gt;</dt> 
<dd>Sets the envelope sender. Kuvert_submit passes this on to kuvert.</dd> 
<dt>-t</dt> 
<dd>Tells an MTA to use the recipients in the mail instead of any commandline arguments. If -t is not given then kuvert_submit passes the recipients from the commandline on to kuvert.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>~/.kuvert</dt> 
<dd>The configuration file read by kuvert and kuvert_submit. If not present, kuvert_submit calls /usr/sbin/sendmail directly.</dd> 
<dt>~/.kuvert_queue</dt> 
<dd>The default queue directory.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>kuvert</b>(1)</p> <h2>AUTHOR</h2>
<p>Alexander Zangerl &lt;az@snafu.priv.at&gt;</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>copyright 1999-2008 Alexander Zangerl &lt;az@snafu.priv.at&gt;</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License version 2 as published by the Free Software Foundation.</p>
