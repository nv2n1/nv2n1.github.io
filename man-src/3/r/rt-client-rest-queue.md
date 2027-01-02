---
title: "RT::Client::REST::Queue(3)"
name: "rt-client-rest-queue"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rt-client-rest-queue/"
description: "RT::Client::REST::Queue – queue object representation."
---

<p>RT::Client::REST::Queue – queue object representation.</p> <h2>VERSION</h2>
<p>version 0.73</p> <h2>SYNOPSIS</h2>
<pre><code>  my $rt = RT::Client::REST-&gt;new(server =&gt; $ENV{RTSERVER});
  my $queue = RT::Client::REST::Queue-&gt;new(
    rt  =&gt; $rt,
    id  =&gt; 'General',
  )-&gt;retrieve;</code></pre><h2>DESCRIPTION</h2>
<p><b>RT::Client::REST::Queue</b> is based on RT::Client::REST::Object. The representation allows one to retrieve, edit, comment on, and create queue in RT.</p>
<p>Note: RT currently does not allow REST client to search queues.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt><b>id</b></dt> 
<dd>For retrieval, you can specify either the numeric ID of the queue or its name (case-sensitive). After the retrieval, however, this attribute will be set to the numeric id.</dd> 
<dt><b>name</b></dt> 
<dd>This is the name of the queue.</dd> 
<dt><b>description</b></dt> 
<dd>Queue description.</dd> 
<dt><b>correspond_address</b></dt> 
<dd>Correspond address.</dd> 
<dt><b>comment_address</b></dt> 
<dd>Comment address.</dd> 
<dt><b>initial_priority</b></dt> 
<dd>Initial priority.</dd> 
<dt><b>final_priority</b></dt> 
<dd>Final priority.</dd> 
<dt><b>default_due_in</b></dt> 
<dd>Default due in.</dd> 
<dt><b>disabled</b></dt> 
<dd>Queue is disabled</dd> 
<dt><b>admin_cc_addresses</b></dt> 
<dd>Admin CC Addresses (comma delimited).</dd> 
<dt><b>cc_addresses</b></dt> 
<dd>CC Addresses (comma delimited).</dd> 
<dt><b>sla_disabled</b></dt> 
<dd>Queue SLA is disabled</dd> 
<dt><b>cf</b></dt> 
<dd>Access custom fields. Inherited from RT::Client::REST::Object, where you can read more details. <p>Trivial example:</p>  <pre> my $queue = RT::Client::REST::Queue-&gt;new(
   rt =&gt; $rt,
   id =&gt; $queue_id
 )-&gt;retrieve();
 my @customfields = $queue-&gt;cf();
 for my $f (@customfields) {
   my $v = $queue-&gt;cf($f);
   say &quot;field: $f&quot;;
   say &quot;value: $v&quot;;
 }
    </pre> </dd>
</dl> <h2>DB METHODS</h2>
<p>For full explanation of these, please see <b>&quot;DB METHODS&quot;</b> in RT::Client::REST::Object documentation.</p>
<dl> 
<dt><b>retrieve</b></dt> 
<dd>Retrieve queue from database.</dd> 
<dt><b>store</b></dt> 
<dd>Create or update the queue.</dd> 
<dt><b>search</b></dt> 
<dd>Currently RT does not allow REST clients to search queues.</dd>
</dl> <h2>QUEUE-SPECIFIC METHODS</h2>
<dl> 
<dt><b>tickets</b></dt> 
<dd>Get tickets that are in this queue (note: this may be a lot of tickets). Note: tickets with status &quot;deleted&quot; will not be shown. Object of type RT::Client::REST::SearchResult is returned which then can be used to get to objects of type RT::Client::REST::Ticket.</dd>
</dl> <h2>INTERNAL METHODS</h2>
<dl> 
<dt><b>rt_type</b></dt> 
<dd>Returns 'queue'.</dd>
</dl> <h2>SEE ALSO</h2>
<p>RT::Client::REST, RT::Client::REST::Object, RT::Client::REST::SearchResult, RT::Client::REST::Ticket.</p> <h2>AUTHOR</h2>
<p>Dean Hamstead &lt;dean@fragfest.com.au&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026, 2020 by Dmitri Tikhonov.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
