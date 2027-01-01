---

title: "ipa-client-automount(1)"
name: "ipa-client-automount"
section: "1"
letter: "i"
url: "/docs/linux/man/1-ipa-client-automount/"
description: "ipa-client-automount – Configure automount and NFS for IPA"
---

<p>ipa-client-automount – Configure automount and NFS for IPA</p> <h2>SYNOPSIS</h2>
<pre><code>ipa-client-automount [OPTION]... &lt;location&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Configures automount for IPA.</p>
<p>The automount configuration consists of two files:</p>
<dl> 
<dt>o</dt> 
<dd>/etc/nsswitch.conf</dd> 
<dt>o</dt> 
<dd>/etc/sysconfig/autofs  </dd>
</dl>
<dl> 
<dt>By default this will use DNS discovery to attempt to determine the IPA server(s) to use. If IPA servers are discovered then the automount client will be configured to use DNS discovery.</dt> 
 
<dt>If DNS discovery fails or a specific server is desired, use the --server option.</dt> 
 
<dt>The default automount location is named default. To specify a different one use the --location option.</dt> 
 
<dt>The IPA client must already be configured in order to configure automount. The IPA client is configured as part of a server installation.</dt> 
 
<dt>SSSD is configured to manage the automount maps.</dt> 
 
<dt>The nss automount service is configured to use sss and files.</dt> 
 
<dt>NFSv4 is also configured. The rpc.gssd and rpc.idmapd are started on clients to support Kerberos-secured mounts.</dt> 

</dl> <h2>OPTIONS</h2>
<p><b>--server</b>=<i>SERVER</i> Set the FQDN of the IPA server to connect to.</p>
<dl> 
<dt><b>--domain</b>=<i>DOMAIN</i></dt> 
<dd>Primary DNS domain of the IPA deployment to be used for server discovery.</dd> 
<dt><b>--location</b>=<i>LOCATION</i></dt> 
<dd>Automount location.</dd> 
<dt><b>--idmap-domain</b>=<i>IDMAP_DOMAIN</i></dt> 
<dd>NFS domain for idmapd.conf. If unset, defaults to the IPA domain. If set to DNS, let idmapd or nfsidmap determine the domain from DNS (see <a href="/docs/linux/man/8-idmapd/">idmapd</a>(8) or nfsidmap(5) for details). If set to anything else, set idmapd.conf's Domain entry to that value.</dd> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>Print debugging information to stdout.</dd> 
<dt><b>-U</b>, <b>--unattended</b></dt> 
<dd>Unattended installation. The user will not be prompted.</dd> 
<dt><b>--uninstall</b></dt> 
<dd>Restore the automount configuration files.  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>Files that will be configured:</dt> 
<dd> <p>/etc/nsswitch.conf</p> <p>/etc/sssd/sssd.conf</p>  </dd>
</dl> <h2>EXIT STATUS</h2>
<p>0 if the installation was successful</p>
<p>1 if an error occurred</p>
<p>2 if uninstalling and automount is not configured</p>
<p>3 if installing and automount already configured</p>
