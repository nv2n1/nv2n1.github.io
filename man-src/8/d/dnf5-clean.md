---
title: "dnf5-clean(8)"
name: "dnf5-clean"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dnf5-clean/"
description: "dnf5-clean – Clean Command"
---

<p>dnf5-clean – Clean Command</p> <h2>SYNOPSIS</h2>
<pre><code>dnf5 clean [options] &lt;cache_types&gt;...</code></pre><h2>DESCRIPTION</h2>
<p>The <b>clean</b> command in <b>DNF5</b> is used to delete temporarily kept repository metadata or marking the cache expired.</p>
<p>Arguments in <b>cache_types</b> specify which types of the cached data to cleanup:</p> <dl> 
<dt><b><i>all</i></b></dt> 
<dd> <pre>Delete all temporary repository data from the system.</pre>  </dd> 
<dt><b><i>packages</i></b></dt> 
<dd> <pre>Delete any cached packages.</pre>  </dd> 
<dt><b><i>metadata</i></b></dt> 
<dd> <pre>Delete repository metadata.
This will delete the files which <b>DNF5</b> uses to determine the remote availability of packages.
Using this option will make <b>DNF5</b> download all the metadata the next time it is run.</pre>  </dd> 
<dt><b><i>dbcache</i></b></dt> 
<dd> <pre>Delete cache files generated from the repository metadata.
This forces <b>DNF5</b> to regenerate the cache files the next time it is run.</pre>  </dd> 
<dt><b><i>expire-cache</i></b></dt> 
<dd> <pre>Mark the repository metadata expired.
This forces <b>DNF5</b> to check the validity of the cache the next time it is run.</pre>  </dd>
</dl><h2>EXAMPLES</h2> <dl> 
<dt><b><b>dnf5 clean all</b></b></dt> 
<dd> <pre>Cleanup all repository cached data.</pre>  </dd> 
<dt><b><b>dnf5 clean packages dbcache</b></b></dt> 
<dd> <pre>Cleanup all cached packages and dbcache metadata.</pre>  </dd>
</dl><h2>Author</h2>
<p>See AUTHORS.md in dnf5 source distribution.</p> <h2>Copyright</h2>
<p>Contributors to the dnf5 project.</p>
