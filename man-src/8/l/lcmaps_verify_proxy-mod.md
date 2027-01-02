---
title: "lcmaps_verify_proxy.mod(8)"
name: "lcmaps_verify_proxy-mod"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lcmaps_verify_proxy-mod/"
description: "lcmaps_verify_proxy.mod – LCMAPS plugin to verify a certificate chain including proxies"
---

<p>lcmaps_verify_proxy.mod – LCMAPS plugin to verify a certificate chain including proxies</p> <h2>SYNOPSIS</h2>
<p>lcmaps_verify_proxy.mod</p><p>[--allow-limited-proxy] [-certdir|-cadir|-capath|--capath &lt;certificate_directory&gt;] [--disallow-limited-proxy] [--discard_private_key_absence] [--max-proxy-level-ttl=&lt;level&gt;|--max-proxy-level-ttl@&lt;level&gt; &lt;timeperiod&gt;] [--max-voms-ttl &lt;timeperiod&gt;] [--never_discard_private_key_absence] [--only-enforce-lifetime-checks] [--require-limited-proxy]</p><h2>DESCRIPTION</h2>
<p>This plugin will test if the presented proxy certificate is authentic. This is done using OpenSSL methods to verify the certificate chain, check if the End-Entity Certificate is not revoked by checking CRLs or OCSP(*). In an <b>lcmaps.db</b> (5) file it is advised to run this plug-in as the first plug-in and fail the policy if there is no other way of verifying the input credentials.</p>
<p>Additional this plug-in can impose other policies, like proxy and VOMS life-time restrictions or require that the certificate chain is offered in a certain way, e.g. by offering a Limited proxy or (optionally) without a private key.</p>
<p>The plug-in takes its input from the LCMAPS framework. The certificate chain is coming from the registered (derived) STACK_OF(X509) * and the private key (when available) is taken from the registered PEM string credentials.</p>
<p>A certificate chain will be checked and verified by OpenSSL, but additionally to these checks this plug-in also performs semantic checks on the certificate chain based on how GT2, GT3 and RFC 3820 proxy certificates are to be constructed and used.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--allow-limited-proxy</b></dt> 
<dd>When enabled allow the certificate chain to contain a limited proxy certificate. GT2, GT3 and RFC Limited proxies are treated as equal.</dd> 
<dt><b>-certdir | -cadir | -capath | --capath </b><i>&lt;certificate_directory&gt;</i></dt> 
<dd>This option sets the directory used to find the CA certificates, CRLs and other files used in the verification process of the presented certificate chain. Setting this option is muted by the option <b>--only-enforce-lifetime-checks</b>. When unset, the value of $X509_CERT_DIR will be used, when that is also unset, /etc/grid-security/certificates will be used.</dd> 
<dt><b>--disallow-limited-proxy</b></dt> 
<dd>When enabled all uses of limited proxies will be prohibited and treated as a failure condition. GT2, GT3 and RFC Limited proxies are treated as equal.</dd> 
<dt><b>--discard_private_key_absence</b></dt> 
<dd>When enabled the plug-in verification process will not fail on the absence of the private key. Having a private key to present is part of the proof of possession of the certificate chain its delegations, therefore a fundamental part of the user credentials. Discarding the private key check is useful in cases where another process has already establish trust in the user credentials by performing the private key proof of possession steps. Example: This feature can be enabled in deployments where gLExec is part of the CREAM CE. The CREAM CE's SSL handshake is taking ensuring that fully verified credentials get passed down. Counter example: This feature is not-enabled on a gLExec-on-the-WN deployment, as gLExec will need to ensure that the pilot-job payload credentials are fully verified before account mapping should occur.</dd> 
<dt><b>--max-proxy-level-ttl=&lt;level&gt; | --max-proxy-level-ttl@&lt;level&gt; </b><i>&lt;timeperiod&gt;</i></dt> 
<dd>Set a maximum to the allowed validity period of the proxy certificate for a specific delegation <b>&lt;level&gt;</b>. The first delegation after an EEC certificate is <b>&lt;level&gt;</b> 0. This delegation level could be used in a MyProxy. A typical setting would be <b>14d-00:00</b> to allow for a MyProxy certificate with a validity period of two weeks. <p>A special <b>&lt;level&gt;</b> is indicated by an <b>l</b> or <b>L</b>. This is the leaf proxy or also known as the final delegation. A safe setting for this would be <b>1d-00:00</b> to allow a proxy certificate validity period of 1 day/24 hours.</p> <p>Set the &lt;timeperiod&gt; in the following format: <b>[0-99]d-[0-23][00-59]</b>. For example <b>2d-13:37</b>.</p> </dd> 
<dt><b>--max-voms-ttl </b><i>&lt;timeperiod&gt;</i></dt> 
<dd>Set a maximum to the allowed validity period of the VOMS credentials (when present). Using VOMS credentials with a validity period longer then the set timeperiod&gt; will result in a failure.</dd> 
<dt><b>--never_discard_private_key_absence</b></dt> 
<dd>This setting will override the option <b>--discard_private_key_absence</b> and option to set the environment variable $VERIFY_PROXY_DISCARD_PRIVATE_KEY_ABSENCE which performs the same behavior.</dd> 
<dt><b>--only-enforce-lifetime-checks</b></dt> 
<dd>When enable this option will bypass all verification steps and will only perform the lifetime checks configured by <b>--max-proxy-level-ttl</b> and/or <b>--max-voms-ttl</b>. This option is ideal to be used in a Globus Gatekeeper, GridFTPd and/or GSI-OpenSSHd deployment.</dd> 
<dt><b>--require-limited-proxy</b></dt> 
<dd>Explicitly require the certificate chain to have a <b>limited proxy</b> as a final delegation. The plug-in will fail if the certificate chain does not have a <b>limited proxy</b>.  </dd>
</dl> <h2>RETURN VALUES</h2>
<dl> 
<dt><b>LCMAPS_MOD_SUCCESS</b></dt> 
<dd>Success.</dd> 
<dt><b>LCMAPS_MOD_FAIL</b></dt> 
<dd>Failure.</dd>
</dl> <h2>BUGS</h2>
<p>OCSP is not functional and will be added when either CAB/Forum or the IGTF publish a clear profile.</p>
<p>Please report any errors to the Nikhef Grid Middleware Security Team &lt;grid-mw-security-support@nikhef.nl&gt;.</p> <h2>SEE ALSO</h2>
<p><b>lcmaps.db</b>(5), <b><a href="/docs/linux/man/3-lcmaps/">lcmaps</a></b>(3).</p> <h2>AUTHORS</h2>
<p>LCMAPS and the LCMAPS plug-ins were written by the Grid Middleware Security Team &lt;grid-mw-security@nikhef.nl&gt;.</p>
