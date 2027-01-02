---
title: "MaxMind::DB::Writer(3)"
name: "maxmind-db-writer"
section: "3"
letter: "m"
url: "/docs/linux/man/3-maxmind-db-writer/"
description: "MaxMind::DB::Writer – DEPRECATED Create MaxMind DB database files"
---

<p>MaxMind::DB::Writer – DEPRECATED Create MaxMind DB database files</p> <h2>VERSION</h2>
<p>version 0.300004</p> <h2>SYNOPSIS</h2>
<pre><code>    use MaxMind::DB::Writer::Tree;
    my %types = (
        color =&gt; 'utf8_string',
        dogs  =&gt; [ 'array', 'utf8_string' ],
        size  =&gt; 'uint16',
    );
    my $tree = MaxMind::DB::Writer::Tree-&gt;new(
        ip_version            =&gt; 6,
        record_size           =&gt; 24,
        database_type         =&gt; 'My-IP-Data',
        languages             =&gt; ['en'],
        description           =&gt; { en =&gt; 'My database of IP data' },
        map_key_type_callback =&gt; sub { $types{ $_[0] } },
    );
    $tree-&gt;insert_network(
        '8.8.8.0/24',
        {
            color =&gt; 'blue',
            dogs  =&gt; [ 'Fido', 'Ms. Pretty Paws' ],
            size  =&gt; 42,
        },
    );
    open my $fh, '&gt;:raw', '/path/to/my-ip-data.mmdb';
    $tree-&gt;write_tree($fh);</code></pre><h2>DESCRIPTION</h2>
<p>This distribution contains the code necessary to write MaxMind DB database files &lt;http://maxmind.github.io/MaxMind-DB/&gt;. See MaxMind::DB::Writer::Tree for API docs.</p> <h2>DEPRECATED</h2>
<p>This code is no longer maintained. We recommend using the Go mmdbwriter package &lt;https://github.com/maxmind/mmdbwriter&gt; to write MMDB files.</p> <h2>MAC OS X SUPPORT</h2>
<p>If you're running into install errors under Mac OS X, you may need to force a build of the 64 bit binary. For example, if you're installing via &quot;cpanm&quot;:</p>

<pre>    ARCHFLAGS=&quot;-arch x86_64&quot; cpanm MaxMind::DB::Writer
</pre> <h2>WINDOWS SUPPORT</h2>
<p>This distribution does not currently work on Windows. Reasonable patches for Windows support are very welcome. You will probably need to start by making Math::Int128 work on Windows, since we use that module's C API for dealing with 128-bit integers to represent IPv6 addresses numerically.</p> <h2>SUPPORT</h2>
<p>Please report all issues with this code using the GitHub issue tracker at &lt;https://github.com/maxmind/MaxMind-DB-Writer-perl/issues&gt;.</p>
<p>We welcome patches as pull requests against our GitHub repository at &lt;https://github.com/maxmind/MaxMind-DB-Writer-perl&gt;.</p>
<p>Bugs may be submitted through &lt;https://github.com/maxmind/MaxMind-DB-Writer-perl/issues&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>Olaf Alders &lt;oalders@maxmind.com&gt;</li> <li>Greg Oschwald &lt;goschwald@maxmind.com&gt;</li> <li>Dave Rolsky &lt;drolsky@maxmind.com&gt;</li> <li>Mark Fowler &lt;mfowler@maxmind.com&gt;</li>
</ul> <h2>CONTRIBUTORS</h2>
<ul> <li>Colin Watson &lt;cjwatson@debian.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Ilya Melamed &lt;ilya77@gmail.com&gt;</li> <li>Jan Bieron &lt;jbieron+github@gmail.com&gt;</li> <li>José Joaquín Atria &lt;jjatria@gmail.com&gt;</li> <li>Mark R &lt;github@mark.org.il&gt;</li> <li>Narsimham Chelluri &lt;nchelluri@users.noreply.github.com&gt;</li> <li>Nick Logan &lt;nlogan@maxmind.com&gt;</li> <li>Thomas J Mather &lt;tjmather@maxmind.com&gt;</li> <li>William Storey &lt;wstorey@maxmind.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2023 by MaxMind, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
