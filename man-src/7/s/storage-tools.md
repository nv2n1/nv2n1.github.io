---
title: "storage-tools(7)"
name: "storage-tools"
section: "7"
letter: "s"
url: "/docs/linux/man/7-storage-tools/"
description: "storage-tools – Additional utilities to manage storage related tasks"
---

<p>storage-tools – Additional utilities to manage storage related tasks</p> <h2>DESCRIPTION</h2>
<p>&quot;Computer data storage [...] is a technology consisting of computer components and recording media used to retain digital data. It is a core function and fundamental component of computers.&quot; — Wikipedia (https://en.wikipedia.org/wiki/Data_storage_device)</p>
<p>storage-tools contains additional utilities to manage storage related tasks.</p> <h2>DOWNLOAD</h2>
<p>•Upstream Releases: https://files.open-infrastructure.net/software/storage-tools/upstream</p>

<p>•Upstream Sources: https://sources.open-infrastructure.net/software/storage-tools</p>

<p>•Debian Releases: https://files.open-infrastructure.net/software/storage-tools/debian</p>

<p>•Debian Sources: https://sources.progress-linux.org/users/daniel/debian/packages/open-infrastructure-storage-tools</p> <h2>INSTALLATION</h2> <h3>SOURCE</h3>
<p>1.sudo apt install asciidoc git docbook-xml docbook-xsl libxml2-utils make xsltproc</p>

<p>2.git clone https://sources.open-infrastructure.net/software/storage-tools</p>

<p>3.cd storage-tools &amp;&amp; sudo make install</p> <h3>DEBIAN 10 (BUSTER) AND NEWER</h3>
<p>•sudo apt install storage-tools</p> <h2>DEVELOPMENT</h2>
<p>Bug reports, feature requests, help, patches, support and everything else are welcome on the Open Infrastructure Software Mailing List:</p>

<p>•https://lists.open-infrastructure.net/listinfo/software</p>
<p>Please base patches against the <i>next</i> Git branch using common sense:</p>

<p>•https://www.kernel.org/doc/Documentation/SubmittingPatches</p>
<p>Debian specific bugs can also be reported in the Debian Bug Tracking System:</p>

<p>•https://bugs.debian.org</p> <h2>TOOLS</h2>
<p><b>ceph-log(1):</b></p>
<p>store Ceph cluster log as a logfile.</p>
<p><b>ceph-info(1):</b></p>
<p>show Ceph cluster information as a website.</p>
<p><b>cephfs-snap(1):</b></p>
<p>create CephFS snapshots periodically.</p> <h2>AUTHORS</h2>
<p>•Daniel Baumann &lt;daniel.baumann@open-infrastructure.net&gt;</p>
