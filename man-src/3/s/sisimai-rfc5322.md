---
title: "Sisimai::RFC5322(3)"
name: "sisimai-rfc5322"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sisimai-rfc5322/"
description: "Sisimai::RFC5322 – Email address related utilities"
---

<p>Sisimai::RFC5322 – Email address related utilities</p> <h2>SYNOPSIS</h2>
<pre><code>    use Sisimai::RFC5322;</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Sisimai::RFC5322&quot; provide methods for checking an email address.</p> <h2>CLASS METHODS</h2> <h3>&quot;<b>received(String)</b>&quot;</h3>
<p>received() method returns an array reference including elements in the &quot;Received:&quot; header.</p>

<pre>    my $v = 'from mx.example.org (c1.example.org [192.0.2.1]) by neko.libsisimai.org
             with ESMTP id neko20180202nyaan for &lt;michitsuna@nyaan.jp&gt;; ...';
    my $r = Sisimai::RFC5322-&gt;received($v);
    warn Dumper $r;
    $VAR1 = [
          'mx.example.org',
          'neko.libsisimai.org',
          '',
          'ESMTP',
          'neko20180202nyaan',
          'michitsuna@nyaan.jp'
        ];
</pre> <h3>&quot;<b>part(String, Array)</b>&quot;</h3>
<p>part() method returns an array reference which include error message lines of given message body and the original message part splitted by the 2nd argument.</p>

<pre>    my $v = 'Error message here
    Content-Type: message/rfc822
    Return-Path: &lt;neko@libsisimai.org&gt;';
    my $r = Sisimai::RFC5322-&gt;part(\$v, ['Content-Type: message/rfc822']);
    warn Dumper $r;
    $VAR1 = [
        'Error message here',
        'Return-Path: &lt;neko@libsisimai.org&gt;';
    ];
</pre> <h2>AUTHOR</h2>
<p>azumakuniyuki</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2014-2025 azumakuniyuki, All rights reserved.</p> <h2>LICENSE</h2>
<p>This software is distributed under The BSD 2-Clause License.</p>
