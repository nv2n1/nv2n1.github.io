---
title: "DPKG::Parse::Available(3)"
name: "dpkg-parse-available"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dpkg-parse-available/"
description: "DPKG::Parse::Available – Parse the \"available\" file"
---

<p>DPKG::Parse::Available – Parse the &quot;available&quot; file</p> <h2>SYNOPSIS</h2>
<pre><code>    use DPKG::Parse::Available;
    my $available = DPKG::Parse::Available-&gt;new;
    while (my $entry = $available-&gt;next_package) {
        print $entry-&gt;package . " " . $entry-&gt;version . "\n";
    }
    my $postfix = $available-&gt;get_package('name' =&gt; 'postfix');</code></pre><h2>DESCRIPTION</h2>
<p>DPKG::Parse::Available parses a dpkg &quot;available&quot; file and turns each entry into a DPKG::Parse::Entry object. By default, it uses the Debian default location of &quot;/var/lib/dpkg/available&quot;.</p>
<p>See DPKG::Parse for more information on the get_package and next_package methods.</p>
<p>See DPKG::Parse::Entry for more information on the entry objects.</p> <h2>METHODS</h2>
<dl> 
<dt>new('filename' =&gt; '/var/lib/dpkg/available')</dt> 
<dd>Creates a new DPKG::Parse::Available object. By default, it tries to open /var/lib/dpkg/available.</dd>
</dl> <h2>SEE ALSO</h2>
<p>DPKG::Parse, DPKG::Parse::Entry</p> <h2>AUTHOR</h2>
<p>Adam Jacob, &quot;holoway@cpan.org&quot;</p> <h2>LICENSE</h2>
<p>This library is free software. You can redistribute it and/or modify it under the same terms as perl itself.</p>
