---
title: "Monitoring::Plugin::Range(3)"
name: "monitoring-plugin-range"
section: "3"
letter: "m"
url: "/docs/linux/man/3-monitoring-plugin-range/"
description: "Monitoring::Plugin::Range – class for handling Monitoring::Plugin range data."
---

<p>Monitoring::Plugin::Range – class for handling Monitoring::Plugin range data.</p> <h2>SYNOPSIS</h2>
<pre><code>    # NB: This is an internal Monitoring::Plugin class.
    # See Monitoring::Plugin itself for public interfaces.
    # Instantiate an empty range object
    $r = Monitoring::Plugin::Range-&gt;new;
    # Instantiate by parsing a standard nagios range string
    $r = Monitoring::Plugin::Range-&gt;parse_range_string( $range_str );
    # Returns true if the range is defined/non-empty
    $r-&gt;is_set;
    # Returns true if $value matches range, false otherwise
    $r-&gt;check_range($value);</code></pre><h2>DESCRIPTION</h2>
<p>Internal Monitoring::Plugin class for handling common range data. See Monitoring::Plugin for public interfaces.</p> <h2>AUTHOR</h2>
<p>This code is maintained by the Monitoring Plugin Development Team: see https://monitoring-plugins.org</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2014 by Monitoring Plugin Team Copyright (C) 2006-2014 by Nagios Plugin Development Team</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
