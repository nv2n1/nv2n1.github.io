---
title: "slapindex(8)"
name: "slapindex"
section: "8"
letter: "s"
url: "/docs/linux/man/8-slapindex/"
description: "slapindex – Reindex entries in a SLAPD database"
---

<p>slapindex – Reindex entries in a SLAPD database</p> <h2>SYNOPSIS</h2>
<pre><code>/usr/sbin/slapindex [-b suffix] [-c] [-d debug-level] [-f slapd.conf] [-F confdir] [-g] [-n dbnum] [-o option[=value]] [-q] [-t] [-v] [attr[...]]</code></pre><h2>DESCRIPTION</h2>
<p><b>Slapindex</b> is used to regenerate <b><a href="/docs/linux/man/8-slapd/">slapd</a></b>(8) indices based upon the current contents of a database. It opens the given database determined by the database number or suffix and updates the indices for all values of all attributes of all entries. If a list of specific attributes is provided on the command line, only the indices for those attributes will be regenerated. Databases configured as <b>subordinate</b> of this one are also re-indexed, unless <b>-g</b> is specified.</p>
<p>All files eventually created by <b>slapindex</b> will belong to the identity <b>slapindex</b> is run as, so make sure you either run <b>slapindex</b> with the same identity <b><a href="/docs/linux/man/8-slapd/">slapd</a></b>(8) will be run as (see option <b>-u</b> in <b><a href="/docs/linux/man/8-slapd/">slapd</a></b>(8)), or change file ownership before running <b><a href="/docs/linux/man/8-slapd/">slapd</a></b>(8).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b><i> suffix</i></dt> 
<dd>Use the specified <i>suffix</i> to determine which database to generate output for. By default, the first database that supports the requested operation is used. The <b>-b</b> cannot be used in conjunction with the <b>-n</b> option.</dd> 
<dt><b>-c</b></dt> 
<dd>enable continue (ignore errors) mode.</dd> 
<dt><b>-d</b><i> debug-level</i></dt> 
<dd>enable debugging messages as defined by the specified <i>debug-level</i>; see <b><a href="/docs/linux/man/8-slapd/">slapd</a></b>(8) for details.</dd> 
<dt><b>-f</b><i> slapd.conf</i></dt> 
<dd>specify an alternative <b><a href="/docs/linux/man/5-slapd-conf/">slapd.conf</a></b>(5) file.</dd> 
<dt><b>-F</b><i> confdir</i></dt> 
<dd>specify a config directory. If both <b>-f</b> and <b>-F</b> are specified, the config file will be read and converted to config directory format and written to the specified directory. If neither option is specified, an attempt to read the default config directory will be made before trying to use the default config file. If a valid config directory exists then the default config file is ignored.</dd> 
<dt><b>-g</b></dt> 
<dd>disable subordinate gluing. Only the specified database will be processed, and not its glued subordinates (if any).</dd> 
<dt><b>-n</b><i> dbnum</i></dt> 
<dd>Generate output for the <i>dbnum</i>-th database listed in the configuration file. The config database <b><a href="/docs/linux/man/5-slapd-config/">slapd-config</a></b>(5), is always the first database, so use <b>-n 0</b> <p>The <b>-n</b> cannot be used in conjunction with the <b>-b</b> option.</p> </dd> 
<dt><b>-o</b><i> option[</i><b>=</b><i>value]</i></dt> 
<dd>Specify an <i>option</i> with a(n optional) <i>value</i>. Possible generic options/values are:</dd>
</dl>

<pre>              syslog=&lt;subsystems&gt;  (see `-s' in slapd(8))
              syslog-level=&lt;level&gt; (see `-S' in slapd(8))
              syslog-user=&lt;user&gt;   (see `-l' in slapd(8))
</pre>
<dl> 
<dt><b>-q</b></dt> 
<dd>enable quick (fewer integrity checks) mode. Performs no consistency checks when writing the database. Improves indexing time, <b>however</b> the database will most likely be unusable if any errors or interruptions occur.</dd> 
<dt><b>-t</b></dt> 
<dd>enable truncate mode. Truncates (empties) an index database before indexing any entries. May only be used with back-mdb.</dd> 
<dt><b>-v</b></dt> 
<dd>enable verbose mode.</dd>
</dl> <h2>LIMITATIONS</h2>
<p>Your <b><a href="/docs/linux/man/8-slapd/">slapd</a></b>(8) should not be running (at least, not in read-write mode) when you do this to ensure consistency of the database.</p>
<p>slapindex ought to be run as the user specified for <b><a href="/docs/linux/man/8-slapd/">slapd</a></b>(8) to ensure correct database permissions.</p>
<p>This command provides ample opportunity for the user to obtain and drink their favorite beverage.</p> <h2>EXAMPLES</h2>
<p>To reindex your SLAPD database, give the command:</p>

<pre>	/usr/sbin/slapindex
</pre><p>To regenerate the index for only a specific attribute, e.g. &quot;uid&quot;, give the command:</p>
<pre>	/usr/sbin/slapindex uid
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ldap/">ldap</a></b>(3), <b><a href="/docs/linux/man/5-ldif/">ldif</a></b>(5), <b><a href="/docs/linux/man/8-slapadd/">slapadd</a></b>(8), <b><a href="/docs/linux/man/1-ldapadd/">ldapadd</a></b>(1), <b><a href="/docs/linux/man/8-slapd/">slapd</a></b>(8)</p>
<p>&quot;OpenLDAP Administrator's Guide&quot; (http://www.OpenLDAP.org/doc/admin/)</p> <h2>ACKNOWLEDGEMENTS</h2>
<p><b>OpenLDAP Software</b> is developed and maintained by The OpenLDAP Project &lt;http://www.openldap.org/&gt;. <b>OpenLDAP Software</b> is derived from the University of Michigan LDAP 3.3 Release.</p>
