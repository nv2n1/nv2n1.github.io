---
title: "mailaddr(7)"
name: "mailaddr"
section: "7"
letter: "m"
url: "/docs/linux/man/7-mailaddr/"
description: "mailaddr – mail addressing description"
---

<p>mailaddr – mail addressing description</p> <h2>DESCRIPTION</h2>
<p>This manual page gives a brief introduction to SMTP mail addresses, as used on the Internet. These addresses are in the general format</p>

<pre>user@domain
</pre><p>where a domain is a hierarchical dot-separated list of subdomains. These examples are valid forms of the same address:</p>

<pre>john.doe@monet.example.com
John Doe &lt;john.doe@monet.example.com&gt;
john.doe@monet.example.com (John Doe)
</pre><p>The domain part (&quot;monet.example.com&quot;) is a mail-accepting domain. It can be a host and in the past it usually was, but it doesn't have to be. The domain part is not case sensitive.</p>
<p>The local part (&quot;john.doe&quot;) is often a username, but its meaning is defined by the local software. Sometimes it is case sensitive, although that is unusual. If you see a local-part that looks like garbage, it is usually because of a gateway between an internal e-mail system and the net, here are some examples:</p>

<pre>&quot;surname/admd=telemail/c=us/o=hp/prmd=hp&quot;@some.where
USER%SOMETHING@some.where
machine!machine!name@some.where
I2461572@some.where
</pre><p>(These are, respectively, an X.400 gateway, a gateway to an arbitrary internal mail system that lacks proper internet support, an UUCP gateway, and the last one is just boring username policy.)</p>
<p>The real-name part (&quot;John Doe&quot;) can either be placed before &lt;&gt;, or in () at the end. (Strictly speaking the two aren't the same, but the difference is beyond the scope of this page.) The name may have to be quoted using &quot;&quot;, for example, if it contains &quot;.&quot;:</p>

<pre>&quot;John Q. Doe&quot; &lt;john.doe@monet.example.com&gt;
</pre><h3>Abbreviation</h3>
<p>Some mail systems let users abbreviate the domain name. For instance, users at example.com may get away with &quot;john.doe@monet&quot; to send mail to John Doe. <i>This behavior is deprecated.</i> Sometimes it works, but you should not depend on it.</p> <h3>Route-addrs</h3>
<p>In the past, sometimes one had to route a message through several hosts to get it to its final destination. Addresses which show these relays are termed &quot;route-addrs&quot;. These use the syntax:</p>

<pre>&lt;@hosta,@hostb:user@hostc&gt;
</pre><p>This specifies that the message should be sent to hosta, from there to hostb, and finally to hostc. Many hosts disregard route-addrs and send directly to hostc.</p>
<p>Route-addrs are very unusual now. They occur sometimes in old mail archives. It is generally possible to ignore all but the &quot;user@hostc&quot; part of the address to determine the actual address.</p> <h3>Postmaster</h3>
<p>Every site is required to have a user or user alias designated &quot;postmaster&quot; to which problems with the mail system may be addressed. The &quot;postmaster&quot; address is not case sensitive.</p> <h2>FILES</h2>
<p><i>/etc/aliases</i> <br/> <i>~/.forward</i></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mail/">mail</a></b>(1), <b><a href="/docs/linux/man/5-aliases/">aliases</a></b>(5), <b><a href="/docs/linux/man/5-forward/">forward</a></b>(5), <b>sendmail</b>(8)</p>
<p><a href="http://www.ietf.org/rfc/rfc5322.txt">IETF RFC 5322</a></p>
