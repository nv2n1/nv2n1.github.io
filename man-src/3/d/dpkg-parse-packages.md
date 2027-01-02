---
title: "DPKG::Parse::Packages(3)"
name: "dpkg-parse-packages"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dpkg-parse-packages/"
description: "DPKG::Parse::Packages – Parse the Packages file"
---

<p>DPKG::Parse::Packages – Parse the Packages file</p> <h2>SYNOPSIS</h2>
<pre><code>    use DPKG::Parse::Packages;
    my $packages = DPKG::Parse::Packages-&gt;new(
        'filename' =&gt; '/usr/src/packages/Packages',
    );
    while (my $entry = $packages-&gt;next_package) {
        print $entry-&gt;package . " " . $entry-&gt;version . "\n";
    }
    my $postfix = $packages-&gt;get_package('name' =&gt; 'postfix');</code></pre><h2>DESCRIPTION</h2>
<p>DPKG::Parse::Packages parses a dpkg/apt style Packages file and turns each entry into a DPKG::Parse::Entry object.</p>
<p>See DPKG::Parse for more information on the get_package and next_package methods.</p>
<p>See DPKG::Parse::Entry for more information on the entry objects.</p> <h2>METHODS</h2>
<dl> 
<dt>new('filename' =&gt; '/usr/src/packages/Packages')</dt> 
<dd>Creates a new DPKG::Parse::Packages object. By default, it tries to open /usr/src/packages/Packages.</dd>
</dl> <h2>SEE ALSO</h2>
<p>DPKG::Parse, DPKG::Parse::Entry</p> <h2>AUTHOR</h2>
<p>Adam Jacob, &quot;holoway@cpan.org&quot;</p> <h2>LICENSE</h2>
<p>This library is free software. You can redistribute it and/or modify it under the same terms as perl itself.</p>
