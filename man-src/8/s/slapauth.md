---
title: "slapauth(8)"
name: "slapauth"
section: "8"
letter: "s"
url: "/docs/linux/man/8-slapauth/"
description: "slapauth – Check a list of string-represented IDs for LDAP authc/authz"
---

<p>slapauth – Check a list of string-represented IDs for LDAP authc/authz</p> <h2>SYNOPSIS</h2>
<pre><code>/usr/sbin/slapauth [-d debug-level] [-f slapd.conf] [-F confdir] [-M mech] [-o option[=value]] [-R realm] [-U authcID] [-v] [-X authzID] ID [...]</code></pre><h2>DESCRIPTION</h2>
<p><b>Slapauth</b> is used to check the behavior of the slapd in mapping identities for authentication and authorization purposes, as specified in <b><a href="/docs/linux/man/5-slapd-conf/">slapd.conf</a></b>(5). It opens the <b><a href="/docs/linux/man/5-slapd-conf/">slapd.conf</a></b>(5) configuration file or the <b><a href="/docs/linux/man/5-slapd-config/">slapd-config</a></b>(5) backend, reads in the <b>authz-policy</b>/<b>olcAuthzPolicy</b> and <b>authz-regexp</b>/<b>olcAuthzRegexp</b> directives, and then parses the <i>ID</i> list given on the command-line.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b><i> debug-level</i></dt> 
<dd>enable debugging messages as defined by the specified <i>debug-level</i>; see <b><a href="/docs/linux/man/8-slapd/">slapd</a></b>(8) for details.</dd> 
<dt><b>-f</b><i> slapd.conf</i></dt> 
<dd>specify an alternative <b><a href="/docs/linux/man/5-slapd-conf/">slapd.conf</a></b>(5) file.</dd> 
<dt><b>-F</b><i> confdir</i></dt> 
<dd>specify a config directory. If both <b>-f</b> and <b>-F</b> are specified, the config file will be read and converted to config directory format and written to the specified directory. If neither option is specified, an attempt to read the default config directory will be made before trying to use the default config file. If a valid config directory exists then the default config file is ignored.</dd> 
<dt><b>-M</b><i> mech</i></dt> 
<dd>specify a mechanism.</dd> 
<dt><b>-o</b><i> option[</i><b>=</b><i>value]</i></dt> 
<dd>Specify an <i>option</i> with a(n optional) <i>value</i>. Possible generic options/values are:</dd>
</dl>

<pre>              syslog=&lt;subsystems&gt;  (see `-s' in slapd(8))
              syslog-level=&lt;level&gt; (see `-S' in slapd(8))
              syslog-user=&lt;user&gt;   (see `-l' in slapd(8))
</pre>
<dl> 
<dt><b>-R</b><i> realm</i></dt> 
<dd>specify a realm.</dd> 
<dt><b>-U</b><i> authcID</i></dt> 
<dd>specify an ID to be used as <i>authcID</i> throughout the test session. If present, and if no <i>authzID</i> is given, the IDs in the ID list are treated as <i>authzID</i>.</dd> 
<dt><b>-X</b><i> authzID</i></dt> 
<dd>specify an ID to be used as <i>authzID</i> throughout the test session. If present, and if no <i>authcID</i> is given, the IDs in the ID list are treated as <i>authcID</i>. If both <i>authcID</i> and <i>authzID</i> are given via command line switch, the ID list cannot be present.</dd> 
<dt><b>-v</b></dt> 
<dd>enable verbose mode.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The command</p>

<pre>	/usr/sbin/slapauth -f //etc/ldap/slapd.conf -v \
            -U bjorn -X u:bjensen
</pre><p>tests whether the user <i>bjorn</i> can assume the identity of the user <i>bjensen</i> provided the directives</p>
<pre>	authz-policy from
	authz-regexp &quot;^uid=([^,]+).*,cn=auth$&quot;
		&quot;ldap:///dc=example,dc=net??sub?uid=$1&quot;
</pre><p>are defined in <b><a href="/docs/linux/man/5-slapd-conf/">slapd.conf</a></b>(5).</p><h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ldap/">ldap</a></b>(3), <b><a href="/docs/linux/man/8-slapd/">slapd</a></b>(8), <b><a href="/docs/linux/man/8-slaptest/">slaptest</a></b>(8)</p>
<p>&quot;OpenLDAP Administrator's Guide&quot; (http://www.OpenLDAP.org/doc/admin/)</p> <h2>ACKNOWLEDGEMENTS</h2>
<p><b>OpenLDAP Software</b> is developed and maintained by The OpenLDAP Project &lt;http://www.openldap.org/&gt;. <b>OpenLDAP Software</b> is derived from the University of Michigan LDAP 3.3 Release.</p>
