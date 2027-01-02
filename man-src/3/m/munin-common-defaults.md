---
title: "Munin::Common::Defaults(3)"
name: "munin-common-defaults"
section: "3"
letter: "m"
url: "/docs/linux/man/3-munin-common-defaults/"
description: "Munin::Common::Defaults – Default values defined by installation scripts."
---

<p>Munin::Common::Defaults – Default values defined by installation scripts.</p> <h2>PACKAGE VARIABLES</h2>
<p>See &lt;http://munin-monitoring.org/wiki/MuninInstallProcedure&gt; for more information on the variables provided by this package.</p> <h2>METHODS</h2>
<dl> 
<dt><b>get_defaults</b></dt> 
<dd> <pre>  \%defaults = $class-&gt;get_defaults()
    </pre> <p>Returns all the package variables as key value pairs in a hash.</p> </dd> 
<dt><b>export_to_environment</b></dt> 
<dd> <pre>  $class = $class-&gt;export_to_environment()
    </pre> <p>Export all the package variables to the environment.</p> </dd>
</dl>
