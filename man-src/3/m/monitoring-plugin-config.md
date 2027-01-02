---
title: "Monitoring::Plugin::Config(3)"
name: "monitoring-plugin-config"
section: "3"
letter: "m"
url: "/docs/linux/man/3-monitoring-plugin-config/"
description: "Monitoring::Plugin::Config – read nagios plugin .ini style config files"
---

<p>Monitoring::Plugin::Config – read nagios plugin .ini style config files</p> <h2>SYNOPSIS</h2>
<pre><code>    # Read given nagios plugin config file
    $Config = Monitoring::Plugin::Config-&gt;read( '/etc/nagios/plugins.ini' );
    # Search for and read default nagios plugin config file
    $Config = Monitoring::Plugin::Config-&gt;read();
    # Access sections and properties (returns scalars or arrayrefs)
    $rootproperty =  $Config-&gt;{_}-&gt;{rootproperty};
    $one = $Config-&gt;{section}-&gt;{one};
    $Foo = $Config-&gt;{section}-&gt;{Foo};</code></pre><h2>DESCRIPTION</h2>
<p>Monitoring::Plugin::Config is a subclass of the excellent Config::Tiny, with the following changes:</p>
<ul> <li>Repeated keys are allowed within sections, returning lists instead of scalars</li> <li>Write functionality has been removed i.e. access is read only</li> <li>Monitoring::Plugin::Config searches for a default nagios plugins file if no explicit filename is given to read(). The current standard locations checked are:</li>
</ul> <dl> 
<dt>/etc/nagios/plugins.ini</dt> 
 
<dt>/usr/local/nagios/etc/plugins.ini</dt> 
 
<dt>/usr/local/etc/nagios /etc/opt/nagios/plugins.ini</dt> 
 
<dt>/etc/nagios-plugins.ini</dt> 
 
<dt>/usr/local/etc/nagios-plugins.ini</dt> 
 
<dt>/etc/opt/nagios-plugins.ini</dt> 

</dl> <p>To use a custom location, set a &quot;NAGIOS_CONFIG_PATH&quot; environment variable to the set of directories that should be checked. The first &quot;plugins.ini&quot; or &quot;nagios-plugins.ini&quot; file found will be used.</p> <h2>SEE ALSO</h2>
<p>Config::Tiny, Monitoring::Plugin</p> <h2>AUTHOR</h2>
<p>This code is maintained by the Monitoring Plugin Development Team: see https://monitoring-plugins.org</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2014 by Monitoring Plugin Team Copyright (C) 2006-2014 by Nagios Plugin Development Team</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
