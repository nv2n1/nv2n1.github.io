---
title: "NetApp::Aggregate(3)"
name: "netapp-aggregate"
section: "3"
letter: "n"
url: "/docs/linux/man/3-netapp-aggregate/"
description: "NetApp::Aggregate – OO class for creating and managing NetApp filer aggregates"
---

<p>NetApp::Aggregate -- OO class for creating and managing NetApp filer aggregates</p> <h2>SYNOPSIS</h2>
<pre><code>    use NetApp::Filer;
    use NetApp::Aggregate;
    my $filer = NetApp::Filer-&gt;new({ .... });
    my @aggregate_names = $filer-&gt;get_aggregate_names;
    my @aggregates      = $filer-&gt;get_aggregates;
    my $aggregate       = $filer-&gt;get_aggregate( 'aggr01' );</code></pre><h2>DESCRIPTION</h2>
<p>This class encapsulates a single NetApp filer aggregate, and provides methods for querying information about the aggregate and it's sub-objects (eg. volumes), as well as methods for managing the aggregate itself.</p> <h2>INSTANCE METHODS</h2> <h3>General Instance Methods</h3>
<p><i>get_filer</i></p>
<p>Returns the NetApp::Filer object representing the filer on which the aggregate exists.</p>
<p><i>get_name</i></p>
<p>Returns the name of the aggregate as a string.</p>
<p><i>get_states, get_statuses, get_options</i></p>
<p>Each of these methods returns a list of strings, each of which represents a single state, status, or option for the aggregate.</p>

<pre>    NOTE: All you English grammar pluralization rules fanatics can
    give up trying to convince the author to call that one method
    get_stati.
</pre>
<p><i>get_state( </i><i>$state</i><i> ), get_status( </i><i>$status</i><i> ), get_option( </i><i>$option</i><i> )</i></p>
<p>Each of these methods returns the value for the specified state, status or option. If that particular key wasn't present, then this method will return undef. This makes it easy to tell the difference between a key that doesn't exist, and one that has a false value.</p>
<p><i>get_plex</i></p>
<p>Returns the NetApp::Aggregate::Plex object representing the plex on which the aggregate lives.</p> <h3>Volume Specific Methods</h3>
<p><i>get_volume_names</i></p>
<p>Returns a list of the volume names which are contained within this aggregate.</p>
<p><i>get_volumes</i></p>
<p>Returns a list of NetApp::Volume objects, each of which represents one of the volumes in the aggregate.</p>
<p><i>get_volume( </i><i>$name</i><i> )</i></p>
<p>Returns a single NetApp::Volume object representing the specified volume. If that volume doesn't exist on the aggregate, then a fatal exception is raised.</p>
<p><i>create_volume( </i><i>%args</i><i> )</i></p>
<p>This method creates a flexible volume in the aggregate, and returns the NetApp::Volume object representing the new volume. The arguments are as follows. All values are simple strings, unless otherwise noted.</p>

<pre>    $aggregate-&gt;create_volume(
        # Required arguments
        name            =&gt; $name,
        size            =&gt; $size,
        # Optional arguments
        space           =&gt; 'none' | 'file' | 'volume',
        language        =&gt; $language,
        source_filer    =&gt; $source_filer,
        source_volume   =&gt; $source_volume,
    );
</pre>
<p>Both the source_filer and source_volume arguments must be given when creating a flexcache volume.</p>
<p>The space and language arguments may not be specified with the source_filer/source_volume arguments.</p>
<p><i>destroy_volume( </i><i>%args</i><i> )</i></p>
<p>Destroys the specified volume. Note that since this API is not designed to be used interactively, the -f (force) argument is always used. Be sure you really want to destroy the volume, programatically.</p>

<pre>    $aggregate-&gt;destroy_volume(
        # Required argument
        name            =&gt; $name,
    );
</pre>
<p>The $name must be a string, and it must be one of the volumes in the $aggregate.</p> <h3>Qtree Specific Methods</h3>
<p><i>get_qtree_names</i></p>
<p>Returns a list of strings, each of which is the name of a qtree on the aggregate.</p>
<p><i>get_qtrees</i></p>
<p>Returns a list of NetApp::Qtree objects, each of which represents a single qtree on the aggregate.</p>
<p><i>get_qtree( </i><i>$name</i><i> )</i></p>
<p>Returns a single NetApp::Qtree object for the specified qtree name. The name must in the form of a pathname, for example:</p>

<pre>    /vol/volume_name/qtree_name
</pre>
<p>The qtree_name is optional if querying the object for a volume's qtree. This method simply returns nothing if the specified qtree doesn't exist on the aggregate.</p> <h3>Snapshot Specific Methods</h3>
<p><i>get_snapshots</i></p>
<p>Returns a list of NetApp::Snapshot objects for each of the snapshots of the aggregate.</p>
<p><i>get_snapshot( </i><i>$name</i><i> )</i></p>
<p>Returns a single NetApp::Snapshot object matching the specified name, if it exists for the aggregate.</p>
<p><i>create_snapshot( </i><i>$name</i><i> )</i></p>
<p>Creates a snapshot of the aggregate with the specified name.</p>
<p><i>delete_snapshot( </i><i>$name</i><i> )</i></p>
<p>Deletes a snapshot of the aggregate with the specified name.</p>
<p><i>get_snapshot_deltas</i></p>
<p>Returns a list of NetApp::Snapshot::Delta objects for each snapshot delta for the aggregate.</p>
<p><i>get_snapshot_reserved</i></p>
<p>Returns a string representing the amount of reserved space, as a percentage. This string does NOT include the % sign.</p>
<p><i>set_snapshot_reserved( </i><i>$percentage</i><i> )</i></p>
<p>Sets the snapshot reserved space to the specified percentage, which should also NOT include the % sign.</p>
<p><i>get_snapshot_schedule</i></p>
<p>Returns a NetApp::Snapshot::Schedule object representing the snapshot schedule for the aggregate.</p>
<p><i>set_snapshot_schedule( </i><i>%args</i><i> )</i></p>
<p>Sets the snapshot schedule for the aggregate based on the arguments passed. The argument syntax is:</p>

<pre>    $aggregate-&gt;set_snapshot_schedule(
        weekly          =&gt; $weekly,
        daily           =&gt; $daily,
        hourly          =&gt; $hourly,
        hourlist        =&gt; [
            $hour1, $hour2, $hour3, ....
        ],
    );
</pre> <h2>TO BE IMPLEMENTED</h2>
<p>NOTE: Currently, all of the following methods have yet to be implemented, but will be soon. This documentation serves as a guideline for how to implement the perl API for each associates CLI function.</p> <h3>NetApp::Aggregate-&gt;create( ... )</h3>
<pre>    my $aggregate       = NetApp::Aggregate-&gt;create(
        # Required arguments
        filer           =&gt; $filer,      # NetApp::Filer object
        name            =&gt; $aggregate_name,
        # Required but mutually exclusive arguments
        # Either 'disks' OR 'diskcount and/or disksize'
        disks           =&gt; [
                             [ $disk1, $disk2, .... ],
                             [ $diskn, $diskn+1, .... ],
                           ],
        diskcount       =&gt; $diskcount,
        disksize        =&gt; $disksize,
        # Optional arguments
        raidtype        =&gt; 'raid0' | 'raid4' | 'raid-dp',
        raidsize        =&gt; $raidsize,
        disktype        =&gt; 'ATA' | 'FCAL' | 'LUN' | 'SAS' | 'SATA' | 'SCSI',
        rpm             =&gt; $rpm,
        mirrored        =&gt; $boolean,
    );
</pre> <h3>$aggregate-&gt;add( ... )</h3>
<pre>    $aggregate-&gt;add(
        # Required arguments
        name            =&gt; $aggregate_name,
        # Required but mutually exclusive arguments
        # Either 'disks' OR 'diskcount and/or disksize'
        disks           =&gt; [
                             [ $disk1, $disk2, .... ],
                             [ $diskn, $diskn+1, .... ],
                           ],
        diskcount       =&gt; $diskcount,
        disksize        =&gt; $disksize,
        # Optional arguments
        raidgroup       =&gt; $raidgroup,
        force           =&gt; 1,
    );
</pre> <h3>$aggregate-&gt;<b>destroy()</b></h3>
<p>NOTE: This always uses the -force option, since this API is not interactive.</p> <h3>$aggregate-&gt;<b>offline()</b></h3>
<pre>    $aggregate-&gt;offline(
        # Optional arguments
        cifsdelaytime   =&gt; $cifsdelaytime,
    );
</pre> <h3>$aggregate-&gt;<b>online()</b></h3>
<p>NOTE: It is unclear whether or not we should always imply -f (force =&gt; 1), or whether we should treat the prompted scenario as an error, and raise an exception. Since forcing an aggregate online can result in data loss when -f is used, perhaps we should force that state to be cleaned up first.</p> <h3>$aggregate-&gt;rename( $newname )</h3> <h3>$aggregate-&gt;restrict( ... )</h3>
<pre>    $aggregate-&gt;restrict(
        # Optional arguments
        cifsdelaytime   =&gt; $cifsdelaytime,
    );
</pre>
