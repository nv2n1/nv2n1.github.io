---
title: "Net::DNS::FAQ(3)"
name: "net-dns-faq"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-dns-faq/"
description: "Net::DNS::FAQ – Frequently Asked Net::DNS Questions"
---

<p>Net::DNS::FAQ – Frequently Asked Net::DNS Questions</p> <h2>SYNOPSIS</h2>
<pre><code>    perldoc Net::DNS::FAQ</code></pre><h2>DESCRIPTION</h2>
<p>This document serves to answer the most frequently asked questions on both the Net::DNS Mailing List and those sent to the author.</p>
<p>The latest version of this FAQ can be found at &lt;http://www.net-dns.org/docs/FAQ.html&gt;</p> <h2>GENERAL</h2> <h3>What is Net::DNS?</h3>
<p>Net::DNS is a perl implementation of a DNS resolver.</p> <h2>INSTALLATION</h2> <h3>Where can I find Test::More?</h3>
<p>Test::More is part of the Test-Simple package, by Michael G Schwern. You should be able to find the distribution at &lt;http://search.cpan.org/dist/Test-Simple/&gt;</p> <h2>USAGE</h2> <h3>Why does $resolver-&gt;<b>query()</b> return undef when the answer section is empty?</h3>
<p>The short answer is, do not use <b>query()</b>. $resolver-&gt;<b>send()</b> will always return the response packet, as long as a response was received.</p>
<p>The longer answer is that <b>query()</b> is modeled after the <b>res_query()</b> function from the libresolv C library, which has similar behavior.</p> <h2>VERSION</h2>
<pre> $Id: FAQ.pod 1709 2018-09-07 08:03:09Z willem $
</pre>
