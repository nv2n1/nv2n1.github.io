---
title: "NetApp::Aggregate::RAIDGroup(3)"
name: "netapp-aggregate-raidgroup"
section: "3"
letter: "n"
url: "/docs/linux/man/3-netapp-aggregate-raidgroup/"
description: "NetApp::Aggregate::RAIDGroup – OO Class for representing NetApp raidgroups"
---

<p>NetApp::Aggregate::RAIDGroup -- OO Class for representing NetApp raidgroups</p> <h2>SYNOPSIS</h2>
<pre><code>    use NetApp::Filer;
    use NetApp::Aggregate;
    my $aggregate       = $filer-&gt;get_aggregate( $name );
    my $raidgroup       = $aggregate-&gt;get_raidgroup;</code></pre><h2>DESCRIPTION</h2>
<p>This class is used to encapsulate a NetApp raidgroup, and provide access to the name and states of the raidgroup.</p> <h2>METHODS</h2> <h3>get_name</h3>
<p>Returns the name of the raidgroup as a string.</p> <h3>get_states</h3>
<p>Returns a list of strings, each of which represents a single state for the raidgroup.</p> <h3>get_state( $state )</h3>
<p>Returns true if the raidgroup has the given state, false otherwise.</p>
