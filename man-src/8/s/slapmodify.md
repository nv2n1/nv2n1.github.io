---
title: "slapmodify(8)"
name: "slapmodify"
section: "8"
letter: "s"
url: "/docs/linux/man/8-slapmodify/"
description: "slapmodify – Modify entries in a SLAPD database"
---

<p>slapmodify – Modify entries in a SLAPD database</p> <h2>SYNOPSIS</h2>
<pre><code>/usr/sbin/slapmodify [-b suffix] [-c] [-d debug-level] [-f slapd.conf] [-F confdir] [-g] [-j lineno] [-l ldif-file] [-n dbnum] [-o option[=value]] [-q] [-s] [-S SID] [-u] [-v] [-w]</code></pre><h2>DESCRIPTION</h2>
<p><b>Slapmodify</b> is used to apply modifications specified in LDAP Directory Interchange Format (LDIF) to a <b><a href="/docs/linux/man/8-slapd/">slapd</a></b>(8) database. It opens the given database determined by the database number or suffix and performs modifications corresponding to the provided LDIF to the database. Databases configured as <b>subordinate</b> of this one are also updated, unless <b>-g</b> is specified. The LDIF input is read from standard input or the specified file.</p>
<p>All files eventually created by <b>slapmodify</b> will belong to the identity <b>slapmodify</b> is run as, so make sure you either run <b>slapmodify</b> with the same identity <b><a href="/docs/linux/man/8-slapd/">slapd</a></b>(8) will be run as (see option <b>-u</b> in <b><a href="/docs/linux/man/8-slapd/">slapd</a></b>(8)), or change file ownership before running <b><a href="/docs/linux/man/8-slapd/">slapd</a></b>(8).</p>
<p>Note: slapmodify will also perform the relevant indexing whilst modifying the database if any are configured. For specific details, please see <b><a href="/docs/linux/man/8-slapindex/">slapindex</a></b>(8).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b><i> suffix</i></dt> 
<dd>Use the specified <i>suffix</i> to determine which database to add entries to. The <b>-b</b> cannot be used in conjunction with the <b>-n</b> option.</dd> 
<dt><b>-c</b></dt> 
<dd>enable continue (ignore errors) mode.</dd> 
<dt><b>-d</b><i> debug-level</i></dt> 
<dd>enable debugging messages as defined by the specified <i>debug-level</i>; see <b><a href="/docs/linux/man/8-slapd/">slapd</a></b>(8) for details.</dd> 
<dt><b>-f</b><i> slapd.conf</i></dt> 
<dd>specify an alternative <b><a href="/docs/linux/man/5-slapd-conf/">slapd.conf</a></b>(5) file.</dd> 
<dt><b>-F</b><i> confdir</i></dt> 
<dd>specify a config directory. If both <b>-f</b> and <b>-F</b> are specified, the config file will be read and converted to config directory format and written to the specified directory. If neither option is specified, an attempt to read the default config directory will be made before trying to use the default config file. If a valid config directory exists then the default config file is ignored. If dry-run mode is also specified, no conversion will occur.</dd> 
<dt><b>-g</b></dt> 
<dd>disable subordinate gluing. Only the specified database will be processed, and not its glued subordinates (if any).</dd> 
<dt><b>-j</b><i> lineno</i></dt> 
<dd>Jump to the specified line number in the LDIF file before processing any entries. This allows a modification that was aborted due to errors in the input LDIF to be resumed after the errors are corrected.</dd> 
<dt><b>-l</b><i> ldif-file</i></dt> 
<dd>Read LDIF from the specified file instead of standard input.</dd> 
<dt><b>-n</b><i> dbnum</i></dt> 
<dd>Perform changes on the <i>dbnum</i>-th database listed in the configuration file. The <b>-n</b> cannot be used in conjunction with the <b>-b</b> option. To manipulate the config database <b><a href="/docs/linux/man/5-slapd-config/">slapd-config</a></b>(5), use <b>-n 0</b> as it is always the first database. It must physically exist on the filesystem prior to this, however.</dd> 
<dt><b>-o</b><i> option[</i><b>=</b><i>value]</i></dt> 
<dd>Specify an <i>option</i> with a(n optional) <i>value</i>. Possible generic options/values are:</dd>
</dl>

<pre>              syslog=&lt;subsystems&gt;  (see `-s' in slapd(8))
              syslog-level=&lt;level&gt; (see `-S' in slapd(8))
              syslog-user=&lt;user&gt;   (see `-l' in slapd(8))
              schema-check={yes|no}
              value-check={yes|no}
The <i>schema-check</i> option toggles schema checking (default on);
the <i>value-check</i> option toggles value checking (default off).
The latter is incompatible with <b>-q</b>.</pre>
<dl> 
<dt><b>-q</b></dt> 
<dd> <pre>enable quick (fewer integrity checks) mode.  Does fewer consistency checks
on the input data, and no consistency checks when writing the database.
Improves the run time but if any errors or interruptions occur the resulting
database will be unusable.</pre> </dd> 
<dt><b>-s</b></dt> 
<dd> <pre>disable schema checking.  This option is intended to be used when
manipulating databases containing special objects, such as fractional
objects on a partial replica.  Creating normal objects which do not
conform to schema may result in unexpected and ill behavior.</pre> </dd> 
<dt><b>-S</b><i> SID</i></dt> 
<dd> <pre>Server ID to use in generated entryCSN.  Also used for contextCSN
if <b>-w</b> is set as well.  Defaults to <b>0</b>.</pre> </dd> 
<dt><b>-u</b></dt> 
<dd> <pre>enable dry-run (don't write to backend) mode.</pre> </dd> 
<dt><b>-v</b></dt> 
<dd> <pre>enable verbose mode.</pre> </dd> 
<dt><b>-w</b></dt> 
<dd> <pre>write syncrepl context information.
After all entries are added, the contextCSN
will be updated with the greatest CSN in the database.</pre> </dd>
</dl> <h2>LIMITATIONS</h2>
<p>Your <b><a href="/docs/linux/man/8-slapd/">slapd</a></b>(8) should not be running when you do this to ensure consistency of the database.</p>
<p>Not all backends support all types of modification, <i>modrdn</i> changetype in particular is not implemented for any of the current backends.</p>
<p><b>slapmodify</b> may not provide naming or schema checks. It is advisable to use <b><a href="/docs/linux/man/1-ldapmodify/">ldapmodify</a></b>(1) when possible.</p> <h2>EXAMPLES</h2>
<p>To make modifications specified in file <b>ldif</b> into your <b><a href="/docs/linux/man/8-slapd/">slapd</a></b>(8) database give the command:</p>

<pre>	/usr/sbin/slapmodify -l ldif
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ldap/">ldap</a></b>(3), <b><a href="/docs/linux/man/5-ldif/">ldif</a></b>(5), <b><a href="/docs/linux/man/8-slapcat/">slapcat</a></b>(8), <b><a href="/docs/linux/man/8-slapadd/">slapadd</a></b>(8), <b><a href="/docs/linux/man/8-slapindex/">slapindex</a></b>(8), <b><a href="/docs/linux/man/1-ldapmodify/">ldapmodify</a></b>(1), <b><a href="/docs/linux/man/8-slapd/">slapd</a></b>(8)</p>
<p>&quot;OpenLDAP Administrator's Guide&quot; (http://www.OpenLDAP.org/doc/admin/)</p> <h2>ACKNOWLEDGEMENTS</h2>
<p><b>OpenLDAP Software</b> is developed and maintained by The OpenLDAP Project &lt;http://www.openldap.org/&gt;. <b>OpenLDAP Software</b> is derived from the University of Michigan LDAP 3.3 Release.</p>
