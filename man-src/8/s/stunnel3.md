---
title: "stunnel3(8)"
name: "stunnel3"
section: "8"
letter: "s"
url: "/docs/linux/man/8-stunnel3/"
description: "stunnel – universal SSL tunnel"
---

<p>stunnel – universal SSL tunnel</p> <h2>SYNOPSIS</h2>
<pre><code>stunnel [-c ⎪ -T]
    [-D [facility.]level]
    [-O a⎪l⎪r:option=value[:value]] [-o file]
    [-C cipherlist] [-p pemfile] [-v level]
    [-A certfile] [-S sources] [-a directory]
    [-t timeout] [-u ident_username] [-s setuid_user]
    [-g setgid_group] [-n protocol]
    [-P { filename ⎪ '' } ]
    [-B bytes] [-R randfile] [-W] [-E socket]
    [-I host] [-d [host:]port [-f] ]
    [ -r [host:]port ⎪ { -l ⎪ -L } program [-- progname args] ]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>stunnel</b> program is designed to work as <i>SSL</i> encryption wrapper between remote clients and local (<i>inetd</i>-startable) or remote servers. The concept is that having non-SSL aware daemons running on your system you can easily set them up to communicate with clients over secure SSL channels.</p>
<p><b>stunnel</b> can be used to add SSL functionality to commonly used <i>inetd</i> daemons like POP-2, POP-3, and IMAP servers, to standalone daemons like NNTP, SMTP and HTTP, and in tunneling PPP over network sockets without changes to the source code.</p>
<p>This product includes cryptographic software written by Eric Young (eay@cryptsoft.com)</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Print stunnel help menu</dd> 
<dt><b>-D</b> level</dt> 
<dd>Debugging level <p>Level is a one of the syslog level names or numbers emerg (0), alert (1), crit (2), err (3), warning (4), notice (5), info (6), or debug (7). All logs for the specified level and all levels numerically less than it will be shown. Use -D debug or -D 7 for greatest debugging output. The default is notice (5).</p> <p>The syslog facility 'daemon' will be used unless a facility name is supplied. (Facilities are not supported on windows.)</p> <p>Case is ignored for both facilities and levels.</p> </dd> 
<dt><b>-O</b> a⎪l⎪r:option=value[:value]</dt> 
<dd>Set an option on accept/local/remote socket <p>The values for linger option are l_onof:l_linger. The values for time are tv_sec:tv_usec.</p> <p><b>Examples:</b></p> <p><b>-O l:SO_LINGER=1:60</b> - set one minute timeout for closing local socket</p> <p><b>-O r:TCP_NODELAY=1</b> - turn off the Nagle algorithm for remote sockets</p> <p><b>-O r:SO_OOBINLINE=1</b> - place out-of-band data directly into the receive data stream for remote sockets</p> <p><b>-O a:SO_REUSEADDR=0</b> - disable address reuse (enabled by default)</p> <p><b>-O a:SO_BINDTODEVICE=lo</b> - only accept connections on loopback interface</p> <p>The available options and their defaults are: <br/> Option Accept Local Remote OS default <br/> SO_DEBUG -- -- -- 0 <br/> SO_DONTROUTE -- -- -- 0 <br/> SO_KEEPALIVE -- -- -- 0 <br/> SO_LINGER -- -- -- 0:0 <br/> SO_OOBINLINE -- -- -- 0 <br/> SO_RCVBUF -- -- -- 87380 <br/> SO_SNDBUF -- -- -- 16384 <br/> SO_RCVLOWAT -- -- -- 1 <br/> SO_SNDLOWAT -- -- -- 1 <br/> SO_RCVTIMEO -- -- -- 0:0 <br/> SO_SNDTIMEO -- -- -- 0:0 <br/> SO_REUSEADDR 1 -- -- 0 <br/> SO_BINDTODEVICE -- -- -- -- <br/> IP_TOS -- -- -- 0 <br/> IP_TTL -- -- -- 64 <br/> TCP_NODELAY -- -- -- 0</p> </dd> 
<dt><b>-o</b> file</dt> 
<dd>Append log messages to a file.</dd> 
<dt><b>-C</b> cipherlist</dt> 
<dd>Select permitted SSL ciphers <p>A colon delimited list of the ciphers to allow in the SSL connection. For example DES-CBC3-SHA:IDEA-CBC-MD5</p> </dd> 
<dt><b>-c</b></dt> 
<dd>client mode (remote service uses SSL) <p>default: server mode</p> </dd> 
<dt><b>-T</b></dt> 
<dd>transparent proxy mode <p>Re-write address to appear as if wrapped daemon is connecting from the SSL client machine instead of the machine running stunnel. Available only on some operating systems (Linux only, we believe) and then only in server mode. Note that this option will not combine with proxy mode (-r) unless the client's default route to the target machine lies through the host running stunnel, which cannot be localhost.</p> </dd> 
<dt><b>-p</b> pemfile</dt> 
<dd>private key and certificate chain PEM file name <p>A PEM is always needed in server mode (by default located in <i>/etc/stunnel/stunnel.pem</i>). Specifying this flag in client mode will use this key and certificate chain as a client side certificate chain. Using client side certs is optional. The certificates must be in PEM format and must be sorted starting with the certificate to the highest level (root CA).</p> </dd> 
<dt><b>-v</b> level</dt> 
<dd>verify peer certificate</dd>
</dl> <ul> <li>level 1 - verify peer certificate if present</li> <li>level 2 - verify peer certificate</li> <li>level 3 - verify peer with locally installed certificate</li> <li>default - no verify</li>
</ul> 
<dl> 
<dt><b>-a</b> directory</dt> 
<dd>client certificate directory <p>This is the directory in which stunnel will look for certificates when using the <i>-v</i> options. Note that the certificates in this directory should be named XXXXXXXX.0 where XXXXXXXX is the hash value of the cert.</p> </dd> 
<dt><b>-A</b> certfile</dt> 
<dd>Certificate Authority file <p>This file contains multiple CA certificates, used with the <i>-v</i> options.</p> </dd> 
<dt><b>-t</b> timeout</dt> 
<dd>session cache timeout <p>default: 300 seconds.</p> </dd> 
<dt><b>-N</b> servicename</dt> 
<dd>Service name to use for tcpwrappers. If not specified then a tcpwrapper service name will be generated automatically for you. This will also be used when auto-generating pid filenames.</dd> 
<dt><b>-u</b> ident_username</dt> 
<dd>Use IDENT (RFC 1413) username checking</dd> 
<dt><b>-n</b> proto</dt> 
<dd>Negotiate SSL with specified protocol <p>currently supported: smtp, pop3, nntp</p> </dd> 
<dt><b>-E</b> socket</dt> 
<dd>Entropy Gathering Daemon socket to use to feed OpenSSL random number generator. (Available only if compiled with OpenSSL 0.9.5a or higher)</dd> 
<dt><b>-R</b> filename</dt> 
<dd>File containing random input. The SSL library will use data from this file first to seed the random number generator.</dd> 
<dt><b>-W</b></dt> 
<dd>Do not overwrite the random seed files with new random data.</dd> 
<dt><b>-B</b> bytes</dt> 
<dd>Number of bytes of data read from random seed files. With SSL versions less than 0.9.5a, also determines how many bytes of data are considered sufficient to seed the PRNG. More recent OpenSSL versions have a builtin function to determine when sufficient randomness is available.</dd> 
<dt><b>-I</b> host</dt> 
<dd>IP of the outgoing interface is used as source for remote connections. Use this option to bind a static local IP address, instead.</dd> 
<dt><b>-d</b> [host:]port</dt> 
<dd>daemon mode <p>Listen for connections on [host:]port. If no host specified, defaults to all IP addresses for the local host.</p> <p>default: inetd mode</p> </dd> 
<dt><b>-f</b></dt> 
<dd>foreground mode <p>Stay in foreground (don't fork) and log to stderr instead of via syslog (unless -o is specified).</p> <p>default: background in daemon mode</p> </dd> 
<dt><b>-l</b> program [-- programname [arg1 arg2 arg3...] ]</dt> 
<dd>execute local inetd-type program.</dd> 
<dt><b>-L</b> program [-- programname [arg1 arg2 arg3...] ]</dt> 
<dd>open local pty and execute program.</dd> 
<dt><b>-s</b> username</dt> 
<dd><i>setuid()</i> to username in daemon mode</dd> 
<dt><b>-g</b> groupname</dt> 
<dd><i>setgid()</i> to groupname in daemon mode. Clears all other groups.</dd> 
<dt><b>-P</b> { file ⎪ '' }</dt> 
<dd>Pid file location <p>If the argument is a filename, then that filename will be used for the pid. If the argument is empty ('', not missing), then no pid file will be created.</p> </dd> 
<dt><b>-r</b> [host:]port</dt> 
<dd>connect to remote service <p>If no host specified, defaults to localhost.</p> </dd>
</dl> <h2>EXAMPLES</h2>
<p>In order to provide SSL encapsulation to your local <i>imapd</i> service, use</p>

<pre>  stunnel -d 993 -l /usr/sbin/imapd -- imapd
</pre>
<p>In order to let your local e-mail client connect to a SSL-enabled <i>imapd</i> service on another server, configure the e-mail client to connect to localhost on port 119 and use:</p>

<pre>  stunnel -c -d 143 -r servername:993
</pre>
<p>If you want to provide tunneling to your <i>pppd</i> daemon on port 2020, use something like</p>

<pre>  stunnel -d 2020 -L /usr/sbin/pppd -- pppd local
</pre> <h2>ENVIRONMENT</h2>
<p>If Stunnel is used to create local processes using the <b>-l</b> or <b>-L</b> options, it will set the following environment variables</p>
<dl> 
<dt>REMOTE_HOST</dt> 
<dd>The IP address of the remote end of the connection.</dd> 
<dt>SSL_CLIENT_DN</dt> 
<dd>The DN (Distinguished Name, aka subject name) of the peer certificate, if a certificate was present and verified.</dd> 
<dt>SSL_CLIENT_I_DN</dt> 
<dd>The Issuer's DN of the peer's certificate, if a certificate was present and verified.</dd>
</dl> <h2>CERTIFICATES</h2>
<dl> 
<dt>•</dt> 
<dd>Each SSL enabled daemon needs to present a valid X.509 certificate to the peer. It also needs a private key to decrypt the incoming data. The easiest way to obtain a certificate and a key is to generate them with the free <i>openssl</i> package. You can find more information on certificates generation on pages listed below. <p>Two things are important when generating certificate-key pairs for <b>stunnel</b>. The private key cannot be encrypted, because the server has no way to obtain the password from the user. To produce an unencrypted key add the <i>-nodes</i> option when running the <b>req</b> command from the <i>openssl</i> kit.</p> <p>The order of contents of the <i>.pem</i> file is also important. It should contain the unencrypted private key first, then a signed certificate (not certificate request). There should be also empty lines after certificate and private key. Plaintext certificate information appended on the top of generated certificate should be discarded. So the file should look like this:</p>  <pre>  -----BEGIN RSA PRIVATE KEY-----
  [encoded key]
  -----END RSA PRIVATE KEY-----
  [empty line]
  -----BEGIN CERTIFICATE-----
  [encoded certificate]
  -----END CERTIFICATE-----
  [empty line]
    </pre> </dd>
</dl> <h2>RANDOMNESS</h2>
<dl> 
<dt>•</dt> 
<dd><i>stunnel</i> needs to seed the PRNG (pseudo random number generator) in order for SSL to use good randomness. The following sources are loaded in order until sufficient random data has been gathered:</dd>
</dl> <ul> <li>The file specified with the <i>-R</i> flag.</li> <li>The file specified by the RANDFILE environment variable, if set.</li> <li>The file .rnd in your home directory, if RANDFILE not set.</li> <li>The file specified with '--with-random' at compile time.</li> <li>The contents of the screen if running on Windows.</li> <li>The egd socket specified with the <i>-E</i> flag.</li> <li>The egd socket specified with '--with-egd-sock' at compile time.</li> <li>The /dev/urandom device.</li>
</ul> <p>With recent (&gt;=OpenSSL 0.9.5a) version of SSL it will stop loading random data automatically when sufficient entropy has been gathered. With previous versions it will continue to gather from all the above sources since no SSL function exists to tell when enough data is available.</p>
<p>Note that on Windows machines that do not have console user interaction (mouse movements, creating windows, etc) the screen contents are not variable enough to be sufficient, and you should provide a random file for use with the <i>-R</i> flag.</p>
<p>Note that the file specified with the <i>-R</i> flag should contain random data -- that means it should contain different information each time <i>stunnel</i> is run. This is handled automatically unless the <i>-W</i> flag is used. If you wish to update this file manually, the <i>openssl</i> <i>rand</i> command in recent versions of OpenSSL, would be useful.</p>
<p>One important note -- if /dev/urandom is available, OpenSSL has a habit of seeding the PRNG with it even when checking the random state, so on systems with /dev/urandom you're likely to use it even though it's listed at the very bottom of the list above. This isn't stunnel's behaviour, it's OpenSSLs.</p> <h2>LIMITATIONS</h2>
<dl> 
<dt>•</dt> 
<dd><i>stunnel</i> cannot be used for the FTP daemon because of the nature of the FTP protocol which utilizes multiple ports for data transfers. There are available SSL enabled versions of FTP and telnet daemons, however.</dd>
</dl> <h2>SEE ALSO</h2> <dl> 
<dt><i><a href="/docs/linux/man/8-tcpd/">tcpd</a></i>(8)</dt> 
<dd>access control facility for internet services</dd> 
<dt><i>inetd</i>(8)</dt> 
<dd>internet ``super-server''</dd> 
<dt><i>https://www.stunnel.org/</i></dt> 
<dd>Stunnel homepage</dd> 
<dt><i>https://www.openssl.org/</i></dt> 
<dd>OpenSSL project website</dd>
</dl>  <h2>AUTHOR</h2> <dl> 
<dt>Michal Trojnara</dt> 
<dd>&lt;<i>Michal.Trojnara@stunnel.org</i>&gt;</dd>
</dl>
