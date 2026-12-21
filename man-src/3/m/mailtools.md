---
title: "MailTools(3)"
name: "mailtools"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mailtools/"
description: "MailTools – bundle of ancient email modules"
---

<p>MailTools – bundle of ancient email modules</p> <h2>SYNOPSIS</h2>
<pre><code> # This is a place-holder for the distribution</code></pre><h2>DESCRIPTION</h2>
<p>MailTools is a bundle: an ancient form of combining packages into one distribution. Gladly, it can be distributed as if it is a normal distribution as well.</p>
<p><b>Be warned:</b> The code you find here is very old. It works for simple emails, but when you start with new code then please use more sofisticated libraries. The main reason that you still find this code on CPAN, is because many books use it as example.</p> <h3>Component</h3>
<p>In this distribution, you find</p>
<dl> 
<dt>Mail::Address</dt> 
<dd>Parse email address from a header line.</dd> 
<dt>Mail::Cap</dt> 
<dd>Interpret mailcap files: mappings of file-types to applications as used by many command-line email programs.</dd> 
<dt>Mail::Field</dt> 
<dd>Simplifies access to (some) email header fields. Used by Mail::Header.</dd> 
<dt>Mail::Filter</dt> 
<dd>Process Mail::Internet messages.</dd> 
<dt>Mail::Header</dt> 
<dd>Collection of Mail::Field objects, representing the header of a Mail::Internet object.</dd> 
<dt>Mail::Internet</dt> 
<dd>Represents a single email message, with header and body.</dd> 
<dt>Mail::Mailer</dt> 
<dd>Send Mail::Internet emails via direct smtp or local MTA's.</dd> 
<dt>Mail::Send</dt> 
<dd>Build a Mail::Internet object, and then send it out using Mail::Mailer.</dd> 
<dt>Mail::Util</dt> 
<dd>&quot;Smart functions&quot; you should not depend on.</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of the MailTools distribution, <i>http://perl.overmeer.net/mailtools/</i>.</p> <h2>AUTHORS</h2>
<p>The MailTools bundle was developed by Graham Barr. Later, Mark Overmeer took over maintenance without commitment to further development.</p>
<p>Mail::Cap by Gisle Aas &lt;aas@oslonett.no&gt;. Mail::Field::AddrList by Peter Orbaek &lt;poe@cit.dk&gt;. Mail::Mailer and Mail::Send by Tim Bunce &lt;Tim.Bunce@ig.co.uk&gt;. For other contributors see ChangeLog.</p> <h2>LICENSE</h2>
<p>Copyrights 1995-2000 Graham Barr &lt;gbarr@pobox.com&gt; and 2001-2024 Mark Overmeer &lt;perl@overmeer.net&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See <i>http://www.perl.com/perl/misc/Artistic.html</i></p>
