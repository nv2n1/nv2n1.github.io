---
title: "SReview::Files::Access::direct(3)"
name: "sreview-files-access-direct"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sreview-files-access-direct/"
description: "SReview::Files::Access::direct – Direct file access"
---

<p>SReview::Files::Access::direct – Direct file access</p> <h2>DESCRIPTION</h2>
<p>The SReview::Files::Access::direct class implements access to files in collections that are stored directly on the filesystem, either on local partitions or mounted over a network filesystem such as NFS or sshfs. It is the default implementation of the SReview::Files::Access API.</p>
<p>It provides an implementation of the &quot;store_file&quot; in SReview::Files::Access::Base method that does not upload anything (as files are directly accessible), of the &quot;delete&quot; in SReview::Files::Access::Base method that calls unlink, and of the &quot;valid_path_filename&quot; in SReview::Files::Access::Base method that returns the value of the &quot;url&quot; in SReview::Files::Base property.</p> <h2>SEE ALSO</h2>
<p>SReview::Files::Base, SReview::Files::Access::Base</p>
