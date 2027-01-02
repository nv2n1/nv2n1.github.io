---
title: "Sisimai::Reason::VirusDetected(3)"
name: "sisimai-reason-virusdetected"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sisimai-reason-virusdetected/"
description: "Sisimai::Reason::VirusDetected – Bounce reason is \"virusdetected\" or not."
---

<p>Sisimai::Reason::VirusDetected – Bounce reason is &quot;virusdetected&quot; or not.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Sisimai::Reason::VirusDetected;
    print Sisimai::Reason::VirusDetected-&gt;match('5.7.1 Email not accept');   # 1</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Sisimai::Reason::VirusDetected&quot; checks the bounce reason is &quot;virusdetected&quot; or not. This class is called only &quot;Sisimai::Reason&quot; class.</p>
<p>This is an error that any virus or trojan horse detected in the message by the virus scanner program at the destination mail server. This reason has been divided from &quot;securityerror&quot; at Sisimai 4.22.0.</p>

<pre>    Your message was infected with a virus. You should download a virus
    scanner and check your computer for viruses.
    Sender:    &lt;sironeko@libsisimai.org&gt;
    Recipient: &lt;kijitora@example.jp&gt;
</pre> <h2>CLASS METHODS</h2> <h3>&quot;<b>text()</b>&quot;</h3>
<p>text() method returns the fixed string &quot;virusdetected&quot;.</p>

<pre>    print Sisimai::Reason::VirusDetected-&gt;text;  # virusdetected
</pre> <h3>&quot;<b>match(string)</b>&quot;</h3>
<p>match() method returns 1 if the argument matched with patterns defined in this class.</p>

<pre>    my $v = 'Your message was infected with a virus. ...';
    print Sisimai::Reason::VirusDetected-&gt;match($v);    # 1
</pre> <h3>&quot;<b>true(Sisimai::Fact)</b>&quot;</h3>
<p>true() method returns 1 if the bounce reason is &quot;virusdetected&quot;. The argument must be &quot;Sisimai::Fact&quot; object and this method is called only from &quot;Sisimai::Reason&quot; class.</p> <h2>AUTHOR</h2>
<p>azumakuniyuki</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2017-2021,2023-2026 azumakuniyuki, All rights reserved.</p> <h2>LICENSE</h2>
<p>This software is distributed under The BSD 2-Clause License.</p>
