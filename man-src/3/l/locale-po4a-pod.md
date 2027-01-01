---
title: "Locale::Po4a::Pod(3)"
name: "locale-po4a-pod"
section: "3"
letter: "l"
url: "/docs/linux/man/3-locale-po4a-pod/"
description: "Locale::Po4a::Pod – convert POD data from/to PO files"
---

<p>Locale::Po4a::Pod – convert POD data from/to PO files</p> <h2>SYNOPSIS</h2>
<pre><code>    use Locale::Po4a::Pod;
    my $parser = Locale::Po4a::Pod-&gt;new();
    # Read POD from STDIN and write to STDOUT.
    $parser-&gt;parse_from_filehandle;
    # Read POD from file.pod and write to file.txt.
    $parser-&gt;parse_from_file ('file.pod', 'file.txt');</code></pre><h2>DESCRIPTION</h2>
<p>Locale::Po4a::Pod is a module to help the translation of documentation in the POD format (the preferred language for documenting Perl) into other [human] languages.</p>
<p>A new SimplePod parser is now available. Please consider using it instead of the current Pod module. If you encounter any bugs, your reports would be greatly appreciated.</p>
<p>The above warning message will be displayed for a transitional period. To disable it, set the &quot;no-warn-simple&quot; option.</p> <h2>STATUS OF THIS MODULE</h2>
<p>I think that this module is rock stable, and there is only one known bug with <i>/usr/lib/perl5/Tk/MainWindow.pod</i> (and some other pages, see below) which contains:</p>

<pre>  C&lt;&quot; #n&quot;&gt;
</pre>
<p>Lack of luck, in the po4a version, this was split on the space by the wrapping. As result, in the original version, the man page contains:</p>

<pre> &quot; #n&quot;
</pre>
<p>and mine contains:</p>

<pre> &quot;&quot; #n&quot;&quot;
</pre>
<p>which is logic since C&lt;foobar&gt; is rewritten &quot;foobar&quot;.</p>
<p>Complete list of pages having this problem on my box (from 564 pages; note that it depends on the chosen wrapping column):</p>

<pre> /usr/lib/perl5/Tk/MainWindow.pod
 /usr/share/perl/5.8.0/overload.pod
 /usr/share/perl/5.8.0/pod/perlapi.pod
 /usr/share/perl/5.8.0/pod/perldelta.pod
 /usr/share/perl/5.8.0/pod/perlfaq5.pod
 /usr/share/perl/5.8.0/pod/perlpod.pod
 /usr/share/perl/5.8.0/pod/perlre.pod
 /usr/share/perl/5.8.0/pod/perlretut.pod
</pre> <h2>INTERNALS</h2>
<p>As a derived class from Pod::Parser, Locale::Po4a::Pod supports the same methods and interfaces. See Pod::Parser for all the details; briefly, one creates a new parser with &quot;Locale::Po4a::Pod-&gt;new()&quot; and then calls either <b>parse_from_filehandle()</b> or <b>parse_from_file()</b>.</p> <h2>SEE ALSO</h2>
<p>Pod::Parser, <b>Locale::Po4a::Man</b>(3pm), <b>Locale::Po4a::TransTractor</b>(3pm), <b><a href="/docs/linux/man/7-po4a/">po4a</a></b>(7)</p> <h2>AUTHORS</h2>
<pre> Denis Barbier &lt;barbier@linuxfr.org&gt;
 Martin Quinson (mquinson#debian.org)
</pre> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright © 2002 SPI, Inc.</p>
<p>This program is free software; you may redistribute it and/or modify it under the terms of GPL v2.0 or later (see the COPYING file).</p>
