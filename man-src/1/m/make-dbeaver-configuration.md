---
title: "make-dbeaver-configuration(1)"
name: "make-dbeaver-configuration"
section: "1"
letter: "m"
url: "/docs/linux/man/1-make-dbeaver-configuration/"
description: "make-dbeaver-configuration – Make DBeaver Configuration from HiPerConTracer Database Configuration Files"
---

<p><code>make-dbeaver-configuration</code> – Make DBeaver Configuration from HiPerConTracer Database Configuration Files</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>make-dbeaver-configuration <var>database_configuration_file</var> <var>...</var></code></td> <td> <br/> [<code>-j</code> | <code>--join</code>]</td> </tr>
</table><table> <tr> <td><code>make-dbeaver-configuration</code></td> <td>[<code>-h</code> | <code>--help</code>]</td> </tr>
</table><table> <tr> <td><code>make-dbeaver-configuration</code></td> <td>[<code>-v</code> | <code>--version</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>make-dbeaver-configuration</code> takes HiPerConTracer database configuration files and merges them into the DBeaver configuration file.</p> <h2>ARGUMENTS</h2>
<p>The following arguments may be provided:</p>
<dl> 
<dt><var>database_configuration_file</var> <var>...</var></dt> 
<dd>Specifies one or more HiPerConTracer database configuration files as input.</dd> 
<dt><code>-j</code> | <code>--join</code></dt> 
<dd>Join with existing DBeaver configuration. The existing configuration is searched in the following directories: <ul> <li>$HOME/.local/share/DBeaverData/workspace6/General/.dbeaver</li> <li>$HOME/snap/dbeaver-ce/current/.local/share/DBeaverData/workspace6/General/.dbeaver</li> </ul> </dd> 
<dt><code>-h</code> | <code>--help</code></dt> 
<dd>Prints command help.</dd> 
<dt><code>-v</code> | <code>--version</code></dt> 
<dd>Prints program version.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The <code>make-dbeaver-configuration</code> tool exits with 0 on success, and &gt;0 in case of an error.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>make-dbeaver-configuration hipercontracer-database.conf</dt> <dd style="width: auto;"> </dd> 
<dt>make-dbeaver-configuration $HOME/test4hpct-*-*.conf --join</dt> <dd style="width: auto;"> </dd> 
<dt>make-dbeaver-configuration hipercontracer-database.conf --join</dt> <dd style="width: auto;"> </dd> 
<dt>make-dbeaver-configuration project1-database.conf project2-database.conf project3-database.conf --join</dt> <dd style="width: auto;"> </dd> 
<dt>make-dbeaver-configuration --version</dt> <dd style="width: auto;"> </dd> 
<dt>make-dbeaver-configuration -h</dt> <dd style="width: auto;"> </dd>
</dl> <h2>NOTES</h2>
<p>This program is part of HiPerConTracer. The latest version of HiPerConTracer can be found on the HiPerConTracer Homepage at <a href="https://www.nntb.no/~dreibh/hipercontracer/">HiPerConTracer Homepage</a>.</p> <h2>AUTHORS</h2>
<p>Thomas Dreibholz, <a href="https://www.nntb.no/~dreibh">Homepage</a></p>
