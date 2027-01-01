---
title: "gfsched(1)"
name: "gfsched"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gfsched/"
description: "gfsched – schedule and display available file system nodes"
---

<p>gfsched – schedule and display available file system nodes</p> <h2>SYNOPSIS</h2>
<p>gfsched -f gfarm-URL [-D domain-name] [-n number] [-LMOSclw]</p><p>gfsched [-P gfarm-URL] [-D domain-name] [-n number] [-LMOSlw]</p><h2>DESCRIPTION</h2>
<p>The <b>gfsched</b> command with the <b>-f</b> <i>gfarm-URL</i> option displays available file system nodes which have a file replica of the specified gfarm-URL.</p>
<p>When the <b>-f</b> <i>gfarm-URL</i> option is not specified, the <b>gfsched</b> command just displays available file system nodes. In this case, you can specify a metadata server by the <b>-P</b> <i>gfarm-URL</i> option, if necessary.</p> <h2>OPTIONS</h2>
<p><b>-D</b> <i>domain-name</i></p>
<p>Limits file system node by specifying a domain name or a hostname.</p>
<p><b>-c</b></p>
<p>Displays scheduling information for a file creation, if the file specified by <b>-f</b> doesn't exist.</p><p>Currently, this option creates the specified file. But please note that this behavior may be changed in future.</p> <p><b>-L</b></p>
<p>Suppresses authentication check. Without this option, the scheduler checks whether the user will be successfully authenticated with the hosts or not. This option omits the check to make scheduling faster, but that creates a risk that hosts which fail authentication with the user may be scheduled.</p>
<p><b>-M</b></p>
<p>Suppresses client-side scheduling and only performs metadata-server-side scheduling. This option makes scheduling faster, but also creates a risk that hosts which is network-unreachable or fails authentication with the user may be scheduled.</p>
<p><b>-O</b></p>
<p>Displays filesystem nodes where the hosts are other than the host that the gfsched command is running.</p>
<p><b>-P</b> <i>gfarm-URL</i></p>
<p>Specifies a <i>gfarm-URL</i> or a pathname to identify a metadata server which is used for the scheduling. This option conflicts with the <b>-f</b> option.</p>
<p><b>-S</b></p>
<p>Displays a filesystem node where the host is same with the host that the gfsched command is running.</p>
<p><b>-f</b> <i>gfarm-URL</i></p>
<p>The <b>gfsched</b> command schedules file system nodes which have a replica of a file specified by this option. This option conflicts with the <b>-P</b> option.</p>
<p><b>-l</b></p>
<p>Long format. This option displays port numbers as well as hostnames. Note that the display format of this option may be changed in future.</p>
<p><b>-n</b> <i>number</i></p>
<p>Displays specified number of file system nodes at most. If this option is not specified, it displays all available nodes.</p>
<p><b>-w</b></p>
<p>Schedules with write-mode. When this option is specified, file system nodes which don't have enough free space won't be displayed.</p><p>When both this option and the <b>-f</b> are specified, and if the file is already opened by an existing process with write-mode, the <b>gfsched</b> command only displays one file system node which is assigned for writing to the file.</p> <p><b>-?</b></p>
<p>Displays a list of command options.</p> <h2>EXAMPLES</h2>
<p>The following is an example to inquire file system nodes that the metadata server thinks they are currently working.</p>
 <pre>$ gfsched -M</pre>
