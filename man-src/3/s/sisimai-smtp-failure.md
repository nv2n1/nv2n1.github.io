---
title: "Sisimai::SMTP::Failure(3)"
name: "sisimai-smtp-failure"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sisimai-smtp-failure/"
description: "Sisimai::SMTP::Failure – SMTP Errors related utilities"
---

<p>Sisimai::SMTP::Failure – SMTP Errors related utilities</p> <h2>SYNOPSIS</h2>
<pre><code>    use Sisimai::SMTP::Failure;
    print Sisimai::SMTP::Failure-&gt;is_temporary('421 SMTP error message');
    print Sisimai::SMTP::Failure-&gt;is_permanent('550 SMTP error message');
    print Sisimai::SMTP::Failure-&gt;is_softbounce('mailboxfull', 4.2.2 mailbox full');
    print Sisimai::SMTP::Failure-&gt;is_hardbounce('userunknown', 5.1.1 user not found');</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Sisimai::SMTP::Failure&quot; provide methods to check an SMTP errors.</p> <h2>CLASS METHODS</h2> <h3>&quot;<b>is_permanent(String)</b>&quot;</h3>
<p>is_permanent() method checks the given string points an permanent error or not.</p>

<pre>    print Sisimai::SMTP::Failure-&gt;is_permanent('5.1.1 User unknown'); # 1
    print Sisimai::SMTP::Failure-&gt;is_permanent('4.2.2 Mailbox Full'); # 0
    print Sisimai::SMTP::Failure-&gt;is_permanent('2.1.5 Message Sent'); # 0
</pre> <h3>&quot;<b>is_temporary(String)</b>&quot;</h3>
<p>is_temporary() method checks the given string points an temporary error or not.</p>

<pre>    print Sisimai::SMTP::Failure-&gt;is_permanent('5.1.1 User unknown'); # 0
    print Sisimai::SMTP::Failure-&gt;is_permanent('4.2.2 Mailbox Full'); # 1
    print Sisimai::SMTP::Failure-&gt;is_permanent('2.1.5 Message Sent'); # 0
</pre> <h3>&quot;<b>is_hardbounce(String, String)</b>&quot;</h3>
<p>is_hardbounce() method checks the given reason is a hard bounce or not</p>

<pre>    print Sisimai::SMTP::Failure-&gt;is_hardbounce('5.1.1 User unknown'); # 1
    print Sisimai::SMTP::Failure-&gt;is_hardbounce('4.2.2 Mailbox Full'); # 0
    print Sisimai::SMTP::Failure-&gt;is_hardbounce('5.7.27 DKIM failed'); # 0
</pre>
<p>is_softbounce() method checks the given reason is a soft bounce or not</p>

<pre>    print Sisimai::SMTP::Failure-&gt;is_softbounce('5.1.1 User unknown'); # 0
    print Sisimai::SMTP::Failure-&gt;is_softbounce('4.2.2 Mailbox Full'); # 1
    print Sisimai::SMTP::Failure-&gt;is_softbounce('5.7.27 DKIM failed'); # 1
</pre> <h2>AUTHOR</h2>
<p>azumakuniyuki</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2016-2018,2020-2022,2024 azumakuniyuki, All rights reserved.</p> <h2>LICENSE</h2>
<p>This software is distributed under The BSD 2-Clause License.</p>
