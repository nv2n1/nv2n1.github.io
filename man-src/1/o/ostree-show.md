---
title: "ostree-show(1)"
name: "ostree-show"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ostree-show/"
description: "ostree-show – Output a metadata object"
---

<p>ostree-show – Output a metadata object</p> <h2>SYNOPSIS</h2>
<pre><code>ostree show [OPTIONS...] {OBJECT}</code></pre><h2>DESCRIPTION</h2>
<p>Given an object, shows the metadata for that object. For a particular revision, it will show the data for the most recent commit to that revision.</p> <h2>OPTIONS</h2>
<p><b>--print-related</b></p>
<p>Show the &quot;related&quot; commits.</p>
<p><b>--print-variant-type</b>=&quot;TYPE&quot;</p>
<p>Memory map <i>OBJECT</i> (in this case a filename) to the GVariant type string.</p>
<p><b>--list-metadata-keys</b></p>
<p>List the available metadata keys.</p>
<p><b>--print-metadata-key</b>=&quot;KEY&quot;</p>
<p>Print string value of metadata key.</p>
<p><b>--list-detached-metadata-keys</b></p>
<p>List the available detached metadata keys.</p>
<p><b>--print-detached-metadata-key</b>=&quot;KEY&quot;</p>
<p>Print string value of detached metadata key.</p>
<p><b>--print-sizes</b></p>
<p>Show the commit size metadata. This in only supported for commits that contain <i>ostree.sizes</i> metadata. This can be included when creating commits with <b>ostree commit --generate-sizes</b>.</p>
<p><b>--raw</b></p>
<p>Show raw variant data.</p>
<p><b>--gpg-homedir</b>=&quot;HOMEDIR&quot;</p>
<p>GPG home directory to use when looking for keyrings (if have GPGME - GNU Privacy Guard Made Easy).</p> <h2>EXAMPLE</h2>
<p><b>$ ostree show my-branch</b></p>
 <pre>        commit 67e382b11d213a402a5313e61cbc69dfd5ab93cb07
        Date:  2014-06-12 13:42:54 +0000</pre>
