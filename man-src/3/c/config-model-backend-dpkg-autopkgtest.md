---
title: "Config::Model::Backend::Dpkg::Autopkgtest(3)"
name: "config-model-backend-dpkg-autopkgtest"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-backend-dpkg-autopkgtest/"
description: "Config::Model::Backend::Dpkg::Autopkgtest – Read and write Debian Dpkg Autopkgtest information"
---

<p>Config::Model::Backend::Dpkg::Autopkgtest – Read and write Debian Dpkg Autopkgtest information</p> <h2>SYNOPSIS</h2>
<p>No synopsis. This class is dedicated to configuration class "Dpkg::Autopkgtest"</p><h2>DESCRIPTION</h2>
<p>This module is used directly by Config::Model to read or write the content of Debian &quot;Autopkgtest&quot; file.</p>
<p>All &quot;Autopkgtest&quot; files keyword are read in a case-insensitive manner.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<p>Parameters: &quot;node =&gt; $node_obj, name =&gt; 'Dpkg::Autopkgtest'&quot;</p>
<p>Inherited from Config::Model::Backend::Any. The constructor will be called by Config::Model::AutoRead.</p> <h3>read</h3>
<p>Read data from Autopkgtest files.</p>
<p>When a file is read, read() returns 1.</p> <h3>write</h3>
<p>Write data to Autopkgtest files.</p>
<p>write() returns 1.</p> <h2>AUTHOR</h2>
<p>Dominique Dumont, (ddumont at cpan dot org)</p> <h2>SEE ALSO</h2>
<p>Config::Model, Config::Model::AutoRead, Config::Model::Backend::Any,</p>
