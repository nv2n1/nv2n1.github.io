---
title: "gfspoolpath(1)"
name: "gfspoolpath"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gfspoolpath/"
description: "gfspoolpath – display a pathname on a filesystem node about a Gfarm file"
---

<p>gfspoolpath – display a pathname on a filesystem node about a Gfarm file</p> <h2>SYNOPSIS</h2>
<p>gfspoolpath [-s spool_directory] [path...]</p><p>gfspoolpath [-I] [inode_number:generation_number...]</p><h2>DESCRIPTION</h2>
<p>This command displays a pathname of a concrete file on a filesystem node, which is corresponding to a Gfarm file specified in the command argument. The pathname is relative to the top directory of a spool directory of gfsd.</p> <h2>OPTIONS</h2>
<p><b>-I</b></p>
<p>If this option is specified, inode_numbers and generation_numbers which are separated by colon (:) are expected as arguments.</p>
<p><b>-s</b> <i>spool_directory</i></p>
<p>If this command is invoked with a privilege which can access gfsd spool directory, and if <b>-I</b> is not specified, the gfspoolpath command will check whether the file size of metadata and the size of the concrete file are same or not, and displays warning when they are different. This option specifies the pathname of the gfsd spool directory for the check. If this option is not specified, /var/gfarm-spool is assumed. If there isn't enough privilege, this check is simply skipped.</p> <h2>BUGS</h2>
<p>No error is reported, if the command argument refers a directory.</p>
