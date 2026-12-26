---
title: "slapcat(8)"
name: "slapcat"
section: "8"
letter: "s"
url: "/docs/linux/man/8-slapcat/"
description: "slapcat – SLAPD database to LDIF utility"
---

<p>slapcat – SLAPD database to LDIF utility</p> <h2>SYNOPSIS</h2>
<pre><code>/usr/sbin/slapcat [-afilter] [-bsuffix] [-c] [-ddebug-level] [-fslapd.conf] [-Fconfdir] [-g] [-HURI] [-lldif-file] [-ndbnum] [-ooption[=value]] [-ssubtree-dn] [-v]</code></pre><h2>DESCRIPTION</h2>
<p><b>Slapcat</b> is used to generate an LDAP Directory Interchange Format (LDIF) output based upon the contents of a <b><a href="/docs/linux/man/8-slapd/">slapd</a></b>(8) database. It opens the given database determined by the database number or suffix and writes the corresponding LDIF to standard output or the specified file. Databases configured as <b>subordinate</b> of this one are also output, unless <b>-g</b> is specified.</p>
<p>The entry records are presented in database order, not superior first order. The entry records will include all (user and operational) attributes stored in the database. The entry records will not include dynamically generated attributes (such as subschemaSubentry).</p>
<p>The output of slapcat is intended to be used as input to <b><a href="/docs/linux/man/8-slapadd/">slapadd</a></b>(8). The output of slapcat cannot generally be used as input to <b><a href="/docs/linux/man/1-ldapadd/">ldapadd</a></b>(1) or other LDAP clients without first editing the output. This editing would normally include reordering the records into superior first order and removing no-user-modification operational attributes.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b><i> filter</i></dt> 
<dd>Only dump entries matching the asserted filter. For example <p>slapcat -a \ <br/> &quot;(!(entryDN:dnSubtreeMatch:=ou=People,dc=example,dc=com))&quot;</p> <p>will dump all but the &quot;ou=People,dc=example,dc=com&quot; subtree of the &quot;dc=example,dc=com&quot; database. Deprecated; use <b>-H</b> <i>ldap:///???(filter)</i> instead.</p> </dd> 
<dt><b>-b</b><i> suffix</i></dt> 
<dd>Use the specified <i>suffix</i> to determine which database to generate output for. By default, the first database that supports the requested operation is used. The <b>-b</b> cannot be used in conjunction with the <b>-n</b> option.</dd> 
<dt><b>-c</b></dt> 
<dd>Enable continue (ignore errors) mode. Multiple occurrences of <b>-c</b> make <b><a href="/docs/linux/man/8-slapcat/">slapcat</a></b>(8) try harder.</dd> 
<dt><b>-d</b><i> debug-level</i></dt> 
<dd>Enable debugging messages as defined by the specified <i>debug-level</i>; see <b><a href="/docs/linux/man/8-slapd/">slapd</a></b>(8) for details.</dd> 
<dt><b>-f</b><i> slapd.conf</i></dt> 
<dd>Specify an alternative <b><a href="/docs/linux/man/5-slapd-conf/">slapd.conf</a></b>(5) file.</dd> 
<dt><b>-F</b><i> confdir</i></dt> 
<dd>specify a config directory. If both <b>-f</b> and <b>-F</b> are specified, the config file will be read and converted to config directory format and written to the specified directory. If neither option is specified, an attempt to read the default config directory will be made before trying to use the default config file. If a valid config directory exists then the default config file is ignored.</dd> 
<dt><b>-g</b></dt> 
<dd>disable subordinate gluing. Only the specified database will be processed, and not its glued subordinates (if any).</dd> 
<dt><b>-H  URI</b></dt> 
<dd>use dn, scope and filter from URI to only handle matching entries.</dd> 
<dt><b>-l</b><i> ldif-file</i></dt> 
<dd>Write LDIF to specified file instead of standard output.</dd> 
<dt><b>-n</b><i> dbnum</i></dt> 
<dd>Generate output for the <i>dbnum</i>-th database listed in the configuration file. The config database <b><a href="/docs/linux/man/5-slapd-config/">slapd-config</a></b>(5), is always the first database, so use <b>-n 0</b> to select it. <p>The <b>-n</b> cannot be used in conjunction with the <b>-b</b> option.</p> </dd> 
<dt><b>-o</b><i> option[</i><b>=</b><i>value]</i></dt> 
<dd>Specify an <i>option</i> with a(n optional) <i>value</i>. Possible generic options/values are:</dd>
</dl>

<pre>              syslog=&lt;subsystems&gt;  (see `-s' in slapd(8))
              syslog-level=&lt;level&gt; (see `-S' in slapd(8))
              syslog-user=&lt;user&gt;   (see `-l' in slapd(8))
              ldif_wrap={no|&lt;n&gt;}
<i>n</i> is the number of columns allowed for the LDIF output
(<i>n</i> equal to <i>0</i> uses the default, corresponding to 78).
The minimum is 2, leaving space for one character and one
continuation character.
Use <i>no</i> for no wrap.</pre>
<dl> 
<dt><b>-s</b><i> subtree-dn</i></dt> 
<dd> <pre>Only dump entries in the subtree specified by this DN.
Implies <b>-b</b> <i>subtree-dn</i> if no
<b>-b</b>
or
<b>-n</b>
option is given.
Deprecated; use <b>-H</b> <i>ldap:///subtree-dn</i> instead.</pre> </dd> 
<dt><b>-v</b></dt> 
<dd> <pre>Enable verbose mode.</pre> </dd>
</dl> <h2>LIMITATIONS</h2>
<p>For some backend types, your <b><a href="/docs/linux/man/8-slapd/">slapd</a></b>(8) should not be running (at least, not in read-write mode) when you do this to ensure consistency of the database. It is always safe to run <b>slapcat</b> with the <b><a href="/docs/linux/man/5-slapd-mdb/">slapd-mdb</a></b>(5), and <b><a href="/docs/linux/man/5-slapd-null/">slapd-null</a></b>(5) backends.</p> <h2>EXAMPLES</h2>
<p>To make a text backup of your SLAPD database and put it in a file called <b>ldif</b>, give the command:</p>

<pre>	/usr/sbin/slapcat -l ldif
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ldap/">ldap</a></b>(3), <b><a href="/docs/linux/man/5-ldif/">ldif</a></b>(5), <b><a href="/docs/linux/man/8-slapadd/">slapadd</a></b>(8), <b><a href="/docs/linux/man/1-ldapadd/">ldapadd</a></b>(1), <b><a href="/docs/linux/man/8-slapd/">slapd</a></b>(8)</p>
<p>&quot;OpenLDAP Administrator's Guide&quot; (http://www.OpenLDAP.org/doc/admin/)</p> <h2>ACKNOWLEDGEMENTS</h2>
<p><b>OpenLDAP Software</b> is developed and maintained by The OpenLDAP Project &lt;http://www.openldap.org/&gt;. <b>OpenLDAP Software</b> is derived from the University of Michigan LDAP 3.3 Release.</p>
