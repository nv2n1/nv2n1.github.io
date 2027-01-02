---
title: "DPKG::Parse(3)"
name: "dpkg-parse"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dpkg-parse/"
description: "DPKG::Parse – Parse various dpkg files into Perl Objects"
---

<p>DPKG::Parse – Parse various dpkg files into Perl Objects</p> <h2>SYNOPSIS</h2>
<pre><code>    use DPKG::Parse::Status;
    my $status = DPKG::Parse::Status-&gt;new;
    while (my $entry = $status-&gt;next_package) {
        print $entry-&gt;package . " " . $entry-&gt;version . "\n";
    }
    use DPKG::Parse::Available;
    my $available = DPKG::Parse::Available-&gt;new;
    while (my $entry = $available-&gt;next_package) {
        print $entry-&gt;package . " " . $entry-&gt;version . "\n";
    }</code></pre><h2>DESCRIPTION</h2>
<p>DPKG::Parse contains utilities to parse the various files created by dpkg and turn them into helpful Perl objects. Current files understood by various DPKG::Parse modules:</p>

<pre>  /var/lib/dpkg/status    - DPKG::Parse::Status
  /var/lib/dpkg/available - DPKG::Parse::Available
  Packages.gz             - DPKG::Parse::Packages
</pre>
<p>See each module's documentation for particulars - You should not be calling DPKG::Parse directly.</p> <h2>METHODS</h2>
<dl> 
<dt>filename($filename)</dt> 
<dd>A simple accessor for the file currently being parsed.</dd> 
<dt>entryarray</dt> 
<dd>Access to the raw array of entries in a given file.</dd> 
<dt>entryhash</dt> 
<dd>Access to the raw hash of entries. The key is determined by the module, but is usually the Package name.</dd> 
<dt>new('filename' =&gt; '/var/lib/dpkg/status');</dt> 
<dd>A generic new function; takes a filename and calls the <b>filename()</b> accessor with it. Should not be called directly, but through on of the children of this package.</dd> 
<dt>parse</dt> 
<dd>A default parse function; simply calls parse_package_format.</dd> 
<dt>parse_package_format</dt> 
<dd>Takes a file in a format similar to the dpkg &quot;available&quot; file, and creates DPKG::Parse::Entry objects from each entry.</dd> 
<dt>get_package('name' =&gt; 'postfix', 'hash' =&gt; 'entryhash');</dt> 
<dd>The value of a hash, if it exists. By default, it uses the value returned by the &quot;entryhash&quot; accessor, but that can be overridden with the &quot;hash&quot; parameter. Usually returns a DPKG::Parse::Entry object.</dd> 
<dt>next_package</dt> 
<dd>Shifts the next value off the array stored in the <b>entryarray()</b> accessor. If you want to access the raw values, do not use this function! It shifts!</dd>
</dl> <h2>SEE ALSO</h2>
<p>DPKG::Parse::Status, DPKG::Parse::Available, DPKG::Parse::Packages, DPKG::Parse::Entry</p> <h2>AUTHOR</h2>
<p>Adam Jacob, &quot;holoway@cpan.org&quot;</p> <h2>LICENSE</h2>
<p>This library is free software. You can redistribute it and/or modify it under the same terms as perl itself.</p>
