---
title: "indomcachectl(1)"
name: "indomcachectl"
section: "1"
letter: "i"
url: "/docs/linux/man/1-indomcachectl/"
description: "indomcachectl – manage instance domain cache files"
---

<p><b>indomcachectl</b> - manage instance domain cache files</p> <h2>SYNOPSIS</h2>
<p>$PCP_BINADM_DIR/indomcachectl [-w] -l indom</p><p>$PCP_BINADM_DIR/indomcachectl [-w] [-m mode] [-g group] [-u user] indom</p><h2>DESCRIPTION</h2>
<p><b>indomcachectl</b> assists in the management of the Instance Domain cache files that are stored in <b>$PCP_VAR_DIR/config/pmda</b>.</p>
<p>The mandatory <i>indom</i> parameter uses a 2-dotted format to specify the <i>domain</i> and <i>serial</i> fields of the instance domain number. The required values can be reported for a particular metric using the <b>-d</b> option to <b><a href="/docs/linux/man/1-pminfo/">pminfo</a></b>(1).</p>
<p>The list of available options can be retrieved using the <b>-?</b>/<b>--help</b> option, which displays a usage message and exits.</p>
<p>If the <b>-l</b>/<b>--list</b> option is specified the contents of the instance domain cache file are dumped on <i>stdout</i> and <i>indomcachectl</i> exits.</p>
<p>Otherwise an empty instance domain cache file will be created. The user ownership of the created file is assigned to the uid of the caller, but may optionally assigned to the uid of <i>user</i> from the <b><a href="/docs/linux/man/5-passwd/">passwd</a></b>(5) file if the <b>-u</b>/<b>--user</b> option is specified. The group ownership of the created file is assigned to the gid of the caller, else the default gid of the user <i>user</i> if the <i>-u</i> option is specified, else the gid of <i>group</i> from the <b><a href="/docs/linux/man/5-group/">group</a></b>(5) file if the <b>-g</b>/<b>--group</b> option is specified.</p>
<p>The instance domain cache file is created with mode 0660 by default (some PMDAs use group read-write permission to access and update the contents of the file) - if this does not suit the <b>-m</b>/<b>--mode</b> option may be used to set the mode to the (octal) value <i>mode</i>.</p>
<p>Because the indom cache files are precious to the associated PMDA <i>indomcachectl</i> will not over-write an existing indom cache file.</p>
<p>Operation is usually silent, except for errors (or warnings if the <b>-w</b>/<b>--warning</b> option is used). The exit status is 0 for success, 1 for failure.</p> <h2>OTHER MANAGEMENT OPTIONS</h2>
<p>The files in <b>$PCP_VAR_DIR/config/pmda</b> are all text files (one per cached instance domain) so judicious surgery may be used to make changes or even remove the files in extreme cases <b>provided</b> the PMDA is not executing.</p>
<p>Here is an example for the instance domain number 60.17 that is associated with the network.interface.* metrics. <br/>
</p>

<pre>$ cat /var/lib/pcp/config/pmda/60.17
2 0 2147483647
0 1712727825 ens33
1 1712727825 virbr0
2 1712727825 lo</pre>

<p>The first line is a magic header, do not change it. Following that is one line per instance with the instance identifier (an integer) in the first field, some magic in the second field (do not change this) and the external instance name in the third field.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-chmod/">chmod</a></b>(1), <b><a href="/docs/linux/man/1-pminfo/">pminfo</a></b>(1), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmda/">PMDA</a></b>(3), <b>pmdaCache</b>(3), <b><a href="/docs/linux/man/5-group/">group</a></b>(5) and <b><a href="/docs/linux/man/5-passwd/">passwd</a></b>(5).</p>
