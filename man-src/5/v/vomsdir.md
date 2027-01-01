---
title: "vomsdir(5)"
name: "vomsdir"
section: "5"
letter: "v"
url: "/docs/linux/man/5-vomsdir/"
description: "vomsdir – The structure of the vomsdir VOMS server trust anchor directory"
---

<p>vomsdir – The structure of the vomsdir VOMS server trust anchor directory</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/grid-security/vomsdir</code></pre><h2>DESCRIPTION</h2>
<p>This manual page describes the structure of the <i>vomsdir</i> VOMS server trust anchor directory. The function of this directory is to keep local information about trusted VOMS servers which is used to verify the signatures on the attributes issued by VOMS servers.</p>
<p>The <i>vomsdir</i> directory is structured as follows:</p>
 <pre>&lt;vomsdir&gt;
   |
   |--vo1
   |
   |--vo2
   |
   |--vo3
   |</pre> <p>A subdirectory is created for each of the trusted VOs. Inside each VO directory two types of files can be found:</p>

<p>•<b>LSC files</b> An LSC file contains a description of the certificate chain of the certificate used by a VOMS server to sign VOMS attributes.</p>

<p>•<b>X509 certificates</b> The certificate used by a VOMS server to sign attributes.</p>
<p>These files are commonly named using the following pattern:</p>
 <pre>&lt;hostname&gt;.lsc
&lt;hostname&gt;.pem</pre> <p>Where hostname is the host where the VOMS server is running.</p>
<p>When both lsc and pem files are present for a given VO and hostname, the lsc file takes precedence.</p> <h3>LSC file syntax</h3>
<p>The LSC file contains a list of X.509 subject strings, one on each line, encoded in OpenSSL slash-separated syntax, describing the certificate chain (up and including the CA that issued the certificate). For instance, the voms.cnaf.infn.it VOMS server has the following LSC file:</p>
 <pre>/C=IT/O=INFN/OU=Host/L=CNAF/CN=voms.cnaf.infn.it
/C=IT/O=INFN/CN=INFN CA</pre> <h2>EXAMPLES</h2>
<p>Assuming locally two VOs are trusted, the <b>cms</b> VO and the <b>cdf</b> VO, the <b>/etc/grid-security/vomsdir</b> directory will be structured as follows:</p>
 <pre>/etc/grid-security/vomsdir
/etc/grid-security/vomsdir/cms
/etc/grid-security/vomsdir/cdf</pre> <p>The <b>/etc/grid-security/vomsdir/cms</b> directory will contain the following files:</p>
 <pre>lcg-voms.cern.ch.lsc
voms.cern.ch.lsc</pre> <p>The <b>/etc/grid-security/vomsdir/cdf</b> directory will contain the following files:</p>
 <pre>voms-01.pd.infn.it.lsc
voms.cnaf.infn.it.lsc
voms.fnal.gov.lsc</pre> <p>The LSC files will contain descriptions of the certificate chains used by VOMS servers to sign attribute certificates.</p> <h2>BUGS</h2>
<p>To report bugs or ask for support, use GGUS: <i></i> &lt;https://ggus.eu/pages/home.php&gt;</p> <h2>AUTHORS</h2>
<p>Enrico Vianello <i></i> &lt;enrico.vianello@cnaf.infn.it&gt;</p>
<p>Francesco Giacomini <i></i> &lt;francesco.giacomini@cnaf.infn.it&gt;</p> <h2>SEE ALSO</h2>
<p>voms-proxy-destroy(1), voms-proxy-info(1), voms-lsc(5)</p>
