---
title: "SReview::Files::Collection::direct(3)"
name: "sreview-files-collection-direct"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sreview-files-collection-direct/"
description: "SReview::Files::Collection::direct"
---

<p>SReview::Files::Collection::direct</p> <h2>DESCRIPTION</h2>
<p>A SReview::Files::Collection::Base subclass that implements direct file access through the filesystem. Files can be shared across hosts over network file systems (e.g., NFS or sshfs), or can be local-only.</p>
<p>It provides no extra methods or properties beyond those implemented by SReview::Files::Collection::Base, but has a more complete implementation of &quot;delete&quot; in SReview::Files::Collection::Base and a more efficient one of &quot;has_file&quot; in SReview::Files::Collection::Base.</p> <h2>AUTHOR</h2>
<p>Wouter Verhelst &lt;w@uter.be&gt;</p>
