---
title: "gfdump.postgresql(8)"
name: "gfdump-postgresql"
section: "8"
letter: "g"
url: "/docs/linux/man/8-gfdump-postgresql/"
description: "gfdump.postgresql – dump/restore Gfarm metadata"
---

<p>gfdump.postgresql – dump/restore Gfarm metadata</p> <h2>SYNOPSIS</h2>
<p>gfdump.postgresql -d [options]</p><p>gfdump.postgresql -r [options]</p><h2>DESCRIPTION</h2>
<p><b>gfdump.postgresql</b> dumps/restores metadata of Gfarm, managed by PostgreSQL running as a backend database. You need to execute this command on the host that the backend database of PostgreSQL is running. The command reads gfmd.conf, the configuration file of <b>gfmd</b> to get access information about the backend database. If <b>gfmd</b> is configured in the non-private mode, the root privilege is required to read the file.</p>
<p>When <b>gfdump.postgresql</b> is executed with <b>-d</b> option, it dumps the database to the file db.out at the current directory.</p>
<p>When it is executed with <b>-r</b> option, it restores the database from the dump file, db.out at the current directory. More specifically, it does the followings.</p>

<p>1.Stop <b>gfmd</b> if running.</p>

<p>2.Remove the current database.</p>

<p>3.Create a database again.</p>

<p>4.Restore a database from the dump file.</p>

<p>5.Delete the current journal file of <b>gfmd</b>, if exists.</p>

<p>6.Start <b>gfmd</b> again.</p> <h2>OPTIONS</h2>
<p><b>--prefix</b> <i>path</i></p>
<p>If this option is given, <b>gfdump.postgresql</b> reads PREFIX/etc/gfmd.conf as the configuration file of <b>gfmd</b>. By default, it reads %%SYSCONFDIR%%/etc/gfmd.conf.</p>
<p><b>-P</b> <i>prefix</i></p>
<p>Specify an installation prefix of the backend database (e.g. /usr/local). When <b>gfdump.postgresql</b> executes a PostgreSQL command such as <b>pg_dump</b>, it assumes the command is installed under the given prefix. If this option is omitted, <b>gfdump.postgresql</b> searches directories listed in the environment variable <b>PATH</b> for the commands.</p>
<p><b>-l</b></p>
<p>Specify a path to the directory where the backend database puts files to store metadata of Gfarm.</p><p>If the backend database is PostgreSQL, the directory is commonly called PGDATA directory. The default is PREFIX/var/gfarm-pgsql where PREFIX is a prefix given by <b>--prefix</b> option.</p> <p><b>-f</b> <i>file</i></p>
<p>Specify the name of dump file. The default is db.out at the current directory.</p>
<p><b>--help</b></p>
<p>Show usage, then exit.</p>
<p><b>-t</b></p>
<p>Show values of configurable parameters in human readable format, then exit immediately.</p>
<p><b>-d</b></p>
<p>Dump mode.</p>
<p><b>-n</b></p>
<p>Do not start/stop <b>gfmd</b>.</p>
<p><b>-r</b></p>
<p>Restore mode.</p> <h2>FILES</h2>
<p>%%SYSCONFDIR%%/gfmd.conf</p>
<p>configuration file for <b>gfmd</b></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pg_dump/">pg_dump</a></b>(1), <b><a href="/docs/linux/man/1-dropdb/">dropdb</a></b>(1), <b><a href="/docs/linux/man/1-createdb/">createdb</a></b>(1), <b><a href="/docs/linux/man/1-psql/">psql</a></b>(1), <b>gfmd</b>(8)</p>
