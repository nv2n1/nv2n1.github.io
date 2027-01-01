---
title: "rpmdb(8)"
name: "rpmdb"
section: "8"
letter: "r"
url: "/docs/linux/man/8-rpmdb/"
description: "rpmdb – RPM Database Tool"
---

<p>rpmdb – RPM Database Tool</p> <h2>SYNOPSIS</h2>
<p>rpmdb [options] {--initdb|--rebuilddb}</p><p>rpmdb [options] {--verifydb}</p><p>rpmdb [options] {--exportdb|--importdb}</p><h2>DESCRIPTION</h2>
<p>The <b>rpmdb</b> is used for <b>rpm</b> database maintenance operations.</p> <h2>OPERATIONS</h2>
<p><b>--initdb</b></p>
<p>Create a new database if one doesn't already exist. An existing database is not overwritten.</p>
<p><b>--rebuilddb</b></p>
<p>Rebuild database from the installed package headers. Rebuilding discards any unreadable (corrupt) headers from the database, but also compacts the database in case it has grown large over time.</p><p>Can also be used to convert between different <b>rpmdb</b> formats.</p> <p><b>--verifydb</b></p>
<p>Perform a low-level integrity check on the database. Rarely useful, for system health <b>rpm --verify -a</b> is a far more meaningful operation.</p>
<p><b>--exportdb</b></p>
<p>Export the database in header-list format, suitable for transporting to another host or database type. The data is output to standard output.</p>
<p><b>--importdb</b></p>
<p>Imports a database from a header-list format as created by <b>--exportdb</b>. The data is read from standard input.</p> <h2>OPTIONS</h2>
<p>See <b>rpm-common</b>(8) for the options common to all <b>rpm</b> executables.</p> <h2>CONFIGURATION</h2>
<p>There are several configurables affecting the rpmdb operations, but in particular the following (see <b>rpm-config</b>(5) for details):</p>
<ul> <li><b>%_dbpath</b></li> <li><b>%_db_backend</b></li>
</ul> <h2>EXIT STATUS</h2>
<p>On success, 0 is returned, a nonzero failure code otherwise.</p> <h2>EXAMPLES</h2>
<p><b>rpmdb --initdb --dbpath /tmp/testdb</b></p>
<p>Initialize a new database in <i>/tmp/testdb</i> directory.</p>
<p><b>rpmdb --rebuilddb</b></p>
<p>Rebuild the system rpmdb.</p>
<p><b>rpmdb --verifydb --root /mnt</b></p>
<p>Verify the system database of a system image mounted at <i>/mnt</i>.</p>
<p><b>rpmdb --exportdb &gt; /tmp/headers</b></p>
<p>Export the system database to <i>/tmp/headers</i> file.</p>
<p><b>rpmdb --importdb --define &quot;_db_backend ndb&quot; --dbpath /tmp/newdb &lt; /tmp/headers</b></p>
<p>Import contents of <i>/tmp/headers</i> header list to a (new) <b>ndb</b>-format database in <i>/tmp/newdb</i>.</p> <h2>OPTIONS</h2>
<p>See <b>rpm-common</b>(8) for the options common to all operations.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-popt/">popt</a></b>(3), <b><a href="/docs/linux/man/8-rpm/">rpm</a></b>(8), <b>rpm-common</b>(8)</p>
<p><b>rpmdb --help</b> - as <b><a href="/docs/linux/man/8-rpm/">rpm</a></b>(8) supports customizing the options via popt aliases it's impossible to guarantee that what's described in the manual matches what's available.</p>
<p><b>http://www.rpm.org/</b></p>
