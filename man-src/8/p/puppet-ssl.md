---
title: "puppet-ssl(8)"
name: "puppet-ssl"
section: "8"
letter: "p"
url: "/docs/linux/man/8-puppet-ssl/"
description: "puppet-ssl – Manage SSL keys and certificates for puppet SSL clients"
---

<p><b>puppet-ssl</b> - Manage SSL keys and certificates for puppet SSL clients</p> <h2>SYNOPSIS</h2>
<pre><code>Manage SSL keys and certificates for SSL clients needing to communicate with a puppet infrastructure.</code></pre><h2>USAGE</h2>
<p>puppet ssl <i>action</i> [-h|--help] [-v|--verbose] [-d|--debug] [--localca] [--target CERTNAME]</p> <h2>OPTIONS</h2>
<ul> <li>--help: Print this help message.</li> <li>--verbose: Print extra information.</li> <li>--debug: Enable full debugging.</li> <li>--localca Also clean the local CA certificate and CRL.</li> <li>--target CERTNAME Clean the specified device certificate instead of this host's certificate.</li>
</ul>
<dl> 
 

</dl> <h2>ACTIONS</h2>
<dl> 
<dt>bootstrap</dt> 
<dd>Perform all of the steps necessary to request and download a client certificate. If autosigning is disabled, then puppet will wait every <b>waitforcert</b> seconds for its certificate to be signed. To only attempt once and never wait, specify a time of 0. Since <b>waitforcert</b> is a Puppet setting, it can be specified as a time interval, such as 30s, 5m, 1h.</dd> 
<dt>submit_request</dt> 
<dd>Generate a certificate signing request (CSR) and submit it to the CA. If a private and public key pair already exist, they will be used to generate the CSR. Otherwise, a new key pair will be generated. If a CSR has already been submitted with the given <b>certname</b>, then the operation will fail.</dd> 
<dt>generate_request</dt> 
<dd>Generate a certificate signing request (CSR). If a private and public key pair exist, they will be used to generate the CSR. Otherwise a new key pair will be generated.</dd> 
<dt>download_cert</dt> 
<dd>Download a certificate for this host. If the current private key matches the downloaded certificate, then the certificate will be saved and used for subsequent requests. If there is already an existing certificate, it will be overwritten.</dd> 
<dt>verify</dt> 
<dd>Verify the private key and certificate are present and match, verify the certificate is issued by a trusted CA, and check revocation status.</dd> 
<dt>clean</dt> 
<dd>Remove the private key and certificate related files for this host. If <b>--localca</b> is specified, then also remove this host's local copy of the CA certificate(s) and CRL bundle. if <b>--target CERTNAME</b> is specified, then remove the files for the specified device on this host instead of this host.</dd> 
<dt>show</dt> 
<dd>Print the full-text version of this host's certificate.  </dd>
</dl>
