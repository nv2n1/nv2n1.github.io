---
title: "NetApp::Filer::Version(3)"
name: "netapp-filer-version"
section: "3"
letter: "n"
url: "/docs/linux/man/3-netapp-filer-version/"
description: "NetApp::Filer::Version – OO Class for representing NetApp Filer versions"
---

<p>NetApp::Filer::Version -- OO Class for representing NetApp Filer versions</p> <h2>SYNOPSIS</h2>
<pre><code>    use NetApp::Filer;
    my $filer = NetApp::Filer-&gt;new({ ... });
    # The "version" is: NetApp Release 7.2.2: Sat Mar 24 20:38:59 PDT 2007
    my $version = $filer-&gt;get_version;
    # $version-&gt;isa("NetApp::Filer::Version")
    print $version-&gt;get_release, "\n";
    # prints "7.2.2"
    print $version-&gt;get_date, "\n";
    # prints "Sat Mar 24 20:38:59 PDT 2007"
    print $version-&gt;get_string, "\n";
    print "$version\n";
    # Both print the same thing, the second one through operator overloading,
    # namely the original, unparsed version string
    print $version-&gt;get_version, "\n";
    # prints "v7.2.2"</code></pre><h2>DESCRIPTION</h2>
<p>This class is used to encapsulate the NetApp Filer version string, and provide access to the components of the string as a numeric release, a perl version, and a date string.</p> <h2>METHODS</h2> <h3>get_release</h3>
<p>Returns the NetApp numerical release as a string, for example:</p>

<pre>    7.2.2
</pre> <h3>get_date</h3>
<p>Returns the NetApp release date as a string, for example:</p>

<pre>    Sat Mar 24 20:38:59 PDT 2007
</pre> <h3>get_string</h3>
<p>Returns the unparsed version string in it's entirety:</p>

<pre>    NetApp Release 7.2.2: Sat Mar 24 20:38:59 PDT 2007
</pre> <h3>get_version</h3>
<p>Returns the NetApp release as a perl version object.</p>
