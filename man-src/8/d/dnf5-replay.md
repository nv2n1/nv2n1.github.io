---
title: "dnf5-replay(8)"
name: "dnf5-replay"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dnf5-replay/"
description: "dnf5-replay – Replay Command"
---

<p>dnf5-replay – Replay Command</p> <h2>SYNOPSIS</h2>
<pre><code>dnf5 replay [options] &lt;transaction-path&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Replay a transaction stored in a directory at <b>&lt;transaction-path&gt;</b>. The transaction directory can be created either by the <b>--store</b> option, available for all transaction commands, or by <i>History Store Command</i>. The replay will perform the exact same operations on the packages as in the original transaction and will return with an error in case of any differences in installed packages or their versions.</p>
<p>To run the replay the transaction directory has to contain a file with the transaction in JSON format named <b>transaction.json</b>. The directory can also contain packages, comps groups or comps environments that will be used used in the replayed transaction.</p> <h2>OPTIONS</h2> <dl> 
<dt><b><b>--ignore-extras</b></b></dt> 
<dd> <pre>Don't consider extra packages pulled into the transaction as errors.
They will still be reported as warnings.</pre>  </dd> 
<dt><b><b>--ignore-installed</b></b></dt> 
<dd> <pre>Don't consider mismatches between installed and stored transaction packages as errors.
They will still be reported as warnings.
For install actions skip already installed packages.
For upgrade actions skip groups or environments that are not installed.
For remove actions skip not installed packages/groups/environments.
Using this option can result in an empty transaction.</pre>  </dd> 
<dt><b><b>--skip-broken</b></b></dt> 
<dd> <pre>Resolve any dependency problems by removing packages that are causing problems from the transaction.</pre>  </dd> 
<dt><b><b>--skip-unavailable</b></b></dt> 
<dd> <pre>In case some packages stored in the transaction are not available on the target system,
skip them instead of erroring out.</pre>  </dd>
</dl><h2>EXAMPLES</h2> <dl> 
<dt><b><b>dnf5 replay ./transaction</b></b></dt> 
<dd> <pre>Replay a transaction stored at ./transaction.</pre>  </dd> 
<dt><b><b>dnf5 replay ./transaction --skip-unavailable</b></b></dt> 
<dd> <pre>Replay a transaction stored at ./transaction skipping unavailable packages.</pre>  </dd>
</dl><h2>Author</h2>
<p>See AUTHORS.md in dnf5 source distribution.</p> <h2>Copyright</h2>
<p>Contributors to the dnf5 project.</p>
