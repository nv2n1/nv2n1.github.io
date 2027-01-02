---
title: "NetSDS::Conf(3)"
name: "netsds-conf"
section: "3"
letter: "n"
url: "/docs/linux/man/3-netsds-conf/"
description: "NetSDS::Conf – API to configuration files"
---

<p>NetSDS::Conf – API to configuration files</p> <h2>SYNOPSIS</h2>
<pre><code>        use NetSDS::Conf;
        my $cf = NetSDS::Conf-&gt;getconf($conf_file);
        my $val = $cf-&gt;{'parameter'};</code></pre><h2>DESCRIPTION</h2>
<p><b>NetSDS::Conf</b> module is a wrapper to <b>Config::General</b> handler for NetSDS configuration files.</p>
<p>This package is for internal usage and is called from <b>NetSDS::App</b> or inherited modules and should be never used directly from applications.</p>
<dl> 
<dt><b>getconf()</b> - read parameters from configuration file</dt> 
<dd>Paramters: configuration file name <p>Returns: cofiguration as hash reference</p> <p>This method tries to read configuration file and fill object properties with read values.</p> <p>NOTE: Parameters set from command line will not be overriden.</p> </dd>
</dl>  <h2>BUGS</h2>
<p>Unknown</p> <h2>SEE ALSO</h2>
<p>Getopt::Long, Config::General, NetSDS::Class::Abstract</p> <h2>TODO</h2>
<p>1. Improve documentation.</p> <h2>AUTHOR</h2>
<p>Michael Bochkaryov &lt;misha@rattler.kiev.ua&gt;</p>
