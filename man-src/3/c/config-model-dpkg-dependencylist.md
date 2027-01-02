---
title: "Config::Model::Dpkg::DependencyList(3)"
name: "config-model-dpkg-dependencylist"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-dpkg-dependencylist/"
description: "Config::Model::Dpkg::DependencyList – Debian dependency list utilities"
---

<p>Config::Model::Dpkg::DependencyList – Debian dependency list utilities</p> <h2>SYNOPSIS</h2>
<pre><code> # to be used in configuration model for Build-Depends
 'Build-Depends' =&gt; {
     type =&gt; 'list'
     class =&gt; 'Config::Model::Dpkg::DependencyList',
     cargo =&gt; { ... },
 },</code></pre><h2>DESCRIPTION</h2>
<p>This class is derived from Config::Model::AnyId. Its purpose is to provides utilities to manage Debian dependency list.</p> <h2>Methods</h2> <h3>sort_algorithms</h3>
<p>Returns a sub to be used to sort Dependencies like wrap-and-sort, i.e. with debhelper variables (e.g. &quot;${misc:Depends}&quot;) first and regular packages after.</p>
<p>This method overrides &quot;sort_algorithms&quot; in Config::Model::ListId.</p> <h3>check_debhelper_compat_presence</h3>
<p>Checks if dependency list contains &quot;debhelper-compat&quot; virtual package.</p>
<p>When called when applying fixes, this method pushes a new dependency like &quot;debhelper-compat (= $current_compat_value)&quot;.</p> <h2>AUTHOR</h2>
<p>Dominique Dumont, dod@debian.org</p> <h2>SEE ALSO</h2>
<p>Config::Model, Config::Model::AnyId, Config::Model::Dpkg::Dependency,</p>
