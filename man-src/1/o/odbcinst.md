---

title: "odbcinst(1)"
name: "odbcinst"
section: "1"
letter: "o"
url: "/docs/linux/man/1-odbcinst/"
description: "odbcinst – A unixODBC utility for managing configuration files"
---

<p>odbcinst – A unixODBC utility for managing configuration files</p>
 <h2>SYNOPSIS</h2>
<pre><code>odbcinst ACTION OBJECT OPTIONS</code></pre><h2>DESCRIPTION</h2>
<p><b>odbcinst</b> is a command-line utility allowing users who develop install scripts or packages for ODBC drivers to easily create or remove entries in odbc.ini and odbcinst.ini.</p>
<p>The utility is part of the odbcinst component of unixODBC and complements the shared library of the same name (libodbcinst).</p>
 <h2>OPTIONS</h2> <h3>ACTIONS</h3>
<dl> 
<dt>-i</dt> 
<dd>Install a new <i>OBJECT</i> (by adding a section to a configuration file).  </dd> 
<dt>-u</dt> 
<dd>Uninstall an existing <i>OBJECT</i> (by removing a section from a configuration file).  </dd> 
<dt>-q</dt> 
<dd>Query ODBC configuration files and print available options for the specified <i>OBJECT</i>.  </dd> 
<dt>-j</dt> 
<dd>Print the current configuration of unixODBC, including paths to configuration files.  </dd> 
<dt>-c</dt> 
<dd>Call SQLCreateDataSource.  </dd> 
<dt>-m</dt> 
<dd>Call SQLManageDataSources.  </dd> 
<dt>--version</dt> 
<dd>Display the program version.  </dd>
</dl> <h3>OBJECTS</h3>
<dl> 
<dt>-d</dt> 
<dd>The specified <i>ACTION</i> affects a driver (and thus the odbcinst.ini configuration file).  </dd> 
<dt>-s</dt> 
<dd>The specified <i>ACTION</i> affects a data source (and thus the user or system odbc.ini configuration file).  </dd>
</dl> <h3>OPTIONS</h3>
<dl> 
<dt>-f <i>FILE</i></dt> 
<dd><i>FILE</i> is a template describing the configuration of the installed <i>OBJECT</i> (only valid with the -i <i>ACTION</i>).  </dd> 
<dt>-r</dt> 
<dd>Act in the same way as for the -f <i>OPTION</i>, but take standard input as the template file.  </dd> 
<dt>-n <i>NAME</i></dt> 
<dd>Specifies the <i>NAME</i> of the <i>OBJECT</i>.  </dd> 
<dt>-v</dt> 
<dd>Disable all information, warning and error messages.  </dd> 
<dt>-l</dt> 
<dd>The specified data source is system-wide. This option is only valid when used with the -s <i>OBJECT</i>.  </dd> 
<dt>-h</dt> 
<dd>The specified data source is user-specific. This option is only valid when used with the -s <i>OBJECT</i>.  </dd>
</dl> <h2>RETURN VALUES</h2>
<p>odbcinst returns zero on success and a non-zero value on failure.</p>
 <h2>FILES</h2>
<p><i>/etc/odbcinst.ini</i></p>
<p>Configuration file containing all database driver definitions. See <b><a href="/docs/linux/man/5-odbcinst-ini/">odbcinst.ini</a></b>(5) for more information.</p>
<p><i>/etc/odbc.ini</i></p>
<p>Configuration file containing system-wide Data Source Name (DSN) definitions. See <b><a href="/docs/linux/man/5-odbc-ini/">odbc.ini</a></b>(5) for more information.</p>
<p><i>$HOME/.odbc.ini</i></p>
<p>Configuration file containing user-specific Data Source Name (DSN) definitions. See <b><a href="/docs/linux/man/5-odbc-ini/">odbc.ini</a></b>(5) for more information.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-odbcinst-ini/">odbcinst.ini</a></b>(5), <b><a href="/docs/linux/man/5-odbc-ini/">odbc.ini</a></b>(5)</p>
 <h2>AUTHORS</h2>
<p>The authors of unixODBC are Peter Harvey &lt;<i>pharvey@codebydesign.com</i>&gt; and Nick Gorham &lt;<i>nick@lurcher.org</i>&gt;.</p>
<p>For a full list of contributors, refer to the <i>AUTHORS</i> file.</p>
 <h2>COPYRIGHT</h2>
<p>unixODBC is licensed under the GNU Lesser General Public License. For details about the license, see the <i>COPYING</i> file.</p>
