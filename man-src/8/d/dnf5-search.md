---
title: "dnf5-search(8)"
name: "dnf5-search"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dnf5-search/"
description: "dnf5-search – Search Command"
---

<p>dnf5-search – Search Command</p> <h2>SYNOPSIS</h2>
<pre><code>dnf5 search [options] &lt;pattern&gt;...</code></pre><h2>DESCRIPTION</h2>
<p>The <b>search</b> command in <b>DNF5</b> is used for searching packages by matching given keywords from the user against various metadata.</p>
<p>By default the command searches for all requested keys (AND operation) in <i>Name</i> or <i>Summary</i> fields from the RPM package metadata. Users can limit the search to specific fields using <b>--name</b> or <b>--summary</b> options. Matching is case-insensitive and globs are supported.</p> <h2>OPTIONS</h2> <dl> 
<dt><b><b>--all</b></b></dt> 
<dd> <pre>Search patterns also inside <i>Description</i> and <i>URL</i> fields.
By applying this option the search lists packages that match at least one of the keys (OR operation).
Cannot be used with <b>--name</b> or <b>--summary</b>.</pre>  </dd> 
<dt><b><b>--name</b></b></dt> 
<dd> <pre>Limit the search to the <i>Name</i> field only.
Cannot be used with <b>--all</b> or <b>--summary</b>.</pre>  </dd> 
<dt><b><b>--summary</b></b></dt> 
<dd> <pre>Limit the search to the <i>Summary</i> field only.
Cannot be used with <b>--all</b> or <b>--name</b>.</pre>  </dd> 
<dt><b><b>--showduplicates</b></b></dt> 
<dd> <pre>Show all versions of packages, not only the latest ones.</pre>  </dd>
</dl><h2>EXAMPLES</h2> <dl> 
<dt><b><b>dnf5 search kernel</b></b></dt> 
<dd> <pre>Search <b>kernel</b> keyword inside <i>Name</i> or <i>Summary</i> package metadata fields.</pre>  </dd> 
<dt><b><b>dnf5 search rpm dbus</b></b></dt> 
<dd> <pre>Search packages having both <b>rpm</b> and <b>dbus</b> keywords inside <i>Name</i> or <i>Summary</i> fields.</pre>  </dd> 
<dt><b><b>dnf5 search --all fedora gnome kde</b></b></dt> 
<dd> <pre>Search packages having any of given keywords in <i>Name</i>, <i>Summary</i>, <i>Description</i> or <i>URL</i> fields.</pre>  </dd> 
<dt><b><b>dnf5 search --name firefox</b></b></dt> 
<dd> <pre>Search <b>firefox</b> keyword only in the <i>Name</i> field of packages.</pre>  </dd> 
<dt><b><b>dnf5 search --summary browser</b></b></dt> 
<dd> <pre>Search <b>browser</b> keyword only in the <i>Summary</i> field of packages.</pre>  </dd>
</dl><h2>SEE ALSO</h2> <pre><b>dnf5-specs(7)</b>, Patterns specification</pre>

<h2>Author</h2>
<p>See AUTHORS.md in dnf5 source distribution.</p> <h2>Copyright</h2>
<p>Contributors to the dnf5 project.</p>
