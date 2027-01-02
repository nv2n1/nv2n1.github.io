---
title: "Sisimai::RFC1894(3)"
name: "sisimai-rfc1894"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sisimai-rfc1894/"
description: "Sisimai::RFC1894 – DSN field defined in RFC3464 (obsoletes RFC1894)"
---

<p>Sisimai::RFC1894 – DSN field defined in RFC3464 (obsoletes RFC1894)</p> <h2>SYNOPSIS</h2>
<pre><code>    use Sisimai::RFC1894;
    print Sisimai::RFC1894-&gt;match('From: Nyaan &lt;kijitora@libsisimai.org&gt;'); # 0
    print Sisimai::RFC1894-&gt;match('Reporting-MTA: DNS; mx.libsisimai.org'); # 1
    print Sisimai::RFC1894-&gt;match('Final-Recipient: RFC822; cat@nyaan.jp'); # 2
    my $v = Sisimai::RFC1894-&gt;field('Reporting-MTA: DNS; mx.nyaan.jp');
    my $r = Sisimai::RFC1894-&gt;field('Status: 5.1.1 (user unknown)');
    print Data::Dumper::Dumper $v;  # ['reporting-mta', 'dns', 'mx.nyaan.org', 'host', ''];
    print Data::Dumper::Dumper $r;  # ['status', '', '5.1.1', 'stat', 'user unknown'];</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Sisimai::RFC1894&quot; provide methods for checking or getting DSN fields</p> <h2>CLASS METHODS</h2> <h3>&quot;<b>match(String)</b>&quot;</h3>
<p>match() method checks the argument includes the field defined in RFC3464 or not</p>

<pre>    print Sisimai::RFC1894-&gt;match('From: Nyaan &lt;kijitora@libsisimai.org&gt;'); # 0
    print Sisimai::RFC1894-&gt;match('Reporting-MTA: DNS; mx.libsisimai.org'); # 1
    print Sisimai::RFC1894-&gt;match('Final-Recipient: RFC822; cat@nyaan.jp'); # 2
</pre> <h3>&quot;<b>label(String)</b>&quot;</h3>
<p>label() method returns a lower cased field name such as &quot;diagnostic-code&quot; from the given email header or the delivery status field.</p>

<pre>    print Sisimai::RFC1894-&gt;label('Remote-MTA: DNS; mx.nyaan.jp');  # remote-mta
    print Sisimai::RFC1894-&gt;field('Status: 5.1.1');                 # status
    print Sisimai::RFC1894-&gt;field('Subject: Nyaan');                # subject
    print Sisimai::RFC1894-&gt;field('');                              # undef
</pre> <h3>&quot;<b>field(String)</b>&quot;</h3>
<p>field() method returns the splited values as an array reference from the given string including DSN fields defined in RFC3464.</p>

<pre>    my $v = Sisimai::RFC1894-&gt;field('Remote-MTA: DNS; mx.nyaan.jp');
    my $r = Sisimai::RFC1894-&gt;field('Status: 5.1.1');
    print Data::Dumper::Dumper $v;  # ['remote-mta', 'dns', 'mx.nyaan.org', 'host'];
    print Data::Dumper::Dumper $r;  # ['status', '', '5.1.1', 'stat'];
</pre> <h2>AUTHOR</h2>
<p>azumakuniyuki</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2018-2026 azumakuniyuki, All rights reserved.</p> <h2>LICENSE</h2>
<p>This software is distributed under The BSD 2-Clause License.</p>
