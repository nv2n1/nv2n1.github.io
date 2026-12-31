---

title: "wimlib-imagex-verify(1)"
name: "wimlib-imagex-verify"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wimlib-imagex-verify/"
description: "wimverify – Verify a WIM archive"
---

<p>wimverify – Verify a WIM archive</p> <h2>SYNOPSIS</h2>
<pre><code>wimverify WIMFILE [OPTION...]</code></pre><h2>DESCRIPTION</h2>
<p><b>wimverify</b> (or equivalently <b>wimlib-imagex verify</b>) checks the validity and integrity of the specified WIM archive.</p>
<p>Specifically, this command performs the following verifications on the WIM:</p>
<dl> 
<dt>•</dt> 
<dd>Verify that the WIM can be successfully opened, which involves parsing the header, blob table, and XML data.</dd> 
<dt>•</dt> 
<dd>If the WIM contains extra integrity information, verify the integrity of the entire WIM.</dd> 
<dt>•</dt> 
<dd>Verify that the metadata for each image in the WIM can be successfully parsed.</dd> 
<dt>•</dt> 
<dd>Verify that all files needed by each image are actually contained in the WIM or in one of the WIMs referenced by the <b>--ref</b> option.</dd> 
<dt>•</dt> 
<dd>Verify that all files contained in the WIM can be successfully decompressed, with matching checksums.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--ref</b>=&quot;<i>GLOB</i>&quot;</dt> 
<dd>File glob of additional WIMs or split WIM parts to reference resources from. This option can be specified multiple times. Note: <i>GLOB</i> is listed in quotes because it is interpreted by <b>wimverify</b> and may need to be quoted to protect against shell expansion.</dd> 
<dt><b>--nocheck</b></dt> 
<dd>Do not verify the WIM's integrity using the extra integrity information (the integrity table).</dd>
</dl> <h2>NOTES</h2>
<p><b>wimverify</b> is a read-only operation; it does not modify the WIM file.</p>
<p>Even if the WIM does not contain extra integrity information (e.g. generated with the <b>--check</b> option to <b>wimcapture</b>), <b>wimverify</b> may still be quite useful because all file data is still checksummed.</p>
<p>In the future, <b>wimverify</b> might do more thorough verifications than it does now.</p> <h2>EXAMPLES</h2>
<p>Verify the WIM file 'boot.wim':</p> <p>wimverify boot.wim</p> <p>Verify the split WIM file consisting of 'boot.swm', 'boot2.swm', 'boot3.swm', ...:</p> <p>wimverify boot.swm --ref=&quot;boot*.swm&quot;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-wimlib-imagex/">wimlib-imagex</a></b>(1)</p>
