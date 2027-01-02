---
title: "bup-gc(1)"
name: "bup-gc"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bup-gc/"
description: "bup-gc – remove unreferenced, unneeded data"
---

<p>bup-gc – remove unreferenced, unneeded data</p> <h2>SYNOPSIS</h2>
<pre><code>bup gc [-#|--verbose] &lt;branch|save...&gt;</code></pre><h2>DESCRIPTION</h2>
<p>bup gc removes (permanently deletes) unreachable data from the repository, data that isn’t referred to directly or indirectly by the current set of branches (backup sets) and tags. But bear in mind that given deduplication, deleting a save and running the garbage collector might or might not actually delete anything (or reclaim any space).</p>
<p>With the current, proababilistic implementation, some fraction of the unreachable data may be retained. In exchange, the garbage collection should require less RAM than might be required by some more precise approaches.</p>
<p>Typically, the garbage collector would be invoked after some set of invocations of bup rm.</p>
<p>WARNING: This is one of the few bup commands that modifies your archive in intentionally destructive ways. Though if an attempt to join or restore the data you still care about after a gc succeeds, that’s a fairly encouraging sign that the commands worked correctly. (The dev/compare-trees command in the source tree can be used to help test before/after results.)</p> <h2>OPTIONS</h2>
<dl> 
<dt>--threshold=N</dt> 
<dd>only rewrite a packfile if it’s over N percent garbage and contains no unreachable trees or commits. The default threshold is 10%.</dd> 
<dt>-v, --verbose</dt> 
<dd>increase verbosity (can be used more than once). With one -v, bup prints every directory name as it gets backed up. With two -v, it also prints every filename.</dd> 
<dt>-<i>#</i>, --compress=<i>#</i></dt> 
<dd>set the compression level to # (a value from 0-9, where 9 is the highest and 0 is no compression). The default is 1 (fast, loose compression).</dd> 
<dt>--ignore-missing</dt> 
<dd>report missing objects, but don’t stop the collection.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The exit status will be nonzero if there were any errors. Encountering any missing object is considered an error.</p> <h2>EXAMPLES</h2>
<dl> 
 
<dd> <pre># Remove all saves of &quot;home&quot; and most of the otherwise unreferenced data.
$ bup rm home
$ bup gc
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>bup-rm(1) and bup-fsck(1)</p> <h2>BUP</h2>
<p>Part of the bup(1) suite.</p> <h2>AUTHORS</h2>
<p>Rob Browning <a href="mailto:rlb@defaultvalue.org">rlb@defaultvalue.org</a>.</p>
