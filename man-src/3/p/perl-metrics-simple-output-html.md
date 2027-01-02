---
title: "Perl::Metrics::Simple::Output::HTML(3)"
name: "perl-metrics-simple-output-html"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-metrics-simple-output-html/"
description: "Perl::Metrics::Simple::Output::HTML – Produce HTML report."
---

<p>Perl::Metrics::Simple::Output::HTML – Produce HTML report.</p> <h2>SYNOPSIS</h2>
<pre><code>    $analysis =  Perl::Metrics::Simple-&gt;new()-&gt;analyze_files(@files);
    $html     = Perl::Metrics::Simple::Putput::HTML-&gt;new($analysis);
    print $html-&gt;make_report;</code></pre>
