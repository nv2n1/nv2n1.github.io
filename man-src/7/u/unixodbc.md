---
title: "unixodbc(7)"
name: "unixodbc"
section: "7"
letter: "u"
url: "/docs/linux/man/7-unixodbc/"
description: "unixODBC – An ODBC implementation for Unix"
---

<p>unixODBC – An ODBC implementation for Unix</p>
 <h2>DESCRIPTION</h2>
<p>ODBC is an open specification providing application developers with a predictable API with which to access data sources. Data sources include SQL servers and any data source with an ODBC driver.</p>
<p>The unixODBC project goals are to develop and promote unixODBC as the definitive standard for ODBC on non-Windows platforms.</p>
<p>The HTML-formatted &quot;Administrator Manual&quot; shipped with unixODBC provides additional details on configuration and usage to supplement these man pages.</p>
 <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><b>ODBCSYSINI</b></dt> 
<dd>Sets the full path to the directory containing the unixODBC configuration files. By default, this is '/etc'.  </dd> 
<dt><b>ODBCINSTINI</b></dt> 
<dd>Sets the name of the unixODBC driver configuration file. The file name is relative to <b>ODBCSYSINI</b> and is set by default to 'odbcinst.ini'.  </dd> 
<dt><b>ODBCINI</b></dt> 
<dd>Sets the full path to the system-wide unixODBC configuration file containing Data Source Names (DSNs). By default, this is set to '/etc/odbc.ini'.  </dd> 
<dt><b>ODBCINSTUI</b></dt> 
<dd>Sets the library name for the UI. The final name that is searched for is evaluated as &quot;lib$ODBCINSTUI&quot;. By default, this variable is set to 'odbcinstQ4', so the resulting library name is 'libodbcinstQ4'.  </dd> 
<dt><b>ODBCSEARCH</b></dt> 
<dd>Sets the configuration mode and determines where to look for configuration files. This variable must be set to one of ODBC_SYSTEM_DSN, ODBC_USER_DSN or ODBC_BOTH_DSN, which is the default value.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-isql/">isql</a></b>(1), <b><a href="/docs/linux/man/1-odbc_config/">odbc_config</a></b>(1), <b><a href="/docs/linux/man/1-odbcinst/">odbcinst</a></b>(1), <b><a href="/docs/linux/man/5-odbc-ini/">odbc.ini</a></b>(5), <b><a href="/docs/linux/man/5-odbcinst-ini/">odbcinst.ini</a></b>(5)</p>
<p>&quot;The <i>unixODBC</i><b> Administrator Manual (HTML)</b>&quot;</p>
 <h2>AUTHORS</h2>
<p>The authors of unixODBC are Peter Harvey &lt;<i>pharvey@codebydesign.com</i>&gt; and Nick Gorham &lt;<i>nick@lurcher.org</i>&gt;.</p>
<p>For a full list of contributors, refer to the <i>AUTHORS</i> file.</p>
 <h2>COPYRIGHT</h2>
<p>unixODBC is licensed under the GNU Lesser General Public License. For details about the license, see the <i>COPYING</i> file.</p>
