---
title: "Mail::MtPolicyd::Client::Response(3)"
name: "mail-mtpolicyd-client-response"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-mtpolicyd-client-response/"
description: "Mail::MtPolicyd::Client::Response – a postfix policyd client response class"
---

<p>Mail::MtPolicyd::Client::Response – a postfix policyd client response class</p> <h2>VERSION</h2>
<p>version 2.05</p> <h2>DESCRIPTION</h2>
<p>Class to handle a policyd response.</p> <h3>SYNOPSIS</h3>
<pre>  use Mail::MtPolicyd::Client::Response;
  my $response = Mail::MtPolicyd::Client::Response-&gt;new_from_fh( $conn );
  --
  my $response = Mail::MtPolicyd::Client::Response-&gt;new(
    action =&gt; 'reject',
    attributes =&gt; {
      action =&gt; 'reject',
    },
  );
  print $response-&gt;as_string;
</pre> <h3>METHODS</h3>
<dl> 
<dt>new_from_fh( $filehandle )</dt> 
<dd>Constructor which reads a response from the supplied filehandle.</dd> 
<dt>as_string</dt> 
<dd>Returns a stringified version of the response.</dd>
</dl> <h3>ATTRIBUTES</h3>
<dl> 
<dt>action (required)</dt> 
<dd>The action specified in the response.</dd> 
<dt>attributes</dt> 
<dd>Holds a hash with all key/values of the response.</dd>
</dl> <h2>AUTHOR</h2>
<p>Markus Benning &lt;ich@markusbenning.de&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2014 by Markus Benning &lt;ich@markusbenning.de&gt;.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 2, June 1991
</pre>
