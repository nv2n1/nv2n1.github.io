---
title: "NetApp::Volume(3)"
name: "netapp-volume"
section: "3"
letter: "n"
url: "/docs/linux/man/3-netapp-volume/"
description: "NetApp::Volume – OO class for creating and managing NetApp filer volumes"
---

<p>NetApp::Volume -- OO class for creating and managing NetApp filer volumes</p> <h2>SYNOPSIS</h2>
<pre><code>    use NetApp::Filer;
    use NetApp::Aggregate;
    my $filer = NetApp::Filer-&gt;new({ .... });
    my @volume_names    = $filer-&gt;get_volume_names;
    my @volumes         = $filer-&gt;get_volumes;
    my $volume          = $filer-&gt;get_volume( 'volname' );</code></pre><h2>DESCRIPTION</h2>
<p>This class encapsulates a single NetApp filer volume, and provides methods for querying information about the volume and it's sub-objects (eg. qtrees), as well as methods for managing the volume itself.</p> <h2>INSTANCE METHODS</h2> <h3>get_filer</h3>
<p>Returns the NetApp::Filer object representing the filer on which the aggregate exists.</p> <h3>get_name</h3>
<p>Returns the name of the volume as a string.</p> <h3>get_states, get_statuses, get_options</h3>
<p>Each of these methods returns a list of strings, each of which represents a single state, status, or option for the volume.</p>

<pre>    NOTE: All you English grammar pluralization rules fanatics can
    give up trying to convince the author to call that one method
    get_stati.
</pre> <h3>get_state( $state ), get_status( $status ), get_option( $option )</h3>
<p>Each of these methods returns the value for the specified state, status or option. If that particular key wasn't present, then this method will return undef. This makes it easy to tell the difference between a key that doesn't exist, and one that has a false value.</p> <h3>set_option( $option =&gt; $value )</h3>
<p>This method sets a single option to the specified value. It always returns true, and raises a fatal exception if it can not set the option.</p> <h3>get_aggregate_name</h3>
<p>Returns the name of the aggregate on which the volume lives. For a &quot;traditonal&quot; volume, this will be a false value.</p> <h3>get_aggregate</h3>
<p>Returns the NetApp::Aggregate object representing the aggregate on which the volume lives. For a &quot;traditonal&quot; volume, this will be a false value.</p> <h3>get_qtree_names</h3>
<p>Returns a list of strings, each of which is the name of a qtree on the volume.</p> <h3>get_qtrees</h3>
<p>Returns a list of NetApp::Qtree objects, each of which represents a single qtree on the volume.</p> <h3>get_qtree( $name )</h3>
<p>Returns a single NetApp::Qtree object for the specified qtree name. The name must in the form of a pathname, for example:</p>

<pre>    /vol/volume_name/qtree_name
</pre>
<p>The qtree_name is optional if querying the object for a volume's qtree. This method simply returns nothing if the specified qtree doesn't exist on the volume.</p> <h3>get_language</h3>
<p>Returns a string representing the language code for the volume.</p> <h3>set_language( $language )</h3>
<p>Set the language code to the specified value. Always returns a true value, or raises a fatal exception if the language code can not be set.</p> <h3>get_size</h3>
<p>Returns the size of the volume as a string.</p> <h3>set_size( $size )</h3>
<p>This method sets the size of the volume to the specified value. In all cases, the $size value is of the same form accepted by the <b>create()</b> method, and the underlying ONTAP CLI command:</p>

<pre>    [+|-] &lt;number&gt; k|m|g|t
</pre> <h3>get_maxfiles</h3>
<p>Returns the maxfiles value for the volume.</p> <h3>set_maxfiles( $maxfiles )</h3>
<p>Sets the maxfiles value for the volume.</p> <h3>is_clone</h3>
<p>Returns true if the volume is a clone, false otherwise.</p> <h3>get_parent_name</h3>
<p>Returns a string representing the name of the parent volume, if this volume is a clone.</p> <h3>get_parent</h3>
<p>Returns a NetApp::Volume object representing the parent volume, if this volume is a clone.</p> <h3>get_snapshot_name</h3>
<p>Returns a string representing the snapshot name, if the volume is a clone.</p> <h3>get_snapshot</h3>
<p>NOT YET IMPLEMENTED. This will return a NetApp::Snapshot object, once the API is extended to support snapshots (RSN, I'm sure...)</p> <h3>get_snapmirrors</h3>
<p>Returns a list of NetApp::Snapmirror objects, each of which represents a snapmirror relationship for this volume.</p> <h3>offline( %args )</h3>
<p>Takes the volume offline. The arguments are as follows:</p>

<pre>    $volume-&gt;offline(
        # Optional arguments
        cifsdelaytime   =&gt; $cifsdelaytime,
    );
</pre> <h3>online( %args )</h3>
<p>Bring the volume online. The arguments are as follows:</p>

<pre>    $volume-&gt;online(
        # Optional arguments
        force   =&gt; 1,
    );
</pre> <h3>rename( %args )</h3>
<p>Renames the volume to the specified newname. Always returns a true value, and raises a fatal exception if the name can not be changed. The arguments are as follows:</p>

<pre>    $volume-&gt;rename(
        # Required arguments
        newname         =&gt; $newname,
    );
</pre> <h3>restrict( %args )</h3>
<p>Puts the volume into the restricted state. The arguments are as follows:</p>

<pre>    $volume-&gt;restrict(
        # Optional arguments
        cifsdelaytime   =&gt; $cifsdelaytime,
    );
</pre> <h3>Snapshot Specific Methods</h3>
<p><i>get_snapshots</i></p>
<p>Returns a list of NetApp::Snapshot objects for each of the snapshots of the volume.</p>
<p><i>get_snapshot( </i><i>$name</i><i> )</i></p>
<p>Returns a single NetApp::Snapshot object matching the specified name, if it exists for the volume.</p>
<p><i>create_snapshot( </i><i>$name</i><i> )</i></p>
<p>Creates a snapshot of the volume with the specified name.</p>
<p><i>delete_snapshot( </i><i>$name</i><i> )</i></p>
<p>Deletes a snapshot of the volume with the specified name.</p>
<p><i>get_snapshot_deltas</i></p>
<p>Returns a list of NetApp::Snapshot::Delta objects for each snapshot delta for the volume.</p>
<p><i>get_snapshot_reserved</i></p>
<p>Returns a string representing the amount of reserved space, as a percentage. This string does NOT include the % sign.</p>
<p><i>set_snapshot_reserved( </i><i>$percentage</i><i> )</i></p>
<p>Sets the snapshot reserved space to the specified percentage, which should also NOT include the % sign.</p>
<p><i>get_snapshot_schedule</i></p>
<p>Returns a NetApp::Snapshot::Schedule object representing the snapshot schedule for the volume.</p>
<p><i>set_snapshot_schedule( </i><i>%args</i><i> )</i></p>
<p>Sets the snapshot schedule for the volume based on the arguments passed. The argument syntax is:</p>

<pre>    $volume-&gt;set_snapshot_schedule(
        weekly          =&gt; $weekly,
        daily           =&gt; $daily,
        hourly          =&gt; $hourly,
        hourlist        =&gt; [
            $hour1, $hour2, $hour3, ....
        ],
    );
</pre>
<p><i>enable_shapshot_autodelete</i></p>
<p>This method turns on snapshot autodelete for the volume.</p>
<p><i>disable_snapshot_autodelete</i></p>
<p>This method turns off snapshot autodelete for the volume.</p>
<p><i>reset_snapshot_autodelete</i></p>
<p>This method resets snapshot autodelete for the volume to the filer defaults.</p>
<p><i>set_snapshot_autodelete_option( </i><i>$name</i><i> =&gt; </i><i>$value</i><i> )</i></p>
<p>Sets the specified snapshot autodelete option ($name) to the specified $value.</p>
<p><i>get_snapshot_autodelete_option( </i><i>$name</i><i> )</i></p>
<p>Returns the value of the specified autodelete option ($name). Note that if the prefix is &quot;(not specified)&quot;, then the value returned is the empty string.</p> <h2>UNIMPLEMENTED COMMANDS</h2>
<p>The following ONTAP vol commands are not implemented, because the same functionality and information is provided through this API via some other means.</p> <h3>container</h3>
<p>The aggregate containing the volume can be obtained using:</p>

<pre>    $volume-&gt;get_aggregate;
</pre>
<p>which will return the NetApp::Aggregate object for it.</p> <h2>TO BE IMPLEMENTED</h2>
<p>All other commands will be implemented in a future release of this API. Commands for flexible volumes will most likely have preference over traditional volumes.</p> <h3>autosize</h3>
<p>It's not yet clear just how this one should be implemented, since the command does several things. It enables and disables the autosize feature, or resets it to defaults, and it also sets the maximum and incremental sizes to autosize to.</p>
<p>This could be implemented a few different ways, for example:</p>

<pre>    $volume-&gt;autosize(
        # Optional arguments
        maximum         =&gt; $maximum,
        incremental     =&gt; $incremental,
        # Optional, but mutually exclusive:
        on              =&gt; 1,
        off             =&gt; 1,
        reset           =&gt; 1,
    );
</pre>
<p>That seems a little clumsy, though. Perhaps a better interface would be to have methods to control the state of the feature:</p>

<pre>    $volume-&gt;enable_autosize;
    $volume-&gt;disable_autosize;
    $volume-&gt;reset_autosize;
</pre>
<p>and then methods to set/get the autosize values:</p>

<pre>    $volume_set_autosize(
        # Required but mutually exclusive options
        maximum         =&gt; $maximum,
        incremental     =&gt; $incremental,
    );
    $volume-&gt;get_autosize;
</pre>
