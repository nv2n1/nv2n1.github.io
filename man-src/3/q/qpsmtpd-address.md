---
title: "Qpsmtpd::Address(3)"
name: "qpsmtpd-address"
section: "3"
letter: "q"
url: "/docs/linux/man/3-qpsmtpd-address/"
description: "Qpsmtpd::Address – Lightweight E-Mail address objects"
---

<p>Qpsmtpd::Address – Lightweight E-Mail address objects</p> <h2>DESCRIPTION</h2>
<p>Based originally on cut and paste from Mail::Address and including every jot and tittle from RFC-2821/2822 on what is a legal e-mail address for use during the SMTP transaction.</p> <h2>USAGE</h2>
<pre>  my $rcpt = Qpsmtpd::Address-&gt;new('&lt;email.address@example.com&gt;');
</pre>
<p>The objects created can be used as is, since they automatically stringify to a standard form, and they have an overloaded comparison for easy testing of values.</p> <h2>METHODS</h2> <h3><b>new()</b></h3>
<p>Can be called two ways:</p>
<ul> <li>Qpsmtpd::Address-&gt;new('&lt;full_address@example.com&gt;') <p>The normal mode of operation is to pass the entire contents of the RCPT TO: command from the SMTP transaction. The value will be fully parsed via the canonify method, using the full RFC 2821 rules.</p> </li> <li>Qpsmtpd::Address-&gt;new(&quot;user&quot;, &quot;host&quot;) <p>If the caller has already split the address from the domain/host, this mode will not canonify the input values. This is not recommended in cases of user-generated input for that reason. This can be used to generate Qpsmtpd::Address objects for accounts like &quot;&lt;postmaster&gt;&quot; or indeed for the bounce address &quot;&lt;&gt;&quot;.</p> </li>
</ul>
<p>The resulting objects can be stored in arrays or used in plugins to test for equality (like in badmailfrom).</p> <h3><b>canonify()</b></h3>
<p>Primarily an internal method, it is used only on the path portion of an e-mail message, as defined in RFC-2821 (this is the part inside the angle brackets and does not include the &quot;human readable&quot; portion of an address). It returns a list of (local-part, domain).</p> <h3><b>parse()</b></h3>
<p>Retained as a compatibility method, it is completely equivalent to <b>new()</b> called with a single parameter.</p> <h3><b>address()</b></h3>
<p>Can be used to reset the value of an existing Q::A object, in which case it takes a parameter with or without the angle brackets.</p>
<p>Returns the stringified representation of the address. NOTE: does not escape any of the characters that need escaping, nor does it include the surrounding angle brackets. For that purpose, see format.</p> <h3><b>format()</b></h3>
<p>Returns the canonical stringified representation of the address. It does escape any characters requiring it (per RFC-2821/2822) and it does include the surrounding angle brackets. It is also the default stringification operator, so the following are equivalent:</p>

<pre>  print $rcpt-&gt;format();
  print $rcpt;
</pre> <h3>user([$user])</h3>
<p>Returns the &quot;localpart&quot; of the address, per RFC-2821, or the portion before the '@' sign.</p>
<p>If called with one parameter, the localpart is set and the new value is returned.</p> <h3>host([$host])</h3>
<p>Returns the &quot;domain&quot; part of the address, per RFC-2821, or the portion after the '@' sign.</p>
<p>If called with one parameter, the domain is set and the new value is returned.</p> <h3>notes($key[,$value])</h3>
<p>Get or set a note on the address. This is a piece of data that you wish to attach to the address and read somewhere else. For example you can use this to pass data between plugins.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2004-2005 Peter J. Holzer. See the LICENSE file for more information.</p>
