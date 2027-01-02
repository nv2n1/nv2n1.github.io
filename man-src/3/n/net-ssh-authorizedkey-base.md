---
title: "Net::SSH::AuthorizedKey::Base(3)"
name: "net-ssh-authorizedkey-base"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-ssh-authorizedkey-base/"
description: "Net::SSH::AuthorizedKey::Base – Virtual Base Class for ssh keys"
---

<p>Net::SSH::AuthorizedKey::Base – Virtual Base Class for ssh keys</p> <h2>SYNOPSIS</h2>
<pre><code>    # Documentation to understand methods shared
    # by all parsers. Not for direct use.</code></pre><h2>DESCRIPTION</h2>
<p>This is the key parser base class, offering methods common to all parsers. Don't use it directly, but read the documentation below to see what functionality all parsers offer.</p>
<dl> 
<dt><b>error()</b></dt> 
<dd>If a parser fails for any reason, it will leave a textual description of the error that threw it off. This methods retrieves the error text.</dd> 
<dt><b>options()</b></dt> 
 
<dt><b>key()</b></dt> 
<dd>The actual content of the key, either a big number in case of ssh-1 or a base64-encoded string for ssh-2.</dd> 
<dt><b>type()</b></dt> 
<dd>Type of a key. (Somewhat redundant, as you could also check what subclass a key is of). Either set to &quot;ssh-1&quot; or &quot;ssh-2&quot;.</dd> 
<dt><b>email()</b></dt> 
<dd>Identical with <b>comment()</b>.</dd> 
<dt><b>comment()</b></dt> 
<dd>Identical with <b>email()</b>. This is the text that follows in the authorized_keys file after the key content. Mostly used for emails and host names.</dd>
</dl> <h2>LEGALESE</h2>
<p>Copyright 2005-2009 by Mike Schilli, all rights reserved. This program is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>2005, Mike Schilli &lt;m@perlmeister.com&gt;</p>
