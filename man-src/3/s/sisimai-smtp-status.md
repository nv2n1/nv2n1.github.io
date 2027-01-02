---
title: "Sisimai::SMTP::Status(3)"
name: "sisimai-smtp-status"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sisimai-smtp-status/"
description: "Sisimai::SMTP::Status – SMTP Enhanced Status Codes related utilities"
---

<p>Sisimai::SMTP::Status – SMTP Enhanced Status Codes related utilities</p> <h2>SYNOPSIS</h2>
<pre><code>    use Sisimai::SMTP::Status;
    print Sisimai::SMTP::Status-&gt;code('userunknown');           # '5.9.213'
    print Sisimai::SMTP::Status-&gt;name('5.1.2');                 # 'hostunknown'
    print Sisimai::SMTP::Status-&gt;find('550 5.1.1 Unknown user');# '5.1.1'</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Sisimai::SMTP::Status&quot; is a utility class for getting the DSN value from the error reason text, getting the reason from the DSN value, and getting the DSN from the text including a DSN.</p> <h2>CLASS METHODS</h2> <h3>&quot;<b>code(reason,temp)</b>&quot;</h3>
<p>code() method returns pseudo DSN value from the specified reason string. The second argument is a flag for getting pseudo DSN value as a temporary error.</p>

<pre>    print Sisimai::SMTP::Status-&gt;code('mailboxfull');   # '5.9.220'
    print Sisimai::SMTP::Status-&gt;code('mailboxfull',1); # '4.9.220'
</pre> <h3>&quot;<b>name(D.S.N.)</b>&quot;</h3>
<p>name() method returns the reason string from the specified DSN value.</p>

<pre>    print Sisimai::SMTP::Status-&gt;name('5.1.6');         # 'hasmoved'
    print Sisimai::SMTP::Status-&gt;name('4.2.3');         # 'emailtoolarge'
</pre> <h3>&quot;<b>test(D.S.N.)</b>&quot;</h3>
<p>test() method checks whether the status code is a valid code or not.</p>

<pre>    print Sisimai::SMTP::Status-&gt;test('5.1.6'); # 1
    print Sisimai::SMTP::Status-&gt;test('3.14');  # 0
</pre> <h3>&quot;<b>find(String, String)</b>&quot;</h3>
<p>find() method returns the DSN value only from the text including a DSN</p>

<pre>    print Sisimai::SMTP::Status-&gt;find('5.0.0');                  # '5.0.0'
    print Sisimai::SMTP::Status-&gt;find('550 5.1.1 User unknown'); # '5.1.1'
    print Sisimai::SMTP::Status-&gt;find('447 delivery expired');   # ''
</pre> <h3>&quot;<b>prefer(Code in Status: field, Code in an error message, [Reply code])</b>&quot;</h3>
<p>prefer() method returns the preferred value selected from the arguments.</p>

<pre>    print Sisimai::SMTP::Status-&gt;prefer(&quot;5.2.1&quot;, &quot;5.0.0&quot;);      # &quot;5.2.1&quot;
    print Sisimai::SMTP::Status-&gt;prefer(&quot;4.4.7&quot;, &quot;5.1.1&quot;, 421); # &quot;4.4.7&quot;
</pre> <h3>&quot;<b>is_explicit(delivery status code)</b>&quot;</h3>
<p>is_explicit() method returns 0 if the delivery status code is empty or is an internal code</p>

<pre>    print Sisimai::SMTP::Status-&gt;is_explicit(&quot;5.9.301&quot;); # 0
    print Sisimai::SMTP::Status-&gt;is_explicit(&quot;5.7.625&quot;); # 1
</pre> <h3>&quot;<b>is_ambiguous(delivery status code)</b>&quot;</h3>
<p>is_ambiguous() method returns 1 if the delivery status code is not empty and ends with &quot;.0.0&quot;.</p>

<pre>    print Sisimai::SMTP::Status-&gt;is_ambiguous(&quot;5.0.0&quot;); # 1
    print Sisimai::SMTP::Status-&gt;is_ambiguous(&quot;&quot;);      # 1
    print Sisimai::SMTP::Status-&gt;is_ambiguous(&quot;4.7.7&quot;); # 0
</pre> <h2>AUTHOR</h2>
<p>azumakuniyuki</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2015-2018,2020-2026 azumakuniyuki, All rights reserved.</p> <h2>LICENSE</h2>
<p>This software is distributed under The BSD 2-Clause License.</p>
