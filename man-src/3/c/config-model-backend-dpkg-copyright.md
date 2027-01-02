---
title: "Config::Model::Backend::Dpkg::Copyright(3)"
name: "config-model-backend-dpkg-copyright"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-backend-dpkg-copyright/"
description: "Config::Model::Backend::Dpkg::Copyright – Read and write Debian Dpkg License information"
---

<p>Config::Model::Backend::Dpkg::Copyright – Read and write Debian Dpkg License information</p> <h2>SYNOPSIS</h2>
<p>No synopsis. This class is dedicated to configuration class "Dpkg::Copyright"</p><h2>DESCRIPTION</h2>
<p>This module is used directly by Config::Model to read or write the content of a configuration tree written with Debian &quot;Dep-5&quot; syntax in &quot;Config::Model&quot; configuration tree. This syntax is used to specify license information in Debian source package format.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<p>Parameters: &quot;node =&gt; $node_obj, name =&gt; 'Dpkg::Copyright'&quot;</p>
<p>Inherited from Config::Model::Backend::Any. The constructor will be called by Config::Model::AutoRead.</p> <h3>read</h3>
<p>Read data from copyright file and return 1.</p> <h3>write</h3>
<p>Write data to copyright file and return 1.</p> <h2>AUTHOR</h2>
<p>Dominique Dumont, (ddumont at cpan dot org)</p> <h2>SEE ALSO</h2>
<p>Config::Model, Config::Model::AutoRead, Config::Model::Backend::Any,</p>
