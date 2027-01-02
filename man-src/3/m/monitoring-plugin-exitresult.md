---
title: "Monitoring::Plugin::ExitResult(3)"
name: "monitoring-plugin-exitresult"
section: "3"
letter: "m"
url: "/docs/linux/man/3-monitoring-plugin-exitresult/"
description: "Monitoring::Plugin::ExitResult – Helper class for returning both output and return codes when testing."
---

<p>Monitoring::Plugin::ExitResult – Helper class for returning both output and return codes when testing.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test::More;
    use Monitoring::Plugin::Functions;
    # In a test file somewhere
    Monitoring::Plugin::Functions::_fake_exit(1);
    # Later ...
    $e = plugin_exit( CRITICAL, 'aiiii ...' );
    print $e-&gt;message;
    print $e-&gt;return_code;
    # MP::ExitResult also stringifies to the message output
    like(plugin_exit( WARNING, 'foobar'), qr/^foo/, 'matches!');</code></pre><h2>DESCRIPTION</h2>
<p>Monitoring::Plugin::ExitResult is a tiny helper class intended for use when testing other Monitoring::Plugin modules. A Monitoring::Plugin::ExitResult object is returned by <b>plugin_exit()</b> and friends when Monitoring::Plugin::Functions::_fake_exit has been set, instead of doing a conventional print + exit.</p> <h2>AUTHOR</h2>
<p>This code is maintained by the Monitoring Plugin Development Team: see https://monitoring-plugins.org</p>
<p>Originally: <br/> Gavin Carr , &lt;gavin@openfusion.com.au&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2014 by Monitoring Plugin Team Copyright (C) 2006-2014 by Nagios Plugin Development Team</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
