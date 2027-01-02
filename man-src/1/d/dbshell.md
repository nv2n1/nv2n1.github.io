---
title: "dbshell(1)"
name: "dbshell"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dbshell/"
description: "dbshell – HiPerConTracer Database Shell"
---

<p><code>dbshell</code> – HiPerConTracer Database Shell</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>dbshell <var>database_configuration</var></code></td> <td>[<code>-d</code> | <code>--dry-run</code>] [<code>-B</code> <var>file_prefix</var> | <code>--write-dbeaver-config</code> <var>file_prefix</var>] [<code>-q</code> | <code>--quiet</code>] [<code>-w</code> | <code>--verbose</code>]</td> </tr>
</table><table> <tr> <td><code>dbshell</code></td> <td>[<code>-h</code> | <code>--help</code>]</td> </tr>
</table><table> <tr> <td><code>dbshell</code></td> <td>[<code>-v</code> | <code>--version</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>dbshell</code> is a simple script to start a database shell, based on the settings from a given database configuration file. It is mainly intended to test database access using the configuration files for HPCT Importer and HPCT Query Tool.</p> <h2>ARGUMENTS</h2>
<p>The following arguments may be provided:</p>
<dl> 
<dt><var>database_configuration</var></dt> 
<dd>Sets the name of the database configuration file.</dd> 
<dt><code>-d</code> | <code>--dry-run</code></dt> 
<dd>Just shows the command-line call to start the database shell, but does not execute it.</dd> 
<dt><code>-B</code> <var>file_prefix</var> | <code>--write-dbeaver-config</code> <var>file_prefix</var></dt> 
<dd>Write DBeaver configuration files (the configuration file itself, as well as a credentials file) with the given file name prefix.</dd> 
<dt><code>-q</code> | <code>--quiet</code></dt> 
<dd>Turns off status output.</dd> 
<dt><code>-w</code> | <code>--verbose</code></dt> 
<dd>Turns on status output.</dd> 
<dt><code>-h</code> | <code>--help</code></dt> 
<dd>Prints command help.</dd> 
<dt><code>-v</code> | <code>--version</code></dt> 
<dd>Prints program version.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The <code>dbshell</code> tool exits with 0 on success, and &gt;0 in case of an error.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>dbshell hipercontracer-importer.conf</dt> <dd style="width: auto;"> </dd> 
<dt>dbshell hipercontracer-database.conf -q</dt> <dd style="width: auto;"> </dd> 
<dt>dbshell hipercontracer-importer.conf -d</dt> <dd style="width: auto;"> </dd> 
<dt>dbshell hipercontracer-database.conf --dry-run</dt> <dd style="width: auto;"> </dd> 
<dt>dbshell hipercontracer-database.conf --dry-run -q -B dbeaver-config</dt> <dd style="width: auto;"> </dd>
</dl> <h2>NOTES</h2>
<p>This program is part of HiPerConTracer. The latest version of HiPerConTracer can be found on the HiPerConTracer Homepage at <a href="https://www.nntb.no/~dreibh/hipercontracer/">HiPerConTracer Homepage</a>.</p> <h2>AUTHORS</h2>
<p>Thomas Dreibholz, <a href="https://www.nntb.no/~dreibh">Homepage</a></p>
