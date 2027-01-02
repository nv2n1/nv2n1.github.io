---
title: "Sisimai::SMTP::Command(3)"
name: "sisimai-smtp-command"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sisimai-smtp-command/"
description: "Sisimai::SMTP::Command – SMTP Command related utilities"
---

<p>Sisimai::SMTP::Command – SMTP Command related utilities</p> <h2>SYNOPSIS</h2>
<pre><code>    use Sisimai::SMTP::Command;
    Sisimai::SMTP::Command-&gt;find('in reply to RCPT TO command');  # RCPT</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Sisimai::SMTP::Command&quot; is a class for finding the last SMTP command from given error message.</p> <h2>CLASS METHODS</h2> <h3>&quot;<b>test(String)</b>&quot;</h3>
<p>test() method checks whether the SMTP command is a valid command or not</p>

<pre>    print Sisimai::SMTP::Command-&gt;test('STARTTLS'); # 1
    print Sisimai::SMTP::Command-&gt;test('NEKO');     # 0
</pre> <h3>&quot;<b>find(String)</b>&quot;</h3>
<p>find() method returns the last SMTP command like the following:</p>

<pre>    print Sisimai::SMTP::Command-&gt;find('MAIL FROM: &lt;&gt; 250 OK RCPT TO: &lt;...&gt; 550');  # &quot;RCPT&quot;
</pre> <h2>AUTHOR</h2>
<p>azumakuniyuki</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2022-2026 azumakuniyuki, All rights reserved.</p> <h2>LICENSE</h2>
<p>This software is distributed under The BSD 2-Clause License.</p>
