---
title: "slapdn(8)"
name: "slapdn"
section: "8"
letter: "s"
url: "/docs/linux/man/8-slapdn/"
description: "slapdn – Check a list of string-represented LDAP DNs based on schema syntax"
---

<p>slapdn – Check a list of string-represented LDAP DNs based on schema syntax</p> <h2>SYNOPSIS</h2>
<pre><code>/usr/sbin/slapdn [-d debug-level] [-f slapd.conf] [-F confdir] [-N|-P] [-o option[=value]] [-v] DN [...]</code></pre><h2>DESCRIPTION</h2>
<p><b>Slapdn</b> is used to check the conformance of a DN based on the schema defined in <b><a href="/docs/linux/man/8-slapd/">slapd</a></b>(8) and that loaded via <b><a href="/docs/linux/man/5-slapd-conf/">slapd.conf</a></b>(5). It opens the <b><a href="/docs/linux/man/5-slapd-conf/">slapd.conf</a></b>(5) configuration file or the slapd-config (5) backend, reads in the schema definitions, and then parses the <i>DN</i> list given on the command-line.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b><i> debug-level</i></dt> 
<dd>enable debugging messages as defined by the specified <i>debug-level</i>; see <b><a href="/docs/linux/man/8-slapd/">slapd</a></b>(8) for details.</dd> 
<dt><b>-f</b><i> slapd.conf</i></dt> 
<dd>specify an alternative <b><a href="/docs/linux/man/5-slapd-conf/">slapd.conf</a></b>(5) file.</dd> 
<dt><b>-F</b><i> confdir</i></dt> 
<dd>specify a config directory. If both <b>-f</b> and <b>-F</b> are specified, the config file will be read and converted to config directory format and written to the specified directory. If neither option is specified, an attempt to read the default config directory will be made before trying to use the default config file. If a valid config directory exists then the default config file is ignored.</dd> 
<dt><b>-N</b></dt> 
<dd>only output a normalized form of the <i>DN</i>, suitable to be used in a normalization tool; incompatible with <b>-P</b>.</dd> 
<dt><b>-o</b><i> option[</i><b>=</b><i>value]</i></dt> 
<dd>Specify an <i>option</i> with a(n optional) <i>value</i>. Possible generic options/values are:</dd>
</dl>

<pre>              syslog=&lt;subsystems&gt;  (see `-s' in slapd(8))
              syslog-level=&lt;level&gt; (see `-S' in slapd(8))
              syslog-user=&lt;user&gt;   (see `-l' in slapd(8))
</pre>
<dl> 
<dt><b>-P</b></dt> 
<dd>only output a prettified form of the <i>DN</i>, suitable to be used in a check and beautification tool; incompatible with <b>-N</b>.</dd> 
<dt><b>-v</b></dt> 
<dd>enable verbose mode.</dd>
</dl> <h2>EXAMPLES</h2>
<p>To check a <b>DN</b> give the command:</p>

<pre>	/usr/sbin/slapdn -f //etc/ldap/slapd.conf -v DN
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ldap/">ldap</a></b>(3), <b><a href="/docs/linux/man/8-slapd/">slapd</a></b>(8), <b><a href="/docs/linux/man/8-slaptest/">slaptest</a></b>(8)</p>
<p>&quot;OpenLDAP Administrator's Guide&quot; (http://www.OpenLDAP.org/doc/admin/)</p> <h2>ACKNOWLEDGEMENTS</h2>
<p><b>OpenLDAP Software</b> is developed and maintained by The OpenLDAP Project &lt;http://www.openldap.org/&gt;. <b>OpenLDAP Software</b> is derived from the University of Michigan LDAP 3.3 Release.</p>
