---
title: "amssl(8)"
name: "amssl"
section: "8"
letter: "a"
url: "/docs/linux/man/8-amssl/"
description: "amssl – Program to manage amanda ssl certificates"
---

<p>amssl – Program to manage amanda ssl certificates</p> <h2>SYNOPSIS</h2>
<pre><code>amssl [--client] [--init | --create-ca | --create-server-cert server-host | --create-client-cert client-host [--server server-host] ] [--country country-code] [--state state] [--locality locality] [--organisation organisation] [--organisation-unit organisation-unit] [--common common-name] [--email email] [-o configoption...] [--config config]</code></pre><h2>DESCRIPTION</h2>
<p><b>amssl</b> is a program to manage amanda ssl certificates for the <b>ssl</b> auth. It can create self-signed CA, server certificate and client certificates.</p> <h2>OPTIONS</h2>
<p><b>--create-ca</b></p>
<p>Create a self-signed CA.</p>
<p><b>--create-server-cert</b></p>
<p>Create a server certificate.</p>
<p><b>--create-client-cert</b> <i>CLIENT-HOSTNAME</i></p>
<p>Create a client certificate.</p>
<p><b>--server</b> <i>SERVER-HOSTNAME</i></p>
<p>The amanda server to connect to.</p>
<p><b>--batch</b></p>
<p>use the certificate fields set in the initialization, there is confirmation.</p><p>This option is useless if one the fields was not set in the initiatization.</p> <p><b>--client</b></p>
<p>When running <b>amssl</b> on a client.</p>
<p><b>--init</b></p>
<p>Initialize the host.</p>
<p>The following options are the one needed by a certificate</p>
<p><b>--country</b></p>
<p>The two letter country code.</p>
<p><b>--state</b></p>
<p>The State.</p>
<p><b>--locality</b></p>
<p>The locality.</p>
<p><b>--organisation</b></p>
<p>The organisation</p>
<p><b>--organisation-unit</b></p>
<p>The organisation unit.</p>
<p><b>--common</b></p>
<p>The common name.</p>
<p><b>--email</b></p>
<p>The email.</p> <h2>INITIALISATION</h2>
<p>Must be run once before any other command</p>
<p>Create a template openssl.cnf file and a configuration file with the value provided, they are used in future command so you do not need to enter them at every invocation.</p>
<p>The value provided must be the one you want in the certificate.</p>
<p><b>amssl</b> [--client] --init [--country <i>country-code</i>] [--state <i>state</i>] [--locality <i>locality</i>] [--organisation <i>organisation</i>] [--organisation-unit <i>organisation-unit</i>] [--common <i>common-name</i>] [--email <i>email</i>] [<b>-o</b> <i>configoption</i>...] [--config <i>config</i>]</p>
<p>A client is initialized with the --client options.</p>
<p>Create</p>

<pre>     <b>$SSL_DIR/openssl.cnf.template</b>
     <b>$SSL_DIR/openssl.data</b></pre> <h2>CREATE A SELF-SIGNED CA</h2>
<p>Create a self-signed CA.</p>
<p><b>amssl</b> --create-ca [--batch] [--config <i>CONFIG</i>]</p>
<p>You can also provide all options of the initialization step</p>
<p>You must enter a new CA passphrase, you must keep it secret and remember it. It will be required every time you need to create a new cetificate.</p>
<p>After you enter the passphrase, it will be asked 3 other times.</p>
<p>Create</p>

<pre>     $SSL_DIR/CA/crt.pem
     $SSL_DIR/CA/private/key.pem</pre> <h2>CREATE THE SERVER CERTIFICATE</h2>
<p>Create the amanda server certificate.</p>
<p><b>amssl</b> --create-server-cert <i>HOSTNAME</i> [--batch] [--config <i>CONFIG</i>]</p>
<p>You can also provide all options of the initialization step</p>
<p>The CA passphrase is asked.</p>
<p>Create</p>

<pre>     $SSL_DIR/me/crt.pem
     $SSL_DIR/me/fingerprint
     $SSL_DIR/me/private/key.pem
     $SSL_DIR/remote/<i>HOSTNAME</i> -&gt; ../me</pre> <h2>CREATE A CLIENT CERTIFICATE</h2>
<p>Create a client certificate, sign it by the CA certicate on the server and both server and client learn the remore fingerprint.</p>
<p>DO NOT RUN IT ON SERVER. This will detroy the server certificate</p>
<p>It require to run amssl on the server and client at the same time</p>
<p><b>ssl-dir</b> must be set in amanda-client.conf on the client.</p>
<p>Both server and client must already be initialized.</p>
<p>Run on the server:</p>
<p><b>amssl</b> --create-client-cert <i>client-host</i> [--config <i>CONFIG</i>]</p>
<p>It wait for the client to connect and then sign the client certificate, The CA passphrase is asked.</p>
<p>Run on the client:</p>
<p><b>amssl</b> --client --create-client-cert <i>CLIENT-HOST</i> --server <i>SERVER-HOST</i> [--batch] [--config <i>CONFIG</i>]</p>
<p>Create on server</p>

<pre>     $SSL_DIR/remote/<i>CLIENT-HOST</i>/fingerprint</pre>
<p>Create on client</p>

<pre>     $SSL_DIR/me/crt.pem
     $SSL_DIR/me/fingerprint
     $SSL_DIR/me/private/key.pem
     $SSL_DIR/remote/<i>SERVER-HOST</i>/fingerprint</pre> <h2>EXAMPLE</h2>
<p><b>Initialize the server</b></p>
<p>amssl --init --country US --state California --locality Sunnyvale --organisation zmanda --organistion-unit engineering --common boss --email 'email@email.com'</p>
<p><b>Create the CA on the server</b></p>
<p>amssl --create-ca</p>
<p><b>Create the server certificate</b></p>
<p>amssl --create-server-cert server.zmanda.com</p>
<p><b>Create a client certificate</b></p> <p><b>On server:</b></p>
<p>amssl --create-client-cert client.zmanda.com</p>
<p><b>On client:</b></p>
<p>amssl --client --init --country US --state California --locality Sunnyvale --organisation zmanda --organistion-unit engineering --common boss --email 'email@email.com'</p><p>amssl --client --create-client-cert client.zmanda.com --server server.zmanda.com</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-amanda/">amanda</a></b>(8), <b><a href="/docs/linux/man/5-amanda-conf/">amanda.conf</a></b>(5), <b><a href="/docs/linux/man/5-amanda-client-conf/">amanda-client.conf</a></b>(5), <b><a href="/docs/linux/man/8-amanda/">amanda</a></b>(8), <b><a href="/docs/linux/man/7-amanda-auth/">amanda-auth</a></b>(7), <b>amanda-auth-ssl</b>(7)</p>
<p>The Amanda Wiki: : http://wiki.zmanda.com/</p> <h2>AUTHORS</h2>
<p><b>James da Silva</b> &lt;jds@amanda.org&gt;</p>
<p><b>Stefan G. Weichinger</b> &lt;sgw@amanda.org&gt;</p>
