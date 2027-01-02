---
title: "Monitoring::Plugin::Threshold(3)"
name: "monitoring-plugin-threshold"
section: "3"
letter: "m"
url: "/docs/linux/man/3-monitoring-plugin-threshold/"
description: "Monitoring::Plugin::Threshold – class for handling Monitoring::Plugin thresholds."
---

<p>Monitoring::Plugin::Threshold – class for handling Monitoring::Plugin thresholds.</p> <h2>SYNOPSIS</h2>
<pre><code>    # NB: This is an internal Monitoring::Plugin class.
    # See Monitoring::Plugin itself for public interfaces.
    # Constructor
    $t = Monitoring::Plugin::Threshold-&gt;set_thresholds(
        warning  =&gt; $warning_range_string,
        critical =&gt; $critical_range_string,
    );
    # Value checking - returns CRITICAL if in the critical range,
    # WARNING if in the warning range, and OK otherwise
    $status = $t-&gt;get_status($value);
    # Accessors - return the associated N::P::Range object
    $warning_range  = $t-&gt;warning;
    $critical_range = $t-&gt;critical;</code></pre><h2>DESCRIPTION</h2>
<p>Internal Monitoring::Plugin class for handling threshold data. See Monitoring::Plugin for public interfaces.</p>
<p>A threshold object contains (typically) a pair of ranges, associated with a particular severity e.g.</p>

<pre>  warning  =&gt; range1
  critical =&gt; range2
</pre> <h2>AUTHOR</h2>
<p>This code is maintained by the Monitoring Plugin Development Team: see https://monitoring-plugins.org</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2014 by Monitoring Plugin Team Copyright (C) 2006-2014 by Nagios Plugin Development Team</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
