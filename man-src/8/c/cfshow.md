---
title: "cfshow(8)"
name: "cfshow"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cfshow/"
description: "cfshow – Dump cfengine databases"
---

<p>cfshow &#8211; Dump cfengine databases</p>
<h2>Synopsis</h2>
<p>/usr/local/sbin/cfshow [options] </p>
<h2>Description</h2>
<p><code>cfengine</code> is a language based system specifically designed for testing and configuring unix-like systems attached to a TCP/IP network. cfshow is a tool for showing the contents of the internal databases used by cfengine in its operation. Many users will not care about these internal details, while cfengine manages the system transparently. More advanced users might desire a simple way to dump the contents of these databases to text, for reporting purposes. HTML and XML versions of the output are provided for easy integration with reporting. </p>
<h2>Examples</h2>
<p>cfshow --locks cfshow --last-seen cfshow --checksum cfshow --active cfshow --audit cfshow --classes cfshow --regex These show the named databases. </p>
<h2>Options</h2>
<p>Here are all of the options supported: </p>
<p> --help (-h) --debug (-d) --verbose (-v) --locks (-l) --last-seen (-s) --performance (-p) --checksum (-c) --classes (-C) --filename (-f) --regex (-r) --active (-a) --version (-V) --html (-H) --xml (-X) --purge (-P) --audit (-A)</p>
<h2>Files</h2>
<p>cfshow reads cfengine internal information that is normally stored in the Work Directory /var/cfengine.</p>
<h2>Author</h2>
<p>Mark Burgess, Oslo University College</p>
<h2>Information</h2>
<p><a rel="nofollow" href="http://www.cfengine.org">http://www.cfengine.org</a></p>
