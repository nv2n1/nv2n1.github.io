---
title: "grid-mapfile-check-consistency(8)"
name: "grid-mapfile-check-consistency"
section: "8"
letter: "g"
url: "/docs/linux/man/8-grid-mapfile-check-consistency/"
description: "grid-mapfile-check-consistency – Add an entry to a grid map file"
---

<p>grid-mapfile-check-consistency – Add an entry to a grid map file</p> <h2>SYNOPSIS</h2>
<p>grid-mapfile-check-consistency [ -h | -help | -usage | -version | -versions ]</p><p>grid-mapfile-check-consistency [ -mapfile MAPFILE | -f MAPFILE ]</p><h2>DESCRIPTION</h2>
<p>The <b>grid-mapfile-check-consistency</b> program performs basic checks for validity of a gridmap file. These checks include checks for existence, duplication of entries, and valid local user names. If the gridmap file is valid, <b>grid-mapfile-check-consistency</b> exits with a zero exit code, otherwise it exits with a non-zero exit code. In either case, it displays information about its progress as it parses and validates the gridmap file.</p>
<p>By default, <b>grid-mapfile-check-consistency</b> will check the gridmap file named by the GRIDMAP environment variable if present. If that variable is not set, it will check the file $HOME/.gridmap for non-root users if present. If that doesn’t exist or <b>grid-mapfile-check-consistency</b> is run as root, it will then check /etc/grid-security/grid-mapfile. This can be changed by the use of the <i>-mapfile</i> or <i>-f</i> command-line options.</p>
<p>The full set of command-line options to <b>grid-mapfile-check-consistency</b> are:</p>
<p><b>-h, -help, -usage</b></p>
<p>Display the command-line options to <b>grid-mapfile-check-consistency</b>.</p>
<p><b>-version, -versions</b></p>
<p>Display the version number of the <b>grid-mapfile-check-consistency</b> command.</p>
<p><b>-mapfile </b><b></b><i>MAPFILE</i><b>, -f </b><b></b><i>MAPFILE</i></p>
<p>Check the gridmap file named by <i>MAPFILE</i> instead of the default.</p> <h2>EXAMPLES</h2>
<p>Check that the gridmap file in /etc/grid-security is valid:</p>
 <pre>% grid-mapfile-check-consistency* -f /etc/grid-security/grid-mapfile
Checking /etc/grid-security/grid-mapfile
Verifying grid mapfile existence...OK
Checking for duplicate entries...OK
Checking for valid user names...OK</pre> <p>Check a gridmap file that has an invalid local user name:</p>
 <pre>grid-mapfile-check-consistency -f /etc/grid-security/grid-mapfile
Checking /etc/grid-security/grid-mapfile
Verifying grid mapfile existence...OK
Checking for duplicate entries...OK
ERROR: baduser is not a valid local username
ERROR: Found 1 invalid username(s)</pre> <h2>ENVIRONMENT</h2>
<p>The following environment variables affect the execution of <b>grid-mapfile-check-consistency</b>:</p>
<p><b>GRIDMAP</b></p>
<p>Path to the gridmap to check.</p> <h2>FILES</h2>
<p>The following files affect the execution of <b>grid-mapfile-check-consistency</b>:</p>
<p><b>$HOME/.gridmap</b></p>
<p>Path to the default gridmap to check if the GRIDMAP environment variable is not set for non-root users.</p>
<p><b>/etc/grid-security/grid-mapfile</b></p>
<p>Path to the default gridmap to check if GRIDMAP environment variable is not set and the above file does not exist.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-grid-mapfile-add-entry/">grid-mapfile-add-entry</a>(8), <a href="/docs/linux/man/8-grid-mapfile-delete-entry/">grid-mapfile-delete-entry</a>(8)</p> <h2>AUTHOR</h2>
<p>Copyright © 1999-2016 University of Chicago</p>
