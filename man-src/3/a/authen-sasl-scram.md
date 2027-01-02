---
title: "Authen::SASL::SCRAM(3)"
name: "authen-sasl-scram"
section: "3"
letter: "a"
url: "/docs/linux/man/3-authen-sasl-scram/"
description: "Authen::SASL::SCRAM – SCRAM support for Authen::SASL"
---

<p>Authen::SASL::SCRAM – SCRAM support for Authen::SASL</p> <h2>VERSION</h2>
<p>0.04</p> <h2>SYNOPSIS</h2>
<pre><code>   # with Authen::SASL::SCRAM installed
   use Authen::SASL;
   my $client = Authen::SASL-&gt;new(
        username =&gt; 'user',
        password =&gt; 'pass',
        mechanism =&gt; 'SCRAM-SHA-512 SCRAM-SHA-256 SCRAM-SHA-1 PLAIN'
   );
   # authenticates using SCRAM SHA hash or PLAIN
   my $salt = 'your-precious-salt';
   # $server_key and $stored_key need to be looked up from a user store
   my $server_key = 'server-key-stored-for-this-user';
   my $stored_key = 'key-stored-for-this-user';
   my $server =&gt; Authen::SASL-&gt;new(
       mechanism =&gt; 'SCRAM-SHA-1', # selected mechanism
       callback =&gt; {
            getsecret =&gt; sub {
                 my $username = shift;
                 return ($salt, $stored_key, $server_key, $iterations);
            },
       }
   );</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;Authen::SASL::SCRAM&quot; distribution adds Authen::SASL support for SCRAM authentication using the mechanisms listed below by wrapping Authen::SCRAM.</p>
<dl> 
<dt>SHA-1 (SCRAM-SHA-1)</dt> 
 
<dt>SHA-256 (SCRAM-SHA-256)</dt> 
 
<dt>SHA-512 (SCRAM-SHA-512)</dt> 

</dl>
<p>The *-PLUS variants are not supported at this time.</p> <h2>BUGS</h2>
<p>Please report bugs via &lt;https://github.com/ehuelsmann/authen-sasl-scram/issues&gt;.</p> <h2>SEE ALSO</h2>
<p>Authen::SASL, Authen::SCRAM</p> <h2>AUTHOR</h2>
<p>Erik Huelsmann &lt;ehuels@gmail.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2023 Erik Huelsmann. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
