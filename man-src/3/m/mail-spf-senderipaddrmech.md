---
title: "Mail::SPF::SenderIPAddrMech(3)"
name: "mail-spf-senderipaddrmech"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-spf-senderipaddrmech/"
description: "Mail::SPF::SenderIPAddrMech – Abstract base class for SPF record mechanisms that operate on the SMTP sender's IP address"
---

<p>Mail::SPF::SenderIPAddrMech – Abstract base class for SPF record mechanisms that operate on the SMTP sender's IP address</p> <h2>VERSION</h2>
<p>version 3.20260331</p> <h2>DESCRIPTION</h2>
<p><b>Mail::SPF::SenderIPAddrMech</b> is an abstract base class for SPF record mechanisms that operate on the SMTP sender's IP address. It cannot be instantiated directly. Create an instance of a concrete sub-class instead.</p> <h3>Constructors</h3>
<p>See &quot;Constructors&quot; in Mail::SPF::Mech.</p> <h3>Class methods</h3>
<p>See &quot;Class methods&quot; in Mail::SPF::Mech.</p> <h3>Instance methods</h3>
<p>See &quot;Instance methods&quot; in Mail::SPF::Mech.</p> <h2>SEE ALSO</h2>
<p>Mail::SPF, Mail::SPF::Record, Mail::SPF::Mech</p>
<p>Mail::SPF::Mech::IP4, Mail::SPF::Mech::IP6, Mail::SPF::Mech::A, Mail::SPF::Mech::MX, Mail::SPF::Mech::PTR</p>
<p>&lt;http://tools.ietf.org/html/rfc4408&gt;</p>
<p>For availability, support, and license information, see the README file included with Mail::SPF.</p> <h2>AUTHORS</h2>
<p>Julian Mehnle &lt;julian@mehnle.net&gt;</p>
