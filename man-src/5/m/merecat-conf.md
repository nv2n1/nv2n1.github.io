---
title: "merecat.conf(5)"
name: "merecat-conf"
section: "5"
letter: "m"
url: "/docs/linux/man/5-merecat-conf/"
description: "merecat.conf – merecat httpd configuration file"
---

<p><code>merecat.conf</code> – merecat httpd configuration file</p> <h2>INTRODUCTION</h2>
<p>When <code>merecat</code> starts up it looks for its configuration file, /etc/merecat.conf. This manual page documents the settings available, which allows for more advanced setups. For simpler use-cases, however, you may not need a <code>merecat.conf</code> since the server runs fine with only command line parameters.</p> <h2>DESCRIPTION</h2>
<p>The syntax of the config file is UNIX style <code>key = value</code>, separated by whitespace. The “#” character marks the start of a comment to end of line. The \ character can be used as an escape character.</p>
<p><i>Note:</i> changes to the configuration file are require a restart of <code>merecat</code>, unlike many other UNIX daemons <code>SIGHUP</code> does not reload the .conf file.</p> <h3>Configuration Directives</h3>
<dl> 
<dt><code>charset =</code> &quot;<var>STRING</var>&quot;</dt> 
<dd>Character set to use with text MIME types, default &quot;UTF-8&quot;. If the default unicode charset causes trouble, try &quot;iso-8859-1&quot;.</dd> 
<dt><code>check-referer =</code> <var>&lt;true</var> | <var>false&gt;</var></dt> 
<dd>Enable check for external sites referencing material on your web server. For more information on referrers, see merecat(8). Disabled by default.</dd> 
<dt><code>check-symlinks =</code> <var>&lt;true</var> | <var>false&gt;</var></dt> 
<dd>For increased security, set this to true. Unless running chrooted in which case this is not really necessary. Disabled by default.</dd> 
<dt><code>chroot =</code> <var>&lt;true</var> | <var>false&gt;</var></dt> 
<dd>Change web server root to <var>WEBDIR</var>, or the current directory, if no <var>WEBDIR</var> is given as argument. Chrooting is a security measure and means that <code>merecat.conf</code> cannot access files outside it, unless files are bind mounted, or similar into the chroot. Disabled by default.</dd> 
<dt><code>compression-level =</code> <var>-1..9</var></dt> 
<dd>Control the compression level of the built-in Apache-like mod_deflate. The default value is -1, which gives a reasonable compromize between speed and compression. To disable compression set this to <var>0</var> and to get maximum compression, <var>9</var>. <p>The default setting, <var>-1</var>, means all &quot;text/*&quot; MIME type files, larger than 256 bytes, are compressed before sending to the client.</p> </dd> 
<dt><code>directory =</code> <var>DIR</var></dt> 
<dd>If no WEBDIR is given on the command line this option can be used to change the web server document root. Defaults to the current directory. When chrooting this is the root directory, see the <code>data-directory</code> directive for more help.</dd> 
<dt><code>data-directory =</code> <var>DIR</var></dt> 
<dd>This setting is only relevant when chrooting, it adjusts the web server document root relative to the <code>directory</code> directive.</dd> 
<dt><code>global-passwd =</code> <var>&lt;true</var> | <var>false&gt;</var></dt> 
<dd>Set this to true to protect the entire directory tree with a single .htpasswd and/or .htaccess file. When unset, which is the default, <code>merecat.conf</code> looks for a local .htpasswd and .htaccess file, or serves the file without password.</dd> 
<dt><code>hostname =</code> <var>HOSTNAME</var></dt> 
<dd>The hostname to bind to when multihoming. For more details on this, see below discussion.</dd> 
<dt><code>list-dotfiles =</code> <var>&lt;true</var> | <var>false&gt;</var></dt> 
<dd>If dotfiles should be skipped in directory listings. Disabled by default.</dd> 
<dt><code>local-pattern =</code> &quot;<var>PATTERN</var>&quot;</dt> 
<dd>Used with <code>check-referer</code>, see merecat(8) for more details.</dd> 
<dt><code>max-age =</code> <var>SEC</var></dt> 
<dd>Controls the global max-age setting, in seconds, set in the HTTP/1.1 &quot;<var>Cache-Control: max-age</var>&quot; header, returned with all responses. The default setting is disabled since v2.32 and the user is recommended to use per-resource cache control. See the server location directive for details.</dd> 
<dt><code>port =</code> <var>PORT</var></dt> 
<dd>The web server Internet port to listen to, defaults to 80, or 443 when HTTPS is enabled. See the <code>ssl</code> section below for more on configuring an HTTPS server.</dd> 
<dt><code>url-pattern =</code> &quot;<var>PATTERN</var>&quot;</dt> 
<dd>Used with <code>check-referer</code>, see merecat(8) for more details.</dd> 
<dt><code>username =</code> &quot;<var>NAME</var>&quot;</dt> 
<dd>Set username to drop privileges to after startup. Defaults to &quot;nobody&quot; which usually is defined on all UNIX systems.</dd> 
<dt><code>virtual-host =</code> <var>&lt;true</var> | <var>false&gt;</var></dt> 
<dd>Enable virtual hosting, disabled by default. For more information on this, see merecat(8).</dd> 
<dt><code>user-agent-deny =</code> &quot;<var>PATTERN</var>&quot;</dt> 
<dd>Wildcard pattern to deny access to illicit hammering bots. When set a matching user-agent will receive a 403 for all its requests. Use for instance &quot;**SemrushBot**&quot; or &quot;**SemrushBot**|**MJ12Bot**|**DotBot**&quot; to match multiple user-agents. <p>The default is disabled, i.e. all user-agents are allowed.</p> </dd> 
<dt><code>cgi</code> &quot;<var>PATTERN</var>&quot; <code>{</code></dt> 
<dd>Wildcard pattern for CGI programs, for instance &quot;**.cgi&quot; or &quot;**.cgi|/cgi-bin/*&quot;. See the dedicated CGI section in merecat(8) for more on this.  <dl> 
<dt><code>enabled =</code> <var>&lt;true</var> | <var>false&gt;</var></dt> 
<dd>The CGI module is disabled by default.</dd> 
<dt><code>limit =</code> <var>NUM</var></dt> 
<dd>Maximum number of allowed simultaneous CGI programs. Default 1.</dd> 
<dt><code>setenv =</code> <var>{ NAME=value</var>, <var>... }</var></dt> 
<dd>List of environment variables to pass to all CGI programs. Use this to inject custom variables that CGI scripts can read from their environment. Example: <pre>setenv = { &quot;MY_VAR=hello&quot;, &quot;APP_ENV=production&quot; }</pre> </dd> </dl> <p><b>Environment variables:</b> Merecat scrubs the process environment before forking CGI children for security reasons. Environment variables set in the shell or via systemd <code>EnvironmentFile</code> are therefore not visible to CGI programs.</p> <p>Use the <code>setenv</code> option to pass custom variables directly, or use a wrapper script for more complex needs:</p> <pre>#!/bin/sh
export GIT_PROJECT_ROOT=/srv/repos
export GIT_HTTP_EXPORT_ALL=1
exec /usr/lib/git-core/git-http-backend</pre> <p>Install the wrapper as the CGI entry point instead of the program itself.</p> </dd> 
<dt><code>}</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>php</code> &quot;<var>PATTERN</var>&quot; <code>{</code></dt> 
<dd>Wildcard pattern for PHP scripts, for instance &quot;**.php*&quot; or &quot;**.php5*|**.php4*|**.php*&quot;. Notice the trailing <code>*</code>, it is very important otherwise any HTTP GET request with arguments will fail.  <dl> 
<dt><code>enabled =</code> <var>&lt;true</var> | <var>false&gt;</var></dt> 
<dd>The PHP module is disabled by default.</dd> 
<dt><code>cgi-path =</code> &quot;/path/to/php-cgi&quot;</dt> 
<dd>Default is &quot;/usr/bin/php-cgi&quot;</dd> </dl> </dd> 
<dt><code>}</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>ssi</code> &quot;<var>PATTERN</var>&quot; <code>{</code></dt> 
<dd>Wildcard pattern for triggering SSI, for instance &quot;**.shtml&quot; or &quot;**.shtml|**.stm|**.shtm&quot;.  <dl> 
<dt><code>enabled =</code> <var>&lt;true</var> | <var>false&gt;</var></dt> 
<dd>The SSI module is disabled by default.</dd> 
<dt><code>cgi-path =</code> &quot;/path/to/ssi&quot;</dt> 
<dd>Default is &quot;cgi-bin/ssi&quot;. See ssi(8) for more information.</dd> 
<dt><code>silent =</code> <var>&lt;true</var> | <var>false&gt;</var></dt> 
<dd>This setting can be used to silence “[an error occurred while processing the directive]”, shown when an error occurrs during SSI processing. Default disabled (false).</dd> </dl> </dd> 
<dt><code>}</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>ssl</code> <code>{</code></dt> 
<dd> <dl> 
<dt><code>protocol =</code> &quot;<var>PROTOCOL</var>&quot;</dt> 
<dd>Minimum SSL/TLS protocol level to enable. Can be one of: <var>SSLv3, TLSv1, TLSv1.1, TLSv1.2, TLSv1.3</var>. The default minimum protocol is <var>TLSv1.1</var>. Note, some (Linux) distributions have <var>SSLv3</var> disabled by default in their OpenSSL packages.</dd> 
<dt><code>ciphers =</code> &quot;<var>CIPHERS</var>&quot;</dt> 
<dd>The preferred list of ciphers the server supports. For a list of available ciphers, see the ciphers(1) man page. The default covers both TLSv1.3 (new ciphersuite) and older cipher list: <pre>TLS_AES_256_GCM_SHA384:TLS_CHACHA20_POLY1305_SHA256:TLS_AES_128_GCM_SHA256: \
HIGH:!aNULL:!kRSA:!PSK:!SRP:!MD5:!RC4:!DHE-RSA-CAMELLIA256-SHA:             \
!DHE-RSA-CAMELLIA128-SHA:!ECDHE-RSA-CHACHA20-POLY1305:                      \
!DHE-RSA-CHACHA20-POLY1305:!DHE-RSA-AES256-CCM8:!DHE-RSA-AES256-CCM:        \
!DHE-RSA-AES128-CCM8:!DHE-RSA-AES128-CCM</pre>  </dd> 
<dt><code>certfile =</code> <var>/path/to/cert.pem</var></dt> 
<dd>Public part of HTTPS certificate, optionally with full certificate chain. E.g., <code>fullchain.pem</code> if you use Let's Encrypt. Only PEM format is supported.</dd> 
<dt><code>keyfile =</code> <var>/path/to/key.pem</var></dt> 
<dd>Private key of HTTPS certificate, e.g., <code>privkey.pem</code> if you use Let's Encrypt. Only PEM format is supported. <p><b>Note:</b> This file must be kept private and should not be in the WEBROOT directory.</p> </dd> 
<dt><code>dhfile =</code> <var>/path/th/dhparam.pem</var></dt> 
<dd>Optional Diffie-Hellman parameters. Not secret, unlike the <code>keyfile</code> the <code>dhfile</code> can be published online, if necessary. Create one like this: <pre>openssl dhparam -out dhparam.pem 2048</pre> </dd> </dl> </dd> 
<dt><code>}</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>server</code> <var>name</var> <code>{</code></dt> 
<dd> <dl> 
<dt><code>port =</code> <var>PORT</var></dt> 
<dd>Server port to listen to.</dd> 
<dt><code>ssl</code> <code>{</code> <var>...</var> <code>}</code></dt> 
<dd>Same as the global settings, above, only for this server.</dd> 
<dt><code>location</code> &quot;<var>PATTERN</var>&quot; {</dt> 
<dd> <dl> 
<dt><code>path =</code> <var>path/to/rewrite</var></dt> 
<dd>If a server location directive is found it has precedence over any <code>redirect</code> or virtual host. It is primarily used to rewrite, or redirect, requests inside the current server context. <p>E.g., for handling <code>certbot</code> HTTP-01 renewal, use this in the port 80 server context. Any other path will be redirected to HTTPS, using the below <code>redirect</code> directive:</p>  <pre>location &quot;/.well-known/acme-challenge/**&quot; {
    path = &quot;letsencrypt/.well-known/acme-challenge/&quot;
}</pre> </dd> </dl> </dd> 
<dt><code>redirect</code> &quot;<var>PATTERN</var>&quot; {</dt> 
<dd> <dl> 
<dt><code>code =</code> <var>CODE</var></dt> 
<dd>HTTP redirect code to use, default: 301. Supported codes are: 301, 302, 303, 307.</dd> 
<dt><code>location =</code> &quot;<var>proto://$host:port$request_uri$args</var>&quot;</dt> 
<dd>Location to return for redirect, e.g. to redirect all request for HTTP to HTTPS for the same (virtual) host:  <pre>redirect &quot;/**&quot; {
    code = 301
    location = &quot;https://$host$request_uri$args&quot;
}</pre> </dd> </dl> </dd> 
<dt><code>}</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>proxy-pass</code> &quot;<var>PATTERN</var>&quot; {</dt> 
<dd> <dl> 
<dt><code>host =</code> &quot;<var>HOSTNAME</var>&quot;</dt> 
<dd>Optional. Only forward requests whose <code>Host:</code> header matches this hostname. Use this with multihoming (<code>virtual-host = true</code>) to route different virtual hosts to different backends on the same port. For example, to proxy only requests for &quot;git.example.com&quot;: <pre>proxy-pass &quot;/**&quot; {
    host    = &quot;git.example.com&quot;
    backend = &quot;http://localhost:3000&quot;
}</pre> <p>When omitted, the rule applies regardless of the <code>Host:</code> header.</p> </dd> 
<dt><code>backend =</code> &quot;<var>http://HOST:PORT[/PATH]</var>&quot;</dt> 
<dd>Forward matching requests to the given HTTP backend server, acting as a reverse proxy. This is similar to the <code>proxy_pass</code> directive in nginx, and is the primary way to front local application servers (Node.js, Python, Go, etc.) with Merecat. <p>The backend hostname is resolved at startup to avoid blocking DNS lookups during request handling. Only HTTP backends are supported (not HTTPS).</p>  <pre>proxy-pass &quot;/api/**&quot; {
    backend = &quot;http://localhost:3000&quot;
}</pre> <p>The following headers are added to every forwarded request:</p> <dl> 
<dt><code>X-Forwarded-For</code></dt> 
<dd>Client IP address (or the value already in <code>X-Forwarded-For</code> if the client is itself a proxy).</dd> 
<dt><code>X-Real-IP</code></dt> 
<dd>Client IP address.</dd> 
<dt><code>X-Forwarded-Proto</code></dt> 
<dd>&quot;http&quot; or &quot;https&quot;, depending on whether the client connected over a plain or TLS connection.</dd> </dl> <p>When the backend <code>URL</code> includes a path component, the matched URL prefix is stripped before forwarding and replaced with the backend path. For example, with:</p>  <pre>proxy-pass &quot;/api/**&quot; {
    backend = &quot;http://localhost:3000/v2&quot;
}</pre> <p>a client request for &quot;/api/users/42&quot; is forwarded as &quot;GET /v2/users/42&quot; to the backend. If the backend URL has no path (or only &quot;/&quot;) the original request URI is forwarded unchanged.</p>  </dd> 
<dt><code>proxy-redirect =</code> &quot;<var>FROM TO</var>&quot;</dt> 
<dd>Optional. Rewrite <code>Location:</code> and <code>Refresh:</code> response headers returned by the backend. Both <var>FROM</var> and <var>TO</var> are literal URL prefixes separated by a space. Any response header value that starts with <var>FROM</var> is rewritten so that prefix becomes <var>TO</var>. This is useful when a backend returns absolute redirects using its own path prefix and the frontend exposes it under a different prefix. <p>For example, if the backend at &quot;http://localhost:6419&quot; redirects to &quot;http://localhost:6419/grip/&quot; but the frontend exposes the app under &quot;/grip/&quot;, add:</p> <pre>proxy-pass &quot;/grip/**&quot; {
    backend        = &quot;http://localhost:6419/&quot;
    proxy-redirect = &quot;http://localhost:6419 http://localhost&quot;
}</pre> <p>Merecat then rewrites &quot;Location: http://localhost:6419/grip/&quot; to &quot;Location: http://localhost/grip/&quot;.</p> <p>Up to <var>8</var> proxy-pass rules may be configured per server.</p> </dd> </dl> </dd> 
<dt><code>}</code></dt> <dd style="width: auto;"> </dd> </dl> </dd> 
<dt><code>}</code></dt> <dd style="width: auto;"> </dd>
</dl> <h2>SEE ALSO</h2>
<p>merecat(8)</p> <h2>AUTHORS</h2><p>Jef Poskanzer ⟨jef@mail.acme.com⟩ wrote the famous <code>thttpd</code> which <code>merecat.conf</code> is based on. <br/> Joachim Wiberg ⟨troglobit@gmail.com⟩ added the .conf file parser and this man page.</p>
