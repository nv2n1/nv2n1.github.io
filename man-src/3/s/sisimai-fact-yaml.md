---
title: "Sisimai::Fact::YAML(3)"
name: "sisimai-fact-yaml"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sisimai-fact-yaml/"
description: "Sisimai::Fact::YAML – Dumps decoded data object as a YAML format"
---

<p>Sisimai::Fact::YAML – Dumps decoded data object as a YAML format</p> <h2>SYNOPSIS</h2>
<pre><code>    use Sisimai::Fact;
    my $fact = Sisimai::Fact-&gt;rise('data' =&gt; 'Entire email text');
    for my $e ( @$fact ) {
        print $e-&gt;dump('yaml');
    }</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Sisimai::Fact::YAML&quot; dumps decoded data object as a YAML format. This class and method should be called only from the parent object &quot;Sisimai::Fact&quot;.</p> <h2>CLASS METHODS</h2> <h3>&quot;<b>dump(Sisimai::Fact)</b>&quot;</h3>
<p>dump() method returns &quot;Sisimai::Fact&quot; object as a YAML formatted string.</p>

<pre>    my $mail = Sisimai::Mail-&gt;new('/var/mail/root');
    while( my $r = $mail-&gt;read ) {
        my $fact = Sisimai::Fact-&gt;rise('data' =&gt; $r);
        for my $e ( @$fact ) {
            print $e-&gt;dump('yaml');
        }
    }
</pre> <h2>AUTHOR</h2>
<p>azumakuniyuki</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2014-2016,2018,2020,2021,2024,2025 azumakuniyuki, All rights reserved.</p> <h2>LICENSE</h2>
<p>This software is distributed under The BSD 2-Clause License.</p>
