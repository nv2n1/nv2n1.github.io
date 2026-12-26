---
title: "slapacl(8)"
name: "slapacl"
section: "8"
letter: "s"
url: "/docs/linux/man/8-slapacl/"
description: "slapacl – Check access to a list of attributes."
---

<p>slapacl – Check access to a list of attributes.</p> <h2>SYNOPSIS</h2>
<pre><code>/usr/sbin/slapacl -b DN [-d debug-level] [-D authcDN | -U authcID] [-f slapd.conf] [-F confdir] [-o option[=value]] [-u] [-v] [-X authzID | -o authzDN=DN] [attr[/access][:value]] [...]</code></pre><h2>DESCRIPTION</h2>
<p><b>slapacl</b> is used to check the behavior of <b><a href="/docs/linux/man/8-slapd/">slapd</a></b>(8) by verifying access to directory data according to the access control list directives defined in its configuration. It opens the <b><a href="/docs/linux/man/5-slapd-conf/">slapd.conf</a></b>(5) configuration file or the <b><a href="/docs/linux/man/5-slapd-config/">slapd-config</a></b>(5) backend, reads in the <b>access</b>/<b>olcAccess</b> directives, and then parses the <b>attr</b> list given on the command-line; if none is given, access to the <b>entry</b> pseudo-attribute is tested.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b><i> DN</i></dt> 
<dd>specify the <i>DN</i> which access is requested to; the corresponding entry is fetched from the database, and thus it must exist. The <i>DN</i> is also used to determine what rules apply; thus, it must be in the naming context of a configured database. By default, the first database that supports the requested operation is used. See also <b>-u</b>.  </dd> 
<dt><b>-d</b><i> debug-level</i></dt> 
<dd>enable debugging messages as defined by the specified <i>debug-level</i>; see <b><a href="/docs/linux/man/8-slapd/">slapd</a></b>(8) for details.</dd> 
<dt><b>-D</b><i> authcDN</i></dt> 
<dd>specify a DN to be used as identity through the test session when selecting appropriate <b>&lt;by&gt;</b> clauses in access lists.</dd> 
<dt><b>-f</b><i> slapd.conf</i></dt> 
<dd>specify an alternative <b><a href="/docs/linux/man/5-slapd-conf/">slapd.conf</a></b>(5) file.</dd> 
<dt><b>-F</b><i> confdir</i></dt> 
<dd>specify a config directory. If both <b>-f</b> and <b>-F</b> are specified, the config file will be read and converted to config directory format and written to the specified directory. If neither option is specified, an attempt to read the default config directory will be made before trying to use the default config file. If a valid config directory exists then the default config file is ignored.</dd> 
<dt><b>-o</b><i> option[</i><b>=</b><i>value]</i></dt> 
<dd>Specify an <i>option</i> with a(n optional) <i>value</i>. Possible generic options/values are:</dd>
</dl>

<pre>              syslog=&lt;subsystems&gt;  (see `-s' in slapd(8))
              syslog-level=&lt;level&gt; (see `-S' in slapd(8))
              syslog-user=&lt;user&gt;   (see `-l' in slapd(8))
</pre>
<p>Possible options/values specific to <b>slapacl</b> are:</p>
<pre>              authzDN
              domain
              peername
              sasl_ssf
              sockname
              sockurl
              ssf
              tls_ssf
              transport_ssf
</pre>
<p>See the related fields in <b><a href="/docs/linux/man/5-slapd-access/">slapd.access</a></b>(5) for details.</p>
<dl> 
<dt><b>-u</b></dt> 
<dd>enable dry-run mode. Do not fetch any entries from the database. In this case, a fake entry with the <i>DN</i> given with the <b>-b</b> option is used, with no attributes. As a consequence, those rules that depend on the contents of the target object or any other database objects will not behave as with the real object. The <i>DN</i> given with the <b>-b</b> option is still used to select what rules apply; thus, it must be in the naming context of a configured database. See also <b>-b</b>.</dd> 
<dt><b>-U</b><i> authcID</i></dt> 
<dd>specify an ID to be mapped to a <b>DN</b> as by means of <b>authz-regexp</b> or <b>authz-rewrite</b> rules (see <b><a href="/docs/linux/man/5-slapd-conf/">slapd.conf</a></b>(5) for details); mutually exclusive with <b>-D</b>.</dd> 
<dt><b>-v</b></dt> 
<dd>enable verbose mode.</dd> 
<dt><b>-X</b><i> authzID</i></dt> 
<dd>specify an authorization ID to be mapped to a <b>DN</b> as by means of <b>authz-regexp</b> or <b>authz-rewrite</b> rules (see <b><a href="/docs/linux/man/5-slapd-conf/">slapd.conf</a></b>(5) for details); mutually exclusive with <b>-o</b> <b>authzDN=</b><i>DN</i>.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The command</p>

<pre>	/usr/sbin/slapacl -f /etc/ldap/slapd.conf -v \
            -U bjorn -b &quot;o=University of Michigan,c=US&quot; \
	    &quot;o/read:University of Michigan&quot;
</pre><p>tests whether the user <i>bjorn</i> can access the attribute <i>o</i> of the entry <i>o=University of Michigan,c=US</i> at <i>read</i> level.</p><h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ldap/">ldap</a></b>(3), <b><a href="/docs/linux/man/8-slapd/">slapd</a></b>(8), <b><a href="/docs/linux/man/8-slaptest/">slaptest</a></b>(8), <b><a href="/docs/linux/man/8-slapauth/">slapauth</a></b>(8)</p>
<p>&quot;OpenLDAP Administrator's Guide&quot; (http://www.OpenLDAP.org/doc/admin/)</p> <h2>ACKNOWLEDGEMENTS</h2>
<p><b>OpenLDAP Software</b> is developed and maintained by The OpenLDAP Project &lt;http://www.openldap.org/&gt;. <b>OpenLDAP Software</b> is derived from the University of Michigan LDAP 3.3 Release.</p>
