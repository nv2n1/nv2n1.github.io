---
title: "Sisimai::SMTP::Reply(3)"
name: "sisimai-smtp-reply"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sisimai-smtp-reply/"
description: "Sisimai::SMTP::Reply – SMTP reply code related class"
---

<p>Sisimai::SMTP::Reply – SMTP reply code related class</p> <h2>SYNOPSIS</h2>
<pre><code>    use Sisimai::SMTP::Reply;
    print Sisimai::SMTP::Reply-&gt;find('550 5.1.1 Unknown user');  # 550</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Sisimai::SMTP::Reply&quot; is a utility class for getting the SMTP reply code value from given error message text.</p> <h2>CLASS METHODS</h2> <h3>&quot;<b>test(D.S.N.)</b>&quot;</h3>
<p>test() method checks whether the reply code is a valid code or not.</p>

<pre>    print Sisimai::SMTP::Reply-&gt;test('521');    # 1
    print Sisimai::SMTP::Reply-&gt;test('386');    # 0
    print Sisimai::SMTP::Reply-&gt;test('101');    # 0
    print Sisimai::SMTP::Reply-&gt;test('640');    # 0
</pre> <h3>&quot;<b>find(String)</b>&quot;</h3>
<p>find() method returns the SMTP reply code value.</p>

<pre>    print Sisimai::SMTP::Reply-&gt;find('5.0.0');                  # ''
    print Sisimai::SMTP::Reply-&gt;find('550 5.1.1 User unknown'); # 550
    print Sisimai::SMTP::Reply-&gt;find('421 Delivery Expired');   # 421
</pre> <h3>&quot;<b>associatedwith(String)</b>&quot;</h3>
<p>associatedwith() method returns a list related to the SMTP reply code in the argument</p>

<pre>    print Sisimai::SMTP::Reply-&gt;associatedwith(&quot;556&quot;); # [&quot;RCPT&quot;, &quot;&quot;, &quot;notaccept&quot;]
    print Sisimai::SMTP::Reply-&gt;associatedwith(&quot;421&quot;); # []
</pre> <h2>AUTHOR</h2>
<p>azumakuniyuki</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2015-2016,2018,2020,2021,2023-2025 azumakuniyuki, All rights reserved.</p> <h2>LICENSE</h2>
<p>This software is distributed under The BSD 2-Clause License.</p>
