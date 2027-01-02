---
title: "Config::Model::Backend::Dpkg::Control(3)"
name: "config-model-backend-dpkg-control"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-backend-dpkg-control/"
description: "Config::Model::Backend::Dpkg::Control – Read and write Debian Dpkg control information"
---

<p>Config::Model::Backend::Dpkg::Control – Read and write Debian Dpkg control information</p> <h2>SYNOPSIS</h2>
<p>No synopsis. This class is dedicated to configuration class "Dpkg::Control"</p><h2>DESCRIPTION</h2>
<p>This module is used directly by Config::Model to read or write the content of Debian &quot;control&quot; file.</p>
<p>All &quot;control&quot; files keyword are read in a case-insensitive manner.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<p>Parameters: &quot;node =&gt; $node_obj, name =&gt; 'Dpkg::Control'&quot;</p>
<p>Inherited from Config::Model::Backend::Any. The constructor will be called by Config::Model::AutoRead.</p> <h3>read</h3>
<p>Read control file and return 1.</p> <h3>write</h3>
<p>Write data to control file and return 1.</p> <h2>AUTHOR</h2>
<p>Dominique Dumont, (ddumont at cpan dot org)</p> <h2>SEE ALSO</h2>
<p>Config::Model, Config::Model::AutoRead, Config::Model::Backend::Any,</p>
