---
title: "Perl::Metrics::Simple::Output::PlainText(3)"
name: "perl-metrics-simple-output-plaintext"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-metrics-simple-output-plaintext/"
description: "Perl::Metrics::Simple::Output::PlainText – Produce plain text report."
---

<p>Perl::Metrics::Simple::Output::PlainText – Produce plain text report.</p> <h2>SYNOPSIS</h2>
<pre><code>    $analysis =  Perl::Metrics::Simple-&gt;new()-&gt;analyze_files(@files);
    $plain    = Perl::Metrics::Simple::Putput::PlainText-&gt;new($analysis);
    print $plain-&gt;make_report;</code></pre>
