---

title: "spice-client(1)"
name: "spice-client"
section: "1"
letter: "s"
url: "/docs/linux/man/1-spice-client/"
description: "Spice-GTK – a client-side library to access remote SPICE displays"
---

<p>Spice-GTK – a client-side library to access remote SPICE displays</p> <h2>DESCRIPTION</h2>
<p>Spice-GTK is a library allowing access to remote displays over the SPICE protocol. At the moment It's mainly used to access remote virtual machines.</p>
<p>The Spice-GTK library provides a set of command line options which can be used to tweak some SPICE-specific option.</p> <h2>URI</h2>
<p>To initiate a plain SPICE connection (the connection will be unencrypted) to hostname.example.com and port 5900, use the following URI:</p>

<pre>  spice://hostname.example.com:5900
</pre>
<p>In order to start a TLS connection, one would use:</p>

<pre>  spice+tls://hostname.example.com:5900
</pre>
<p>Note: 'spice+tls' is available since v0.35, you have to use the spice:// query string with the 'tls-port' parameter before that.</p> <h2>URI query string</h2>
<p>spice URI accepts query string. Several parameters can be specified at once if they are separated by &amp; or ;</p>

<pre>  spice://hostname.example.com?port=5900;tls-port=5901
</pre>
<p>When using 'tls-port', it's recommended to not specify any non-TLS port. If you give both 'port' and 'tls-port', make sure you use the --spice-secure-channels options to indicate which channels must be secure. Otherwise, Spice-GTK first attempts a connection to the non-TLS port, and then try to use the TLS port. This means a man-in-the-middle could force the whole SPICE session to go in clear text regardless of the TLS settings of the SPICE server.</p>
<p>Other valid URI parameters are 'username' and 'password'. Be careful that passing a password through a SPICE URI might cause the password to be visible by any local user through 'ps'.</p> <h2>OPTIONS</h2>
<p>The following options are accepted when running a SPICE client which makes use of the default Spice-GTK options:</p>
<dl> 
<dt>--spice-secure-channels=&lt;main,display,inputs,...,all&gt;</dt> 
<dd>Force the specified channels to be secured <p>This instructs the SPICE client that it must use a TLS connection for these channels. If the server only offers non-TLS connections for these channels, the client will not use these. If the special value &quot;all&quot; is used, this indicates that all SPICE channels must be encrypted.</p> <p>The current SPICE channels are: main, display, inputs, cursor, playback, record, smartcard, usbredir.</p> </dd> 
<dt>--spice-disable-effects=&lt;wallpaper,font-smooth,animation,all&gt;</dt> 
<dd>Disable guest display effects <p>This tells the SPICE client that it should attempt to disable some guest features in order to lower bandwidth usage. This requires guest support, usually through a SPICE agent. This is currently only supported on Windows guests.</p> <p>&quot;wallpaper&quot; will disable the guest wallpaper, &quot;font-smooth&quot; will disable font antialiasing, &quot;animation&quot; will try to disable some of the desktop environment animations. &quot;all&quot; will attempt to disable everything which can be disabled.</p> </dd> 
<dt>--spice-color-depth=&lt;16,32&gt;</dt> 
<dd>Guest display color depth - DEPRECATED <p>This tells the SPICE client that it should attempt to force the guest OS color depth. A lower color depth should lower bandwith usage. This requires guest support, usually through a SPICE agent. This is currently only supported on Windows 7 and older guests.</p> </dd> 
<dt>--spice-ca-file=&lt;file&gt;</dt> 
<dd>Truststore file for secure connections <p>This option is used to specify a .crt file containing the CA certificate with which the SPICE server TLS certificates are signed. This is useful when using self-signed TLS certificates rather than certificates signed by an official CA.</p> </dd> 
<dt>--spice-host-subject=&lt;host-subject&gt;</dt> 
<dd>Subject of the host certificate (field=value pairs separated by commas) <p>When using self-signed certificates, or when the guest is migrated between different hosts, the subject/altSubject of the TLS certificate the SPICE server will provide will not necessarily match the hostname we are connecting to. This option makes it possible to override the expected subject of the TLS certificate.</p> <p>The subject must correspond to the &quot;Subject:&quot; line returned by: <br/> openssl x509 -noout -text -in server-cert.pem</p> </dd> 
<dt>--spice-debug</dt> 
<dd>Enable Spice-GTK debugging. This can also be toggled on with the SPICE_DEBUG environment variable, or using G_MESSAGES_DEBUG=all</dd> 
<dt>--spice-disable-audio</dt> 
<dd>Disable audio support</dd> 
<dt>--spice-disable-usbredir</dt> 
<dd>Disable USB redirection support</dd> 
<dt>--spice-usbredir-auto-redirect-filter=&lt;filter-string&gt;</dt> 
<dd>Filter selecting USB devices to be auto-redirected when plugged in <p>This filter specifies which USB devices should be automatically redirected when they are plugged in during the lifetime of a SPICE session.</p> <p>A rule has the form of: &quot;class,vendor,product,version,allow&quot;</p> <p>-1 can be used instead of class, vendor, product or version in order to accept any value. Several rules can be concatenated with '|': &quot;rule1|rule2|rule3&quot;</p> </dd> 
<dt>--spice-usbredir-redirect-on-connect=&lt;filter-string&gt;</dt> 
<dd>Filter selecting USB devices to redirect on connect <p>This filter specifies which USB devices should be automatically redirected when a SPICE connection to a remote display has been established.</p> </dd> 
<dt>--spice-gtk-version</dt> 
<dd>Display Spice-GTK version information</dd> 
<dt>--spice-smartcard</dt> 
<dd>Enable smartcard support</dd> 
<dt>--spice-smartcard-db=&lt;certificate-db&gt;</dt> 
<dd>Path to the local certificate database to use for software smartcard certificates <p>This option is only useful for testing purpose. Instead of having a hardware smartcard reader, and a physical smartcard, you can specify a file containing 3 certificates which will be used to emulate a smartcard in software. See &quot;http://www.spice-space.org/page/SmartcardUsage#Using_a_software_smartcard&quot; for more details about how to generate these certificates.</p> </dd> 
<dt>--spice-smartcard-certificates=&lt;certificates&gt;</dt> 
<dd>Certificates to use for software smartcards (field=values separated by commas) <p>This option is only useful for testing purpose. This allows to specify which certificates from the certificate database specified with --spice-smartcard-db should be used for smartcard emulation.</p> </dd> 
<dt>--spice-cache-size=&lt;bytes&gt;</dt> 
<dd>Image cache size - DEPRECATED <p>This option should only be used for testing/debugging.</p> </dd> 
<dt>--spice-glz-window-size=&lt;bytes&gt;</dt> 
<dd>Glz compression history size - DEPRECATED <p>This option should only be used for testing/debugging.</p> </dd>
</dl> <h2>BUGS</h2>
<p>Report bugs to the mailing list &quot;http://lists.freedesktop.org/mailman/listinfo/spice-devel&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2011, 2014 Red Hat, Inc., and various contributors. This is free software. You may redistribute copies of it under the terms of the GNU Lesser General Public License &quot;https://www.gnu.org/licenses/old-licenses/lgpl-2.1.html&quot;. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>&quot;<a href="/docs/linux/man/1-virt-viewer/">virt-viewer</a>(1)&quot;, the project website &quot;http://spice-space.org&quot;</p>
