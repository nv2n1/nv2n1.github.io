---
title: "Mail::MtPolicyd::Client::Request(3)"
name: "mail-mtpolicyd-client-request"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-mtpolicyd-client-request/"
description: "Mail::MtPolicyd::Client::Request – a postfix policyd client request class"
---

<p>Mail::MtPolicyd::Client::Request – a postfix policyd client request class</p> <h2>VERSION</h2>
<p>version 2.05</p> <h2>DESCRIPTION</h2>
<p>Class for construction of policyd requests.</p> <h3>SYNOPSIS</h3>
<pre>  use Mail::MtPolicyd::Client::Request;
  $request = Mail::MtPolicyd::Client::Request-&gt;new(
    'client_address' =&gt; '127.0.0.1',
  );
</pre> <h3>METHODS</h3>
<dl> 
<dt>as_string</dt> 
<dd>Returns the request in as a string in the policyd request format.</dd>
</dl> <h3>ATTRIBUTES</h3>
<dl> 
<dt>type (default: smtpd_access_policy)</dt> 
<dd>The type of the request.</dd> 
<dt>instance (default: <b>rand()</b> )</dt> 
<dd>The instance ID of the mail processed by the MTA.</dd> 
<dt>attributes (default: {} )</dt> 
<dd>A hashref with contains all key/value pairs of the request.</dd>
</dl> <h2>AUTHOR</h2>
<p>Markus Benning &lt;ich@markusbenning.de&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2014 by Markus Benning &lt;ich@markusbenning.de&gt;.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 2, June 1991
</pre>
