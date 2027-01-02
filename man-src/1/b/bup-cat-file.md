---
title: "bup-cat-file(1)"
name: "bup-cat-file"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bup-cat-file/"
description: "bup-cat-file – extract archive content (low-level)"
---

<p>bup-cat-file – extract archive content (low-level)</p> <h2>SYNOPSIS</h2>
<pre><code>bup cat-file [--meta|--bupm] &lt;path&gt;</code></pre><h2>DESCRIPTION</h2>
<p>bup cat-file extracts content associated with <i>path</i> from the archive and dumps it to standard output. If nothing special is requested, the actual data contained by <i>path</i> (which must be a regular file) will be dumped.</p> <h2>OPTIONS</h2>
<dl> 
<dt>--meta</dt> 
<dd>retrieve the metadata entry associated with <i>path</i>. Note that currently this does not return the raw bytes for the entry recorded in the relevant .bupm in the archive, but rather a decoded and then re-encoded version. When that matters, it should be possible (though awkward) to use --bupm on the parent directory and then find the relevant entry in the output.</dd> 
<dt>--bupm</dt> 
<dd>retrieve the .bupm file associated with <i>path</i>, which must be a directory.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
 
<dd> <pre># Retrieve the content of somefile.
$ bup cat-file /foo/latest/somefile &gt; somefile-content
# Examine the metadata associated with something.
$ bup cat-file --meta /foo/latest/something | bup meta -tvvf -
# Examine the metadata for somedir, including the items it contains.
$ bup cat-file --bupm /foo/latest/somedir | bup meta -tvvf -
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>bup-join(1), bup-meta(1)</p> <h2>BUP</h2>
<p>Part of the bup(1) suite.</p> <h2>AUTHORS</h2>
<p>Rob Browning <a href="mailto:rlb@defaultvalue.org">rlb@defaultvalue.org</a>.</p>
