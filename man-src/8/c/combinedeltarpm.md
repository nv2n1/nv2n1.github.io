---
title: "combinedeltarpm(8)"
name: "combinedeltarpm"
section: "8"
letter: "c"
url: "/docs/linux/man/8-combinedeltarpm/"
description: "combindeltarpm – combine multiple deltarpms to a single one"
---

<p>combindeltarpm – combine multiple deltarpms to a single one</p>
 <h2>SYNOPSIS</h2>
<pre><code>combinedeltarpm [-v] [-V version] [-z compression] [-S signaturerpm] olddeltarpms... newdeltarpm</code></pre><h2>DESCRIPTION</h2>
<p>combinedeltarpm creates a new deltarpm from multiple old ones. Applying the resulting deltarpm has the same effect as applying each of the old ones in the specified order. Use the <b>-v</b> option to make combinedeltarpm more verbose about its work.</p>
<p>combinedeltarpm normally produces a V3 format deltarpm, use the <b>-V</b> option to specify a different version if desired. The <b>-z</b> option can be used to specify a different compression method, the default is to use the same compression method as used in the last of the old deltarpms.</p>
<p>If you want to use a different header signature you can also specify a rpm with the <b>-S</b> option which will be used as signature reference. This feature can be used to if a deltarpm was made against an unsigned rpm which was later signed.</p>
 <h2>MEMORY CONSIDERATIONS</h2>
<p>The implementation of combinedeltarpm currently unpacks the add-blocks of the deltarpms in memory, thus it needs about twice the uncompressed payload size of the target rpm.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-makedeltarpm/">makedeltarpm</a></b>(8) <b><a href="/docs/linux/man/8-applydeltarpm/">applydeltarpm</a></b>(8)</p>
 <h2>AUTHOR</h2>
<p>Michael Schroeder &lt;mls@suse.de&gt;</p>
