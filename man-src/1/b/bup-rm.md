---
title: "bup-rm(1)"
name: "bup-rm"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bup-rm/"
description: "bup-rm – remove references to archive content"
---

<p>bup-rm – remove references to archive content</p> <h2>SYNOPSIS</h2>
<pre><code>bup rm [-#|--verbose] &lt;branch|save...&gt;</code></pre><h2>DESCRIPTION</h2>
<p>bup rm removes the indicated <i>branch</i>es (backup sets) and <i>save</i>s. By itself, this command does not delete any actual data (nor recover any storage space), but it may make it very difficult or impossible to refer to the deleted items, unless there are other references to them (e.g. tags).</p>
<p>A subsequent garbage collection, either by a bup gc, or by a normal git gc, may permanently delete data that is no longer reachable from the remaining branches or tags, and reclaim the related storage space.</p>
<p>WARNING: This is one of the few bup commands that modifies your archive in intentionally destructive ways.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-v, --verbose</dt> 
<dd>increase verbosity (can be used more than once).</dd> 
<dt>-<i>#</i>, --compress=<i>#</i></dt> 
<dd>set the compression level to # (a value from 0-9, where 9 is the highest and 0 is no compression). The default is 6. Note that bup rm may only write new commits.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
 
<dd> <pre># Delete the backup set (branch) foo and a save in bar.
$ bup rm /foo /bar/2014-10-21-214720
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>bup-gc(1), bup-save(1), bup-fsck(1), and bup-tag(1)</p> <h2>BUP</h2>
<p>Part of the bup(1) suite.</p> <h2>AUTHORS</h2>
<p>Rob Browning <a href="mailto:rlb@defaultvalue.org">rlb@defaultvalue.org</a>.</p>
