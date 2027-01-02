---
title: "Test::Most::Exception(3)"
name: "test-most-exception"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-most-exception/"
description: "Test::Most::Exception – Internal exception class"
---

<p>Test::Most::Exception – Internal exception class</p> <h2>VERSION</h2>
<p>Version 0.41</p> <h2>SYNOPSIS</h2>
<pre><code>This is the exception thrown by "die_on_fail" by "Test::Most".</code></pre><h2>EXPORT</h2>
<p>We export only one function:</p> <h3>&quot;throw_failure&quot;</h3>
<p>This is the exception for &quot;die_on_fail&quot;.</p> <h2>AUTHOR</h2>
<p>Curtis Poe, &quot;&lt;ovid at cpan.org&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-test-extended at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Test-Most&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc Test::Most
</pre>
<p>You can also look for information at:</p>
<ul> <li>RT: CPAN's request tracker <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=Test-Most&gt;</p> </li> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/Test-Most&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/Test-Most&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/Test-Most&gt;</p> </li>
</ul> <h2>CAVEATS</h2>
<p>The stack trace is likely useless due to how &quot;Test::Builder&quot; internals work. Sorry 'bout that.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Many thanks to &quot;perl-qa&quot; for arguing about this so much that I just went ahead and did it :)</p>
<p>Thanks to Aristotle for suggesting a better way to die or bailout.</p>
<p>Thanks to 'swillert' (&lt;http://use.perl.org/~swillert/&gt;) for suggesting a better implementation of my &quot;dumper explain&quot; idea (&lt;http://use.perl.org/~Ovid/journal/37004&gt;).</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2008 Curtis Poe, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
