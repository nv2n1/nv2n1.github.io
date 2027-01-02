---
title: "tlshd(8)"
name: "tlshd"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tlshd/"
description: "tlshd – TLS handshake for kernel TLS sockets"
---

<p>tlshd – TLS handshake for kernel TLS sockets</p> <h2>SYNOPSIS</h2>
<pre><code>/usr/sbin/tlshd [options]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>tlshd</b> program implements a user agent that services TLS handshake requests on behalf of kernel TLS consumers. It materializes kernel socket endpoints in user space in order to perform TLS handshakes using a standard TLS library. After each handshake completes, <b>tlshd</b> plants TLS session metadata into the kernel socket to enable the use of kTLS to secure subsequent communication on that socket, and passes the socket back to the kernel.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c or --config</b></dt> 
<dd>When specified this option sets the location for <b>tlshd</b>'s config file.</dd> 
<dt><b>-h or --help</b></dt> 
<dd>When specified <b>tlshd</b> displays a help message then exits immediately.</dd> 
<dt><b>-s or --stderr</b></dt> 
<dd>When specified this option forces messages to go to both <i>stderr</i> and the system log. By default, messages go only to the system log.</dd> 
<dt><b>-v or --version</b></dt> 
<dd>When specified <b>tlshd</b> displays build version information then exits immediately.</dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<p>The GnuTLS library provides certain capabilities that can be enabled by setting environment variables before <b>tlshd</b> is started. More information about these variables is available in GnuTLS library documentation.</p>
<dl> 
<dt><b>SSLKEYLOGFILE</b></dt> 
<dd>When set, this variable specifies the pathname of a file to which the GnuTLS library appends negotiated session keys in the NSS Key Log format. The NSS Key Log format can be read by wireshark, enabling decryption of recorded sessions.</dd> 
<dt><b>GNUTLS_FORCE_FIPS_MODE</b></dt> 
<dd>When set to `1', this variable forces the TLS library into FIPS mode if FIPS140-2 support is available.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/etc/tlshd/config</i></dt> 
<dd>Primary configuration file</dd> 
<dt><i>/etc/tlshd.conf</i></dt> 
<dd>Legacy configuration file (deprecated)</dd>
</dl> <h2>SIGNALS</h2>
<dl> 
<dt><b>SIGHUP</b> or <b>SIGUSR1</b></dt> 
<dd>Reload the configuration file. Debug verbosity and keyring associations are updated without terminating active TLS sessions. After reload completes, <b>tlshd</b> continues polling for netlink messages.</dd> 
<dt><b>SIGINT</b> or <b>SIGTERM</b></dt> 
<dd>Terminate the daemon cleanly.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>tlshd.conf</b>(5), <b>ssl</b>(7)</p> <h2>AUTHOR</h2>
<p>Chuck Lever</p>
