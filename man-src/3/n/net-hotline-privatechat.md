---
title: "Net::Hotline::PrivateChat(3)"
name: "net-hotline-privatechat"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-hotline-privatechat/"
description: "Net::Hotline::PrivateChat – Private chat object used internally by Net::Hotline::Client"
---

<p>Net::Hotline::PrivateChat – Private chat object used internally by Net::Hotline::Client</p> <h2>SYNOPSIS</h2>
<pre><code>    use Net::Hotline::PrivateChat;
    $pchat = new Net::Hotline::PrivateChat;
    $pchat-&gt;subject("Issue 1: Monkey beards");
    $pchat-&gt;reference(0x313337);
    ...</code></pre><h2>DESCRIPTION</h2>
<p>Net::Hotline::PrivateChat is a simple class for storing and retrieving private chat information, You should never have to create your own Net::Hotline::PrivateChat objects when using Net::Hotline::Client. Getting and (to a lesser extent) setting attributes is all that should be necessary.</p> <h2>CONSTRUCTION</h2>
<dl> 
<dt>new REF, USERLIST, SUBJECT</dt> 
<dd>Creates a new Net::Hotline::PrivateChat object with the reference REF, userlist USERLIST, and subject SUBJECT, where REF is a number, USERLIST is a reference to a hash of Net::Hotline::User objects keyed by socket number, and SUBJECT is a string. Any missing arguments will be set to undef.</dd>
</dl> <h2>METHODS</h2>
<p>All the Net::Hotline::PrivateChat methods are simple attribute get/set routines. If given an argument, they set an attribute. In all cases, they return the current value of the attribute.</p>
<dl> 
<dt>reference NUM</dt> 
<dd>The private chat reference number.</dd> 
<dt>subject TEXT</dt> 
<dd>The subject of the private chat.</dd> 
<dt>userlist HASHREF</dt> 
<dd>The list of users in the private chat.</dd>
</dl> <h2>AUTHOR</h2>
<p>John C. Siracusa (siracusa@mindspring.com)</p> <h2>COPYRIGHT</h2>
<p>Copyright(c) 1999 by John Siracusa. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
