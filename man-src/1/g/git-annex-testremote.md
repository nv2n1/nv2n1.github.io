---
title: "git-annex-testremote(1)"
name: "git-annex-testremote"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-testremote/"
description: "git-annex-testremote – test transfers to/from a remote"
---

<p>git-annex-testremote – test transfers to/from a remote</p> <h2>SYNOPSIS</h2>
<pre><code>git annex testremote remote</code></pre><h2>DESCRIPTION</h2>
<p>This tests a remote by sending objects to it, downloading objects from it, etc.</p>
<p>It's safe to run in an existing repository (the repository contents are not altered), although it may perform expensive data transfers.</p>
<p>It's best to make a new remote for testing purposes. While the test tries to clean up after itself, if the remote being tested had a bug, the cleanup might fail, leaving test data in the remote. Also, some special remotes don't support removal of data that has been stored in them, so test data won't be able to be cleaned up when testing those.</p>
<p>Testing will use the remote's configuration, automatically varying the chunk sizes, and with simple shared encryption disabled and enabled, and exporttree disabled and enabled. If the remote is readonly, testing is limited to checking various properties of downloading from it.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--fast</b></dt> 
 
 
<dd>Perform a smaller set of tests.</dd> 
<dt><b>--test-readonly=file</b></dt> 
<dd>Normally, random objects are generated for the test and are sent to the remote. When a readonly remote is being tested, that cannot be done, and so you need to specify some annexed files to use in the testing, using this option. Their content needs to be present in the readonly remote being tested, and in the local repository.</dd> 
 
<dd>This option can be repeated.</dd> 
<dt><b>--size=NUnits</b></dt> 
<dd>Tune the base size of generated objects. The default is 1MiB.</dd> 
<dt>Also the git-annex-common-options(1) can be used.</dt> 

</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p>
<p>git-annex-test(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
