---
title: "grid-mapfile-add-entry(8)"
name: "grid-mapfile-add-entry"
section: "8"
letter: "g"
url: "/docs/linux/man/8-grid-mapfile-add-entry/"
description: "grid-mapfile-add-entry – Add an entry to a gridmap file"
---

<p>grid-mapfile-add-entry – Add an entry to a gridmap file</p> <h2>SYNOPSIS</h2>
<p>grid-mapfile-add-entry [ -h | -help | -usage | -version | -versions ]</p><p>grid-mapfile-add-entry -dn DISTINGUISHED-NAME -ln LOCAL-NAME... [-d | -dryrun] [ -f MAPFILE | -mapfile MAPFILE ] [-force] [ -n ] [ -c ]</p><h2>DESCRIPTION</h2>
<p>The <b>grid-mapfile-add-entry</b> program adds a new mapping from an X.509 distinguished name to a local POSIX user name to a gridmap file. Gridmap files are used as a simple authorization method for services such as GRAM5 or GridFTP.</p>
<p>The <b>grid-mapfile-add-entry</b> program verifies that the <i>LOCAL-NAME</i> is a valid user name on the system on which it was run, and that the mapping between <i>DISTINGUISHED-NAME</i> and <i>LOCAL-NAME</i> does not already exist in the gridmap file.</p>
<p>By default, <b>grid-mapfile-add-entry</b> will modify the gridmap file named by the GRIDMAP environment variable if present, or the file /etc/grid-security/grid-mapfile if not. This can be changed by the use of the <i>-mapfile</i> or <i>-f</i> command-line options.</p>
<p>If the gridmap file does not exist, <b>grid-mapfile-add-entry</b> will create it. If it already exists, <b>grid-mapfile-add-entry</b> will save the current contents of the file to a new file with the string .old appended to the file name.</p>
<p>The full set of command-line options to <b>grid-mapfile-add-entry</b> are:</p>
<p><b>-help, -usage</b></p>
<p>Display the command-line options to <b>grid-mapfile-add-entry</b>.</p>
<p><b>-version, -versions</b></p>
<p>Display the version number of the <b>grid-mapfile-add-entry</b> command. The second form includes more details.</p>
<p><b>-dn </b><b></b><i>DISTINGUISHED-NAME</i></p>
<p>The X.509 distinguished name to add a mapping for. The name should be in OpenSSL’s oneline format.</p>
<p><b>-ln </b><b></b><i>LOCAL-NAME</i><b>...</b></p>
<p>The POSIX user name to map the distinguished name to. This name must be a valid username. Add multiple <i>LOCAL-NAME</i> strings after the <i>-ln</i> command-line option. If any of the local names are invalid, no changes will be made to the gridmap file (but see force option below).</p>
<p><b>-d, -dryrun</b></p>
<p>Verify local names and display diagnostics about what would be added to the gridmap file, but don’t actually modify the file.</p>
<p><b>-mapfile </b><b></b><i>MAPFILE</i><b>, -f </b><b></b><i>MAPFILE</i></p>
<p>Modify the gridmap file named by <i>MAPFILE</i> instead of the default.</p>
<p><b>-force</b></p>
<p>Make modifications even if user does not exist (needed for B2STAGE).</p>
<p><b>-n</b></p>
<p>Don’t copy the original file to <i>MAPFILE</i>.old.</p>
<p><b>-c</b></p>
<p>Don’t check for changes to the gridmap during program execution.</p> <h2>EXAMPLES</h2>
<p>Add a mapping between the current user’s certificate to the current user id to a gridmap file in $HOME/.gridmap:</p>
 <pre>% grid-mapfile-add-entry -f $HOME/.gridmap -dn &quot;`grid-cert-info -subject`&quot; -ln &quot;`id -un`&quot;
Modifying /home/juser/.gridmap ...
/home/juser/.gridmap does not exist... Attempting to create /home/juser/.gridmap
New entry:
&quot;/DC=org/DC=example/DC=grid/CN=Joe User&quot; juser
(1) entry added</pre> <p>Add a mapping between the a distinguished name and multiple local names:</p>
 <pre>% grid-mapfile-add-entry -dn &quot;/DC=org/DC=example/DC=grid/CN=Joe User&quot; juser&quot; local1 local2
Modifying /home/juser/.gridmap ...
/home/juser/.gridmap does not exist... Attempting to create /home/juser/.gridmap
New entry:
&quot;/DC=org/DC=example/DC=grid/CN=Joe User&quot; local1,local2
(1) entry added</pre> <h2>ENVIRONMENT</h2>
<p>The following environment variables affect the execution of <b>grid-mapfile-add-entry</b>:</p>
<p>GRIDMAP</p>
<p>Path to the default gridmap to modify</p> <h2>FILES</h2>
<p>The following files affect the execution of <b>grid-mapfile-add-entry</b>:</p>
<p>/etc/grid-security/grid-mapfile</p>
<p>Path to the default gridmap to modify if GRIDMAP environment variable is not set.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-grid-mapfile-check-consistency/">grid-mapfile-check-consistency</a>(8), <a href="/docs/linux/man/8-grid-mapfile-delete-entry/">grid-mapfile-delete-entry</a>(8)</p> <h2>AUTHOR</h2>
<p>Copyright © 1999-2016 University of Chicago</p>
