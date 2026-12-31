---

title: "faxq(1)"
name: "faxq"
section: "1"
letter: "f"
url: "/docs/linux/man/1-faxq/"
description: "faxq – display fax jobs queued by faxspool(1)"
---

<p>faxq – display fax jobs queued by <a href="/docs/linux/man/1-faxspool/">faxspool</a>(1)</p> <h2>SYNOPSIS</h2>
<pre><code>faxq [&lt;command&gt;] [-osa] [-v] [-r&lt;job&gt;] [-rall] [-P&lt;job&gt;&lt;prio&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>Display the fax queue set up by <a href="/docs/linux/man/1-faxspool/">faxspool</a>(1).</p>
<p><i>faxq</i> looks for all the jobs queued by <a href="/docs/linux/man/1-faxspool/">faxspool</a>(1) to /var/spool/fax/outgoing/*. For each job in the queue, <i>faxq</i> displays some status informations about it. If no options are specified, one line per queued fax job is printed, displaying the job number, sender, number of pages and target fax number.</p>
 <h2>COMMANDS</h2>
<p><b>faxq stop</b> stops the fax queue processing by creating the file /var/spool/fax/outgoing/stop. This command works only if you have write access to the spool directory. Depending on local setup, this means ``root only'' or ``fax administrator group''. If you don't have write access, an error message is printed.</p>
<p><b>faxq start</b> re-starts a previously stopped fax queue, by removing the ``stop'' file. As for <i>faxq stop</i> this only works if you have write access.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b></dt> 
<dd>Tells <i>faxq</i> to print a more verbose report for each job (multiple lines).</dd> 
<dt><b>-o</b></dt> 
<dd>Show old jobs, already sent but still in the queue directory, too.</dd> 
<dt><b>-s</b></dt> 
<dd>Show suspended jobs (stopped because of too many fatal errors during sending). You can restart those jobs with <i>faxq -r &lt;job&gt;</i></dd> 
<dt><b>-a</b></dt> 
<dd>Show all jobs (active, old, suspended).</dd> 
<dt><b>-r &lt;job&gt;</b></dt> 
<dd>Restart job with the given ID(s) (&quot;-r F012345&quot; or &quot;-r F01234*&quot;).</dd> 
<dt><b>-r all</b></dt> 
<dd>Restart ALL suspended jobs. Every suspended job in the queue (that you have write permissions for) will be requeued. Use <i>faxrm</i> to delete jobs that you do not want to be sent!</dd> 
<dt><b>-P &lt;job&gt; &lt;prio&gt;</b></dt> 
<dd>Change the priority of fax job &lt;job&gt; to &lt;prio&gt;. Example: &quot;faxq -P F000247 3&quot;.  </dd>
</dl> <h2>BUGS</h2>
<p><i>faxq</i> doesn't handle time scheduling yet.</p>
<p><i>faxq -P</i> is currently broken (needs re-implementing with faxq-helper).</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-faxrunq/">faxrunq</a>(1), <a href="/docs/linux/man/1-faxspool/">faxspool</a>(1), <a href="/docs/linux/man/1-faxrm/">faxrm</a>(1), <a href="/docs/linux/man/5-faxqueue/">faxqueue</a>(5)</p> <h2>AUTHOR</h2>
<p><i>faxq</i> is Copyright (C) 1993 by Gert Doering, &lt;gert@greenie.muc.de&gt;.</p>
