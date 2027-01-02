---
title: "Email::MIME::CreateHTML::Resolver::LWP(3)"
name: "email-mime-createhtml-resolver-lwp"
section: "3"
letter: "e"
url: "/docs/linux/man/3-email-mime-createhtml-resolver-lwp/"
description: "Email::MIME::CreateHTML::Resolver::LWP – uses LWP as a resource resolver"
---

<p>Email::MIME::CreateHTML::Resolver::LWP – uses LWP as a resource resolver</p> <h2>SYNOPSIS</h2>
<pre><code>        my $o = new Email::MIME::CreateHTML::Resolver::LWP(\%args)
        my ($content,$filename,$mimetype,$xfer_encoding) = $o-&gt;get_resource($uri)</code></pre><h2>DESCRIPTION</h2>
<p>This is used by Email::MIME::CreateHTML to load resources.</p> <h2>METHODS</h2>
<dl> 
<dt>$o = new Email::MIME::CreateHTML::Resolver::LWP(\%args)</dt> 
<dd>%args can contain:</dd>
</dl> <dl> 
<dt>base</dt> 
<dd>Base URI to resolve URIs passed to get_resource.</dd>
</dl> 
<dl> 
<dt>($content,$filename,$mimetype,$xfer_encoding) = $o-&gt;get_resource($uri)</dt> 

</dl> <h2>AUTHOR</h2>
<p>Tony Hennessy, Simon Flack and John Alden with additional contributions by Ricardo Signes &lt;rjbs@cpan.org&gt; and Henry Van Styn &lt;vanstyn@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>(c) BBC 2005,2006. This program is free software; you can redistribute it and/or modify it under the GNU GPL.</p>
<p>See the file COPYING in this distribution, or http://www.gnu.org/licenses/gpl.txt</p>
