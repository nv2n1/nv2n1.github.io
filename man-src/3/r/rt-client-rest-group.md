---
title: "RT::Client::REST::Group(3)"
name: "rt-client-rest-group"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rt-client-rest-group/"
description: "RT::Client::REST::Group – group object representation."
---

<p>RT::Client::REST::Group – group object representation.</p> <h2>VERSION</h2>
<p>version 0.73</p> <h2>SYNOPSIS</h2>
<pre><code>  my $rt = RT::Client::REST-&gt;new(server =&gt; $ENV{RTSERVER});
  my $group = RT::Client::REST::Group-&gt;new(
    rt  =&gt; $rt,
    id  =&gt; $id,
  )-&gt;retrieve;</code></pre><h2>DESCRIPTION</h2>
<p><b>RT::Client::REST::Group</b> is based on RT::Client::REST::Object. The representation allows one to retrieve, edit, and create groups in RT.</p>
<p>Note: RT currently does not allow REST client to search groups.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt><b>id</b></dt> 
<dd>For retrieval, you can specify either the numeric ID of the group or his group name. After the retrieval, however, this attribute will be set to the numeric id.</dd> 
<dt><b>name</b></dt> 
<dd>Name of the group</dd> 
<dt><b>description</b></dt> 
<dd>Description</dd> 
<dt><b>members</b></dt> 
<dd>List of the members of this group.</dd>
</dl> <h2>DB METHODS</h2>
<p>For full explanation of these, please see <b>&quot;DB METHODS&quot;</b> in RT::Client::REST::Object documentation.</p>
<dl> 
<dt><b>retrieve</b></dt> 
<dd>Retrieve RT group from database.</dd> 
<dt><b>store</b></dt> 
<dd>Create or update the group.</dd> 
<dt><b>search</b></dt> 
<dd>Currently RT does not allow REST clients to search groups.</dd>
</dl> <h2>INTERNAL METHODS</h2>
<dl> 
<dt><b>rt_type</b></dt> 
<dd>Returns 'group'.</dd>
</dl> <h2>SEE ALSO</h2>
<p>RT::Client::REST, RT::Client::REST::Object, RT::Client::REST::SearchResult.</p> <h2>AUTHOR</h2>
<p>Dean Hamstead &lt;dean@fragfest.com.au&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026, 2020 by Dmitri Tikhonov.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
