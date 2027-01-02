---
title: "shib-keygen(8)"
name: "shib-keygen"
section: "8"
letter: "s"
url: "/docs/linux/man/8-shib-keygen/"
description: "shib-keygen – Generate a key pair for a Shibboleth SP"
---

<p>shib-keygen – Generate a key pair for a Shibboleth SP</p> <h2>SYNOPSIS</h2>
<pre><code>shib-keygen [-bf] [-e entity-id] [-g group] [-n prefix]
[-h hostname] [-o output-dir] [-u user] [-y years]</code></pre><h2>DESCRIPTION</h2>
<p>Generate a self-signed X.509 certificate for a Shibboleth SP. By default, the certificate will be for the local fully-qualified (as returned by &quot;hostname --fqdn&quot;) hostname. An entity ID can be specified with the <b>-e</b> flag. The <b>openssl</b> command-line client is used to generate the key pair. By default, the public certificate will be created in <i>/etc/shibboleth/sp-cert.pem</i> and the private key in <i>/etc/shibboleth/sp-key.pem</i>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b></dt> 
<dd>Batch mode: exit successfully without doing anything if <i>sp-key.pem</i> or <i>sp-cert.pem</i> already exists, unless <b>-f</b> was also specified. Suppress standard error output from <b>openssl</b> when creating the certificate.</dd> 
<dt><b>-e</b> <i>entity-id</i></dt> 
<dd>Add <i>entity-id</i> (which should be a URI) as an alternative name for the certificate.</dd> 
<dt><b>-f</b></dt> 
<dd>Remove <i>sp-cert.pem</i> and <i>sp-key.pem</i> before generating a new certificate. Without this option, if those files already exist, <b>shib-keygen</b> prints an error and exits rather than overwriting them.</dd> 
<dt><b>-g</b> <i>group</i></dt> 
<dd>After generating the key and certificate, change the group ownership of the key file to this group. By default, the group used is &quot;_shibd&quot;.</dd> 
<dt><b>-h</b> <i>hostname</i></dt> 
<dd>Specify the fully-qualified domain name for which to generate a certificate. If this option isn't given, the hostname defaults to the result of &quot;hostname --fqdn&quot;.</dd> 
<dt><b>-o</b> <i>output-dir</i></dt> 
<dd>Store <i>sp-cert.pem</i> and <i>sp-key.pem</i> in the directory <i>output-dir</i> rather than the default of <i>/etc/shibboleth</i>.</dd> 
<dt><b>-n</b> <i>prefix</i></dt> 
<dd>Use <i>prefix</i> instead of <i>sp</i> in the name of the generated certificate and private key file.</dd> 
<dt><b>-u</b> <i>user</i></dt> 
<dd>After generating the key and certificate, change the ownership of the key file to this user. This is used to allow the key to be read by a non-root user so that <b>shibd</b> can be run as a non-root user. By default, the key is owned by &quot;_shibd&quot;.</dd> 
<dt><b>-y</b> <i>years</i></dt> 
<dd>The number of years for which the certificate should be valid. The default expiration time is ten years into the future.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/etc/shibboleth/sp-cert.cnf</i></dt> 
<dd>The OpenSSL configuration file used for generating the self-signed certificate. This configuration file is generated when the script is run and deleted afterwards.</dd> 
<dt><i>/etc/shibboelth/sp-cert.pem</i></dt> 
<dd>The default location of the public certificate created by this script.</dd> 
<dt><i>/etc/shibboleth/sp-key.pem</i></dt> 
<dd>The default location of the private key for the certificate created by this script.</dd>
</dl>
<p>These three files are stored in the directory given with <b>-o</b> instead, if that option is given.</p> <h2>AUTHOR</h2>
<p>This manual page was written by Russ Allbery for Debian GNU/Linux.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2008, 2011 Russ Allbery. This manual page is hereby placed into the public domain by its author.</p>
