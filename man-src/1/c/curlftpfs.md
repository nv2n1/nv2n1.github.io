---

title: "curlftpfs(1)"
name: "curlftpfs"
section: "1"
letter: "c"
url: "/docs/linux/man/1-curlftpfs/"
description: "curlftpfs – mount a ftp host as a local directory"
---

<p>curlftpfs – mount a ftp host as a local directory</p> <h2>SYNOPSIS</h2>
<pre><code>curlftpfs [options] host path</code></pre><h2>DESCRIPTION</h2>
<p>The program <b>curlftpfs</b> is a tool to mount remote ftp hosts as local directories. It connects to the <i>host</i> FTP server and maps its directory structure to the <i>path</i> directory.</p>
<p>curlftpfs is powered by libcurl for all transfer-related features. See <b><a href="/docs/linux/man/3-libcurl/">libcurl</a></b>(3) for details. The filesystem part is implemented on top of FUSE. See <b>http://fuse.sourceforge.net/</b> for details.</p> <h2>FTP OPTIONS</h2>
<dl> 
<dt><b>-h/--help</b></dt> 
<dd>Print help options.</dd> 
<dt><b>-v/--verbose</b></dt> 
<dd>Make libcurl print verbose debug output.</dd> 
<dt><b>-V/--version</b></dt> 
<dd>Print curlftpfs, libcurl and fuse versions.</dd> 
<dt><b>-o</b></dt> 
<dd>Options are specified with a <b>-o</b> flag followed by a comma separated string of options.</dd>
</dl> <dl> 
<dt><b>cacert=&lt;file&gt;</b></dt> 
<dd>(SSL) Pass a string naming a file holding one or more certificates to verify the peer with. <p>Note that option is by default set to the system path where libcurl's cacert bundle is assumed to be stored, as established at build time.</p> </dd> 
<dt><b>capath=&lt;directory&gt;</b></dt> 
<dd>(SSL) Tells curlftpfs to use the specified certificate directory to verify the peer. The certificates must be in PEM format, and the directory must have been processed using the c_rehash utility supplied with openssl. Using <b>capath</b> can allow curlftpfs to make connections much more efficiently than using <b>cacert</b> if the <b>cacert</b> file contains many CA certificates.</dd> 
<dt><b>cert=&lt;certificate&gt;</b></dt> 
<dd>(SSL) Tells curlftpfs to use the specified certificate file. The default format is &quot;PEM&quot; and can be changed with <b>cert_type</b>.</dd> 
<dt><b>cert_type=&lt;type&gt;</b></dt> 
<dd>(SSL) Tells curlftpfs what certificate type the provided certificate is in. PEM, DER and ENG are recognized types.</dd> 
<dt><b>ciphers=&lt;list of ciphers&gt;</b></dt> 
<dd>(SSL) Specifies which ciphers to use in the connection. The list must be syntactically correct, it consists of one or more cipher strings separated by colons. Commas or spaces are also acceptable separators but colons are normally used, , - and + can be used as operators. Valid examples of cipher lists include 'RC4-SHA', ´SHA1+DES', 'TLSv1' and 'DEFAULT'. The default list is normally set when you compile OpenSSL. <p>Read up on SSL cipher list details on this URL: <i>http://www.openssl.org/docs/apps/ciphers.html</i></p> </dd> 
<dt><b>codepage=&lt;name&gt;</b></dt> 
<dd>Sets the encoding the ftp server uses to encode file names.</dd> 
<dt><b>connect_timeout=&lt;seconds&gt;</b></dt> 
<dd>Maximum time in seconds that you allow the connection to the server to take. This only limits the connection phase, once curlftpfs has connected this option is of no more use.</dd> 
<dt><b>custom_list=&lt;command&gt;</b></dt> 
<dd>Command used by curlftpfs to list files. The default is &quot;LIST -a&quot; but some servers might require extra options, e.g. &quot;LIST -la&quot;.</dd> 
<dt><b>disable_eprt</b></dt> 
<dd>Tell curlftpfs to disable the use of the EPRT and LPRT commands when doing active FTP transfers. Curlftpfs will normally always first attempt to use EPRT, then LPRT before using PORT, but with this option, it will use PORT right away. EPRT and LPRT are extensions to the original FTP protocol, may not work on all servers but enable more functionality in a better way than the traditional PORT command.</dd> 
<dt><b>disable_epsv</b></dt> 
<dd>Tell curlftpfs to disable the use of the EPSV command when doing passive FTP transfers. This is the default.</dd> 
<dt><b>enable_epsv</b></dt> 
<dd>Tell curlftpfs to enable the use of the EPSV command when doing passive FTP transfers. Curlftpfs will first attempt to use EPSV before PASV.</dd> 
<dt><b>engine=&lt;name&gt;</b></dt> 
<dd>Select the OpenSSL crypto engine to use for cipher operations. Use: <br/> <b>curl --engine list</b> <br/> to print a list of build-time supported engines. Note that not all (or none) of the engines may be available at run-time.</dd> 
<dt><b>ftpfs_debug</b></dt> 
<dd>Make curlftpfs print lots of debug information. Useful only in conjunction with the <b>-d</b> option.</dd> 
<dt><b>ftp_method=&lt;method&gt;</b></dt> 
<dd>Control what method curlftpfs should use to reach a file on the server. The method argument should be one of the following alternatives:</dd>
</dl> <dl> 
<dt>multicwd</dt> 
<dd>curlftpfs does a single CWD operation for each path part in the given URL. For deep hierarchies this means very many commands. This is how RFC1738 says it should be done. This is the default but the slowest behavior.</dd> 
<dt>singlecwd</dt> 
<dd>curlftpfs does one CWD with the full target directory and then operates on the file &quot;normally&quot; (like in the multicwd case).</dd>
</dl> <dl> 
<dt><b>ftp_port=&lt;address&gt;</b></dt> 
<dd>Reverses the initiator/listener roles when connecting with ftp. This switch makes curlftpfs use the PORT command instead of PASV. In practice, PORT tells the server to connect to the client's specified address and port, while PASV asks the server for an ip address and port to connect to. &lt;address&gt; should be one of:</dd>
</dl> <dl> 
<dt>interface</dt> 
<dd>i.e &quot;eth0&quot; to specify which interface's IP address you want to use</dd> 
<dt>IP address</dt> 
<dd>i.e &quot;192.168.10.1&quot; to specify exact IP number</dd> 
<dt>host name</dt> 
<dd>i.e &quot;my.host.domain&quot; to specify machine</dd> 
<dt>-</dt> 
<dd>make curlftpfs pick the same IP address that is already used for the control connection</dd>
</dl> <p>Disable the attempt to use the EPRT command instead of PORT by using <i>disable_eprt</i>. EPRT is really PORT++.</p> <dl> 
<dt><b>httpproxy</b></dt> 
<dd>Set the proxy type to HTTP. This is the default type.</dd> 
<dt><b>interface=&lt;name&gt;</b></dt> 
<dd>Pass a string as parameter. This set the interface name to use as outgoing network interface. The name can be an interface name, an IP address or a host name.</dd> 
<dt><b>iocharset=&lt;name&gt;</b></dt> 
<dd>Sets the charset used by the client side for codepage to charset translation. Default: UTF8.</dd> 
<dt><b>ipv4</b></dt> 
<dd>If libcurl is capable of resolving an address to multiple IP versions (which it is if it is ipv6-capable), this option tells libcurl to resolve names to IPv4 addresses only.</dd> 
<dt><b>ipv6</b></dt> 
<dd>If libcurl is capable of resolving an address to multiple IP versions (which it is if it is ipv6-capable), this option tells libcurl to resolve names to IPv6 addresses only.</dd> 
<dt><b>key=&lt;key&gt;</b></dt> 
<dd>(SSL) Private key file name. Allows you to provide your private key in this separate file. The default format is &quot;PEM&quot; and can be changed with <b>key_type</b>.</dd> 
<dt><b>key_type=&lt;type&gt;</b></dt> 
<dd>(SSL) Pass a string in the format of your private key. Supported formats are &quot;PEM&quot;, &quot;DER&quot; and &quot;ENG&quot;. <p>The format &quot;ENG&quot; enables you to load the private key from a crypto engine. In this case <b>key</b> is used as an identifier passed to the engine. You have to set the crypto engine with <b>engine</b> option. &quot;DER&quot; format key file currently does not work because of a bug in OpenSSL.</p> </dd> 
<dt><b>krb4=&lt;level&gt;</b></dt> 
<dd>Enable kerberos4 authentication and use. The level must be entered and should be one of 'clear', 'safe', 'confidential' or 'private'. Should you use a level that is not one of these, 'private' will instead be used. <p>This option requires that the libcurl library was built with kerberos4 support. This is not very common.</p> </dd> 
<dt><b>no_verify_hostname</b></dt> 
<dd>(SSL) Curlftpfs will not verify the hostname when connecting to a SSL enabled server.</dd> 
<dt><b>no_verify_peer</b></dt> 
<dd>(SSL) Curlftpfs will not verify the certificate when connecting to a SSL enabled server.</dd> 
<dt><b>pass=&lt;password&gt;</b></dt> 
<dd>(SSL) Pass phrase for the private key.</dd> 
<dt><b>proxy=&lt;host[:port]&gt;</b></dt> 
<dd>Use specified HTTP proxy. If the port number is not specified, it is assumed at port 1080. <p>This option overrides existing environment variables that sets proxy to use. If there's an environment variable setting a proxy, you can set proxy to &quot;&quot; to override it.</p> <p>This options implies the <b>proxytunnel</b> option.</p> <p>Starting with libcurl version 7.14.1, the proxy host can be specified the exact same way as the proxy environment variables, including protocol prefix (http://) and embedded user + password.</p> </dd> 
<dt><b>proxytunnel</b></dt> 
<dd>Tells curlftpfs to use a tunnel proxy. This option is implied by the <b>proxy</b> option but you need to set it manually if you use the <i>proxy</i> environment variable.</dd> 
<dt><b>proxy_anyauth</b></dt> 
<dd>Tells curl to pick a suitable authentication method when communicating with the given proxy. This will cause an extra request/response round-trip.</dd> 
<dt><b>proxy_basic</b></dt> 
<dd>Tells curlftpfs to use HTTP Basic authentication when communicating with the given proxy. Basic is the default authentication method curlftpfs is used with proxies.</dd> 
<dt><b>proxy_digest</b></dt> 
<dd>Tells curlftpfs to use HTTP Digest authentication when communicating with the given proxy.</dd> 
<dt><b>proxy_ntlm</b></dt> 
<dd>Tells curlftpfs to use HTTP NTLM authentication when communicating with the given proxy.</dd> 
<dt><b>proxy_user=&lt;user:password&gt;</b></dt> 
<dd>Specify user and password to use for proxy authentication.</dd> 
<dt><b>skip_pasv_ip</b></dt> 
<dd>Tell curlftpfs to not use the IP address the server suggests in its response to curlftpfs's PASV command when curlftpfs connects the data connection. Instead curlftpfs will re-use the same IP address it already uses for the control connection.</dd> 
<dt><b>socks4</b></dt> 
<dd>Set the proxy type to SOCKS4.</dd> 
<dt><b>socks5</b></dt> 
<dd>Set the proxy type to SOCKS5.</dd> 
<dt><b>ssl</b></dt> 
<dd>Make curlftpfs use SSL/TLS for both control and data connections.</dd> 
<dt><b>sslv3</b></dt> 
<dd>Forces curlftpfs to use SSL version 3 when negotiating with a remote SSL server.</dd> 
<dt><b>ssl_control</b></dt> 
<dd>Make curlftpfs use SSL/TLS only for the control connection.</dd> 
<dt><b>ssl_try</b></dt> 
<dd>Curlftpfs will try to use SSL/TLS for both the control and data connections but if the server doesn't support it, it will still connect unencrypted.</dd> 
<dt><b>tcp_nodelay</b></dt> 
<dd>Turn on the TCP_NODELAY option. See the <i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> man page for details about this option.</dd> 
<dt><b>tlsv1</b></dt> 
<dd>(SSL) Forces curlftpfs to use TLS version 1 when negotiating with a remote TLS server.</dd> 
<dt><b>transform_symlinks</b></dt> 
<dd>Append <i>path</i> to the absolute symlinks so that they still point inside the ftp directory structure. Otherwise those links will very probably be broken.</dd> 
<dt><b>user=&lt;user:password&gt;</b></dt> 
<dd>Specify user and password to use for server authentication. Overrides netrc configuration.</dd> 
<dt><b>utf8</b></dt> 
<dd>Try to transfer file list with UTF-8 encoding. Send OPTS UTF8 ON at the beginning of file list transfer.</dd>
</dl> <h2>FUSE OPTIONS</h2>
<dl> 
<dt><b>-d</b></dt> 
<dd>Enable FUSE debug output. Implies <b>-f</b>.</dd> 
<dt><b>-f</b></dt> 
<dd>Run curlftpfs in foreground mode.</dd> 
<dt><b>-r</b></dt> 
<dd>Mount read-only.</dd> 
<dt><b>-s</b></dt> 
<dd>Disable multi-threaded operation.</dd> 
<dt><b>-o</b></dt> 
<dd>Options are specified with a <b>-o</b> flag followed by a comma separated string of options.</dd>
</dl> <dl> 
<dt><b>allow_other</b></dt> 
<dd>Allow access to other users. By default the mount point is only accessible to the user that mounted it and not even to root.</dd> 
<dt><b>allow_root</b></dt> 
<dd>Allow access to root user. By default the mount point is only accessible to the user that mounted it and not even to root.</dd> 
<dt><b>debug</b></dt> 
<dd>enable debug output</dd> 
<dt><b>direct_io</b></dt> 
<dd>use direct I/O</dd> 
<dt><b>fsname=NAME</b></dt> 
<dd>set filesystem name in mtab</dd> 
<dt><b>gid=N</b></dt> 
<dd>set file group</dd> 
<dt><b>hard_remove</b></dt> 
<dd>immediate removal (don't hide files)</dd> 
<dt><b>kernel_cache</b></dt> 
<dd>Let the kernel VFS do some caching of the files.</dd> 
<dt><b>large_read</b></dt> 
<dd>issue large read requests (2.4 only)</dd> 
<dt><b>max_read=N</b></dt> 
<dd>set maximum size of read requests</dd> 
<dt><b>nonempty</b></dt> 
<dd>allow mounts over non-empty file/dir</dd> 
<dt><b>readdir_ino</b></dt> 
<dd>try to fill in d_ino in readdir</dd> 
<dt><b>uid=N</b></dt> 
<dd>set file owner</dd> 
<dt><b>umask=M</b></dt> 
<dd>set file permissions (octal)</dd> 
<dt><b>use_ino</b></dt> 
<dd>let filesystem set inode numbers</dd>
</dl> <h2>AUTHORS</h2>
<p>Robson Braga Araujo is the author and maintainer of CurlFtpFS.</p> <h2>WWW</h2>
<p>http://curlftpfs.sourceforge.net</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-mount/">mount</a></b>(8)</p>
