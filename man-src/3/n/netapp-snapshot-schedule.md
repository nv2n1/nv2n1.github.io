---
title: "NetApp::Snapshot::Schedule(3)"
name: "netapp-snapshot-schedule"
section: "3"
letter: "n"
url: "/docs/linux/man/3-netapp-snapshot-schedule/"
description: "NetApp::Snapshot::Schedule – OO class which represents a snapshot schedule"
---

<p>NetApp::Snapshot::Schedule -- OO class which represents a snapshot schedule</p> <h2>SYNOPSIS</h2>
<pre><code>    use NetApp::Filer;
    use NetApp::Aggregate;
    use NetApp::Volume;
    use NetApp::Snapshot;
    my $filer = NetApp::Filer-&gt;new({ .... });
    my $volume = $filer-&gt;get_volume( $volname );
    my $schedule = $volume-&gt;get_snapshot_schedule;
    $volume-&gt;set_snapshot_schedule(
        weekly          =&gt; 0,
        daily           =&gt; 2,
        hourly          =&gt; 4,
        hourlist        =&gt; [ 4, 8, 12, 16 ],
    );</code></pre><h2>DESCRIPTION</h2>
<p>This class encapsulates a snapshot schedule for an aggregate of volume.</p> <h2>INSTANCE METHODS</h2> <h3>get_parent</h3>
<p>This method returns the parent object for the schedule, which is either a NetApp::Aggregate or NetApp::Volume object.</p> <h3>get_weekly, get_daily, get_hourly</h3>
<p>These methods return the number of weekly, daily, or hourly snapshots in the schedule.</p> <h3>get_hourlist</h3>
<p>This method returns a list of integers, each of which is one of the hours at which to create an hourly snapshot.</p>
