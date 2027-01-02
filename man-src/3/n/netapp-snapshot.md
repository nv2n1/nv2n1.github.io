---
title: "NetApp::Snapshot(3)"
name: "netapp-snapshot"
section: "3"
letter: "n"
url: "/docs/linux/man/3-netapp-snapshot/"
description: "NetApp::Snapshot – OO class for creating and managing snapshots"
---

<p>NetApp::Snapshot -- OO class for creating and managing snapshots</p> <h2>SYNOPSIS</h2>
<pre><code>    use NetApp::Filer;
    use NetApp::Snapshot;
    my $filer   = NetApp::Filer-&gt;new( .... );</code></pre><h2>DESCRIPTION</h2>
<p>This class encapsulates a single NetApp snapshot, and provides methods for querying information about the snapshot, as well as methods for managing it.</p> <h2>METHODS</h2> <h3>get_parent</h3>
<p>Returns the NetApp::Aggregate or NetApp::Volume object for the aggregate or volume for which object is a snapshot.</p> <h3>get_name</h3>
<p>Returns a string representing the name of the snapshot.</p> <h3>get_date</h3>
<p>Returns the date the snapshot was created.</p> <h3>get_used</h3>
<p>Returns the percentage of space used by snapshot.</p> <h3>get_total</h3>
<p>Returns the percentage of total space used by the snapshot.</p> <h3>get_snapshot_deltas</h3>
<p>Returns an array of NetApp::Snapshot:Delta objects, each representing a single delta for this snapshot.</p> <h3>get_reclaimable</h3>
<p>Returns the amount of reclaimable space, if the snapshot is deleted. Note that experimentally, this command has a lot of failure scenarios, most of which are reasonable (there are a lot of cases where you can't query this data). Therefore, unlike most of the methods in this API, it doesn't raise a fatal exception if it can't query the information, it simply generates warnings.</p> <h3>rename( $newname )</h3>
<p>Renames the snapshot to the specified name.</p> <h3>restore( %args )</h3>
<p>This method is an interface to the &quot;snap restore&quot; command. The argument syntax is:</p>

<pre>    $snapshot-&gt;restore(
        type            =&gt; 'vol' | 'file', # Defaults to vol
        from_path       =&gt; $from_path,
        to_path         =&gt; $to_path,
    );
</pre>
<p>The 'type' argument maps to the -t CLI argument, and the 'to_path' argument maps to the -r CLI argument. Refer to the <b>na_snap</b>(1) man page, and the &quot;snap restore&quot; documentation for further information.</p>
