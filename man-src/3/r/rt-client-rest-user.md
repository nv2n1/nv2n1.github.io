---
title: "RT::Client::REST::User(3)"
name: "rt-client-rest-user"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rt-client-rest-user/"
description: "RT::Client::REST::User – user object representation."
---

<p>RT::Client::REST::User – user object representation.</p> <h2>VERSION</h2>
<p>version 0.73</p> <h2>SYNOPSIS</h2>
<pre><code>  my $rt = RT::Client::REST-&gt;new(server =&gt; $ENV{RTSERVER});
  my $user = RT::Client::REST::User-&gt;new(
    rt  =&gt; $rt,
    id  =&gt; $id,
  )-&gt;retrieve;</code></pre><h2>DESCRIPTION</h2>
<p><b>RT::Client::REST::User</b> is based on RT::Client::REST::Object. The representation allows one to retrieve, edit, comment on, and create users in RT.</p>
<p>Note: RT currently does not allow REST client to search users.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt><b>id</b></dt> 
<dd>For retrieval, you can specify either the numeric ID of the user or his username. After the retrieval, however, this attribute will be set to the numeric id.</dd> 
<dt><b>name</b></dt> 
<dd>This is the username of the user.</dd> 
<dt><b>password</b></dt> 
<dd>User's password. Reading it will only give you a bunch of stars (what else would you expect?).</dd> 
<dt><b>privileged</b></dt> 
<dd>Can the user have special rights?</dd> 
<dt><b>disabled</b></dt> 
<dd>Can this user access RT?</dd> 
<dt><b>email_address</b></dt> 
<dd>E-mail address of the user, EmailAddress.</dd> 
<dt><b>real_name</b></dt> 
<dd>Real name of the user, RealName.</dd> 
<dt><b>gecos</b></dt> 
<dd>Gecos.</dd> 
<dt><b>comments</b></dt> 
<dd>Comments about this user.</dd> 
<dt><b>nickname</b></dt> 
<dd>Nickname of this user.</dd> 
<dt><b>lang</b></dt> 
<dd>Language for this user.</dd> 
<dt><b>organization</b></dt> 
 
<dt><b>address_one</b></dt> 
<dd>First line of the street address, Address1.</dd> 
<dt><b>address_two</b></dt> 
<dd>Second line of the street address, Address2.</dd> 
<dt><b>city</b></dt> 
<dd>City segment of user's address.</dd> 
<dt><b>zip</b></dt> 
<dd>ZIP or Postal code segment of user's address.</dd> 
<dt><b>country</b></dt> 
<dd>Country segment of user's address.</dd> 
<dt><b>home_phone</b></dt> 
<dd>User's home phone number, HomePhone.</dd> 
<dt><b>work_phone</b></dt> 
<dd>User's work phone number, WorkPhone.</dd> 
<dt><b>cell_phone</b></dt> 
<dd>User's cell phone number, MobilePhone.</dd> 
<dt><b>pager</b></dt> 
<dd>User's pager number, PagerPhone.</dd> 
<dt><b>contactinfo</b></dt> 
<dd>Contact info (Extra Info field).</dd> 
<dt><b>signature</b></dt> 
<dd>Signature for the user.</dd>
</dl> <h2>DB METHODS</h2>
<p>For full explanation of these, please see <b>&quot;DB METHODS&quot;</b> in RT::Client::REST::Object documentation.</p>
<dl> 
<dt><b>retrieve</b></dt> 
<dd>Retrieve RT user from database.</dd> 
<dt><b>store</b></dt> 
<dd>Create or update the user.</dd> 
<dt><b>search</b></dt> 
<dd>Currently RT does not allow REST clients to search users.</dd>
</dl> <h2>INTERNAL METHODS</h2>
<dl> 
<dt><b>rt_type</b></dt> 
<dd>Returns 'user'.</dd>
</dl> <h2>SEE ALSO</h2>
<p>RT::Client::REST, RT::Client::REST::Object, RT::Client::REST::SearchResult.</p> <h2>AUTHOR</h2>
<p>Dean Hamstead &lt;dean@fragfest.com.au&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026, 2020 by Dmitri Tikhonov.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
