---
title: "Statistics::TopK(3)"
name: "statistics-topk"
section: "3"
letter: "s"
url: "/docs/linux/man/3-statistics-topk/"
description: "Statistics::TopK – Implementation of the top-k streaming algorithm"
---

<p>Statistics::TopK – Implementation of the top-k streaming algorithm</p> <h2>SYNOPSIS</h2>
<pre><code>    use Statistics::TopK;
    my $counter = Statistics::TopK-&gt;new(10);
    while (my $val = &lt;STDIN&gt;) {
        chomp $val;
        $counter-&gt;add($val);
    }
    my @top = $counter-&gt;top;
    my %counts = $counter-&gt;counts;</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;Statistics::TopK&quot; module implements the top-k streaming algorithm, also know as the &quot;heavy hitters&quot; algorithm. It is designed to process data streams and probabilistally calculate the &quot;k&quot; most frequent items while using limited memory.</p>
<p>A typical example would be to determine the top 10 IP addresses listed in an access log. A simple solution would be to hash each IP address to a counter and then sort the resulting hash by the counter size. But the hash could theoretically require over 4 billion keys.</p>
<p>The top-k algorithm only requires storage space proportional to the number of items of interest. It accomplishes this by sacrificing precision, as it is only a probabilistic counter.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>    $counter = Statistics::TopK-&gt;new($k)
</pre>
<p>Creates a new &quot;Statistics::TopK&quot; object which is prepared to count the top $k elements.</p> <h3>add</h3>
<pre>    $count = $counter-&gt;add($element)
</pre>
<p>Count the given $element and return its approximate count (if any) in the &quot;Statistics::TopK&quot; object.</p>
<p>Note that adding an element does not guarantee it will be counted yet, as the algorithm is probabilistic, and the occurrence of the current element might only be used decrease the count of one of the current top elements.</p> <h3>top</h3>
<pre>    @top = $counter-&gt;top()
</pre>
<p>Returns a list of the top-k counted elements.</p> <h3>counts</h3>
<pre>    %counts = $counter-&gt;counts()
</pre>
<p>Returns a hash of the top-k counted elements and their counts.</p> <h2>SEE ALSO</h2>
<p>http://en.wikipedia.org/wiki/Streaming_algorithm#Heavy_hitters</p> <h2>REQUESTS AND BUGS</h2>
<p>Please report any bugs or feature requests to &lt;http://rt.cpan.org/Public/Bug/Report.html?Queue=Statistics-TopK&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc Statistics::TopK
</pre>
<p>You can also look for information at:</p>
<ul> <li>GitHub Source Repository <p>&lt;http://github.com/gray/statistics-topk&gt;</p> </li> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/Statistics-TopK&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/Statistics-TopK&gt;</p> </li> <li>RT: CPAN's request tracker <p>&lt;http://rt.cpan.org/Public/Dist/Display.html?Name=Statistics-TopK&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/Statistics-TopK/&gt;</p> </li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2009-2015 gray &lt;gray at cpan.org&gt;, all rights reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>gray, &lt;gray at cpan.org&gt;</p>
