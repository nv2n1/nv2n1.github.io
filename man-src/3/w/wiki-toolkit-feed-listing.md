---
title: "Wiki::Toolkit::Feed::Listing(3)"
name: "wiki-toolkit-feed-listing"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wiki-toolkit-feed-listing/"
description: "Wiki::Toolkit::Feed::Listing – parent class for Feeds from Wiki::Toolkit."
---

<p>Wiki::Toolkit::Feed::Listing – parent class for Feeds from Wiki::Toolkit.</p> <h2>DESCRIPTION</h2>
<p>Handles common data fetching tasks, so that child classes need only worry about formatting the feeds.</p>
<p>Also enforces some common methods that must be implemented.</p> <h2>METHODS</h2> <h3>&quot;fetch_recently_changed_nodes&quot;</h3>
<p>Based on the supplied criteria, fetch a list of the recently changed nodes</p> <h3>&quot;fetch_newest_for_recently_changed&quot;</h3>
<p>Based on the supplied criteria (but not using all of those used by <b>fetch_recently_changed_nodes</b>), find the newest node from the recently changed nodes set. Normally used for dating the whole of a Feed.</p> <h3>&quot;fetch_node_all_versions&quot;</h3>
<p>For a given node (name or ID), return all the versions there have been, including all metadata required for it to go into a &quot;recent changes&quot; style listing.</p> <h3>&quot;recent_changes&quot;</h3>
<p>Build an Atom Feed of the recent changes to the Wiki::Toolkit instance, using any supplied parameters to narrow the results.</p>
<p>If the argument &quot;also_return_timestamp&quot; is supplied, it will return an array of the feed, and the feed timestamp. Otherwise it just returns the feed.</p> <h3>&quot;node_all_versions&quot;</h3>
<p>Build an Atom Feed of all the different versions of a given node.</p>
<p>If the argument &quot;also_return_timestamp&quot; is supplied, it will return an array of the feed, and the feed timestamp. Otherwise it just returns the feed.</p> <h3>&quot;format_geo&quot;</h3>
<p>Using the geo and space xml namespaces, format the supplied node metadata into geo: and space: tags, suitable for inclusion in a feed with those namespaces imported.</p>
<p>The following are methods that any feed renderer must provide:</p> <h3>&quot;feed_timestamp&quot;</h3>
<p>All implementing feed renderers must implement a method to produce a feed specific timestamp, based on the supplied node</p> <h3>&quot;generate_node_list_feed&quot;</h3>
<p>All implementing feed renderers must implement a method to produce a feed from the supplied list of nodes</p> <h3>&quot;generate_node_name_distance_feed&quot;</h3>
<p>All implementing feed renderers must implement a method to produce a stripped down feed from the supplied list of node names, and optionally locations and distance from a reference point.</p> <h3>&quot;parse_feed_timestamp&quot;</h3>
<p>Take a feed_timestamp and return a Time::Piece object.</p> <h2>MAINTAINER</h2>
<p>The Wiki::Toolkit team, http://www.wiki-toolkit.org/.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2006-2009 the Wiki::Toolkit team.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
