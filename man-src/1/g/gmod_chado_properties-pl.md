---
title: "gmod_chado_properties.pl(1)"
name: "gmod_chado_properties-pl"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmod_chado_properties-pl/"
description: "$0 – reads or modifies the chadoprop table"
---

<p>$0 – reads or modifies the chadoprop table</p> <h2>SYNOPSIS</h2>
<pre><code>  % gmod_chado_properties.pl [options]</code></pre><h2>COMMAND-LINE OPTIONS</h2>
<pre> --version        Without an argument, returns the schema version
 --force          Provided with the version option to update the schema version
 --property       Get the value of a specific property (&quot;all&quot; to get all)
 --dbprofile      Specify a gmod.conf profile name (otherwise use default)
</pre> <h2>DESCRIPTION</h2>
<p>The main use of this script is to get or set the schema version for use during schema updates. It can also get any named property (based on the cvterm in the chadoprop table), or a list of all properties in the chadoprop table.</p>
<p>In older (pre-1.2) versions of Chado, updating the schema version has the side effect of creating the chadoprop table and a chado_properties cv.</p> <h2>AUTHOR</h2>
<p>Scott Cain &lt;scain@cpan.org&gt;</p>
<p>Copyright (c) 2011</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
