---
title: "NetApp::Filer::License(3)"
name: "netapp-filer-license"
section: "3"
letter: "n"
url: "/docs/linux/man/3-netapp-filer-license/"
description: "NetApp::Filer::License – OO Class for representing NetApp Filer licenses"
---

<p>NetApp::Filer::License -- OO Class for representing NetApp Filer licenses</p> <h2>SYNOPSIS</h2>
<pre><code>    use NetApp::Filer;
    my $filer = NetApp::Filer-&gt;new({ ... });
    my @licenses        = $filer-&gt;get_licenses;
    $filer-&gt;add_license( $code );
    $filer-&gt;delete_license( 'cifs' );
    my $license         = $filer-&gt;get_license( 'nfs' );</code></pre><h2>DESCRIPTION</h2>
<p>This class is used to encapsulate the NetApp Filer license information.</p> <h2>METHODS</h2> <h3>get_service</h3>
<p>Returns the name of the service for the license.</p> <h3>get_type</h3>
<p>Returns either 'site' or 'node', depending on whether or not the license was in fact a site license.</p> <h3>get_code</h3>
<p>Returns the code for the license</p> <h3>get_expired</h3>
<p>Returns a false value if the license is not expired, and if it is expired, it returns the data the license expired, for example: &quot;26 Jun 2008&quot;</p>
