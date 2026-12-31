---
title: "faxqueue(5)"
name: "faxqueue"
section: "5"
letter: "f"
url: "/docs/linux/man/5-faxqueue/"
description: "faxqueue – sendfax fax spool queue control files"
---

<p>faxqueue – sendfax fax spool queue control files</p> <h2>SYNOPSIS</h2>
<pre><code>/var/spool/fax/outgoing/F*/JOB</code></pre><h2>DESCRIPTION</h2>
<p>The <i>JOB</i> files in the subdirectories of the outgoing fax spool directory, <i>/var/spool/fax/outgoing</i> build up a queue of faxes to be sent by <a href="/docs/linux/man/1-faxrunq/">faxrunq</a>(1). They are created by <a href="/docs/linux/man/1-faxspool/">faxspool</a>(1), can be viewed with <a href="/docs/linux/man/1-faxq/">faxq</a>(1), and be deleted by <a href="/docs/linux/man/1-faxrm/">faxrm</a>(1).</p>
 <h2>FORMAT</h2>
<p>The format of the JOB file is as follows:</p>
<p>Each line consists of a leading keyword and associated data (rest of the line). Some are required, some others are optional. The currently implemented keywords are:</p>
<dl> 
<dt><b>phone &lt;number&gt;</b></dt> 
<dd>The telephone number to send the fax to. Required.</dd> 
<dt><b>user &lt;user&gt;</b></dt> 
<dd>The originating user name (on the local machine). If no &quot;mail&quot; field is present, this user will get the status mail about the fax. Required.</dd> 
<dt><b>mail &lt;email&gt;</b></dt> 
<dd>If this field is present, <a href="/docs/linux/man/1-faxrunq/">faxrunq</a>(1) will send its status mail to the address given here. If not, <a href="/docs/linux/man/1-faxrunq/">faxrunq</a>(1) will use the &quot;user&quot; field. Optional.</dd> 
<dt><b>input &lt;file(s)&gt;</b></dt> 
<dd>The file names passed to <a href="/docs/linux/man/1-faxspool/">faxspool</a>(1). Optional, used only by <a href="/docs/linux/man/1-faxq/">faxq</a>(1).</dd> 
<dt><b>pages &lt;file(s)&gt;</b></dt> 
<dd>The file names, relative to the directory where the JOB file is found, that are to be sent with <a href="/docs/linux/man/8-sendfax/">sendfax</a>(8). The files have to exist, and be readable by the user that runs <a href="/docs/linux/man/1-faxrunq/">faxrunq</a>(1). Required, except if &quot;poll&quot; is used, then it's optional.</dd> 
<dt><b>priority &lt;0-9&gt;</b></dt> 
<dd>This can be used to set the priority for this job in the fax queue (higher priority jobs get sent before all lower-pri jobs). So far, only <i>faxrunqd</i> uses this field, <i>faxrunq</i> does NOT. 9 is the highest, 0 the lowest priority. 5 is the default.</dd> 
<dt><b>Status &lt;message&gt;</b></dt> 
<dd>Automatically appended by <a href="/docs/linux/man/1-faxrunq/">faxrunq</a>(1) after each run, tells the reader about successful and unsuccessful tries to send this job. If more than five &quot;FATAL&quot; errors are listed, the fax job is removed from the queue.</dd> 
<dt><b>verbose_to &lt;blurb&gt;</b></dt> 
<dd>A plain-text description of the receiver of the fax. Is returned, if present, in the mail messages &quot;your fax to &lt;blurb&gt;&quot;. Optional.</dd> 
<dt><b>time &lt;hhmm&gt;</b></dt> 
<dd>If present, <i>faxrunq</i> won't send this job before the given time. The format must be exactly &quot;hhmm&quot;, in 24-hr-format, otherwise faxrunq won't understand it. Optional. (Notice: this implies &quot;stop trying after midnight, until hh:mm next day&quot;)</dd> 
<dt><b>time &lt;hhmm&gt;-&lt;hhmm&gt;</b></dt> 
<dd>This format specifies a time window when sending this fax is permitted, e.g. &quot;time 2300-0500&quot;. This format will only work if you use <i>faxrunqd,</i> as support for it has not been implemented for <i>faxrunq</i> yet.</dd> 
<dt><b>poll</b></dt> 
<dd>Flag token. If present, faxrunq will try to poll the given phone number for documents (see &quot;sendfax -p&quot;).</dd> 
<dt><b>normal_res</b></dt> 
<dd>Flag token. If present, faxrunq will transmit all pages using normal resolution (see &quot;sendfax -n&quot;).</dd> 
<dt><b>acct_handle &lt;arbitrary string&gt;</b></dt> 
<dd>This is a pure comment field, but <a href="/docs/linux/man/8-sendfax/">sendfax</a>(8) will log it into its transaction log file. So this can be used as a customer handle, a job number, whatever you need to get the phone bills charged to the customer (the programs won't look at it, just pass it through). Optional.</dd> 
<dt><b>subject &lt;arbitrary string&gt;</b></dt> 
<dd>This is also a pure comment field, used only for informational purposes. <i>faxrunq</i> will return it in the sucess/failure mail. If you use <i>faxspool -s &lt;subj&gt;,</i> it will put this string on the cover page and in the JOB file.  </dd>
</dl> <h2>PERMISSIONS</h2>
<p>Starting with mgetty 1.1.29, the fax spool directory /var/spool/fax/outgoing is no longer world-writeable. It should be owned by the user 'uucp' and be mode 755. The <a href="/docs/linux/man/1-faxrunq/">faxrunq</a>(1) and faxrunqd(1) programs should also be run under that user ID if possible.</p>
<p>If the fax spool directory is world- or group-writeable, there are a number of denial of service or file overwrite / file access attacks possible that it's very hard to guard against. So don't do this!</p>
<p>If the fax spool directory has the proper permissions, there are currently no known attacks against faxrunq/faxrunqd, even if they run as &quot;root&quot;, but it's always more safe to run as untrusted user.</p>

 <h2>PROCESSING</h2>
<p>While a given JOB file is processed by <a href="/docs/linux/man/1-faxrunq/">faxrunq</a>(1), it's locked against sending it multiple times by temporarily renaming it to <i>JOB.locked,</i> thus it may happen that a <a href="/docs/linux/man/1-faxq/">faxq</a>(1) command doesn't show this job. ( <i><a href="/docs/linux/man/8-faxrunqd/">faxrunqd</a>(8)</i> is a bit smarter and does the locking by creating a hard link).</p>
<p>When a job is successfully sent, it's not deleted but the JOB file is renamed to <i>JOB.done.</i> Because of this, you can still see old jobs with &quot;faxq -o&quot;. You should regularly clean up the outgoing fax directory, removing old faxes. If you don't want this behaviour, edit the <a href="/docs/linux/man/1-faxrunq/">faxrunq</a>(1) config file and enable the option <i>delete-sent-jobs yes</i></p>
<p>When a job cannot be sent after several tries (excluding normal difficulties like the called number being busy or the modem being in use), the JOB file is renamed to <i>JOB.suspended.</i> To re-queue this job, call <i>faxq -r</i> -- this renames the JOB file back.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-faxrunq/">faxrunq</a>(1), <a href="/docs/linux/man/1-faxspool/">faxspool</a>(1), <a href="/docs/linux/man/1-faxrm/">faxrm</a>(1), <a href="/docs/linux/man/1-faxq/">faxq</a>(1), <a href="/docs/linux/man/8-faxrunqd/">faxrunqd</a>(8)</p>
