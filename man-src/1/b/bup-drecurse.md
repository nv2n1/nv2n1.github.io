---
title: "bup-drecurse(1)"
name: "bup-drecurse"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bup-drecurse/"
description: "bup-drecurse – recursively list files in your filesystem"
---

<p>bup-drecurse – recursively list files in your filesystem</p> <h2>SYNOPSIS</h2>
<pre><code>bup drecurse [-x] [-q] [--exclude path] [--exclude-from filename] [--exclude-rx pattern] [--exclude-rx-from filename] [--profile] &lt;path&gt;</code></pre><h2>DESCRIPTION</h2>
<p>bup drecurse traverses files in the filesystem in a way similar to <a href="/docs/linux/man/1-find/">find</a>(1). In most cases, you should use <a href="/docs/linux/man/1-find/">find</a>(1) instead.</p>
<p>This program is useful mainly for testing the file traversal algorithm used in bup-index(1).</p>
<p>Note that filenames are returned in reverse alphabetical order, as in bup-index(1). This is important because you can’t generate the hash of a parent directory until you have generated the hashes of all its children. When listing files in reverse order, the parent directory will come after its children, making this easy.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-x, --xdev, --one-file-system</dt> 
<dd>don’t cross filesystem boundaries – though as with tar and rsync, the mount points themselves will still be reported.</dd> 
<dt>-q, --quiet</dt> 
<dd>don’t print filenames as they are encountered. Useful when testing performance of the traversal algorithms.</dd> 
<dt>--exclude=<i>path</i></dt> 
<dd>exclude <i>path</i> from the backup (may be repeated).</dd> 
<dt>--exclude-from=<i>filename</i></dt> 
<dd>read –exclude paths from <i>filename</i>, one path per-line (may be repeated). Ignore completely empty lines.</dd> 
<dt>--exclude-rx=<i>pattern</i></dt> 
<dd>exclude any path matching <i>pattern</i>. See bup-index(1) for details, but note that unlike index, drecurse will produce relative paths if the drecurse target is a relative path. (may be repeated).</dd> 
<dt>--exclude-rx-from=<i>filename</i></dt> 
<dd>read –exclude-rx patterns from <i>filename</i>, one pattern per-line (may be repeated). Ignore completely empty lines.</dd> 
<dt>--profile</dt> 
<dd>print profiling information upon completion. Useful when testing performance of the traversal algorithms.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
 
<dd> <pre>bup drecurse -x /
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>bup-index(1)</p> <h2>BUP</h2>
<p>Part of the bup(1) suite.</p> <h2>AUTHORS</h2>
<p>Avery Pennarun <a href="mailto:apenwarr@gmail.com">apenwarr@gmail.com</a>.</p>
