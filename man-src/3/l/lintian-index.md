---
title: "Lintian::Index(3)"
name: "lintian-index"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lintian-index/"
description: "Lintian::Index – access to collected data about the upstream (orig) sources"
---

<p>Lintian::Index – access to collected data about the upstream (orig) sources</p> <h2>SYNOPSIS</h2>
<pre><code>    use Lintian::Index;</code></pre><h2>DESCRIPTION</h2>
<p>Lintian::Processable::Source::Orig::Index provides an interface to collected data about the upstream (orig) sources.</p> <h2>INSTANCE METHODS</h2>
<dl> 
<dt>identifier</dt> 
 
<dt>catalog</dt> 
<dd>Returns a reference to a hash with elements catalogued by path names.</dd> 
<dt>&quot;basedir&quot;</dt> 
<dd>Returns the base directory for file references.</dd> 
<dt>&quot;anchored&quot;</dt> 
 
<dt>unpack_messages</dt> 
 
<dt>lookup (FILE)</dt> 
<dd>Like &quot;index&quot; except orig_index is based on the &quot;orig tarballs&quot; of the source packages. <p>For native packages &quot;index&quot; and &quot;orig_index&quot; are generally identical.</p> <p>NB: If sorted_index includes a debian packaging, it is was contained in upstream part of the source package (or the package is native).</p> </dd> 
<dt>resolve_path</dt> 
 
<dt>create_from_basedir</dt> 
 
<dt>create_from_piped_tar</dt> 
 
<dt>load</dt> 
 
<dt>merge_in</dt> 
 
<dt>capture_common_prefix</dt> 
 
<dt>drop_common_prefix</dt> 
 
<dt>drop_basedir_segment</dt> 

</dl> <h2>AUTHOR</h2>
<p>Originally written by Felix Lechner &lt;felix.lechner@lease-up.com&gt; for Lintian.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-lintian/">lintian</a></b>(1)</p>
