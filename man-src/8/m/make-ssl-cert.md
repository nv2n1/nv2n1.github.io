---
title: "make-ssl-cert(8)"
name: "make-ssl-cert"
section: "8"
letter: "m"
url: "/docs/linux/man/8-make-ssl-cert/"
description: "make-ssl-cert – Debconf wrapper for openssl"
---

<p>make-ssl-cert – Debconf wrapper for openssl</p> <h2>SYNOPSIS</h2>
<pre><code>make-ssl-cert [OPTION]... template
    output-combined-key-certificate
  
  make-ssl-cert [OPTION]... template output-key
    output-certificate
  
  make-ssl-cert [OPTION]... generate-default-snakeoil</code></pre><h2>DESCRIPTION</h2>
<p>make-ssl-cert is a simple debconf to openssl wrapper to create self-signed certificates. It requires a source template (Ex: /usr/share/ssl-cert/ssleay.cnf) and it will place the new generated certificate in the specified output file(s). <br/> Invoked with &quot;generate-default-snakeoil&quot;, it will generate /etc/ssl/certs/ssl-cert-snakeoil.pem and /etc/ssl/private/ssl-cert-snakeoil.key.</p> <h2>OPTIONS</h2>
<p>A summary of options are included below.</p>
<dl> 
<dt><b>--force-overwrite</b></dt> 
<dd>Always create a new certificate, even if the file already exists. For backwards compatibility with 1.0.x, this option can be given as last argument, too.</dd> 
<dt><b>--no-overwrite</b></dt> 
<dd>Never overwrite an existing file, even if the old certificate's key length is too small or if it uses an obsoltete signature algorithm.</dd> 
<dt><b>--expiration-days <i>N</i></b></dt> 
<dd>Make the new certificate expire in <i>N</i> days. Default is 3650.</dd>
</dl> <h2>SEE ALSO</h2>
<p><i>openssl</i>(1)</p> <h2>AUTHOR</h2>
<p>The program author is Thom May &lt;thom@debian.org&gt;, manual page was written for completeness by Fabio M. Di Nitto &lt;fabbione@fabbione.net&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
