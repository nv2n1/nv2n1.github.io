---
title: "Config::Model::Backend::Fstab(3)"
name: "config-model-backend-fstab"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-backend-fstab/"
description: "Config::Model::Backend::Fstab – Read and write config from fstab file"
---

<p>Config::Model::Backend::Fstab – Read and write config from fstab file</p> <h2>VERSION</h2>
<p>version 2.166</p> <h2>SYNOPSIS</h2>
<p>No synopsis. This class is dedicated to configuration class "Fstab"</p><h2>DESCRIPTION</h2>
<p>This module is used directly by Config::Model to read or write the content of a configuration tree written with &quot;fstab&quot; syntax in &quot;Config::Model&quot; configuration tree. Typically this backend is used to read and write &quot;/etc/fstab&quot;.</p> <h2>Comments in file_path</h2>
<p>This backend is able to read and write comments in the &quot;/etc/fstab&quot; file.</p> <h2>STOP</h2>
<p>The documentation below describes methods that are currently used only by Config::Model. You don't need to read it to write a model.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<p>Parameters: &quot;( node =&gt; $node_obj, name =&gt; 'fstab' )&quot;</p>
<p>Inherited from Config::Model::Backend::Any. The constructor is called by Config::Model::BackendMgr.</p> <h3>read</h3>
<p>Of all parameters passed to this read call-back, only &quot;file_path&quot; is used. This parameter must be a Path::Tiny object.</p>
<p>When a file is read, &quot;read&quot; returns 1.</p> <h3>write</h3>
<p>Of all parameters passed to this write call-back, only &quot;file_path&quot; is used.</p>
<p>&quot;write&quot; returns 1.</p> <h2>AUTHOR</h2>
<p>Dominique Dumont, (ddumont at cpan dot org)</p> <h2>SEE ALSO</h2>
<p>Config::Model, Config::Model::BackendMgr, Config::Model::Backend::Any,</p> <h2>AUTHOR</h2>
<p>Dominique Dumont</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2005-2022 by Dominique Dumont.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU Lesser General Public License, Version 2.1, February 1999
</pre>
