---
title: "Pod::Simple::JustPod(3)"
name: "pod-simple-justpod"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-simple-justpod/"
description: "Pod::Simple::JustPod – just the Pod, the whole Pod, and nothing but the Pod"
---

<p>Pod::Simple::JustPod -- just the Pod, the whole Pod, and nothing but the Pod</p> <h2>SYNOPSIS</h2>
<pre><code> my $infile  = "mixed_code_and_pod.pm";
 my $outfile = "just_the_pod.pod";
 open my $fh, "&gt;$outfile" or die "Can't write to $outfile: $!";
 my $parser = Pod::Simple::JustPod-&gt;new();
 $parser-&gt;output_fh($fh);
 $parser-&gt;parse_file($infile);
 close $fh or die "Can't close $outfile: $!";</code></pre><h2>DESCRIPTION</h2>
<p>This class returns a copy of its input, translated into Perl's internal encoding (UTF-8), and with all the non-Pod lines removed.</p>
<p>This is a subclass of Pod::Simple::Methody and inherits all its methods. And since, that in turn is a subclass of Pod::Simple, you can use any of its methods. This means you can output to a string instead of a file, or you can parse from an array.</p>
<p>This class strives to return the Pod lines of the input completely unchanged, except for any necessary translation into Perl's internal encoding, and it makes no effort to return trailing spaces on lines; these likely will be stripped. If the input pod is well-formed with no warnings nor errors generated, the extracted pod should generate the same documentation when formatted by a Pod formatter as the original file does.</p>
<p>By default, warnings are output to STDERR</p> <h2>SEE ALSO</h2>
<p>Pod::Simple, Pod::Simple::Methody</p> <h2>SUPPORT</h2>
<p>Questions or discussion about POD and Pod::Simple should be sent to the &lt;mailto:pod-people@perl.org&gt; mail list. Send an empty email to &lt;mailto:pod-people-subscribe@perl.org&gt; to subscribe.</p>
<p>This module is managed in an open GitHub repository, &lt;https://github.com/theory/pod-simple/&gt;. Feel free to fork and contribute, or to clone &lt;https://github.com/theory/pod-simple.git&gt; and send patches!</p>
<p>Patches against Pod::Simple are welcome. Please send bug reports to &lt;mailto:&lt;bug-pod-simple@rt.cpan.org&gt;.</p> <h2>COPYRIGHT AND DISCLAIMERS</h2>
<p>Copyright (c) 2002 Sean M. Burke.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p> <h2>AUTHOR</h2>
<p>Pod::Simple was created by Sean M. Burke &lt;sburke@cpan.org&gt;. But don't bother him, he's retired.</p>
<p>Pod::Simple is maintained by:</p>
<ul> <li>Allison Randal &quot;allison@perl.org&quot;</li> <li>Hans Dieter Pearcey &quot;hdp@cpan.org&quot;</li> <li>David E. Wheeler &quot;dwheeler@cpan.org&quot;</li>
</ul>
<p>Pod::Simple::JustPod was developed by John SJ Anderson &quot;genehack@genehack.org&quot;, with contributions from Karl Williamson &quot;khw@cpan.org&quot;.</p>
