---
title: "Config::Model::Backend::Dpkg::Patch(3)"
name: "config-model-backend-dpkg-patch"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-backend-dpkg-patch/"
description: "Config::Model::Backend::Dpkg::Patch – Read and write Debian Dpkg Patch information"
---

<p>Config::Model::Backend::Dpkg::Patch – Read and write Debian Dpkg Patch information</p> <h2>SYNOPSIS</h2>
<p>No synopsis. This class is dedicated to configuration class "Dpkg::Patch"</p><h2>DESCRIPTION</h2>
<p>This module is used directly by Config::Model to read or write the content of Debian &quot;Patch&quot; file.</p>
<p>All &quot;Patch&quot; files keyword are read in a case-insensitive manner.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<p>Parameters: &quot;node =&gt; $node_obj, name =&gt; 'Dpkg::Patch'&quot;</p>
<p>Inherited from Config::Model::Backend::Any. The constructor will be called by Config::Model::AutoRead.</p> <h3>read</h3>
<p>Read data from patch file.</p> <h3>write</h3>
<p>Write data to patch file</p> <h2>AUTHOR</h2>
<p>Dominique Dumont, (ddumont at cpan dot org)</p> <h2>SEE ALSO</h2>
<p>Config::Model, Config::Model::AutoRead, Config::Model::Backend::Any,</p>
