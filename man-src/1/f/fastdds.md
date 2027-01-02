---
title: "fastdds(1)"
name: "fastdds"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fastdds/"
description: "fastdds – FastDDS tool"
---

<p>fastdds – FastDDS tool</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>fastdds</code></td> <td><b>discovery</b> [<i>options</i>]</td> </tr>
</table><table> <tr> <td><code>fastdds</code></td> <td><b>shm clean</b></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>fastdds discovery</b> is an alias for the <b>fast-discovery-server</b>, which has its own manual page.</p>
<p><b>fastdds shm</b> is for shared memory management. Currently, only the <b>clean</b> action is implemented; it removes stale files which might remain after a program using FastDDS with SHM transport has crashed.</p> <h2>SEE ALSO</h2>
<p><b>fast-discovery-server</b>(1)</p> <h2>AUTHOR</h2>
<p>eProsima FastDDS is developed by Proyectos y Sistemas de Mantenimiento SL. This manual page was written for the Debian distribution by <a href="mailto:timo@gaussglocke.de">Timo Röhling</a>, and may be used without restriction.</p>
