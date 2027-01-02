---
title: "ostree-summary(1)"
name: "ostree-summary"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ostree-summary/"
description: "ostree-summary – Regenerate or view the summary metadata file"
---

<p>ostree-summary – Regenerate or view the summary metadata file</p> <h2>SYNOPSIS</h2>
<p>ostree summary [--gpg-sign=KEYID] [--gpg-homedir=HOMEDIR] [--sign=KEYID] [--sign-type=ENGINE] {--update} [--add-metadata=KEY=VALUE...]</p><p>ostree summary {--view | --raw}</p><h2>DESCRIPTION</h2>
<p>The summary file is an optional higher level form of repository metadata that describes the available branches. It needs to be manually regenerated after a series of commits. Among other things, this allows atomically updating multiple commits.</p> <h2>OPTIONS</h2>
<p><b>--update</b>,<b>-u</b></p>
<p>Update the summary file. This option can be combined with <b>--add-metadata</b> to add metadata fields to the summary.</p><p>If the repository has a collection ID configured, the ostree-metadata branch for that collection ID will also be updated with a new commit containing the given metadata, which will be signed if the summary file is signed.</p> <p><b>--add-metadata</b>,<b>-m</b>=KEY=VALUE</p>
<p>Specify an additional metadata field to add to the summary. It must be in the format <b></b><i>KEY</i><b>=</b><b></b><i>VALUE</i> or as two separate arguments. The keys must be namespaced for your organisation or repository using a dot prefix. The values must be in GVariant text format. For example, <b>exampleos.end-of-life &quot;@t 1445385600&quot;</b>. This option can be used multiple times.</p>
<p><b>--view</b>,<b>-v</b></p>
<p>View the contents of the summary file in a human readable format.</p>
<p><b>--raw</b></p>
<p>View the raw bytes of the summary file.</p>
<p><b>--gpg-sign</b>=KEYID</p>
<p>GPG Key ID to sign the summary with.</p>
<p><b>--gpg-homedir</b>=HOMEDIR</p>
<p>GPG Homedir to use when looking for keyrings.</p>
<p><b>--sign-type</b>=ENGINE</p>
<p>Use particular signature engine. Currently available ed25519 and dummy signature types. The default is ed25519.</p>
<p><b>--sign</b>=&quot;KEY-ID&quot;</p>
<p>There KEY-ID is:</p><p><b>for ed25519:</b></p>
<p>base64-encoded secret key for commit signing.</p>
<p><b>for dummy:</b></p>
<p>ASCII-string used as secret key.</p>
 <h2>EXAMPLES</h2>
<p><b>$ ostree summary -u</b></p>
<p><b>$ ostree summary -u -m key=&quot;'value'&quot;</b></p>
<p><b>$ ostree summary -v</b></p>
 <pre>* ostree/1/1/0
    Latest Commit (4.2 MB):
      9828ab80f357459b4ab50f0629beab2ae3b67318fc3d161d10a89fae353afa90
    Timestamp (ostree.commit.timestamp): 2017-11-21T01:41:10-08
    Version (ostree.commit.version): 1.2.3
Last-Modified (ostree.summary.last-modified): 2018-01-12T22:06:38-08</pre>
