---
title: "Pod::Eventual::Simple(3)"
name: "pod-eventual-simple"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-eventual-simple/"
description: "Pod::Eventual::Simple – just get an array of the stuff Pod::Eventual finds"
---

<p>Pod::Eventual::Simple – just get an array of the stuff Pod::Eventual finds</p> <h2>VERSION</h2>
<p>version 0.094003</p> <h2>SYNOPSIS</h2>
<pre><code>  use Pod::Eventual::Simple;
  my $output = Pod::Eventual::Simple-&gt;read_file('awesome.pod');</code></pre><p>This subclass just returns an array reference when you use the reading methods. The arrayref contains all the Pod events and non-Pod content. Non-Pod content is given as hashrefs like this:</p><pre><code>  {
    type       =&gt; 'nonpod',
    content    =&gt; "This is just some text\n",
    start_line =&gt; 162,
  }</code></pre><p>For just the POD events, grep for "type" not equals "nonpod"</p><h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
