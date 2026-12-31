---
title: "nnrpd(8)"
name: "nnrpd"
section: "8"
letter: "n"
url: "/docs/linux/man/8-nnrpd/"
description: "nnrpd – NNTP server for reader clients"
---

<p>nnrpd – NNTP server for reader clients</p> <h2>SYNOPSIS</h2>
<pre><code>nnrpd [-BDfnoSt] [-4 address] [-6 address] [-b address] [-c configfile] [-i initial] [-I instance] [-p port] [-P prefork] [-r reason] [-s padding]</code></pre><h2>DESCRIPTION</h2>
<p><b>nnrpd</b> is an NNTP server for newsreaders. It accepts commands on its standard input and responds on its standard output. It is normally invoked by <a href="/docs/linux/man/8-innd/">innd</a>(8) with those descriptors attached to a remote client connection. <b>nnrpd</b> also supports running as a standalone daemon.</p>
<p>Unlike <a href="/docs/linux/man/8-innd/">innd</a>(8), <b>nnrpd</b> supports all NNTP commands for user-oriented reading and posting. <b>nnrpd</b> uses the <i>readers.conf</i> file to control who is authorized to access the Usenet database.</p>
<p>On exit, <b>nnrpd</b> will report usage statistics through <a href="/docs/linux/man/3-syslog/">syslog</a>(3).</p>
<p><b>nnrpd</b> is run from <b>innd</b> (the default) or from inetd(8), <a href="/docs/linux/man/8-xinetd/">xinetd</a>(8), or some equivalent. As often as not, it is also run as a daemon, with the <b>-D</b> option, to provide TLS support on a dedicated port.</p>
<p><b>nnrpd</b> only reads config files (<i>readers.conf</i>, <i>inn.conf</i> and <i>inn-secrets.conf</i>) when it is spawned. You can therefore never change the behaviour of a client that's already connected. As a new <b>nnrpd</b> process is spawned for every connection, any changes to these configuration files will be immediately effective for all new connections. There's only one exception: when <b>nnrpd</b> is run as a daemon with the <b>-D</b> option, any configuration changes in <i>inn.conf</i> won't take effect until <b>nnrpd</b> is restarted.</p>
<p>The <i>inn.conf</i> setting <i>nnrpdflags</i> can be used to pass any of the options below to instances of <b>nnrpd</b> that are spawned directly from <b>innd</b>. Many options only make sense when <b>-D</b> is used, so these options should not be used with <i>nnrpdflags</i>. See also the discussion of <i>nnrpdflags</i> in <a href="/docs/linux/man/5-inn-conf/">inn.conf</a>(5).</p>
<p>When <i>nnrpdloadlimit</i> in <i>inn.conf</i> is not &quot;0&quot;, it will also reject connections if the load average is greater than that value (typically &quot;16&quot;). <b>nnrpd</b> can also prevent high-volume posters from abusing your resources. See the discussion of exponential backoff in <a href="/docs/linux/man/5-inn-conf/">inn.conf</a>(5).</p>
<p><b>nnrpd</b> injects articles into the local server running <b>innd</b> through a UNIX domain socket, or an INET domain socket if not supported. If another server should be used for injection, you can set it with the <i>nnrpdposthost</i> parameter in <i>inn.conf</i>. In case authentication credentials are requested during the injection, <b>nnrpd</b> will use the <i>passwd.nntp</i> file in <i>pathetc</i>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-4</b> <i>address</i></dt> 
<dd>The <b>-4</b> parameter instructs <b>nnrpd</b> to bind to the specified IPv4 address when started as a standalone daemon using the <b>-D</b> flag. This has to be a valid IPv4 address belonging to an interface of the local host. It can also be &quot;0.0.0.0&quot;, saying to bind to all addresses (this is the default).</dd> 
<dt><b>-6</b> <i>address</i></dt> 
<dd>The <b>-6</b> parameter instructs <b>nnrpd</b> to bind to the specified IPv6 address when started as a standalone daemon using the <b>-D</b> flag. This has to be a valid IPv6 address belonging to an interface of the local host. It can also be &quot;::0&quot;, saying to bind to all IPv6 addresses. <p>By default, <b>nnrpd</b> in daemon mode listens to both IPv4 and IPv6 addresses. With this option, it will listen only to the specified IPv6 addresses. On some systems however, a value of &quot;::0&quot; will cause it to listen to all IPv4 addresses as well.</p> </dd> 
<dt><b>-b</b> <i>address</i></dt> 
<dd>Similar to the <b>-4</b> flag. <b>-b</b> is kept for backward compatibility.</dd> 
<dt><b>-B</b></dt> 
<dd>If specified, <b>nnrpd</b> will report login attempts to blocklistd(8) for automatic blocking after a number of failed attempts. To use this flag, the blocklist library must have been found at configure time, or <b>--with-blocklist</b> specified at configure time. For more information, see &quot;BLOCKLISTD SUPPORT&quot; below.</dd> 
<dt><b>-c</b> <i>configfile</i></dt> 
<dd>By default, <b>nnrpd</b> reads the <i>readers.conf</i> configuration file to determine how to authenticate connections. The <b>-c</b> flag specifies an alternate file for this purpose. If the file name isn't fully qualified, it is taken to be relative to <i>pathetc</i> in <i>inn.conf</i>. (This is useful to have several instances of <b>nnrpd</b> running on different ports or IP addresses with different settings.)</dd> 
<dt><b>-D</b></dt> 
<dd>If specified, this parameter causes <b>nnrpd</b> to operate as a daemon. That is, it detaches itself and runs in the background, forking a process for every connection. By default, <b>nnrpd</b> listens on the NNTP port (119), so either <a href="/docs/linux/man/8-innd/">innd</a>(8) has to be started on another port or the <b>-p</b> parameter used. Note that with this parameter, <b>nnrpd</b> continues running until killed. This means that it reads <i>inn.conf</i> once on startup and never again until restarted. <b>nnrpd</b> should therefore be restarted if <i>inn.conf</i> is changed. <p>When started in daemon mode, <b>nnrpd</b> will write its PID into a file in the <i>pathrun</i> directory. The file will be named <i>nnrpd.pid</i> if <b>nnrpd</b> listens on port 119 (default), or <i>nnrpd-%d.pid</i>, where &quot;%d&quot; is replaced with the port that <b>nnrpd</b> is configured to listen on (<b>-p</b> option is given and its argument is not &quot;119&quot;).</p> <p>You may also want to use <b>-s</b> when running <b>nnrpd</b> as a daemon.</p> </dd> 
<dt><b>-f</b></dt> 
<dd>If specified, <b>nnrpd</b> does not detach itself and runs in the foreground when started as a standalone daemon using the <b>-D</b> flag.</dd> 
<dt><b>-i</b> <i>initial</i></dt> 
<dd>Specify an initial command to <b>nnrpd</b>. When used, <i>initial</i> is taken as if it were the first command received by <b>nnrpd</b>. After having responded, <b>nnrpd</b> will close the connection.</dd> 
<dt><b>-I</b> <i>instance</i></dt> 
<dd>If specified, <i>instance</i> is used as an additional static portion within Message-IDs generated by <b>nnrpd</b>, when <i>virtualhost</i> is set in access groups in <i>readers.conf</i>; typically this option would be used where a cluster of machines exist with the same virtual hostname and must be disambiguated during posts.</dd> 
<dt><b>-n</b></dt> 
<dd>The <b>-n</b> flag turns off resolution of IP addresses to names. If you only use IP-based restrictions in <i>readers.conf</i> and can handle IP addresses in your logs, using this flag may result in some additional speed.</dd> 
<dt><b>-o</b></dt> 
<dd>The <b>-o</b> flag causes all articles to be spooled instead of sending them to <a href="/docs/linux/man/8-innd/">innd</a>(8). <b>rnews</b> with the <b>-U</b> flag should be invoked from cron on a regular basis to take care of these articles. This flag is useful if <b>innd</b> is accepting articles and <b>nnrpd</b> is started standalone or using inetd(8).</dd> 
<dt><b>-p</b> <i>port</i></dt> 
<dd>The <b>-p</b> parameter instructs <b>nnrpd</b> to listen on <i>port</i> when started as a standalone daemon using the <b>-D</b> flag.</dd> 
<dt><b>-P</b> <i>prefork</i></dt> 
<dd>The <b>-P</b> parameter instructs <b>nnrpd</b> to prefork <i>prefork</i> children awaiting connections when started as a standalone daemon using the <b>-D</b> flag.</dd> 
<dt><b>-r</b> <i>reason</i></dt> 
<dd>If the <b>-r</b> flag is used, then <b>nnrpd</b> will reject the incoming connection giving <i>reason</i> as the text. This flag is used by <a href="/docs/linux/man/8-innd/">innd</a>(8) when it is paused or throttled. <i>reason</i> should be encoded in UTF-8.</dd> 
<dt><b>-s</b> <i>padding</i></dt> 
<dd>As each command is received from a client, <b>nnrpd</b> tries to change its &quot;argv&quot; array containing the process title so that commands like <a href="/docs/linux/man/1-ps/">ps</a>(1) will print out the hostname of the connected client and the command being executed. To get a full display, the <b>-s</b> flag may be used with a long string as its argument, which will be overwritten when <b>nnrpd</b> changes its title. <p>When <b>innd</b> spawns <b>nnrpd</b>, this flag is used with an argument made of 48 spaces.</p> </dd> 
<dt><b>-S</b></dt> 
<dd>If specified, <b>nnrpd</b> will start a negotiation for a TLS session as soon as connected. To use this flag, the OpenSSL SSL and crypto libraries must have been found at configure time, or <b>--with-openssl</b> specified at configure time. For more information on running <b>nnrpd</b> with TLS support, see &quot;TLS SUPPORT&quot;.</dd> 
<dt><b>-t</b></dt> 
<dd>If the <b>-t</b> flag is used, then all client commands and initial responses will be traced by reporting them in syslog. This flag is set by <a href="/docs/linux/man/8-innd/">innd</a>(8) under the control of the <a href="/docs/linux/man/8-ctlinnd/">ctlinnd</a>(8) &quot;trace&quot; command, and is toggled upon receipt of a SIGHUP; see <a href="/docs/linux/man/2-signal/">signal</a>(2).</dd>
</dl> <h2>TLS SUPPORT</h2>
<p>If INN is built with <b>--with-openssl</b> or if the OpenSSL SSL and crypto libraries are found at configure time, <b>nnrpd</b> will support news reading over TLS (also known as SSL). For clients that use the STARTTLS command, no special configuration is needed beyond creating a TLS/SSL certificate for the server. You should do this in exactly the same way that you would generate a certificate for a web server.</p>
<p>If you're happy with a self-signed certificate (which will generate warnings with some news reader clients), you can create and install one in the default path by running &quot;make cert&quot; after &quot;make install&quot; when installing INN, or by running the following commands:</p>

<pre>    umask 077
    openssl req -new -x509 -nodes -out &lt;pathetc&gt;/cert.pem \
        -days 366 -keyout &lt;pathetc&gt;/key.pem
    chown news:news &lt;pathetc&gt;/cert.pem
    chmod 640 &lt;pathetc&gt;/cert.pem
    chown news:news &lt;pathetc&gt;/key.pem
    chmod 600 &lt;pathetc&gt;/key.pem
</pre>
<p>Replace the paths with something appropriate to your INN installation. This will create a self-signed certificate that will expire in a year. The <b>openssl</b> program will ask you a variety of questions about your organization. Enter the fully qualified domain name of your news service (either the server canonical name or a dedicated alias for the news service) as the name the certificate is for.</p>
<p>You then have to set these <i>inn.conf</i> parameters with the right paths:</p>

<pre>    tlscapath:      &lt;pathetc&gt;
    tlscertfile:    &lt;pathetc&gt;/cert.pem
    tlskeyfile:     &lt;pathetc&gt;/key.pem
</pre>
<p>If you want to use a complete certificate chain, you can directly put it in <i>tlscertfile</i> (like Apache's <i>SSLCertificateFile</i> directive). Alternately, you can put a single certificate in <i>tlscertfile</i> and use <i>tlscafile</i> for additional certificates needed to complete the chain, like a separate authority root certificate.</p>
<p>More concretely, when using Let's Encrypt certificates, Certbot's files can be installed as follows:</p>

<pre>    tlscapath:      /etc/letsencrypt/live/news.server.com
    tlscertfile:    /etc/letsencrypt/live/news.server.com/fullchain.pem
    tlskeyfile:     /etc/letsencrypt/live/news.server.com/privkey.pem
</pre>
<p>or:</p>

<pre>    tlscapath:      /etc/letsencrypt/live/news.server.com
    tlscafile:      /etc/letsencrypt/live/news.server.com/chain.pem
    tlscertfile:    /etc/letsencrypt/live/news.server.com/cert.pem
    tlskeyfile:     /etc/letsencrypt/live/news.server.com/privkey.pem
</pre>
<p>Make sure that the permission rights are properly set so that the news user or the news group can read these directories and files (typically, he should access <i>/etc/letsencrypt/live/news.server.com</i> and <i>/etc/letsencrypt/archive/news.server.com</i> where the real keys are located, and the private key should not be world-readable).</p>
<p>If you prefer to point to files outside the directory of Let's Encrypt, you may add a post-renewal hook for Let's Encrypt to copy the generated files to another location, and give them the expected rights.</p>
<p>There are two common ways for a news client to negotiate a TLS connection: either via the use of a dedicated port (usually 563) on which TLS is immediately negotiated upon connection, or via the now discouraged way (per RFC 8143) to use the STARTTLS command on the usual NNTP port (119) to dynamically upgrade from unencrypted to TLS-protected traffic during an NNTP session. <b>innd</b> does not, however, know how to listen for connections to that separate port (563). You will therefore need to arrange for <b>nnrpd</b> to listen on that port through some other means. This can be done with the <b>-D</b> flag along with &quot;-p 563&quot; and put into your init scripts:</p>

<pre>    su news -s /bin/sh -c '&lt;pathbin&gt;/nnrpd -D -p 563 -S'
</pre>
<p>but the easiest way is probably to add a line like:</p>

<pre>    nntps stream tcp nowait news &lt;pathbin&gt;/nnrpd nnrpd -S
</pre>
<p>to <i>/etc/inetd.conf</i> or the equivalent on your system and let <b>inetd</b> run <b>nnrpd</b>. (Change the path to <b>nnrpd</b> to match your installation.) You may need to replace &quot;nntps&quot; with &quot;563&quot; if &quot;nntps&quot; isn't defined in <i>/etc/services</i> on your system. You may also want to use the lowercase <b>-s</b> flag with a long string as its argument to see more information about incoming connections in <a href="/docs/linux/man/1-ps/">ps</a>(1) output.</p>
<p>Optionally, you may set the <i>tlsciphers</i>, <i>tlsciphers13</i>, <i>tlscompression</i>, <i>tlseccurve</i>, <i>tlspreferserverciphers</i>, and <i>tlsprotocols</i> parameters in <i>inn.conf</i> to fine-tune the behaviour of the TLS/SSL negotiation whenever a new attack on the TLS protocol or some supported cipher suite is discovered.</p> <h2>BLOCKLISTD SUPPORT</h2>
<p>blocklistd(8) is a FreeBSD/NetBSD daemon for preventing brute force attacks by blocking attackers after a number of failed login attempts. When <b>nnrpd</b> is built with blocklistd support, it will report login attempts to the blocklistd daemon for potential blocking.</p>
<p>Adding the configuration below to <i>/etc/blocklistd.conf</i> under the &quot;[local]&quot; section, assuming <b>nnrpd</b> is listening on port 563, would lead to attackers being blocked for 10 minutes after 5 failed login attempts.</p>

<pre>    # adr/mask:port type    proto owner name nfail disable
    563             stream  *     *     *    5     10m
</pre>
<p>See the blocklistd(8) documentation for more information.</p> <h2>PROTOCOL DIFFERENCES</h2>
<p><b>nnrpd</b> implements the NNTP commands defined in RFC 3977 (NNTP), RFC 4642 updated by RFC 8143 (TLS/NNTP), RFC 4643 (NNTP authentication), RFC 6048 (NNTP LIST additions) and RFC 8054 (NNTP compression) with the following differences:</p>
<dl> 
<dt>1.</dt> 
<dd>The XGTITLE [<i>wildmat</i>] command is provided. This extension is used by ANU-News and documented in RFC 2980. It returns a &quot;282&quot; reply code, followed by a one-line description of all newsgroups that match the pattern. The default is the current group. <p>Note that LIST NEWSGROUPS should be used instead of XGTITLE.</p> </dd> 
<dt>2.</dt> 
<dd>The XHDR <i>header</i> [<i>message-ID</i>|<i>range</i>] command is implemented. It returns a &quot;221&quot; reply code, followed by specific header fields for the specified range; the default is to return the data for the current article. See RFC 2980. <p>Note that HDR should be used instead of XHDR.</p> </dd> 
<dt>3.</dt> 
<dd>The XOVER [<i>range</i>] command is provided. It returns a &quot;224&quot; reply code, followed by the overview data for the specified range; the default is to return the data for the current article. See RFC 2980. <p>Note that OVER should be used instead of XOVER.</p> </dd> 
<dt>4.</dt> 
<dd>A new command, XPAT <i>header</i> <i>message-ID</i>|<i>range</i> <i>pattern</i> [<i>pattern</i> ...], is provided. The first argument is the case-insensitive name of the header field to be searched. The second argument is either an article range or a single message-ID, as specified in RFC 2980. The third argument is a <i>uwildmat</i>-style pattern; if there are additional arguments, they are joined together separated by a single space to form the complete pattern. This command is similar to the XHDR command. It returns a &quot;221&quot; response code, followed by the text response of all article numbers that match the pattern.</dd> 
<dt>5.</dt> 
<dd>A newsgroup name is case-sensitive for <b>nnrpd</b>.</dd> 
<dt>6.</dt> 
<dd>If IHAVE has been advertised, it will not necessarily be advertised for the entire session (contrary to section 3.4.1 of RFC 3977). <b>nnrpd</b> only advertises the IHAVE capability when it is really available.</dd> 
<dt>7.</dt> 
<dd><b>nnrpd</b> allows a wider syntax for wildmats and ranges (especially &quot;-&quot; and &quot;-<i>article-number</i>&quot;).</dd> 
<dt>8.</dt> 
<dd>When keyword generation is used, an experimental feature enabled with the <i>keywords</i> parameter in <i>inn.conf</i>, &quot;Keywords:full&quot; is advertised in LIST OVERVIEW.FMT even though overview information is computed and does not necessarily come from Keywords header fields.</dd>
</dl> <h2>HISTORY</h2>
<p>Written by Rich $alz &lt;rsalz@uunet.uu.net&gt; for InterNetNews. Overview support added by Rob Robertston &lt;rob@violet.berkeley.edu&gt; and Rich in January, 1993. Exponential backoff (for posting) added by Dave Hayes in Febuary 1998.</p> <h2>SEE ALSO</h2>
<p>blocklistd(8), <a href="/docs/linux/man/8-ctlinnd/">ctlinnd</a>(8), <a href="/docs/linux/man/8-innd/">innd</a>(8), <a href="/docs/linux/man/5-inn-conf/">inn.conf</a>(5), inn-secrets.conf(5), libinn_uwildmat(3), <a href="/docs/linux/man/5-nnrpd-track/">nnrpd.track</a>(5), <a href="/docs/linux/man/5-passwd-nntp/">passwd.nntp</a>(5), <a href="/docs/linux/man/5-readers-conf/">readers.conf</a>(5), <a href="/docs/linux/man/2-signal/">signal</a>(2).</p>
