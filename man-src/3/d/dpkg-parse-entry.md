---
title: "DPKG::Parse::Entry(3)"
name: "dpkg-parse-entry"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dpkg-parse-entry/"
description: "DPKG::Parse::Entry – Parse a Package style entry"
---

<p>DPKG::Parse::Entry – Parse a Package style entry</p> <h2>SYNOPSIS</h2>
<pre><code>    use DPKG::Parse::Entry;
    my $data = &lt;&lt;EOH;
 Package: kernel-image-2.6.12.2
 Source: kernel-source-2.6.12.2
 Version: wrk01
 Priority: optional
 Section: base
 Maintainer: Jamie Heilman &lt;jamie@marchex.com&gt;
 Depends: coreutils | fileutils (&gt;= 4.0)
 Suggests: lilo (&gt;= 19.1) | grub, fdutils, kernel-doc-2.6.12.2 | kernel-source-2.6.12.2
 Provides: kernel-image, kernel-image-2.6
 Architecture: i386
 Filename: packages/./kernel-image-2.6.12.2_wrk01_i386.deb
 Size: 4293154
 Installed-Size: 10312
 MD5sum: 2acf846b127b71a1fa1143214b2b85a9
 Description: Linux kernel binary image for version 2.6.12.2.
 EOH
    my $entry = DPKG::Parse::Entry-&gt;new('data' =&gt; $data);
    print $entry-&gt;package . " " . $entry-&gt;version . "\n";
    $entry-&gt;package("kernel-foobar");</code></pre><h2>DESCRIPTION</h2>
<p>DPKG::Parse::Entry parses a dpkg &quot;Package&quot; file entry, creating a new DPKG::Parse::Entry instance for it. You submit the contents, beginning with a &quot;Package:&quot; line, as the 'data' argument to new. After that, all the data is populated as lowercased instance methods. For example, if we used the above to create an $entry object, we would have:</p>

<pre>   $entry-&gt;package == &quot;kernel-image-2.6.12.2&quot;
   $entry-&gt;size    == 4293154
   $entry-&gt;md5sum  == 2acf846b127b71a1fa1143214b2b85a9
</pre>
<p>DPKG::Parse::Entry will skip any attribute it does not know about. You can see what it has skipped by passing a true value to the 'debug' option to '<b>new()</b>'.</p>
<p>It should know all the attributes present in a Packages, available, and status file.</p>
<p>See DPKG::Parse::Status, DPKG::Parse::Available, and DPKG::Parse::Packages for more information on how to easily generate DPKG::Parse::Entry objects.</p> <h2>METHODS</h2>
<dl> 
<dt>Accessor Methods</dt> 
<dd>The following accessor methods correspond directly to the values found in the parsed Package block, with one exception: &quot;-&quot; characters are replaced with &quot;_&quot;. So, &quot;build-essential&quot; becomes &quot;build_essential&quot;. <p>The accessors are:</p>  <pre>    architecture
    bugs
    build_essential
    conflicts
    config_version
    conffiles
    depends
    description
    enhances
    essential
    filename
    installed_size
    maintainer
    md5sum
    origin
    package
    priority
    provides
    pre_depends
    recommends
    replaces
    size
    source
    section
    suggests
    status
    task
    tag
    url
    version
    </pre> </dd> 
<dt>new('data' =&gt; $data, 'debug' =&gt; 1)</dt> 
<dd>Creates a new DPKG::Parse::Entry object. 'data' should be a scalar that contains the text of a dpkg-style Package entry. If the 'debug' flag is set, we will Carp about entries we don't have accessors for.</dd> 
<dt>parse('data' =&gt; $data);</dt> 
<dd>Does the actual parsing of the Package block given to <b>new()</b>. Probably should only be called once per object.</dd>
</dl>
