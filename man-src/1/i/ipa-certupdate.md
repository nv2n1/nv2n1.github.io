---

title: "ipa-certupdate(1)"
name: "ipa-certupdate"
section: "1"
letter: "i"
url: "/docs/linux/man/1-ipa-certupdate/"
description: "ipa-certupdate – Update local IPA certificate databases with certificates from the server"
---

<p>ipa-certupdate – Update local IPA certificate databases with certificates from the server</p> <h2>SYNOPSIS</h2>
<pre><code>ipa-certupdate [OPTIONS...]</code></pre><h2>DESCRIPTION</h2>
<p><b>ipa-certupdate</b> can be used to update local IPA certificate databases with certificates from the server.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--force-server</b>=<i>ipa.server.fqdn</i></dt> 
<dd>Force the use of the specified server for the update. Use only fully-qualified domain name of the server, and verify that target server has a correct set of CA certificates, local certificates will be overwritten.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Print debugging information.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Output only errors.</dd> 
<dt><b>--log-file</b>=<i>FILE</i></dt> 
<dd>Log to the given file.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>0 if the command was successful</p>
<p>1 if an error occurred</p>
