---

title: "dirmngr-client(1)"
name: "dirmngr-client"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dirmngr-client/"
description: "dirmngr-client – Tool to access the Dirmngr services"
---

<p><b>dirmngr-client</b> - Tool to access the Dirmngr services</p> <h2>SYNOPSIS</h2>
<pre><code>dirmngr-client [options]
    [certfile|pattern]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>dirmngr-client</b> is a simple tool to contact a running dirmngr and test whether a certificate has been revoked — either by being listed in the corresponding CRL or by running the OCSP protocol. If no dirmngr is running, a new instances will be started but this is in general not a good idea due to the huge performance overhead.</p>

<p>The usual way to run this tool is either:</p>
 <pre>dirmngr-client <i>acert</i></pre> 
<p>or</p>
 <pre>dirmngr-client &lt;<i>acert</i></pre> <p>Where <i>acert</i> is one DER encoded (binary) X.509 certificates to be tested.</p>
 <h2>RETURN VALUE</h2>
<p><b>dirmngr-client</b> returns these values:</p>

<dl> 
<dt><b>0</b></dt> 
<dd>The certificate under question is valid; i.e. there is a valid CRL available and it is not listed there or the OCSP request returned that that certificate is valid.  </dd> 
<dt><b>1</b></dt> 
<dd>The certificate has been revoked  </dd> 
<dt><b>2 (and other values)</b></dt> 
<dd>There was a problem checking the revocation state of the certificate. A message to stderr has given more detailed information. Most likely this is due to a missing or expired CRL or due to a network problem.  </dd>
</dl> <h2>OPTIONS</h2>
<p><b>dirmngr-client</b> may be called with the following options:</p>

<dl> 
<dt><b>--version</b></dt> 
<dd>Print the program version and licensing information. Note that you cannot abbreviate this command.  </dd> 
<dt><b>--help, -h</b></dt> 
<dd>Print a usage message summarizing the most useful command-line options. Note that you cannot abbreviate this command.  </dd> 
<dt><b>--quiet, -q</b></dt> 
<dd>Make the output extra brief by suppressing any informational messages.  </dd> 
<dt><b>-v</b></dt> 
 
<dt><b>--verbose</b></dt> 
<dd>Outputs additional information while running. You can increase the verbosity by giving several verbose commands to <b>dirmngr</b>, such as ‘-vv’.  </dd> 
<dt><b>--pem</b></dt> 
<dd>Assume that the given certificate is in PEM (armored) format.  </dd> 
<dt><b>--ocsp</b></dt> 
<dd>Do the check using the OCSP protocol and ignore any CRLs.  </dd> 
<dt><b>--force-default-responder</b></dt> 
<dd>When checking using the OCSP protocol, force the use of the default OCSP responder. That is not to use the Reponder as given by the certificate.  </dd> 
<dt><b>--ping</b></dt> 
<dd>Check whether the dirmngr daemon is up and running.  </dd> 
<dt><b>--cache-cert</b></dt> 
<dd>Put the given certificate into the cache of a running dirmngr. This is mainly useful for debugging.  </dd> 
<dt><b>--validate</b></dt> 
<dd>Validate the given certificate using dirmngr's internal validation code. This is mainly useful for debugging.  </dd> 
<dt><b>--load-crl</b></dt> 
<dd>This command expects a list of filenames with DER encoded CRL files. With the option <b>--url</b> URLs are expected in place of filenames and they are loaded directly from the given location. All CRLs will be validated and then loaded into dirmngr's cache.  </dd> 
<dt><b>--lookup</b></dt> 
<dd>Take the remaining arguments and run a lookup command on each of them. The results are Base-64 encoded outputs (without header lines). This may be used to retrieve certificates from a server. However the output format is not very well suited if more than one certificate is returned.  </dd> 
<dt><b>--url</b></dt> 
 
<dt><b>-u</b></dt> 
<dd>Modify the <b>lookup</b> and <b>load-crl</b> commands to take an URL.  </dd> 
<dt><b>--local</b></dt> 
 
<dt><b>-l</b></dt> 
<dd>Let the <b>lookup</b> command only search the local cache.  </dd> 
<dt><b>--squid-mode</b></dt> 
<dd>Run <b>dirmngr-client</b> in a mode suitable as a helper program for Squid's <b>external_acl_type</b> option.   </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-dirmngr/">dirmngr</a></b>(8), <b><a href="/docs/linux/man/1-gpgsm/">gpgsm</a></b>(1)</p>
<p>The full documentation for this tool is maintained as a Texinfo manual. If GnuPG and the info program are properly installed at your site, the command</p>
 <pre>info gnupg</pre> <p>should give you access to the complete manual including a menu structure and an index.</p>
