---
title: "NetApp::Aggregate::Plex(3)"
name: "netapp-aggregate-plex"
section: "3"
letter: "n"
url: "/docs/linux/man/3-netapp-aggregate-plex/"
description: "NetApp::Aggregate::Plex – OO Class for representing NetApp plexes"
---

<p>NetApp::Aggregate::Plex -- OO Class for representing NetApp plexes</p> <h2>SYNOPSIS</h2>
<pre><code>    use NetApp::Filer;
    use NetApp::Aggregate;
    my $aggregate       = $filer-&gt;get_aggregate( $name );
    my $plex            = $aggregate-&gt;get_plex;
    my @raidgroups      = $plex-&gt;get_raidgroups;</code></pre><h2>DESCRIPTION</h2>
<p>This class is used to encapsulate a NetApp plex, and provide access to the name and states of the plex.</p> <h2>METHODS</h2> <h3>get_name</h3>
<p>Returns the name of the plex as a string.</p> <h3>get_raidgroups</h3>
<p>Returns a list of NetApp::Aggregate::RAIDGroup objects, one for each RAIDGroup in the Plex.</p> <h3>get_states</h3>
<p>Returns a list of strings, each of which represents a single state for the plex.</p> <h3>get_state( $state )</h3>
<p>Returns true if the plex has the given state, false otherwise.</p>
