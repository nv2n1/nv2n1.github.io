---
title: "NetApp::Snapmirror(3)"
name: "netapp-snapmirror"
section: "3"
letter: "n"
url: "/docs/linux/man/3-netapp-snapmirror/"
description: "NetApp::Snapmirror – OO class for snapmirror relationships"
---

<p>NetApp::Snapmirror -- OO class for snapmirror relationships</p> <h2>SYNOPSIS</h2>
<pre><code>    use NetApp::Filer;
    use NetApp::Snapmirror;
    my $filer   = NetApp::Filer-&gt;new( .... );
    my @snapmirrors     = $filer-&gt;get_snapmirrors;
    my $volume  = $filer-&gt;get_volume( .... );
    my @snapmirrors     = $volume-&gt;get_snapmirrors;</code></pre><h2>DESCRIPTION</h2>
<p>This class encapsulates a single snapmirror relationship, and provides methods for querying information about it, as well as methods for managing it.</p> <h2>METHODS</h2> <h3>get_filer</h3>
<p>Returns the NetApp::Filer object for the filer on which this snapmirror relationship is defined.</p> <h3>get_source</h3>
<p>Returns a NetApp::Snapmirror::Source object representing the source filer/volume for this snapmirror relationship.</p> <h3>get_destination</h3>
<p>Returns a NetApp::Snapmirror::Destination object representing the source filer/volume for this snapmirror relationship.</p> <h3>Miscellaneous get_* methods</h3>
<p>All of the following get methods return strings which match the values found for each of the obvious keywords in the output of &quot;snapmirror status -l&quot;:</p>
<dl> 
<dt>get_status</dt> 
 
<dt>get_progress</dt> 
 
<dt>get_state</dt> 
 
<dt>get_lag</dt> 
 
<dt>get_mirror_timestamp</dt> 
 
<dt>get_base_snapshot</dt> 
 
<dt>get_current_transfer_type</dt> 
 
<dt>get_current_transfer_error</dt> 
 
<dt>get_contents</dt> 
 
<dt>get_last_transfer_type</dt> 
 
<dt>get_last_transfer_size</dt> 
 
<dt>get_last_transfer_duration</dt> 
 
<dt>get_last_transfer_from</dt> 

</dl>
<p>NOTE: In a future release, when snapshots are supported as a proper object, the return value of get_snapshot will almost certainly return such an object.</p>
