---
title: "ldap2dnsd(1)"
name: "ldap2dnsd"
section: "1"
letter: "l"
url: "/docs/linux/man/1-ldap2dnsd/"
description: "ldap2dns – LDAP based DNS management system"
---

<p>ldap2dns – LDAP based DNS management system</p> <h2>SYNOPSIS</h2>
<pre><code>ldap2dns[d] [-D binddn] [-b searchbase] [-o data|db] [-h host] [-p port] [-w password] [-L[filename]] [-u numsecs] [-v[v]] [-V]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>ldap2dns</b> commands. This manual page was written for the Debian GNU/Linux distribution because the original program does not have a manual page yet.</p>
<p><b>ldap2dns</b> is an efficient, administration friendly way to maintain DNS information and distribute DNS records to multiple primary DNS servers running <b>djbdns</b> or <b>BIND</b></p>
 <h2>OPTIONS</h2>
<p>A summary of commanline options is included below.</p>
<dl> 
<dt><b>-D binddn</b></dt> 
<dd>Use the distinguished name binddn to bind to the LDAP directory.</dd> 
<dt><b>-w bindpasswd</b></dt> 
<dd>Use bindpasswd as the password for simple authentication.</dd> 
<dt><b>-b</b></dt> 
<dd>Use searchbase as the starting point for the search instead of the default.</dd> 
<dt><b>-o data</b></dt> 
<dd>Generate a &quot;data&quot; file to be processed by <b>tinydns-data</b></dd> 
<dt><b>-o db</b></dt> 
<dd>For each zone generate a &quot;&lt;zonename&gt;.db&quot; file to be used by <b>named</b></dd> 
<dt><b>-L[filename]</b></dt> 
<dd>Print output in LDIF format for reimport.</dd> 
<dt><b>-h host</b></dt> 
<dd>Hostname of LDAP server, defaults to localhost.</dd> 
<dt><b>-p port</b></dt> 
<dd>Portnumber to connect to LDAP server, defaults to 389</dd> 
<dt><b>-u numsecs</b></dt> 
<dd>Update DNS data after numsecs. Defaults to 59 if started as daemon. <p>Important notice: data.cdb is rewritten only after DNSserial in DNSzone is increased.</p>  </dd> 
<dt><b> -e exec-cmd</b></dt> 
<dd>This command is executed after ldap2dns regenerated its data files.  </dd> 
<dt><b> -v</b></dt> 
<dd>Run in verbose mode.  </dd> 
<dt><b> -vv</b></dt> 
<dd>Run in even more verbose mode.  </dd> 
<dt><b> -V</b></dt> 
<dd>Print version and exit.  </dd>
</dl> <h2>ENVIRONMENT</h2>
<p><b>LDAP2DNS_UPDATE</b> The LDAP2DNS_UPDATE environment variable sets the time interval in seconds to update DNS data. This variable is overridden by -u option.</p>
<p><b>LDAP2DNS_OUTPUT</b> Specify the type of output. It may be set to 'data' so that its output may be used by tinydns. It may be set to 'db' so that its output may be used by 'named'. This variable is overridden by the -o option.</p>
<p><b>TINYDNSDIR</b> The root-directory used by tinydns, ie. the one in which to tinydns expects its 'data'-file.</p>
 <h2>FILES</h2>
<p>/etc/openldap/ldap.conf <br/> Options specified here fulfil the same purpose as for other ldap-tools.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-ldap-conf/">ldap.conf</a>(5), <a href="/docs/linux/man/1-ldapsearch/">ldapsearch</a>(1), tinydns, <a href="/docs/linux/man/5-named-conf/">named.conf</a>(5).</p>
<p>Please visit the project homepage for more detail: [<i>http://ldap2dns.tiscover.com/</i>]</p> <h2>AUTHOR</h2>
<p>This manual page was written by Johann Botha &lt;joe@blio.net&gt;, for the Debian GNU/Linux system and is distributed under the GPL version 2 or later.</p>
<p>Jacob Rief &lt;jacob.rief@tiscover.com&gt; is the original author of this program.</p>
