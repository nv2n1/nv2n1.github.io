---
title: "NetApp::Snapshot::Delta(3)"
name: "netapp-snapshot-delta"
section: "3"
letter: "n"
url: "/docs/linux/man/3-netapp-snapshot-delta/"
description: "NetApp::Snapshot::Delta – OO class which represents a single snapshot delta"
---

<p>NetApp::Snapshot::Delta -- OO class which represents a single snapshot delta</p> <h2>SYNOPSIS</h2>
<pre><code>    use NetApp::Filer;
    use NetApp::Snapshot;
    my $filer = NetApp::Filer-&gt;new({ .... });
    my $volume = $filer-&gt;get_volume( $volname );
    my @deltas = $volume-&gt;get_snapshot_deltas;
    foreach my $snapshot ( $volume-&gt;get_snapshots ) {
        my @deltas = $snapshot-&gt;get_snapshot_deltas;
    }</code></pre><h2>DESCRIPTION</h2>
<p>This class encapsulates a single snapshot delta.</p> <h2>INSTANCE METHODS</h2>
<p>There are 5 key instance methods, each of this returns the data from the column of the same name in the snap delta table.</p>
<dl> 
<dt>get_from</dt> 
 
<dt>get_to</dt> 
 
<dt>get_changed</dt> 
 
<dt>get_time</dt> 
 
<dt>get_rate</dt> 

</dl> <h3>is_summary</h3>
<p>This method returns true of false, indicating that the delta was a summary, as opposed to an individual delta.</p>
