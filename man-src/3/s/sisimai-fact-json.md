---
title: "Sisimai::Fact::JSON(3)"
name: "sisimai-fact-json"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sisimai-fact-json/"
description: "Sisimai::Fact::JSON – Dumps decoded data object as a JSON format"
---

<p>Sisimai::Fact::JSON – Dumps decoded data object as a JSON format</p> <h2>SYNOPSIS</h2>
<pre><code>    use Sisimai::Fact;
    my $fact = Sisimai::Fact-&gt;rise('data' =&gt; 'entire email text');
    for my $e ( @$fact ) {
        print $e-&gt;dump('json');
    }</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Sisimai::Fact::JSON&quot; dumps decoded data object as a JSON format. This class and method should be called only from the parent object &quot;Sisimai::Fact&quot;.</p> <h2>CLASS METHODS</h2> <h3>&quot;<b>dump(Sisimai::Fact)</b>&quot;</h3>
<p>dump() method returns &quot;Sisimai::Fact&quot; object as a JSON formatted string.</p>

<pre>    my $mail = Sisimai::Mail-&gt;new('/var/mail/root');
    while( my $r = $mail-&gt;read ) {
        my $fact = Sisimai::Fact-&gt;rise('data' =&gt; 'entire email text');
        for my $e ( @$fact ) {
            print $e-&gt;dump('json');
        }
    }
</pre> <h2>AUTHOR</h2>
<p>azumakuniyuki</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2014-2016,2018,2020,2021,2024,2025 azumakuniyuki, All rights reserved.</p> <h2>LICENSE</h2>
<p>This software is distributed under The BSD 2-Clause License.</p>
