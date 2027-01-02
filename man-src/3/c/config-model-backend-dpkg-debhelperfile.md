---
title: "Config::Model::Backend::Dpkg::DebHelperFile(3)"
name: "config-model-backend-dpkg-debhelperfile"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-backend-dpkg-debhelperfile/"
description: "Config::Model::Backend::Dpkg::DebHelperFile – R/W backend for DebHelper files"
---

<p>Config::Model::Backend::Dpkg::DebHelperFile – R/W backend for DebHelper files</p> <h2>SYNOPSIS</h2>
<p>No synopsis. Internal class for cme dpkg</p><h2>DESCRIPTION</h2>
<p>This backend module is used directly by Config::Model to read or write the content of Debian DebHelper files like &quot;debian/install&quot;, &quot;debian/package.postinst&quot; and any variation thereof.</p>
<p>The backend must be declared with:</p>

<pre> 'backend' =&gt; 'Dpkg::DebHelperFile',
 'config_dir' =&gt; 'debian',
 'file' =&gt; 'install'
</pre>
<p>The &quot;file&quot; parameter specifies the &quot;main&quot; name of the dh file, for instance &quot;install&quot;, &quot;postinst&quot; ... This parameter can also be used to specify a file name that take into account the path in the tree using &amp;index() and &amp;element() functions from Config::Model::Role::ComputeFunction.</p>
<p>The backend will then be able to load files like &quot;install&quot;, &quot;pkg.install&quot;, &quot;pkg.postinst.amd64&quot;...</p>
<p>This backend is derived from Config::Model::Backend::PlainFile</p> <h2>AUTHOR</h2>
<p>Dominique Dumont, (dod at debian.org)</p> <h2>SEE ALSO</h2>
<p>Config::Model, Config::Model::Backend::PlainFile, Config::Model::Backend::Any, <b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7)</p>
