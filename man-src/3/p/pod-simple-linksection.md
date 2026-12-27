---
title: "Pod::Simple::LinkSection(3)"
name: "pod-simple-linksection"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-simple-linksection/"
description: "Pod::Simple::LinkSection – represent \"section\" attributes of L codes"
---

<p>Pod::Simple::LinkSection -- represent &quot;section&quot; attributes of L codes</p> <h2>SYNOPSIS</h2>
<pre><code> # a long story</code></pre><h2>DESCRIPTION</h2>
<p>This class is not of interest to general users.</p>
<p>Pod::Simple uses this class for representing the value of the &quot;section&quot; attribute of &quot;L&quot; start-element events. Most applications can just use the normal stringification of objects of this class; they stringify to just the text content of the section, such as &quot;foo&quot; for &quot;L&lt;Stuff/foo&gt;&quot;, and &quot;bar&quot; for &quot;L&lt;Stuff/bI&lt;ar&gt;&gt;&quot;.</p>
<p>However, anyone particularly interested in getting the full value of the treelet, can just traverse the content of the treeleet @$treelet_object. To wit:</p>

<pre>  % perl -MData::Dumper -e
    &quot;use base qw(Pod::Simple::Methody);
     sub start_L { print Dumper($_[1]{'section'} ) }
     __PACKAGE__-&gt;new-&gt;parse_string_document('=head1 L&lt;Foo/bI&lt;ar&gt;baz&gt;&gt;')
    &quot;
Output:
  $VAR1 = bless( [
                   '',
                   {},
                   'b',
                   bless( [
                            'I',
                            {},
                            'ar'
                          ], 'Pod::Simple::LinkSection' ),
                   'baz'
                 ], 'Pod::Simple::LinkSection' );
</pre>
<p>But stringify it and you get just the text content:</p>

<pre>  % perl -MData::Dumper -e
    &quot;use base qw(Pod::Simple::Methody);
     sub start_L { print Dumper( '' . $_[1]{'section'} ) }
     __PACKAGE__-&gt;new-&gt;parse_string_document('=head1 L&lt;Foo/bI&lt;ar&gt;baz&gt;&gt;')
    &quot;
Output:
  $VAR1 = 'barbaz';
</pre> <h2>SEE ALSO</h2>
<p>Pod::Simple</p> <h2>SUPPORT</h2>
<p>Questions or discussion about POD and Pod::Simple should be sent to the pod-people@perl.org mail list. Send an empty email to pod-people-subscribe@perl.org to subscribe.</p>
<p>This module is managed in an open GitHub repository, &lt;https://github.com/perl-pod/pod-simple/&gt;. Feel free to fork and contribute, or to clone &lt;https://github.com/perl-pod/pod-simple.git&gt; and send patches!</p>
<p>Patches against Pod::Simple are welcome. Please send bug reports to &lt;bug-pod-simple@rt.cpan.org&gt;.</p> <h2>COPYRIGHT AND DISCLAIMERS</h2>
<p>Copyright (c) 2004 Sean M. Burke.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p> <h2>AUTHOR</h2>
<p>Pod::Simple was created by Sean M. Burke &lt;sburke@cpan.org&gt;. But don't bother him, he's retired.</p>
<p>Pod::Simple is maintained by:</p>
<ul> <li>Allison Randal &quot;allison@perl.org&quot;</li> <li>Hans Dieter Pearcey &quot;hdp@cpan.org&quot;</li> <li>David E. Wheeler &quot;dwheeler@cpan.org&quot;</li>
</ul>
