---
title: "slaptest(8)"
name: "slaptest"
section: "8"
letter: "s"
url: "/docs/linux/man/8-slaptest/"
description: "slaptest – Check the suitability of the OpenLDAP slapd configuration"
---

<p>slaptest – Check the suitability of the OpenLDAP slapd configuration</p> <h2>SYNOPSIS</h2>
<pre><code>/usr/sbin/slaptest [-d debug-level] [-f slapd.conf] [-F confdir] [-ndbnum] [-o option[=value]] [-Q] [-u] [-v]</code></pre><h2>DESCRIPTION</h2>
<p><b>Slaptest</b> is used to check the conformance of the <b><a href="/docs/linux/man/8-slapd/">slapd</a></b>(8) configuration. It opens the <b><a href="/docs/linux/man/5-slapd-conf/">slapd.conf</a></b>(5) configuration file or the <b><a href="/docs/linux/man/5-slapd-config/">slapd-config</a></b>(5) backend, and parses it according to the general and the backend-specific rules, checking its sanity.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b><i> debug-level</i></dt> 
<dd>enable debugging messages as defined by the specified <i>debug-level</i>; see <b><a href="/docs/linux/man/8-slapd/">slapd</a></b>(8) for details.</dd> 
<dt><b>-f</b><i> slapd.conf</i></dt> 
<dd>specify an alternative <b><a href="/docs/linux/man/5-slapd-conf/">slapd.conf</a></b>(5) file.</dd> 
<dt><b>-F</b><i> confdir</i></dt> 
<dd>specify a config directory. If both <b>-f</b> and <b>-F</b> are specified, the config file will be read and converted to config directory format and written to the specified directory. If neither option is specified, slaptest will attempt to read the default config directory before trying to use the default config file. If a valid config directory exists then the default config file is ignored. If dry-run mode is also specified, no conversion will occur.</dd> 
<dt><b>-n</b><i> dbnum</i></dt> 
<dd>Just open and test the <i>dbnum</i>-th database listed in the configuration file. To only test the config database <b><a href="/docs/linux/man/5-slapd-config/">slapd-config</a></b>(5), use <b>-n 0</b> as it is always the first database.</dd> 
<dt><b>-o</b><i> option[</i><b>=</b><i>value]</i></dt> 
<dd>Specify an <i>option</i> with a(n optional) <i>value</i>. Possible generic options/values are:</dd>
</dl>

<pre>              syslog=&lt;subsystems&gt;  (see `-s' in slapd(8))
              syslog-level=&lt;level&gt; (see `-S' in slapd(8))
              syslog-user=&lt;user&gt;   (see `-l' in slapd(8))
</pre>
<dl> 
<dt><b>-Q</b></dt> 
<dd>Be extremely quiet: only the exit code indicates success (0) or not (any other value).</dd> 
<dt><b>-u</b></dt> 
<dd>enable dry-run mode (i.e. don't fail if databases cannot be opened, but config is fine).</dd> 
<dt><b>-v</b></dt> 
<dd>enable verbose mode.</dd>
</dl> <h2>EXAMPLES</h2>
<p>To check a <b><a href="/docs/linux/man/5-slapd-conf/">slapd.conf</a></b>(5) give the command:</p>

<pre>	/usr/sbin/slaptest -f //etc/ldap/slapd.conf -v
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ldap/">ldap</a></b>(3), <b><a href="/docs/linux/man/8-slapd/">slapd</a></b>(8), <b><a href="/docs/linux/man/8-slapdn/">slapdn</a></b>(8)</p>
<p>&quot;OpenLDAP Administrator's Guide&quot; (http://www.OpenLDAP.org/doc/admin/)</p> <h2>ACKNOWLEDGEMENTS</h2>
<p><b>OpenLDAP Software</b> is developed and maintained by The OpenLDAP Project &lt;http://www.openldap.org/&gt;. <b>OpenLDAP Software</b> is derived from the University of Michigan LDAP 3.3 Release.</p>
