---
title: "grid-mapfile-delete-entry(8)"
name: "grid-mapfile-delete-entry"
section: "8"
letter: "g"
url: "/docs/linux/man/8-grid-mapfile-delete-entry/"
description: "grid-mapfile-delete-entry – Remove entries from a gridmap file"
---

<p>grid-mapfile-delete-entry – Remove entries from a gridmap file</p> <h2>SYNOPSIS</h2>
<p>grid-mapfile-delete-entry [ -help | -usage | -version | -versions ]</p><p>grid-mapfile-delete-entry -dn DISTINGUISHED-NAME -ln LOCAL-NAME... [ -d | -dryrun ] [ -mapfile MAPFILE | -f MAPFILE ]</p><h2>DESCRIPTION</h2>
<p>The <b>grid-mapfile-delete-entry</b> program deletes mappings from a gridmap file. If both the <i>-dn</i> and <i>-ln</i> options are specified, <b>grid-mapfile-delete-entry</b> removes entries which meet both criteria (remove entries mapping <i>DISTINGUISHED-NAME</i> to <i>LOCAL-NAME</i> for each <i>LOCAL-NAME</i> specified). If only <i>-dn</i> or <i>-ln</i> is specified <b>all</b> entries for the specified <i>DISTINGUISHED-NAME</i> or <i>LOCAL-NAME</i> are removed.</p>
<p>By default, <b>grid-mapfile-delete-entry</b> will modify the gridmap file named by the GRIDMAP environment variable if present, or the file /etc/grid-security/grid-mapfile if not. This can be changed by the use of the <i>-mapfile</i> or '-f command-line options.</p>
<p>Prior to modifying a gridmap file, <b>grid-mapfile-delete-entry</b> saves its current contents to a file with the string .old appended to the original file name.</p>
<p>The full set of command-line options to <b>grid-mapfile-delete-entry</b> are:</p>
<p><b>-help, -usage</b></p>
<p>Display the command-line options to <b>grid-mapfile-delete-entry</b>.</p>
<p><b>-version, -versions</b></p>
<p>Display the version number of the <b>grid-mapfile-delete-entry</b> command. The second form includes more details.</p>
<p><b>-dn DISTINGUISHED-NAME</b></p>
<p>The X.509 distinguished name to remove from the gridmap file. If the <i>-ln</i> option is not specified, remove all entries for this name; otherwise, remove entries that match both this name and the local name. The name should be in OpenSSL’s oneline format.</p>
<p><b>-ln LOCAL-NAME...</b></p>
<p>The POSIX user name to remove from the gridmap file. Include multiple <i>LOCAL-NAME</i> strings after the <i>-ln</i> command-line option to remove multiple names from the gridmap. If the <i>-dn</i> option is not specifeid, remove all entries for these names; otherwise, remove entries that match the <i>DISTINGUISHED-NAME</i> and any of the <i>LOCAL-NAME</i> values.</p>
<p><b>-d, -dryrun</b></p>
<p>Display diagnostics about what would be removed from the gridmap file, but don’t actually modify the file.</p>
<p><b>-mapfile MAPFILE, -f MAPFILE</b></p>
<p>Modify the gridmap file named by <i>MAPFILE</i> instead of the default.</p> <h2>EXAMPLES</h2>
<p>Remove all mappings for a distinguished name:</p>
 <pre>% grid-mapfile-delete-entry &quot;/DC=org/DC=example/DC=grid/CN=Joe User&quot;
Modifying /etc/grid-security/grid-mapfile ...
Deleting entry: &quot;/DC=org/DC=example/DC=grid/CN=Joe User&quot; juser,juser2
(1) entry deleted</pre> <p>Remove the mapping between a distinguished name and a single local username:</p>
 <pre>% grid-mapfile-delete-entry &quot;/DC=org/DC=example/DC=grid/CN=Joe User&quot; -ln juser2
Modifying /etc/grid-security/grid-mapfile ...
Current entry: &quot;/DC=org/DC=example/DC=grid/CN=Joe User&quot; juser
(1) mapping removed: (juser2), (0) not present and ignored
(0) entries deleted</pre> <h2>ENVIRONMENT</h2>
<p>The following environment variables affect the execution of <b>grid-mapfile-delete-entry</b>:</p>
<p><b>GRIDMAP</b></p>
<p>Path to the gridmap to modify.</p> <h2>FILES</h2>
<p>The following files affect the execution of <b>grid-mapfile-delete-entry</b>:</p>
<p><b>/etc/grid-security/grid-mapfile</b></p>
<p>Path to the default gridmap to modify if GRIDMAP environment variable is not set.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-grid-mapfile-add-entry/">grid-mapfile-add-entry</a>(8), <a href="/docs/linux/man/8-grid-mapfile-check-consistency/">grid-mapfile-check-consistency</a>(8)</p> <h2>AUTHOR</h2>
<p>Copyright © 1999-2016 University of Chicago</p>
