---
title: "DPKG::Parse::Status(3)"
name: "dpkg-parse-status"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dpkg-parse-status/"
description: "DPKG::Parse::Status – Parse the \"status\" file"
---

<p>DPKG::Parse::Status – Parse the &quot;status&quot; file</p> <h2>SYNOPSIS</h2>
<pre><code>    use DPKG::Parse::Status;
    my $status = DPKG::Parse::Status-&gt;new;
    while (my $entry = $status-&gt;next_package) {
        print $entry-&gt;package . " " . $entry-&gt;version . "\n";
    }
    my $postfix = $status-&gt;get_package('name' =&gt; 'postfix');
    my $postfix = $status-&gt;get_installed('name' =&gt; 'postfix');</code></pre><h2>DESCRIPTION</h2>
<p>DPKG::Parse::Status parses a dpkg &quot;status&quot; file and turns each entry into a DPKG::Parse::Entry object. By default, it uses the Debian default location of &quot;/var/lib/dpkg/status&quot;.</p>
<p>See DPKG::Parse for more information on the get_package and next_package methods.</p>
<p>See DPKG::Parse::Entry for more information on the entry objects.</p> <h2>METHODS</h2>
<dl> 
<dt>new('filename' =&gt; '/var/lib/dpkg/status')</dt> 
<dd>Creates a new DPKG::Parse::Status object. By default, it tries to open /var/lib/dpkg/status.</dd> 
<dt>parse</dt> 
<dd>Calls DPKG::Parse::parse, and populates the &quot;installed&quot; accessor with a hash of packages whose &quot;status&quot; is &quot;install ok installed&quot;.</dd> 
<dt>get_installed('name' =&gt; 'postfix');</dt> 
<dd>Returns a DPKG::Parse::Entry object for the given package, or undef if it's not found.</dd>
</dl> <h2>SEE ALSO</h2>
<p>DPKG::Parse, DPKG::Parse::Entry</p> <h2>AUTHOR</h2>
<p>Adam Jacob, &quot;holoway@cpan.org&quot;</p> <h2>LICENSE</h2>
<p>This library is free software. You can redistribute it and/or modify it under the same terms as perl itself.</p>
