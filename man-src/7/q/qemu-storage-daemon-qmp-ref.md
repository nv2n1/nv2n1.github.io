---
title: "qemu-storage-daemon-qmp-ref(7)"
name: "qemu-storage-daemon-qmp-ref"
section: "7"
letter: "q"
url: "/docs/linux/man/7-qemu-storage-daemon-qmp-ref/"
description: "qemu-storage-daemon-qmp-ref – QEMU Storage Daemon QMP Reference Manual"
---

<p>qemu-storage-daemon-qmp-ref – QEMU Storage Daemon QMP Reference Manual</p> <ul> <li>Introduction</li> <li>Common data types</li> <li>Socket data types</li> <li>Cryptography</li> <li>Background jobs</li> <li>Block devices</li>
</ul> <ul> <li>Block core (VM unrelated)</li> <li>Block device exports</li>
</ul>
<ul> <li>Character devices</li> <li>User authorization</li> <li>Transactions</li> <li>QMP monitor control</li> <li>QMP introspection</li> <li>QEMU Object Model (QOM)</li>
</ul><h2>INTRODUCTION</h2>
<p>This manual describes the commands and events supported by the QEMU storage daemon QMP.</p>
<p>For locating a particular item, please see the QSD Index.</p>
<p>The following notation is used in examples:</p> <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; ... text sent by client (commands) ...
&lt;- ... text sent by server (command responses and events) ...
</pre>
<p>Example text is formatted for readability. However, in real protocol usage, its commonly emitted as a single line.</p>
<p>Please refer to the QEMU Machine Protocol Specification for the general format of commands, responses, and events.</p> <h2>COMMON DATA TYPES</h2> <dl> 
<dt><b>Enum IoOperationType (Since: 2.1)</b></dt> 
<dd>An enumeration of the I/O operation types</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>read</b> -- read operation</li> <li><b>write</b> -- write operation</li>
</ul>
<dl> 
<dt><b>Enum OnOffAuto (Since: 2.2)</b></dt> 
<dd>An enumeration of three options: on, off, and auto</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>auto</b> -- QEMU selects the value between on and off</li> <li><b>on</b> -- Enabled</li> <li><b>off</b> -- Disabled</li>
</ul>
<dl> 
<dt><b>Enum OnOffSplit (Since: 2.6)</b></dt> 
<dd>An enumeration of three values: on, off, and split</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>on</b> -- Enabled</li> <li><b>off</b> -- Disabled</li> <li><b>split</b> -- Mixed</li>
</ul>
<dl> 
<dt><b>Alternate StrOrNull (Since: 2.10)</b></dt> 
<dd>This is a string value or the explicit lack of a string (null pointer in C). Intended for cases when 'optional absent' already has a different meaning.</dd>
</dl> <dl> 
<dt><b>Alternatives</b></dt> 

</dl> <ul> <li><b>s</b> (<b>string</b>) -- the string value</li> <li><b>n</b> (<b>null</b>) -- no string value</li>
</ul>
<dl> 
<dt><b>Enum OffAutoPCIBAR (Since: 2.12)</b></dt> 
<dd>An enumeration of options for specifying a PCI BAR</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>off</b> -- The specified feature is disabled</li> <li><b>auto</b> -- The PCI BAR for the feature is automatically selected</li> <li><b>bar0</b> -- PCI BAR0 is used for the feature</li> <li><b>bar1</b> -- PCI BAR1 is used for the feature</li> <li><b>bar2</b> -- PCI BAR2 is used for the feature</li> <li><b>bar3</b> -- PCI BAR3 is used for the feature</li> <li><b>bar4</b> -- PCI BAR4 is used for the feature</li> <li><b>bar5</b> -- PCI BAR5 is used for the feature</li>
</ul>
<dl> 
<dt><b>Enum PCIELinkSpeed (Since: 4.0)</b></dt> 
<dd>An enumeration of PCIe link speeds in units of GT/s</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>2_5</b> -- 2.5GT/s</li> <li><b>5</b> -- 5.0GT/s</li> <li><b>8</b> -- 8.0GT/s</li> <li><b>16</b> -- 16.0GT/s</li> <li><b>32</b> -- 32.0GT/s (since 9.0)</li> <li><b>64</b> -- 64.0GT/s (since 9.0)</li>
</ul>
<dl> 
<dt><b>Enum PCIELinkWidth (Since: 4.0)</b></dt> 
<dd>An enumeration of PCIe link width</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>1</b> -- x1</li> <li><b>2</b> -- x2</li> <li><b>4</b> -- x4</li> <li><b>8</b> -- x8</li> <li><b>12</b> -- x12</li> <li><b>16</b> -- x16</li> <li><b>32</b> -- x32</li>
</ul>
<dl> 
<dt><b>Enum HostMemPolicy (Since: 2.1)</b></dt> 
<dd>Host memory policy types</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>default</b> -- restore default policy, remove any nondefault policy</li> <li><b>preferred</b> -- set the preferred host nodes for allocation</li> <li><b>bind</b> -- a strict policy that restricts memory allocation to the host nodes specified</li> <li><b>interleave</b> -- memory allocations are interleaved across the set of host nodes specified</li>
</ul>
<dl> 
<dt><b>Enum NetFilterDirection (Since: 2.5)</b></dt> 
<dd>Indicates whether a netfilter is attached to a netdev's transmit queue or receive queue or both.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>all</b> -- the filter is attached both to the receive and the transmit queue of the netdev (default).</li> <li><b>rx</b> -- the filter is attached to the receive queue of the netdev, where it will receive packets sent to the netdev.</li> <li><b>tx</b> -- the filter is attached to the transmit queue of the netdev, where it will receive packets sent by the netdev.</li>
</ul>
<dl> 
<dt><b>Enum GrabToggleKeys (Since: 4.0)</b></dt> 
<dd>Key combinations to toggle input-linux between host and guest.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>ctrl-ctrl</b> -- left and right control key</li> <li><b>alt-alt</b> -- left and right alt key</li> <li><b>shift-shift</b> -- left and right shift key</li> <li><b>meta-meta</b> -- left and right meta key</li> <li><b>scrolllock</b> -- scroll lock key</li> <li><b>ctrl-scrolllock</b> -- either control key and scroll lock key</li>
</ul>
<dl> 
<dt><b>Object HumanReadableText (Since: 6.2)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>human-readable-text</b> (<b>string</b>) -- Formatted output intended for humans.</dd>
</dl>
<dl> 
<dt><b>Enum EndianMode (Since: 10.0)</b></dt> 

</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>unspecified</b> -- Endianness not specified</li> <li><b>little</b> -- Little endianness</li> <li><b>big</b> -- Big endianness</li>
</ul>
<h2>SOCKET DATA TYPES</h2> <dl> 
<dt><b>Enum NetworkAddressFamily (Since: 2.1)</b></dt> 
<dd>The network address family</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>ipv4</b> -- IPV4 family</li> <li><b>ipv6</b> -- IPV6 family</li> <li><b>unix</b> -- unix socket</li> <li><b>vsock</b> -- vsock family (since 2.8)</li> <li><b>unknown</b> -- otherwise</li>
</ul>
<dl> 
<dt><b>Object InetSocketAddressBase</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>host</b> (<b>string</b>) -- host part of the address</li> <li><b>port</b> (<b>string</b>) -- port part of the address</li>
</ul>
<dl> 
<dt><b>Object InetSocketAddress (Since: 1.3)</b></dt> 
<dd>Captures a socket address or address range in the Internet namespace.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>numeric</b> (<b>boolean</b>, <i>optional</i>) -- true if the host/port are guaranteed to be numeric, false if name resolution should be attempted. Defaults to false. (Since 2.9)</li> <li><b>to</b> (<b>int</b>, <i>optional</i>) -- If present, this is range of possible addresses, with port between <b>port</b> and <b>to</b>.</li> <li><b>ipv4</b> (<b>boolean</b>, <i>optional</i>) -- whether to accept IPv4 addresses, default try both IPv4 and IPv6</li> <li><b>ipv6</b> (<b>boolean</b>, <i>optional</i>) -- whether to accept IPv6 addresses, default try both IPv4 and IPv6</li> <li><b>keep-alive</b> (<b>boolean</b>, <i>optional</i>) -- enable keep-alive when connecting to/listening on this socket. (Since 4.2, not supported for listening sockets until 10.1)</li> <li><b>keep-alive-count</b> (<b>int</b>, <i>optional</i>) -- number of keep-alive packets sent before the connection is closed. Only supported for TCP sockets on systems where TCP_KEEPCNT socket option is defined (this includes Linux, Windows, macOS, FreeBSD, but not OpenBSD). When set to 0, system setting is used. (Since 10.1)</li> <li><b>keep-alive-idle</b> (<b>int</b>, <i>optional</i>) -- time in seconds the connection needs to be idle before sending a keepalive packet. Only supported for TCP sockets on systems where TCP_KEEPIDLE socket option is defined (this includes Linux, Windows, macOS, FreeBSD, but not OpenBSD). When set to 0, system setting is used. (Since 10.1)</li> <li><b>keep-alive-interval</b> (<b>int</b>, <i>optional</i>) -- time in seconds between keep-alive packets. Only supported for TCP sockets on systems where TCP_KEEPINTVL is defined (this includes Linux, Windows, macOS, FreeBSD, but not OpenBSD). When set to 0, system setting is used. (Since 10.1)</li> <li><b>mptcp</b> (<b>boolean</b>, <i>optional</i>) -- enable multi-path TCP. (Since 6.1)</li> <li>The members of <b>InetSocketAddressBase</b>.</li>
</ul>
<dl> 
<dt><b>Object UnixSocketAddress (Since: 1.3)</b></dt> 
<dd>Captures a socket address in the local (&quot;Unix socket&quot;) namespace.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>path</b> (<b>string</b>) -- filesystem path to use</li> <li><b>abstract</b> (<b>boolean</b>, <i>optional</i>) -- if true, this is a Linux abstract socket address. <b>path</b> will be prefixed by a null byte, and optionally padded with null bytes. Defaults to false. (Since 5.1)</li> <li><b>tight</b> (<b>boolean</b>, <i>optional</i>) -- if false, pad an abstract socket address with enough null bytes to make it fill struct sockaddr_un member sun_path. Defaults to true. (Since 5.1)</li>
</ul>
<dl> 
<dt><b>Object VsockSocketAddress (Since: 2.8)</b></dt> 
<dd>Captures a socket address in the vsock namespace.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>cid</b> (<b>string</b>) -- unique host identifier</li> <li><b>port</b> (<b>string</b>) -- port</li>
</ul>
<p><b>Note:</b></p> <p>String types are used to allow for possible future hostname or service resolution support.</p><dl> 
<dt><b>Object FdSocketAddress (Since: 1.2)</b></dt> 
<dd>A file descriptor name or number.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>str</b> (<b>string</b>) -- decimal is for file descriptor number, otherwise it's a file descriptor name. Named file descriptors are permitted in monitor commands, in combination with the <b>getfd</b> command. Decimal file descriptors are permitted at startup or other contexts where no monitor context is active.</dd>
</dl>
<dl> 
<dt><b>Object InetSocketAddressWrapper (Since: 1.3)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>data</b> (<b>InetSocketAddress</b>) -- internet domain socket address</dd>
</dl>
<dl> 
<dt><b>Object UnixSocketAddressWrapper (Since: 1.3)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>data</b> (<b>UnixSocketAddress</b>) -- UNIX domain socket address</dd>
</dl>
<dl> 
<dt><b>Object VsockSocketAddressWrapper (Since: 2.8)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>data</b> (<b>VsockSocketAddress</b>) -- VSOCK domain socket address</dd>
</dl>
<dl> 
<dt><b>Object FdSocketAddressWrapper (Since: 1.3)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>data</b> (<b>FdSocketAddress</b>) -- file descriptor name or number</dd>
</dl>
<dl> 
<dt><b>Object SocketAddressLegacy (Since: 1.3)</b></dt> 
<dd>Captures the address of a socket, which could also be a named file descriptor</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>type</b> (<b>SocketAddressType</b>) -- Transport type</li> <li>When <b>type</b> is <b>inet</b>: The members of <b>InetSocketAddressWrapper</b>.</li> <li>When <b>type</b> is <b>unix</b>: The members of <b>UnixSocketAddressWrapper</b>.</li> <li>When <b>type</b> is <b>vsock</b>: The members of <b>VsockSocketAddressWrapper</b>.</li> <li>When <b>type</b> is <b>fd</b>: The members of <b>FdSocketAddressWrapper</b>.</li>
</ul>
<dl> 
<dt><b>Enum SocketAddressType (Since: 2.9)</b></dt> 
<dd>Available <b>SocketAddress</b> types</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>inet</b> -- Internet address</li> <li><b>unix</b> -- Unix domain socket</li> <li><b>vsock</b> -- VMCI address</li> <li><b>fd</b> -- Socket file descriptor</li>
</ul>
<dl> 
<dt><b>Object SocketAddress (Since: 2.9)</b></dt> 
<dd>Captures the address of a socket, which could also be a socket file descriptor</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>type</b> (<b>SocketAddressType</b>) -- Transport type</li> <li>When <b>type</b> is <b>inet</b>: The members of <b>InetSocketAddress</b>.</li> <li>When <b>type</b> is <b>unix</b>: The members of <b>UnixSocketAddress</b>.</li> <li>When <b>type</b> is <b>vsock</b>: The members of <b>VsockSocketAddress</b>.</li> <li>When <b>type</b> is <b>fd</b>: The members of <b>FdSocketAddress</b>.</li>
</ul>
<h2>CRYPTOGRAPHY</h2> <dl> 
<dt><b>Enum QCryptoTLSCredsEndpoint (Since: 2.5)</b></dt> 
<dd>The type of network endpoint that will be using the credentials. Most types of credential require different setup / structures depending on whether they will be used in a server versus a client.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>client</b> -- the network endpoint is acting as the client</li> <li><b>server</b> -- the network endpoint is acting as the server</li>
</ul>
<dl> 
<dt><b>Enum QCryptoSecretFormat (Since: 2.6)</b></dt> 
<dd>The data format that the secret is provided in</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>raw</b> -- raw bytes. When encoded in JSON only valid UTF-8 sequences can be used</li> <li><b>base64</b> -- arbitrary base64 encoded binary data</li>
</ul>
<dl> 
<dt><b>Enum QCryptoHashAlgo (Since: 2.6)</b></dt> 
<dd>The supported algorithms for computing content digests</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>md5</b> -- MD5. Should not be used in any new code, legacy compat only</li> <li><b>sha1</b> -- SHA-1. Should not be used in any new code, legacy compat only</li> <li><b>sha224</b> -- SHA-224. (since 2.7)</li> <li><b>sha256</b> -- SHA-256. Current recommended strong hash.</li> <li><b>sha384</b> -- SHA-384. (since 2.7)</li> <li><b>sha512</b> -- SHA-512. (since 2.7)</li> <li><b>ripemd160</b> -- RIPEMD-160. (since 2.7)</li> <li><b>sm3</b> -- SM3. (since 9.2.0)</li>
</ul>
<dl> 
<dt><b>Enum QCryptoCipherAlgo (Since: 2.6)</b></dt> 
<dd>The supported algorithms for content encryption ciphers</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>aes-128</b> -- AES with 128 bit / 16 byte keys</li> <li><b>aes-192</b> -- AES with 192 bit / 24 byte keys</li> <li><b>aes-256</b> -- AES with 256 bit / 32 byte keys</li> <li><b>des</b> -- DES with 56 bit / 8 byte keys. Do not use except in VNC. (since 6.1)</li> <li><b>3des</b> -- 3DES(EDE) with 192 bit / 24 byte keys (since 2.9)</li> <li><b>cast5-128</b> -- Cast5 with 128 bit / 16 byte keys</li> <li><b>serpent-128</b> -- Serpent with 128 bit / 16 byte keys</li> <li><b>serpent-192</b> -- Serpent with 192 bit / 24 byte keys</li> <li><b>serpent-256</b> -- Serpent with 256 bit / 32 byte keys</li> <li><b>twofish-128</b> -- Twofish with 128 bit / 16 byte keys</li> <li><b>twofish-192</b> -- Twofish with 192 bit / 24 byte keys</li> <li><b>twofish-256</b> -- Twofish with 256 bit / 32 byte keys</li> <li><b>sm4</b> -- SM4 with 128 bit / 16 byte keys (since 9.0)</li>
</ul>
<dl> 
<dt><b>Enum QCryptoCipherMode (Since: 2.6)</b></dt> 
<dd>The supported modes for content encryption ciphers</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>ecb</b> -- Electronic Code Book</li> <li><b>cbc</b> -- Cipher Block Chaining</li> <li><b>xts</b> -- XEX with tweaked code book and ciphertext stealing</li> <li><b>ctr</b> -- Counter (Since 2.8)</li>
</ul>
<dl> 
<dt><b>Enum QCryptoIVGenAlgo (Since: 2.6)</b></dt> 
<dd>The supported algorithms for generating initialization vectors for full disk encryption. The 'plain' generator should not be used for disks with sector numbers larger than 2^32, except where compatibility with pre-existing Linux dm-crypt volumes is required.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>plain</b> -- 64-bit sector number truncated to 32-bits</li> <li><b>plain64</b> -- 64-bit sector number</li> <li><b>essiv</b> -- 64-bit sector number encrypted with a hash of the encryption key</li>
</ul>
<dl> 
<dt><b>Enum QCryptoBlockFormat (Since: 2.6)</b></dt> 
<dd>The supported full disk encryption formats</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>qcow</b> -- QCow/QCow2 built-in AES-CBC encryption. Use only for liberating data from old images.</li> <li><b>luks</b> -- LUKS encryption format. Recommended for new images</li>
</ul>
<dl> 
<dt><b>Object QCryptoBlockOptionsBase (Since: 2.6)</b></dt> 
<dd>The common options that apply to all full disk encryption formats</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>format</b> (<b>QCryptoBlockFormat</b>) -- the encryption format</dd>
</dl>
<dl> 
<dt><b>Object QCryptoBlockOptionsQCow (Since: 2.6)</b></dt> 
<dd>The options that apply to QCow/QCow2 AES-CBC encryption format</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>key-secret</b> (<b>string</b>, <i>optional</i>) -- the ID of a QCryptoSecret object providing the decryption key. Mandatory except when probing image for metadata only.</dd>
</dl>
<dl> 
<dt><b>Object QCryptoBlockOptionsLUKS (Since: 2.6)</b></dt> 
<dd>The options that apply to LUKS encryption format</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>key-secret</b> (<b>string</b>, <i>optional</i>) -- the ID of a QCryptoSecret object providing the decryption key. Mandatory except when probing image for metadata only.</dd>
</dl>
<dl> 
<dt><b>Object QCryptoBlockCreateOptionsLUKS (Since: 2.6)</b></dt> 
<dd>The options that apply to LUKS encryption format initialization</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>cipher-alg</b> (<b>QCryptoCipherAlgo</b>, <i>optional</i>) -- the cipher algorithm for data encryption. Currently defaults to 'aes-256'.</li> <li><b>cipher-mode</b> (<b>QCryptoCipherMode</b>, <i>optional</i>) -- the cipher mode for data encryption. Currently defaults to 'xts'</li> <li><b>ivgen-alg</b> (<b>QCryptoIVGenAlgo</b>, <i>optional</i>) -- the initialization vector generator. Currently defaults to 'plain64'</li> <li><b>ivgen-hash-alg</b> (<b>QCryptoHashAlgo</b>, <i>optional</i>) -- the initialization vector generator hash. Currently defaults to 'sha256'</li> <li><b>hash-alg</b> (<b>QCryptoHashAlgo</b>, <i>optional</i>) -- the master key hash algorithm. Currently defaults to 'sha256'</li> <li><b>iter-time</b> (<b>int</b>, <i>optional</i>) -- number of milliseconds to spend in PBKDF passphrase processing. Currently defaults to 2000. (since 2.8)</li> <li>The members of <b>QCryptoBlockOptionsLUKS</b>.</li>
</ul>
<dl> 
<dt><b>Object QCryptoBlockOpenOptions (Since: 2.6)</b></dt> 
<dd>The options that are available for all encryption formats when opening an existing volume</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li>The members of <b>QCryptoBlockOptionsBase</b>.</li> <li>When <b>format</b> is <b>qcow</b>: The members of <b>QCryptoBlockOptionsQCow</b>.</li> <li>When <b>format</b> is <b>luks</b>: The members of <b>QCryptoBlockOptionsLUKS</b>.</li>
</ul>
<dl> 
<dt><b>Object QCryptoBlockCreateOptions (Since: 2.6)</b></dt> 
<dd>The options that are available for all encryption formats when initializing a new volume</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li>The members of <b>QCryptoBlockOptionsBase</b>.</li> <li>When <b>format</b> is <b>qcow</b>: The members of <b>QCryptoBlockOptionsQCow</b>.</li> <li>When <b>format</b> is <b>luks</b>: The members of <b>QCryptoBlockCreateOptionsLUKS</b>.</li>
</ul>
<dl> 
<dt><b>Object QCryptoBlockInfoBase (Since: 2.7)</b></dt> 
<dd>The common information that applies to all full disk encryption formats</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>format</b> (<b>QCryptoBlockFormat</b>) -- the encryption format</dd>
</dl>
<dl> 
<dt><b>Object QCryptoBlockInfoLUKSSlot (Since: 2.7)</b></dt> 
<dd>Information about the LUKS block encryption key slot options</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>active</b> (<b>boolean</b>) -- whether the key slot is currently in use</li> <li><b>key-offset</b> (<b>int</b>) -- offset to the key material in bytes</li> <li><b>iters</b> (<b>int</b>, <i>optional</i>) -- number of PBKDF2 iterations for key material</li> <li><b>stripes</b> (<b>int</b>, <i>optional</i>) -- number of stripes for splitting key material</li>
</ul>
<dl> 
<dt><b>Object QCryptoBlockInfoLUKS (Since: 2.7)</b></dt> 
<dd>Information about the LUKS block encryption options</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>cipher-alg</b> (<b>QCryptoCipherAlgo</b>) -- the cipher algorithm for data encryption</li> <li><b>cipher-mode</b> (<b>QCryptoCipherMode</b>) -- the cipher mode for data encryption</li> <li><b>ivgen-alg</b> (<b>QCryptoIVGenAlgo</b>) -- the initialization vector generator</li> <li><b>ivgen-hash-alg</b> (<b>QCryptoHashAlgo</b>, <i>optional</i>) -- the initialization vector generator hash</li> <li><b>hash-alg</b> (<b>QCryptoHashAlgo</b>) -- the master key hash algorithm</li> <li><b>detached-header</b> (<b>boolean</b>) -- whether the LUKS header is detached (Since 9.0)</li> <li><b>payload-offset</b> (<b>int</b>) -- offset to the payload data in bytes</li> <li><b>master-key-iters</b> (<b>int</b>) -- number of PBKDF2 iterations for key material</li> <li><b>uuid</b> (<b>string</b>) -- unique identifier for the volume</li> <li><b>slots</b> (<b>[</b><b>QCryptoBlockInfoLUKSSlot</b><b>]</b>) -- information about each key slot</li>
</ul>
<dl> 
<dt><b>Object QCryptoBlockInfo (Since: 2.7)</b></dt> 
<dd>Information about the block encryption options</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li>The members of <b>QCryptoBlockInfoBase</b>.</li> <li>When <b>format</b> is <b>luks</b>: The members of <b>QCryptoBlockInfoLUKS</b>.</li>
</ul>
<dl> 
<dt><b>Enum QCryptoBlockLUKSKeyslotState (Since: 5.1)</b></dt> 
<dd>Defines state of keyslots that are affected by the update</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>active</b> -- The slots contain the given password and marked as active</li> <li><b>inactive</b> -- The slots are erased (contain garbage) and marked as inactive</li>
</ul>
<dl> 
<dt><b>Object QCryptoBlockAmendOptionsLUKS (Since: 5.1)</b></dt> 
<dd>This struct defines the update parameters that activate/de-activate set of keyslots</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>state</b> (<b>QCryptoBlockLUKSKeyslotState</b>) -- the desired state of the keyslots</li> <li><b>new-secret</b> (<b>string</b>, <i>optional</i>) -- The ID of a QCryptoSecret object providing the password to be written into added active keyslots</li> <li><b>old-secret</b> (<b>string</b>, <i>optional</i>) -- Optional (for deactivation only). If given will deactivate all keyslots that match password located in QCryptoSecret with this ID</li> <li><b>iter-time</b> (<b>int</b>, <i>optional</i>) -- Optional (for activation only). Number of milliseconds to spend in PBKDF passphrase processing for the newly activated keyslot. Currently defaults to 2000.</li> <li><b>keyslot</b> (<b>int</b>, <i>optional</i>) -- <p>Optional. ID of the keyslot to activate/deactivate. For keyslot activation, keyslot should not be active already (this is unsafe to update an active keyslot), but possible if 'force' parameter is given. If keyslot is not given, first free keyslot will be written.</p> <p>For keyslot deactivation, this parameter specifies the exact keyslot to deactivate</p>  </li> <li><b>secret</b> (<b>string</b>, <i>optional</i>) -- Optional. The ID of a QCryptoSecret object providing the password to use to retrieve current master key. Defaults to the same secret that was used to open the image</li>
</ul>
<dl> 
<dt><b>Object QCryptoBlockAmendOptions (Since: 5.1)</b></dt> 
<dd>The options that are available for all encryption formats when amending encryption settings</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li>The members of <b>QCryptoBlockOptionsBase</b>.</li> <li>When <b>format</b> is <b>luks</b>: The members of <b>QCryptoBlockAmendOptionsLUKS</b>.</li>
</ul>
<dl> 
<dt><b>Object SecretCommonProperties (Since: 2.6)</b></dt> 
<dd>Properties for objects of classes derived from secret-common.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>format</b> (<b>QCryptoSecretFormat</b>, <i>optional</i>) -- the data format that the secret is provided in (default: raw)</li> <li><b>keyid</b> (<b>string</b>, <i>optional</i>) -- the name of another secret that should be used to decrypt the provided data. If not present, the data is assumed to be unencrypted.</li> <li><b>iv</b> (<b>string</b>, <i>optional</i>) -- the random initialization vector used for encryption of this particular secret. Should be a base64 encrypted string of the 16-byte IV. Mandatory if <b>keyid</b> is given. Ignored if <b>keyid</b> is absent.</li>
</ul>
<dl> 
<dt><b>Object SecretProperties (Since: 2.6)</b></dt> 
<dd>Properties for secret objects. <p>Either <b>data</b> or <b>file</b> must be provided, but not both.</p> </dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>data</b> (<b>string</b>, <i>optional</i>) -- the associated with the secret from</li> <li><b>file</b> (<b>string</b>, <i>optional</i>) -- the filename to load the data associated with the secret from</li> <li>The members of <b>SecretCommonProperties</b>.</li>
</ul>
<dl> 
<dt><b>Object SecretKeyringProperties (Since: 5.1)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_SECRET_KEYRING</b> <p>Properties for secret_keyring objects.</p> </dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>serial</b> (<b>int</b>) -- serial number that identifies a key to get from the kernel</li> <li>The members of <b>SecretCommonProperties</b>.</li>
</ul>
<dl> 
<dt><b>Object TlsCredsProperties (Since: 2.5)</b></dt> 
<dd>Properties for objects of classes derived from tls-creds.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>verify-peer</b> (<b>boolean</b>, <i>optional</i>) -- if true the peer credentials will be verified once the handshake is completed. This is a no-op for anonymous credentials. (default: true)</li> <li><b>dir</b> (<b>string</b>, <i>optional</i>) -- the path of the directory that contains the credential files</li> <li><b>endpoint</b> (<b>QCryptoTLSCredsEndpoint</b>, <i>optional</i>) -- whether the QEMU network backend that uses the credentials will be acting as a client or as a server (default: client)</li> <li><b>priority</b> (<b>string</b>, <i>optional</i>) -- a gnutls priority string as described at &lt;https://gnutls.org/manual/html_node/Priority-Strings.html&gt;</li>
</ul>
<dl> 
<dt><b>Object TlsCredsAnonProperties (Since: 2.5)</b></dt> 
<dd>Properties for tls-creds-anon objects.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>The members of <b>TlsCredsProperties</b>.</dd>
</dl>
<dl> 
<dt><b>Object TlsCredsPskProperties (Since: 3.0)</b></dt> 
<dd>Properties for tls-creds-psk objects.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>username</b> (<b>string</b>, <i>optional</i>) -- the username which will be sent to the server. For clients only. If absent, &quot;qemu&quot; is sent and the property will read back as an empty string.</li> <li>The members of <b>TlsCredsProperties</b>.</li>
</ul>
<dl> 
<dt><b>Object TlsCredsX509Properties (Since: 2.5)</b></dt> 
<dd>Properties for tls-creds-x509 objects.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>sanity-check</b> (<b>boolean</b>, <i>optional</i>) -- if true, perform some sanity checks before using the credentials (default: true)</li> <li><b>passwordid</b> (<b>string</b>, <i>optional</i>) -- For the server-key.pem and client-key.pem files which contain sensitive private keys, it is possible to use an encrypted version by providing the <b>passwordid</b> parameter. This provides the ID of a previously created secret object containing the password for decryption.</li> <li>The members of <b>TlsCredsProperties</b>.</li>
</ul>
<dl> 
<dt><b>Enum QCryptoAkCipherAlgo (Since: 7.1)</b></dt> 
<dd>The supported algorithms for asymmetric encryption ciphers</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>rsa</b> -- RSA algorithm</dd>
</dl>
<dl> 
<dt><b>Enum QCryptoAkCipherKeyType (Since: 7.1)</b></dt> 
<dd>The type of asymmetric keys.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>public</b> -- public key</li> <li><b>private</b> -- private key</li>
</ul>
<dl> 
<dt><b>Enum QCryptoRSAPaddingAlgo (Since: 7.1)</b></dt> 
<dd>The padding algorithm for RSA.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>raw</b> -- no padding used</li> <li><b>pkcs1</b> -- pkcs1#v1.5</li>
</ul>
<dl> 
<dt><b>Object QCryptoAkCipherOptionsRSA (Since: 7.1)</b></dt> 
<dd>Specific parameters for RSA algorithm.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>hash-alg</b> (<b>QCryptoHashAlgo</b>) -- <b>QCryptoHashAlgo</b></li> <li><b>padding-alg</b> (<b>QCryptoRSAPaddingAlgo</b>) -- <b>QCryptoRSAPaddingAlgo</b></li>
</ul>
<dl> 
<dt><b>Object QCryptoAkCipherOptions (Since: 7.1)</b></dt> 
<dd>The options that are available for all asymmetric key algorithms when creating a new QCryptoAkCipher.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>alg</b> (<b>QCryptoAkCipherAlgo</b>) -- encryption cipher algorithm</li> <li>When <b>alg</b> is <b>rsa</b>: The members of <b>QCryptoAkCipherOptionsRSA</b>.</li>
</ul>
<h2>BACKGROUND JOBS</h2> <dl> 
<dt><b>Enum JobType (Since: 1.7)</b></dt> 
<dd>Type of a background job.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>commit</b> -- block commit job type, see <b>block-commit</b></li> <li><b>stream</b> -- block stream job type, see <b>block-stream</b></li> <li><b>mirror</b> -- drive mirror job type, see <b>drive-mirror</b></li> <li><b>backup</b> -- drive backup job type, see <b>drive-backup</b></li> <li><b>create</b> -- image creation job type, see <b>blockdev-create</b> (since 3.0)</li> <li><b>amend</b> -- image options amend job type, see <b>x-blockdev-amend</b> (since 5.1)</li> <li><b>snapshot-load</b> -- snapshot load job type, see <b>snapshot-load</b> (since 6.0)</li> <li><b>snapshot-save</b> -- snapshot save job type, see <b>snapshot-save</b> (since 6.0)</li> <li><b>snapshot-delete</b> -- snapshot delete job type, see <b>snapshot-delete</b> (since 6.0)</li>
</ul>
<dl> 
<dt><b>Enum JobStatus (Since: 2.12)</b></dt> 
<dd>Indicates the present state of a given job in its lifetime.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>undefined</b> -- Erroneous, default state. Should not ever be visible.</li> <li><b>created</b> -- The job has been created, but not yet started.</li> <li><b>running</b> -- The job is currently running.</li> <li><b>paused</b> -- The job is running, but paused. The pause may be requested by either the QMP user or by internal processes.</li> <li><b>ready</b> -- The job is running, but is ready for the user to signal completion. This is used for long-running jobs like mirror that are designed to run indefinitely.</li> <li><b>standby</b> -- The job is ready, but paused. This is nearly identical to <b>paused</b>. The job may return to <b>ready</b> or otherwise be canceled.</li> <li><b>waiting</b> -- The job is waiting for other jobs in the transaction to converge to the waiting state. This status will likely not be visible for the last job in a transaction.</li> <li><b>pending</b> -- The job has finished its work, but has finalization steps that it needs to make prior to completing. These changes will require manual intervention via <b>job-finalize</b> if auto-finalize was set to false. These pending changes may still fail.</li> <li><b>aborting</b> -- The job is in the process of being aborted, and will finish with an error. The job will afterwards report that it is <b>concluded</b>. This status may not be visible to the management process.</li> <li><b>concluded</b> -- The job has finished all work. If auto-dismiss was set to false, the job will remain in this state until it is dismissed via <b>job-dismiss</b>.</li> <li><b>null</b> -- The job is in the process of being dismantled. This state should not ever be visible externally.</li>
</ul>
<dl> 
<dt><b>Enum JobVerb (Since: 2.12)</b></dt> 
<dd>Represents command verbs that can be applied to a job.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>cancel</b> -- see <b>job-cancel</b></li> <li><b>pause</b> -- see <b>job-pause</b></li> <li><b>resume</b> -- see <b>job-resume</b></li> <li><b>set-speed</b> -- see <b>block-job-set-speed</b></li> <li><b>complete</b> -- see <b>job-complete</b></li> <li><b>dismiss</b> -- see <b>job-dismiss</b></li> <li><b>finalize</b> -- see <b>job-finalize</b></li> <li><b>change</b> -- see <b>block-job-change</b> (since 8.2)</li>
</ul>
<dl> 
<dt><b>Event JOB_STATUS_CHANGE (Since: 3.0)</b></dt> 
<dd>Emitted when a job transitions to a different status.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>id</b> (<b>string</b>) -- The job identifier</li> <li><b>status</b> (<b>JobStatus</b>) -- The new job status</li>
</ul>
<dl> 
<dt><b>Command job-pause (Since: 3.0)</b></dt> 
<dd>Pause an active job. <p>This command returns immediately after marking the active job for pausing. Pausing an already paused job is an error.</p> <p>The job will pause as soon as possible, which means transitioning into the PAUSED state if it was RUNNING, or into STANDBY if it was READY. The corresponding <b>JOB_STATUS_CHANGE</b> event will be emitted.</p> <p>Cancelling a paused job automatically resumes it.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>id</b> (<b>string</b>) -- The job identifier.</dd>
</dl>
<dl> 
<dt><b>Command job-resume (Since: 3.0)</b></dt> 
<dd>Resume a paused job. <p>This command returns immediately after resuming a paused job. Resuming an already running job is an error.</p> <p>This command also clears the error status for block-jobs (stream, commit, mirror, backup).</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>id</b> (<b>string</b>) -- The job identifier.</dd>
</dl>
<dl> 
<dt><b>Command job-cancel (Since: 3.0)</b></dt> 
<dd>Instruct an active background job to cancel at the next opportunity. This command returns immediately after marking the active job for cancellation. <p>The job will cancel as soon as possible and then emit a <b>JOB_STATUS_CHANGE</b> event. Usually, the status will change to ABORTING, but it is possible that a job successfully completes (e.g. because it was almost done and there was no opportunity to cancel earlier than completing the job) and transitions to PENDING instead.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>id</b> (<b>string</b>) -- The job identifier.</dd>
</dl>
<dl> 
<dt><b>Command job-complete (Since: 3.0)</b></dt> 
<dd>Manually trigger completion of an active job in the READY or STANDBY state. Completing the job in any other state is an error. <p>This is supported only for drive mirroring, where it also switches the device to write to the target path only. Note that drive mirroring includes <b>drive-mirror</b>, <b>blockdev-mirror</b> and <b>block-commit</b> job (only in case of &quot;active commit&quot;, when the node being committed is used by the guest). The ability to complete is signaled with a <b>BLOCK_JOB_READY</b> event.</p> <p>This command completes an active background block operation synchronously. The ordering of this command's return with the <b>BLOCK_JOB_COMPLETED</b> event is not defined. Note that if an I/O error occurs during the processing of this command: 1) the command itself will fail; 2) the error will be processed according to the rerror/werror arguments that were specified when starting the operation.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>id</b> (<b>string</b>) -- The job identifier.</dd>
</dl>
<dl> 
<dt><b>Command job-dismiss (Since: 3.0)</b></dt> 
<dd>Deletes a job that is in the CONCLUDED state. This command only needs to be run explicitly for jobs that don't have automatic dismiss enabled. In turn, automatic dismiss may be enabled only for jobs that have <b>auto-dismiss</b> option, which are <b>drive-backup</b>, <b>blockdev-backup</b>, <b>drive-mirror</b>, <b>blockdev-mirror</b>, <b>block-commit</b> and <b>block-stream</b>. <b>auto-dismiss</b> is enabled by default for these jobs. <p>This command will refuse to operate on any job that has not yet reached its terminal state, CONCLUDED. For jobs that make use of the JOB_READY event, <b>job-cancel</b> or <b>job-complete</b> will still need to be used as appropriate.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>id</b> (<b>string</b>) -- The job identifier.</dd>
</dl>
<dl> 
<dt><b>Command job-finalize (Since: 3.0)</b></dt> 
<dd>Instructs all jobs in a transaction (or a single job if it is not part of any transaction) to finalize any graph changes and do any necessary cleanup. This command requires that all involved jobs are in the PENDING state. <p>For jobs in a transaction, instructing one job to finalize will force ALL jobs in the transaction to finalize, so it is only necessary to instruct a single member job to finalize.</p> <p>The command is applicable only to jobs which have <b>auto-finalize</b> option and only when this option is set to false.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>id</b> (<b>string</b>) -- The identifier of any job in the transaction, or of a job that is not part of any transaction.</dd>
</dl>
<dl> 
<dt><b>Object JobInfo (Since: 3.0)</b></dt> 
<dd>Information about a job.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>id</b> (<b>string</b>) -- The job identifier</li> <li><b>type</b> (<b>JobType</b>) -- The kind of job that is being performed</li> <li><b>status</b> (<b>JobStatus</b>) -- Current job state/status</li> <li><b>current-progress</b> (<b>int</b>) -- Progress made until now. The unit is arbitrary and the value can only meaningfully be used for the ratio of <b>current-progress</b> to <b>total-progress</b>. The value is monotonically increasing.</li> <li><b>total-progress</b> (<b>int</b>) -- Estimated <b>current-progress</b> value at the completion of the job. This value can arbitrarily change while the job is running, in both directions.</li> <li><b>error</b> (<b>string</b>, <i>optional</i>) -- <p>If this field is present, the job failed; if it is still missing in the CONCLUDED state, this indicates successful completion.</p> <p>The value is a human-readable error message to describe the reason for the job failure. It should not be parsed by applications.</p>  </li>
</ul>
<dl> 
<dt><b>Command query-jobs (Since: 3.0)</b></dt> 
<dd>Return information about jobs.</dd>
</dl> <dl> 
<dt><b>Return</b></dt> 
<dd><b>[</b><b>JobInfo</b><b>]</b> -- a list with info for each active job</dd>
</dl>
<h2>BLOCK DEVICES</h2> <h3>Block core (VM unrelated)</h3> <dl> 
<dt><b>Object SnapshotInfo (Since: 1.3)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>id</b> (<b>string</b>) -- unique snapshot id</li> <li><b>name</b> (<b>string</b>) -- user chosen name</li> <li><b>vm-state-size</b> (<b>int</b>) -- size of the VM state</li> <li><b>date-sec</b> (<b>int</b>) -- UTC date of the snapshot in seconds</li> <li><b>date-nsec</b> (<b>int</b>) -- fractional part in nano seconds to be used with date-sec</li> <li><b>vm-clock-sec</b> (<b>int</b>) -- VM clock relative to boot in seconds</li> <li><b>vm-clock-nsec</b> (<b>int</b>) -- fractional part in nano seconds to be used with vm-clock-sec</li> <li><b>icount</b> (<b>int</b>, <i>optional</i>) -- Current instruction count. Appears when execution record/replay is enabled. Used for &quot;time-traveling&quot; to match the moment in the recorded execution with the snapshots. This counter may be obtained through <b>query-replay</b> command (since 5.2)</li>
</ul>
<dl> 
<dt><b>Object ImageInfoSpecificQCow2EncryptionBase (Since: 2.10)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>format</b> (<b>BlockdevQcow2EncryptionFormat</b>) -- The encryption format</dd>
</dl>
<dl> 
<dt><b>Object ImageInfoSpecificQCow2Encryption (Since: 2.10)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li>The members of <b>ImageInfoSpecificQCow2EncryptionBase</b>.</li> <li>When <b>format</b> is <b>luks</b>: The members of <b>QCryptoBlockInfoLUKS</b>.</li>
</ul>
<dl> 
<dt><b>Object ImageInfoSpecificQCow2 (Since: 1.7)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>compat</b> (<b>string</b>) -- compatibility level</li> <li><b>data-file</b> (<b>string</b>, <i>optional</i>) -- the filename of the external data file that is stored in the image and used as a default for opening the image (since: 4.0)</li> <li><b>data-file-raw</b> (<b>boolean</b>, <i>optional</i>) -- True if the external data file must stay valid as a standalone (read-only) raw image without looking at qcow2 metadata (since: 4.0)</li> <li><b>extended-l2</b> (<b>boolean</b>, <i>optional</i>) -- true if the image has extended L2 entries; only valid for compat &gt;= 1.1 (since 5.2)</li> <li><b>lazy-refcounts</b> (<b>boolean</b>, <i>optional</i>) -- on or off; only valid for compat &gt;= 1.1</li> <li><b>corrupt</b> (<b>boolean</b>, <i>optional</i>) -- true if the image has been marked corrupt; only valid for compat &gt;= 1.1 (since 2.2)</li> <li><b>refcount-bits</b> (<b>int</b>) -- width of a refcount entry in bits (since 2.3)</li> <li><b>encrypt</b> (<b>ImageInfoSpecificQCow2Encryption</b>, <i>optional</i>) -- details about encryption parameters; only set if image is encrypted (since 2.10)</li> <li><b>bitmaps</b> (<b>[</b><b>Qcow2BitmapInfo</b><b>]</b>, <i>optional</i>) -- A list of qcow2 bitmap details (since 4.0)</li> <li><b>compression-type</b> (<b>Qcow2CompressionType</b>) -- the image cluster compression method (since 5.1)</li>
</ul>
<dl> 
<dt><b>Object ImageInfoSpecificVmdk (Since: 1.7)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>create-type</b> (<b>string</b>) -- The create type of VMDK image</li> <li><b>cid</b> (<b>int</b>) -- Content id of image</li> <li><b>parent-cid</b> (<b>int</b>) -- Parent VMDK image's cid</li> <li><b>extents</b> (<b>[</b><b>VmdkExtentInfo</b><b>]</b>) -- List of extent files</li>
</ul>
<dl> 
<dt><b>Object VmdkExtentInfo (Since: 8.0)</b></dt> 
<dd>Information about a VMDK extent file</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>filename</b> (<b>string</b>) -- Name of the extent file</li> <li><b>format</b> (<b>string</b>) -- Extent type (e.g. FLAT or SPARSE)</li> <li><b>virtual-size</b> (<b>int</b>) -- Number of bytes covered by this extent</li> <li><b>cluster-size</b> (<b>int</b>, <i>optional</i>) -- Cluster size in bytes (for non-flat extents)</li> <li><b>compressed</b> (<b>boolean</b>, <i>optional</i>) -- Whether this extent contains compressed data</li>
</ul>
<dl> 
<dt><b>Object ImageInfoSpecificRbd (Since: 6.1)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>encryption-format</b> (<b>RbdImageEncryptionFormat</b>, <i>optional</i>) -- Image encryption format. If encryption is enabled for the image (see encrypted in BlockNodeInfo), this is the actual format in which the image is accessed. If encryption is not enabled, this is the result of probing when the image was opened, to give a suggestion which encryption format could be enabled. Note that probing results can be changed by the guest by writing a (possibly partial) encryption format header to the image, so don't treat this information as trusted if the guest is not trusted.</dd>
</dl>
<dl> 
<dt><b>Object ImageInfoSpecificFile (Since: 8.0)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>extent-size-hint</b> (<b>int</b>, <i>optional</i>) -- Extent size hint (if available)</dd>
</dl>
<dl> 
<dt><b>Enum ImageInfoSpecificKind (Since: 1.7)</b></dt> 

</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>luks</b> -- Since 2.7</li> <li><b>rbd</b> -- Since 6.1</li> <li><b>file</b> -- Since 8.0</li> <li><b>qcow2</b> -- Not documented</li> <li><b>vmdk</b> -- Not documented</li>
</ul>
<dl> 
<dt><b>Object ImageInfoSpecificQCow2Wrapper (Since: 1.7)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>data</b> (<b>ImageInfoSpecificQCow2</b>) -- image information specific to QCOW2</dd>
</dl>
<dl> 
<dt><b>Object ImageInfoSpecificVmdkWrapper (Since: 6.1)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>data</b> (<b>ImageInfoSpecificVmdk</b>) -- image information specific to VMDK</dd>
</dl>
<dl> 
<dt><b>Object ImageInfoSpecificLUKSWrapper (Since: 2.7)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>data</b> (<b>QCryptoBlockInfoLUKS</b>) -- image information specific to LUKS</dd>
</dl>
<dl> 
<dt><b>Object ImageInfoSpecificRbdWrapper (Since: 6.1)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>data</b> (<b>ImageInfoSpecificRbd</b>) -- image information specific to RBD</dd>
</dl>
<dl> 
<dt><b>Object ImageInfoSpecificFileWrapper (Since: 8.0)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>data</b> (<b>ImageInfoSpecificFile</b>) -- image information specific to files</dd>
</dl>
<dl> 
<dt><b>Object ImageInfoSpecific (Since: 1.7)</b></dt> 
<dd>A discriminated record of image format specific information structures.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>type</b> (<b>ImageInfoSpecificKind</b>) -- block driver name</li> <li>When <b>type</b> is <b>qcow2</b>: The members of <b>ImageInfoSpecificQCow2Wrapper</b>.</li> <li>When <b>type</b> is <b>vmdk</b>: The members of <b>ImageInfoSpecificVmdkWrapper</b>.</li> <li>When <b>type</b> is <b>luks</b>: The members of <b>ImageInfoSpecificLUKSWrapper</b>.</li> <li>When <b>type</b> is <b>rbd</b>: The members of <b>ImageInfoSpecificRbdWrapper</b>.</li> <li>When <b>type</b> is <b>file</b>: The members of <b>ImageInfoSpecificFileWrapper</b>.</li>
</ul>
<dl> 
<dt><b>Object BlockLimitsInfo</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>request-alignment</b> (<b>int</b>) -- Alignment requirement, in bytes, for offset/length of I/O requests.</li> <li><b>max-discard</b> (<b>int</b>, <i>optional</i>) -- Maximum number of bytes that can be discarded at once. If not present, there is no specific maximum.</li> <li><b>discard-alignment</b> (<b>int</b>, <i>optional</i>) -- Optimal alignment for discard requests in bytes. Note that this doesn't have to be a power of two. If not present, discards don't have a alignment requirement different from <b>request-alignment</b>.</li> <li><b>max-write-zeroes</b> (<b>int</b>, <i>optional</i>) -- Maximum number of bytes that can be zeroed out at once. If not present, there is no specific maximum.</li> <li><b>write-zeroes-alignment</b> (<b>int</b>, <i>optional</i>) -- Optimal alignment for write zeroes requests in bytes. Note that this doesn't have to be a power of two. If not present, write_zeroes doesn't have a alignment requirement different from <b>request-alignment</b>.</li> <li><b>opt-transfer</b> (<b>int</b>, <i>optional</i>) -- Optimal transfer length in bytes. If not present, there is no preferred size.</li> <li><b>max-transfer</b> (<b>int</b>, <i>optional</i>) -- Maximal transfer length in bytes. If not present, there is no specific maximum.</li> <li><b>max-hw-transfer</b> (<b>int</b>, <i>optional</i>) -- Maximal hardware transfer length in bytes. Applies whenever transfers to the device bypass the kernel I/O scheduler, for example with SG_IO. If not present, there is no specific maximum.</li> <li><b>max-iov</b> (<b>int</b>) -- Maximum number of scatter/gather elements</li> <li><b>max-hw-iov</b> (<b>int</b>, <i>optional</i>) -- Maximum number of scatter/gather elements allowed by the hardware. Applies whenever transfers to the device bypass the kernel I/O scheduler, for example with SG_IO. If not present, the hardware limits is unknown and <b>max-iov</b> is always used.</li> <li><b>min-mem-alignment</b> (<b>int</b>) -- Minimal required memory alignment in bytes for zero-copy I/O to succeed. For unaligned requests, a bounce buffer will be used.</li> <li><b>opt-mem-alignment</b> (<b>int</b>) -- Optimal memory alignment in bytes. This is the alignment used for any buffer allocations QEMU performs internally.</li>
</ul>
<dl> 
<dt><b>Object BlockNodeInfo (Since: 8.0)</b></dt> 
<dd>Information about a QEMU image file</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>filename</b> (<b>string</b>) -- name of the image file</li> <li><b>format</b> (<b>string</b>) -- format of the image file</li> <li><b>virtual-size</b> (<b>int</b>) -- maximum capacity in bytes of the image</li> <li><b>actual-size</b> (<b>int</b>, <i>optional</i>) -- actual size on disk in bytes of the image</li> <li><b>dirty-flag</b> (<b>boolean</b>, <i>optional</i>) -- true if image is not cleanly closed</li> <li><b>cluster-size</b> (<b>int</b>, <i>optional</i>) -- size of a cluster in bytes</li> <li><b>encrypted</b> (<b>boolean</b>, <i>optional</i>) -- true if the image is encrypted</li> <li><b>compressed</b> (<b>boolean</b>, <i>optional</i>) -- true if the image is compressed (Since 1.7)</li> <li><b>backing-filename</b> (<b>string</b>, <i>optional</i>) -- name of the backing file</li> <li><b>full-backing-filename</b> (<b>string</b>, <i>optional</i>) -- full path of the backing file</li> <li><b>backing-filename-format</b> (<b>string</b>, <i>optional</i>) -- the format of the backing file</li> <li><b>snapshots</b> (<b>[</b><b>SnapshotInfo</b><b>]</b>, <i>optional</i>) -- list of VM snapshots</li> <li><b>limits</b> (<b>BlockLimitsInfo</b>, <i>optional</i>) -- block limits that are used for I/O on the node (Since 10.2)</li> <li><b>format-specific</b> (<b>ImageInfoSpecific</b>, <i>optional</i>) -- structure supplying additional format-specific information (since 1.7)</li>
</ul>
<dl> 
<dt><b>Object ImageInfo (Since: 1.3)</b></dt> 
<dd>Information about a QEMU image file, and potentially its backing image</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>backing-image</b> (<b>ImageInfo</b>, <i>optional</i>) -- info of the backing image</li> <li>The members of <b>BlockNodeInfo</b>.</li>
</ul>
<dl> 
<dt><b>Object BlockChildInfo (Since: 8.0)</b></dt> 
<dd>Information about all nodes in the block graph starting at some node, annotated with information about that node in relation to its parent.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>name</b> (<b>string</b>) -- Child name of the root node in the <b>BlockGraphInfo</b> struct, in its role as the child of some undescribed parent node</li> <li><b>info</b> (<b>BlockGraphInfo</b>) -- Block graph information starting at this node</li>
</ul>
<dl> 
<dt><b>Object BlockGraphInfo (Since: 8.0)</b></dt> 
<dd>Information about all nodes in a block (sub)graph in the form of <b>BlockNodeInfo</b> data. The base <b>BlockNodeInfo</b> struct contains the information for the (sub)graph's root node.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>children</b> (<b>[</b><b>BlockChildInfo</b><b>]</b>) -- Array of links to this node's child nodes' information</li> <li>The members of <b>BlockNodeInfo</b>.</li>
</ul>
<dl> 
<dt><b>Object ImageCheck (Since: 1.4)</b></dt> 
<dd>Information about a QEMU image file check</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>filename</b> (<b>string</b>) -- name of the image file checked</li> <li><b>format</b> (<b>string</b>) -- format of the image file checked</li> <li><b>check-errors</b> (<b>int</b>) -- number of unexpected errors occurred during check</li> <li><b>image-end-offset</b> (<b>int</b>, <i>optional</i>) -- offset (in bytes) where the image ends, this field is present if the driver for the image format supports it</li> <li><b>corruptions</b> (<b>int</b>, <i>optional</i>) -- number of corruptions found during the check if any</li> <li><b>leaks</b> (<b>int</b>, <i>optional</i>) -- number of leaks found during the check if any</li> <li><b>corruptions-fixed</b> (<b>int</b>, <i>optional</i>) -- number of corruptions fixed during the check if any</li> <li><b>leaks-fixed</b> (<b>int</b>, <i>optional</i>) -- number of leaks fixed during the check if any</li> <li><b>total-clusters</b> (<b>int</b>, <i>optional</i>) -- total number of clusters, this field is present if the driver for the image format supports it</li> <li><b>allocated-clusters</b> (<b>int</b>, <i>optional</i>) -- total number of allocated clusters, this field is present if the driver for the image format supports it</li> <li><b>fragmented-clusters</b> (<b>int</b>, <i>optional</i>) -- total number of fragmented clusters, this field is present if the driver for the image format supports it</li> <li><b>compressed-clusters</b> (<b>int</b>, <i>optional</i>) -- total number of compressed clusters, this field is present if the driver for the image format supports it</li>
</ul>
<dl> 
<dt><b>Object MapEntry (Since: 2.6)</b></dt> 
<dd>Mapping information from a virtual block range to a host file range</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>start</b> (<b>int</b>) -- virtual (guest) offset of the first byte described by this entry</li> <li><b>length</b> (<b>int</b>) -- the number of bytes of the mapped virtual range</li> <li><b>data</b> (<b>boolean</b>) -- reading the image will actually read data from a file (in particular, if <b>offset</b> is present this means that the sectors are not simply preallocated, but contain actual data in raw format)</li> <li><b>zero</b> (<b>boolean</b>) -- whether the virtual blocks read as zeroes</li> <li><b>compressed</b> (<b>boolean</b>) -- true if the data is stored compressed (since 8.2)</li> <li><b>depth</b> (<b>int</b>) -- number of layers (0 = top image, 1 = top image's backing file, ..., n - 1 = bottom image (where n is the number of images in the chain)) before reaching one for which the range is allocated</li> <li><b>present</b> (<b>boolean</b>) -- true if this layer provides the data, false if adding a backing layer could impact this region (since 6.1)</li> <li><b>offset</b> (<b>int</b>, <i>optional</i>) -- if present, the image file stores the data for this range in raw format at the given (host) offset</li> <li><b>filename</b> (<b>string</b>, <i>optional</i>) -- filename that is referred to by <b>offset</b></li>
</ul>
<dl> 
<dt><b>Object BlockdevCacheInfo (Since: 2.3)</b></dt> 
<dd>Cache mode information for a block device</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>writeback</b> (<b>boolean</b>) -- true if writeback mode is enabled</li> <li><b>direct</b> (<b>boolean</b>) -- true if the host page cache is bypassed (O_DIRECT)</li> <li><b>no-flush</b> (<b>boolean</b>) -- true if flush requests are ignored for the device</li>
</ul>
<dl> 
<dt><b>Object BlockdevChild (Since: 10.1)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>child</b> (<b>string</b>) -- The name of the child, for example 'file' or 'backing'.</li> <li><b>node-name</b> (<b>string</b>) -- The name of the child's block driver node.</li>
</ul>
<dl> 
<dt><b>Object BlockDeviceInfo (Since: 0.14)</b></dt> 
<dd>Information about the backing device for a block device.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>file</b> (<b>string</b>) -- the filename of the backing device</li> <li><b>node-name</b> (<b>string</b>) -- the name of the block driver node (Since 2.0)</li> <li><b>ro</b> (<b>boolean</b>) -- true if the backing device was open read-only</li> <li><b>drv</b> (<b>string</b>) -- the name of the block format used to open the backing device. As of 0.14 this can be: 'blkdebug', 'bochs', 'cloop', 'cow', 'dmg', 'file', 'file', 'ftp', 'ftps', 'host_cdrom', 'host_device', 'http', 'https', 'luks', 'nbd', 'parallels', 'qcow', 'qcow2', 'raw', 'vdi', 'vmdk', 'vpc', 'vvfat' 2.2: 'archipelago' added, 'cow' dropped 2.3: 'host_floppy' deprecated 2.5: 'host_floppy' dropped 2.6: 'luks' added 2.8: 'replication' added, 'tftp' dropped 2.9: 'archipelago' dropped</li> <li><b>backing_file</b> (<b>string</b>, <i>optional</i>) -- the name of the backing file (for copy-on-write)</li> <li><b>backing_file_depth</b> (<b>int</b>) -- number of files in the backing file chain (since: 1.2)</li> <li><b>children</b> (<b>[</b><b>BlockdevChild</b><b>]</b>) -- Information about child block nodes. (since: 10.1)</li> <li><b>active</b> (<b>boolean</b>) -- true if the backend is active; typical cases for inactive backends are on the migration source instance after migration completes and on the destination before it completes. (since: 10.0)</li> <li><b>encrypted</b> (<b>boolean</b>) -- true if the backing device is encrypted</li> <li><b>detect_zeroes</b> (<b>BlockdevDetectZeroesOptions</b>) -- detect and optimize zero writes (Since 2.1)</li> <li><b>bps</b> (<b>int</b>) -- total throughput limit in bytes per second is specified</li> <li><b>bps_rd</b> (<b>int</b>) -- read throughput limit in bytes per second is specified</li> <li><b>bps_wr</b> (<b>int</b>) -- write throughput limit in bytes per second is specified</li> <li><b>iops</b> (<b>int</b>) -- total I/O operations per second is specified</li> <li><b>iops_rd</b> (<b>int</b>) -- read I/O operations per second is specified</li> <li><b>iops_wr</b> (<b>int</b>) -- write I/O operations per second is specified</li> <li><b>image</b> (<b>ImageInfo</b>) -- the info of image used (since: 1.6)</li> <li><b>bps_max</b> (<b>int</b>, <i>optional</i>) -- total throughput limit during bursts, in bytes (Since 1.7)</li> <li><b>bps_rd_max</b> (<b>int</b>, <i>optional</i>) -- read throughput limit during bursts, in bytes (Since 1.7)</li> <li><b>bps_wr_max</b> (<b>int</b>, <i>optional</i>) -- write throughput limit during bursts, in bytes (Since 1.7)</li> <li><b>iops_max</b> (<b>int</b>, <i>optional</i>) -- total I/O operations per second during bursts, in bytes (Since 1.7)</li> <li><b>iops_rd_max</b> (<b>int</b>, <i>optional</i>) -- read I/O operations per second during bursts, in bytes (Since 1.7)</li> <li><b>iops_wr_max</b> (<b>int</b>, <i>optional</i>) -- write I/O operations per second during bursts, in bytes (Since 1.7)</li> <li><b>bps_max_length</b> (<b>int</b>, <i>optional</i>) -- maximum length of the <b>bps_max</b> burst period, in seconds. (Since 2.6)</li> <li><b>bps_rd_max_length</b> (<b>int</b>, <i>optional</i>) -- maximum length of the <b>bps_rd_max</b> burst period, in seconds. (Since 2.6)</li> <li><b>bps_wr_max_length</b> (<b>int</b>, <i>optional</i>) -- maximum length of the <b>bps_wr_max</b> burst period, in seconds. (Since 2.6)</li> <li><b>iops_max_length</b> (<b>int</b>, <i>optional</i>) -- maximum length of the <b>iops</b> burst period, in seconds. (Since 2.6)</li> <li><b>iops_rd_max_length</b> (<b>int</b>, <i>optional</i>) -- maximum length of the <b>iops_rd_max</b> burst period, in seconds. (Since 2.6)</li> <li><b>iops_wr_max_length</b> (<b>int</b>, <i>optional</i>) -- maximum length of the <b>iops_wr_max</b> burst period, in seconds. (Since 2.6)</li> <li><b>iops_size</b> (<b>int</b>, <i>optional</i>) -- an I/O size in bytes (Since 1.7)</li> <li><b>group</b> (<b>string</b>, <i>optional</i>) -- throttle group name (Since 2.4)</li> <li><b>cache</b> (<b>BlockdevCacheInfo</b>) -- the cache mode used for the block device (since: 2.3)</li> <li><b>write_threshold</b> (<b>int</b>) -- configured write threshold for the device. 0 if disabled. (Since 2.3)</li> <li><b>dirty-bitmaps</b> (<b>[</b><b>BlockDirtyInfo</b><b>]</b>, <i>optional</i>) -- dirty bitmaps information (only present if node has one or more dirty bitmaps) (Since 4.2)</li>
</ul>
<dl> 
<dt><b>Enum BlockDeviceIoStatus (Since: 1.0)</b></dt> 
<dd>An enumeration of block device I/O status.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>ok</b> -- The last I/O operation has succeeded</li> <li><b>failed</b> -- The last I/O operation has failed</li> <li><b>nospace</b> -- The last I/O operation has failed due to a no-space condition</li>
</ul>
<dl> 
<dt><b>Object BlockDirtyInfo (Since: 1.3)</b></dt> 
<dd>Block dirty bitmap information.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>name</b> (<b>string</b>, <i>optional</i>) -- the name of the dirty bitmap (Since 2.4)</li> <li><b>count</b> (<b>int</b>) -- number of dirty bytes according to the dirty bitmap</li> <li><b>granularity</b> (<b>int</b>) -- granularity of the dirty bitmap in bytes (since 1.4)</li> <li><b>recording</b> (<b>boolean</b>) -- true if the bitmap is recording new writes from the guest. (since 4.0)</li> <li><b>busy</b> (<b>boolean</b>) -- true if the bitmap is in-use by some operation (NBD or jobs) and cannot be modified via QMP or used by another operation. (since 4.0)</li> <li><b>persistent</b> (<b>boolean</b>) -- true if the bitmap was stored on disk, is scheduled to be stored on disk, or both. (since 4.0)</li> <li><b>inconsistent</b> (<b>boolean</b>, <i>optional</i>) -- true if this is a persistent bitmap that was improperly stored. Implies <b>persistent</b> to be true; <b>recording</b> and <b>busy</b> to be false. This bitmap cannot be used. To remove it, use <b>block-dirty-bitmap-remove</b>. (Since 4.0)</li>
</ul>
<dl> 
<dt><b>Enum Qcow2BitmapInfoFlags (Since: 4.0)</b></dt> 
<dd>An enumeration of flags that a bitmap can report to the user.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>in-use</b> -- This flag is set by any process actively modifying the qcow2 file, and cleared when the updated bitmap is flushed to the qcow2 image. The presence of this flag in an offline image means that the bitmap was not saved correctly after its last usage, and may contain inconsistent data.</li> <li><b>auto</b> -- The bitmap must reflect all changes of the virtual disk by any application that would write to this qcow2 file.</li>
</ul>
<dl> 
<dt><b>Object Qcow2BitmapInfo (Since: 4.0)</b></dt> 
<dd>Qcow2 bitmap information.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>name</b> (<b>string</b>) -- the name of the bitmap</li> <li><b>granularity</b> (<b>int</b>) -- granularity of the bitmap in bytes</li> <li><b>flags</b> (<b>[</b><b>Qcow2BitmapInfoFlags</b><b>]</b>) -- flags of the bitmap</li>
</ul>
<dl> 
<dt><b>Object BlockLatencyHistogramInfo (Since: 4.0)</b></dt> 
<dd>Block latency histogram.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>boundaries</b> (<b>[</b><b>int</b><b>]</b>) -- list of interval boundary values in nanoseconds, all greater than zero and in ascending order. For example, the list [10, 50, 100] produces the following histogram intervals: [0, 10), [10, 50), [50, 100), [100, +inf).</li> <li><b>bins</b> (<b>[</b><b>int</b><b>]</b>) -- <p>list of io request counts corresponding to histogram intervals, one more element than <b>boundaries</b> has. For the example above, <b>bins</b> may be something like [3, 1, 5, 2], and corresponding histogram looks like:</p> </li>
</ul> 
<pre>5|           *
4|           *
3| *         *
2| *         *    *
1| *    *    *    *
 +------------------
     10   50   100
</pre>

<dl> 
<dt><b>Object BlockInfo (Since: 0.14)</b></dt> 
<dd>Block device information. This structure describes a virtual device and the backing device associated with it.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>device</b> (<b>string</b>) -- The device name associated with the virtual device.</li> <li><b>qdev</b> (<b>string</b>, <i>optional</i>) -- The qdev ID, or if no ID is assigned, the QOM path of the block device. (since 2.10)</li> <li><b>type</b> (<b>string</b>) -- This field is returned only for compatibility reasons, it should not be used (always returns 'unknown')</li> <li><b>removable</b> (<b>boolean</b>) -- True if the device supports removable media.</li> <li><b>locked</b> (<b>boolean</b>) -- True if the guest has locked this device from having its media removed</li> <li><b>tray_open</b> (<b>boolean</b>, <i>optional</i>) -- True if the device's tray is open (only present if it has a tray)</li> <li><b>io-status</b> (<b>BlockDeviceIoStatus</b>, <i>optional</i>) -- <b>BlockDeviceIoStatus</b>. Only present if the device supports it and the VM is configured to stop on errors (supported device models: virtio-blk, IDE, SCSI except scsi-generic)</li> <li><b>inserted</b> (<b>BlockDeviceInfo</b>, <i>optional</i>) -- <b>BlockDeviceInfo</b> describing the device if media is present</li>
</ul>
<dl> 
<dt><b>Object BlockMeasureInfo (Since: 2.10)</b></dt> 
<dd>Image file size calculation information. This structure describes the size requirements for creating a new image file. <p>The size requirements depend on the new image file format. File size always equals virtual disk size for the 'raw' format, even for sparse POSIX files. Compact formats such as 'qcow2' represent unallocated and zero regions efficiently so file size may be smaller than virtual disk size.</p> <p>The values are upper bounds that are guaranteed to fit the new image file. Subsequent modification, such as internal snapshot or further bitmap creation, may require additional space and is not covered here.</p> </dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>required</b> (<b>int</b>) -- Size required for a new image file, in bytes, when copying just allocated guest-visible contents.</li> <li><b>fully-allocated</b> (<b>int</b>) -- Image file size, in bytes, once data has been written to all sectors, when copying just guest-visible contents.</li> <li><b>bitmaps</b> (<b>int</b>, <i>optional</i>) -- Additional size required if all the top-level bitmap metadata in the source image were to be copied to the destination, present only when source and destination both support persistent bitmaps. (since 5.1)</li>
</ul>
<dl> 
<dt><b>Command query-block (Since: 0.14)</b></dt> 
<dd>Get a list of <b>BlockInfo</b> for all virtual block devices.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>flat</b> (<b>boolean</b>, <i>optional</i>) -- Omit nested data about the backing image, i.e. <b>BlockInfo</b> member 'inserted.image.backing-image' will be absent. Default is false. (Since 11.0)</dd>
</dl>
<dl> 
<dt><b>Return</b></dt> 
<dd><b>[</b><b>BlockInfo</b><b>]</b> -- a list describing each virtual block device. Filter nodes that were created implicitly are skipped over.</dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;query-block&quot; }
&lt;- {
      &quot;return&quot;:[
         {
            &quot;io-status&quot;: &quot;ok&quot;,
            &quot;device&quot;:&quot;ide0-hd0&quot;,
            &quot;locked&quot;:false,
            &quot;removable&quot;:false,
            &quot;inserted&quot;:{
               &quot;ro&quot;:false,
               &quot;drv&quot;:&quot;qcow2&quot;,
               &quot;encrypted&quot;:false,
               &quot;file&quot;:&quot;disks/test.qcow2&quot;,
               &quot;backing_file_depth&quot;:1,
               &quot;bps&quot;:1000000,
               &quot;bps_rd&quot;:0,
               &quot;bps_wr&quot;:0,
               &quot;iops&quot;:1000000,
               &quot;iops_rd&quot;:0,
               &quot;iops_wr&quot;:0,
               &quot;bps_max&quot;: 8000000,
               &quot;bps_rd_max&quot;: 0,
               &quot;bps_wr_max&quot;: 0,
               &quot;iops_max&quot;: 0,
               &quot;iops_rd_max&quot;: 0,
               &quot;iops_wr_max&quot;: 0,
               &quot;iops_size&quot;: 0,
               &quot;detect_zeroes&quot;: &quot;on&quot;,
               &quot;write_threshold&quot;: 0,
               &quot;image&quot;:{
                  &quot;filename&quot;:&quot;disks/test.qcow2&quot;,
                  &quot;format&quot;:&quot;qcow2&quot;,
                  &quot;virtual-size&quot;:2048000,
                  &quot;backing_file&quot;:&quot;base.qcow2&quot;,
                  &quot;full-backing-filename&quot;:&quot;disks/base.qcow2&quot;,
                  &quot;backing-filename-format&quot;:&quot;qcow2&quot;,
                  &quot;snapshots&quot;:[
                     {
                        &quot;id&quot;: &quot;1&quot;,
                        &quot;name&quot;: &quot;snapshot1&quot;,
                        &quot;vm-state-size&quot;: 0,
                        &quot;date-sec&quot;: 10000200,
                        &quot;date-nsec&quot;: 12,
                        &quot;vm-clock-sec&quot;: 206,
                        &quot;vm-clock-nsec&quot;: 30
                     }
                  ],
                  &quot;backing-image&quot;:{
                      &quot;filename&quot;:&quot;disks/base.qcow2&quot;,
                      &quot;format&quot;:&quot;qcow2&quot;,
                      &quot;virtual-size&quot;:2048000
                  }
               }
            },
            &quot;qdev&quot;: &quot;ide_disk&quot;,
            &quot;type&quot;:&quot;unknown&quot;
         },
         {
            &quot;io-status&quot;: &quot;ok&quot;,
            &quot;device&quot;:&quot;ide1-cd0&quot;,
            &quot;locked&quot;:false,
            &quot;removable&quot;:true,
            &quot;qdev&quot;: &quot;/machine/unattached/device[23]&quot;,
            &quot;tray_open&quot;: false,
            &quot;type&quot;:&quot;unknown&quot;
         },
         {
            &quot;device&quot;:&quot;floppy0&quot;,
            &quot;locked&quot;:false,
            &quot;removable&quot;:true,
            &quot;qdev&quot;: &quot;/machine/unattached/device[20]&quot;,
            &quot;type&quot;:&quot;unknown&quot;
         },
         {
            &quot;device&quot;:&quot;sd0&quot;,
            &quot;locked&quot;:false,
            &quot;removable&quot;:true,
            &quot;type&quot;:&quot;unknown&quot;
         }
      ]
   }
</pre>
<dl> 
<dt><b>Object BlockDeviceTimedStats (Since: 2.5)</b></dt> 
<dd>Statistics of a block device during a given interval of time.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>interval_length</b> (<b>int</b>) -- Interval used for calculating the statistics, in seconds.</li> <li><b>min_rd_latency_ns</b> (<b>int</b>) -- Minimum latency of read operations in the defined interval, in nanoseconds.</li> <li><b>min_wr_latency_ns</b> (<b>int</b>) -- Minimum latency of write operations in the defined interval, in nanoseconds.</li> <li><b>min_zone_append_latency_ns</b> (<b>int</b>) -- Minimum latency of zone append operations in the defined interval, in nanoseconds (since 8.1)</li> <li><b>min_flush_latency_ns</b> (<b>int</b>) -- Minimum latency of flush operations in the defined interval, in nanoseconds.</li> <li><b>max_rd_latency_ns</b> (<b>int</b>) -- Maximum latency of read operations in the defined interval, in nanoseconds.</li> <li><b>max_wr_latency_ns</b> (<b>int</b>) -- Maximum latency of write operations in the defined interval, in nanoseconds.</li> <li><b>max_zone_append_latency_ns</b> (<b>int</b>) -- Maximum latency of zone append operations in the defined interval, in nanoseconds (since 8.1)</li> <li><b>max_flush_latency_ns</b> (<b>int</b>) -- Maximum latency of flush operations in the defined interval, in nanoseconds.</li> <li><b>avg_rd_latency_ns</b> (<b>int</b>) -- Average latency of read operations in the defined interval, in nanoseconds.</li> <li><b>avg_wr_latency_ns</b> (<b>int</b>) -- Average latency of write operations in the defined interval, in nanoseconds.</li> <li><b>avg_zone_append_latency_ns</b> (<b>int</b>) -- Average latency of zone append operations in the defined interval, in nanoseconds (since 8.1)</li> <li><b>avg_flush_latency_ns</b> (<b>int</b>) -- Average latency of flush operations in the defined interval, in nanoseconds.</li> <li><b>avg_rd_queue_depth</b> (<b>number</b>) -- Average number of pending read operations in the defined interval.</li> <li><b>avg_wr_queue_depth</b> (<b>number</b>) -- Average number of pending write operations in the defined interval.</li> <li><b>avg_zone_append_queue_depth</b> (<b>number</b>) -- Average number of pending zone append operations in the defined interval (since 8.1).</li>
</ul>
<dl> 
<dt><b>Object BlockDeviceStats (Since: 0.14)</b></dt> 
<dd>Statistics of a virtual block device or a block backing device.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>rd_bytes</b> (<b>int</b>) -- The number of bytes read by the device.</li> <li><b>wr_bytes</b> (<b>int</b>) -- The number of bytes written by the device.</li> <li><b>zone_append_bytes</b> (<b>int</b>) -- The number of bytes appended by the zoned devices (since 8.1)</li> <li><b>unmap_bytes</b> (<b>int</b>) -- The number of bytes unmapped by the device (Since 4.2)</li> <li><b>rd_operations</b> (<b>int</b>) -- The number of read operations performed by the device.</li> <li><b>wr_operations</b> (<b>int</b>) -- The number of write operations performed by the device.</li> <li><b>zone_append_operations</b> (<b>int</b>) -- The number of zone append operations performed by the zoned devices (since 8.1)</li> <li><b>flush_operations</b> (<b>int</b>) -- The number of cache flush operations performed by the device (since 0.15)</li> <li><b>unmap_operations</b> (<b>int</b>) -- The number of unmap operations performed by the device (Since 4.2)</li> <li><b>rd_total_time_ns</b> (<b>int</b>) -- Total time spent on reads in nanoseconds (since 0.15)</li> <li><b>wr_total_time_ns</b> (<b>int</b>) -- Total time spent on writes in nanoseconds (since 0.15)</li> <li><b>zone_append_total_time_ns</b> (<b>int</b>) -- Total time spent on zone append writes in nanoseconds (since 8.1)</li> <li><b>flush_total_time_ns</b> (<b>int</b>) -- Total time spent on cache flushes in nanoseconds (since 0.15).</li> <li><b>unmap_total_time_ns</b> (<b>int</b>) -- Total time spent on unmap operations in nanoseconds (Since 4.2)</li> <li><b>wr_highest_offset</b> (<b>int</b>) -- The offset after the greatest byte written to the device. The intended use of this information is for growable sparse files (like qcow2) that are used on top of a physical device.</li> <li><b>rd_merged</b> (<b>int</b>) -- Number of read requests that have been merged into another request (Since 2.3).</li> <li><b>wr_merged</b> (<b>int</b>) -- Number of write requests that have been merged into another request (Since 2.3).</li> <li><b>zone_append_merged</b> (<b>int</b>) -- Number of zone append requests that have been merged into another request (since 8.1)</li> <li><b>unmap_merged</b> (<b>int</b>) -- Number of unmap requests that have been merged into another request (Since 4.2)</li> <li><b>idle_time_ns</b> (<b>int</b>, <i>optional</i>) -- Time since the last I/O operation, in nanoseconds. If the field is absent it means that there haven't been any operations yet (Since 2.5).</li> <li><b>failed_rd_operations</b> (<b>int</b>) -- The number of failed read operations performed by the device (Since 2.5)</li> <li><b>failed_wr_operations</b> (<b>int</b>) -- The number of failed write operations performed by the device (Since 2.5)</li> <li><b>failed_zone_append_operations</b> (<b>int</b>) -- The number of failed zone append write operations performed by the zoned devices (since 8.1)</li> <li><b>failed_flush_operations</b> (<b>int</b>) -- The number of failed flush operations performed by the device (Since 2.5)</li> <li><b>failed_unmap_operations</b> (<b>int</b>) -- The number of failed unmap operations performed by the device (Since 4.2)</li> <li><b>invalid_rd_operations</b> (<b>int</b>) -- The number of invalid read operations performed by the device (Since 2.5)</li> <li><b>invalid_wr_operations</b> (<b>int</b>) -- The number of invalid write operations performed by the device (Since 2.5)</li> <li><b>invalid_zone_append_operations</b> (<b>int</b>) -- The number of invalid zone append operations performed by the zoned device (since 8.1)</li> <li><b>invalid_flush_operations</b> (<b>int</b>) -- The number of invalid flush operations performed by the device (Since 2.5)</li> <li><b>invalid_unmap_operations</b> (<b>int</b>) -- The number of invalid unmap operations performed by the device (Since 4.2)</li> <li><b>account_invalid</b> (<b>boolean</b>) -- Whether invalid operations are included in the last access statistics (Since 2.5)</li> <li><b>account_failed</b> (<b>boolean</b>) -- Whether failed operations are included in the latency and last access statistics (Since 2.5)</li> <li><b>timed_stats</b> (<b>[</b><b>BlockDeviceTimedStats</b><b>]</b>) -- Statistics specific to the set of previously defined intervals of time (Since 2.5)</li> <li><b>rd_latency_histogram</b> (<b>BlockLatencyHistogramInfo</b>, <i>optional</i>) -- <b>BlockLatencyHistogramInfo</b>. (Since 4.0)</li> <li><b>wr_latency_histogram</b> (<b>BlockLatencyHistogramInfo</b>, <i>optional</i>) -- <b>BlockLatencyHistogramInfo</b>. (Since 4.0)</li> <li><b>zone_append_latency_histogram</b> (<b>BlockLatencyHistogramInfo</b>, <i>optional</i>) -- <b>BlockLatencyHistogramInfo</b>. (since 8.1)</li> <li><b>flush_latency_histogram</b> (<b>BlockLatencyHistogramInfo</b>, <i>optional</i>) -- <b>BlockLatencyHistogramInfo</b>. (Since 4.0)</li>
</ul>
<dl> 
<dt><b>Object BlockStatsSpecificFile (Since: 4.2)</b></dt> 
<dd>File driver statistics</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>discard-nb-ok</b> (<b>int</b>) -- The number of successful discard operations performed by the driver.</li> <li><b>discard-nb-failed</b> (<b>int</b>) -- The number of failed discard operations performed by the driver.</li> <li><b>discard-bytes-ok</b> (<b>int</b>) -- The number of bytes discarded by the driver.</li>
</ul>
<dl> 
<dt><b>Object BlockStatsSpecificNvme (Since: 5.2)</b></dt> 
<dd>NVMe driver statistics</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>completion-errors</b> (<b>int</b>) -- The number of completion errors.</li> <li><b>aligned-accesses</b> (<b>int</b>) -- The number of aligned accesses performed by the driver.</li> <li><b>unaligned-accesses</b> (<b>int</b>) -- The number of unaligned accesses performed by the driver.</li>
</ul>
<dl> 
<dt><b>Object BlockStatsSpecific (Since: 4.2)</b></dt> 
<dd>Block driver specific statistics</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>driver</b> (<b>BlockdevDriver</b>) -- block driver name</li> <li>When <b>driver</b> is <b>file</b>: The members of <b>BlockStatsSpecificFile</b>.</li> <li>When <b>driver</b> is <b>host_device</b>: The members of <b>BlockStatsSpecificFile</b>.</li> <li>When <b>driver</b> is <b>nvme</b>: The members of <b>BlockStatsSpecificNvme</b>.</li>
</ul>
<dl> 
<dt><b>Object BlockStats (Since: 0.14)</b></dt> 
<dd>Statistics of a virtual block device or a block backing device.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>device</b> (<b>string</b>, <i>optional</i>) -- If the stats are for a virtual block device, the name corresponding to the virtual block device.</li> <li><b>node-name</b> (<b>string</b>, <i>optional</i>) -- The node name of the device. (Since 2.3)</li> <li><b>qdev</b> (<b>string</b>, <i>optional</i>) -- The qdev ID, or if no ID is assigned, the QOM path of the block device. (since 3.0)</li> <li><b>stats</b> (<b>BlockDeviceStats</b>) -- A <b>BlockDeviceStats</b> for the device.</li> <li><b>driver-specific</b> (<b>BlockStatsSpecific</b>, <i>optional</i>) -- Optional driver-specific stats. (Since 4.2)</li> <li><b>parent</b> (<b>BlockStats</b>, <i>optional</i>) -- This describes the file block device if it has one. Contains recursively the statistics of the underlying protocol (e.g. the host file for a qcow2 image). If there is no underlying protocol, this field is omitted</li> <li><b>backing</b> (<b>BlockStats</b>, <i>optional</i>) -- This describes the backing block device if it has one. (Since 2.0)</li>
</ul>
<dl> 
<dt><b>Command query-blockstats (Since: 0.14)</b></dt> 
<dd>Query the <b>BlockStats</b> for all virtual block devices.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>query-nodes</b> (<b>boolean</b>, <i>optional</i>) -- If true, the command will query all the block nodes that have a node name, in a list which will include &quot;parent&quot; information, but not &quot;backing&quot;. If false or omitted, the behavior is as before - query all the device backends, recursively including their &quot;parent&quot; and &quot;backing&quot;. Filter nodes that were created implicitly are skipped over in this mode. (Since 2.3)</dd>
</dl>
<dl> 
<dt><b>Return</b></dt> 
<dd><b>[</b><b>BlockStats</b><b>]</b> -- A list of statistics for each virtual block device.</dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;query-blockstats&quot; }
&lt;- {
      &quot;return&quot;:[
         {
            &quot;device&quot;:&quot;ide0-hd0&quot;,
            &quot;parent&quot;:{
               &quot;stats&quot;:{
                  &quot;wr_highest_offset&quot;:3686448128,
                  &quot;wr_bytes&quot;:9786368,
                  &quot;wr_operations&quot;:751,
                  &quot;rd_bytes&quot;:122567168,
                  &quot;rd_operations&quot;:36772
                  &quot;wr_total_times_ns&quot;:313253456
                  &quot;rd_total_times_ns&quot;:3465673657
                  &quot;flush_total_times_ns&quot;:49653
                  &quot;flush_operations&quot;:61,
                  &quot;rd_merged&quot;:0,
                  &quot;wr_merged&quot;:0,
                  &quot;idle_time_ns&quot;:2953431879,
                  &quot;account_invalid&quot;:true,
                  &quot;account_failed&quot;:false
               }
            },
            &quot;stats&quot;:{
               &quot;wr_highest_offset&quot;:2821110784,
               &quot;wr_bytes&quot;:9786368,
               &quot;wr_operations&quot;:692,
               &quot;rd_bytes&quot;:122739200,
               &quot;rd_operations&quot;:36604
               &quot;flush_operations&quot;:51,
               &quot;wr_total_times_ns&quot;:313253456
               &quot;rd_total_times_ns&quot;:3465673657
               &quot;flush_total_times_ns&quot;:49653,
               &quot;rd_merged&quot;:0,
               &quot;wr_merged&quot;:0,
               &quot;idle_time_ns&quot;:2953431879,
               &quot;account_invalid&quot;:true,
               &quot;account_failed&quot;:false
            },
            &quot;qdev&quot;: &quot;/machine/unattached/device[23]&quot;
         },
         {
            &quot;device&quot;:&quot;ide1-cd0&quot;,
            &quot;stats&quot;:{
               &quot;wr_highest_offset&quot;:0,
               &quot;wr_bytes&quot;:0,
               &quot;wr_operations&quot;:0,
               &quot;rd_bytes&quot;:0,
               &quot;rd_operations&quot;:0
               &quot;flush_operations&quot;:0,
               &quot;wr_total_times_ns&quot;:0
               &quot;rd_total_times_ns&quot;:0
               &quot;flush_total_times_ns&quot;:0,
               &quot;rd_merged&quot;:0,
               &quot;wr_merged&quot;:0,
               &quot;account_invalid&quot;:false,
               &quot;account_failed&quot;:false
            },
            &quot;qdev&quot;: &quot;/machine/unattached/device[24]&quot;
         },
         {
            &quot;device&quot;:&quot;floppy0&quot;,
            &quot;stats&quot;:{
               &quot;wr_highest_offset&quot;:0,
               &quot;wr_bytes&quot;:0,
               &quot;wr_operations&quot;:0,
               &quot;rd_bytes&quot;:0,
               &quot;rd_operations&quot;:0
               &quot;flush_operations&quot;:0,
               &quot;wr_total_times_ns&quot;:0
               &quot;rd_total_times_ns&quot;:0
               &quot;flush_total_times_ns&quot;:0,
               &quot;rd_merged&quot;:0,
               &quot;wr_merged&quot;:0,
               &quot;account_invalid&quot;:false,
               &quot;account_failed&quot;:false
            },
            &quot;qdev&quot;: &quot;/machine/unattached/device[16]&quot;
         },
         {
            &quot;device&quot;:&quot;sd0&quot;,
            &quot;stats&quot;:{
               &quot;wr_highest_offset&quot;:0,
               &quot;wr_bytes&quot;:0,
               &quot;wr_operations&quot;:0,
               &quot;rd_bytes&quot;:0,
               &quot;rd_operations&quot;:0
               &quot;flush_operations&quot;:0,
               &quot;wr_total_times_ns&quot;:0
               &quot;rd_total_times_ns&quot;:0
               &quot;flush_total_times_ns&quot;:0,
               &quot;rd_merged&quot;:0,
               &quot;wr_merged&quot;:0,
               &quot;account_invalid&quot;:false,
               &quot;account_failed&quot;:false
            }
         }
      ]
   }
</pre>
<dl> 
<dt><b>Enum BlockdevOnError (Since: 1.3)</b></dt> 
<dd>An enumeration of possible behaviors for errors on I/O operations. The exact meaning depends on whether the I/O was initiated by a guest or by a block job</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>report</b> -- for guest operations, report the error to the guest; for jobs, cancel the job</li> <li><b>ignore</b> -- ignore the error, only report a QMP event (<b>BLOCK_IO_ERROR</b> or <b>BLOCK_JOB_ERROR</b>). The backup, mirror and commit block jobs retry the failing request later and may still complete successfully. The stream block job continues to stream and will complete with an error.</li> <li><b>enospc</b> -- same as <b>stop</b> on ENOSPC, same as <b>report</b> otherwise.</li> <li><b>stop</b> -- for guest operations, stop the virtual machine; for jobs, pause the job</li> <li><b>auto</b> -- inherit the error handling policy of the backend (since: 2.7)</li>
</ul>
<dl> 
<dt><b>Enum MirrorSyncMode (Since: 1.3)</b></dt> 
<dd>An enumeration of possible behaviors for the initial synchronization phase of storage mirroring.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>top</b> -- copies data in the topmost image to the destination</li> <li><b>full</b> -- copies data from all images to the destination</li> <li><b>none</b> -- only copy data written from now on</li> <li><b>incremental</b> -- only copy data described by the dirty bitmap. (since: 2.4)</li> <li><b>bitmap</b> -- only copy data described by the dirty bitmap. Behavior on completion is determined by the <b>BitmapSyncMode</b>. (since: 4.2)</li>
</ul>
<dl> 
<dt><b>Enum BitmapSyncMode (Since: 4.2)</b></dt> 
<dd>An enumeration of possible behaviors for the synchronization of a bitmap when used for data copy operations.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>on-success</b> -- The bitmap is only synced when the operation is successful. This is the behavior always used for incremental backups.</li> <li><b>never</b> -- The bitmap is never synchronized with the operation, and is treated solely as a read-only manifest of blocks to copy.</li> <li><b>always</b> -- The bitmap is always synchronized with the operation, regardless of whether or not the operation was successful.</li>
</ul>
<dl> 
<dt><b>Enum MirrorCopyMode (Since: 3.0)</b></dt> 
<dd>An enumeration whose values tell the mirror block job when to trigger writes to the target.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>background</b> -- copy data in background only.</li> <li><b>write-blocking</b> -- when data is written to the source, write it (synchronously) to the target as well. In addition, data is copied in background just like in <b>background</b> mode.</li>
</ul>
<dl> 
<dt><b>Object BlockJobInfoMirror (Since: 8.2)</b></dt> 
<dd>Information specific to mirror block jobs.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>actively-synced</b> (<b>boolean</b>) -- Whether the source is actively synced to the target, i.e. same data and new writes are done synchronously to both.</dd>
</dl>
<dl> 
<dt><b>Object BlockJobInfo (Since: 1.1)</b></dt> 
<dd>Information about a long-running block device operation.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>type</b> (<b>JobType</b>) -- the job type ('stream' for image streaming)</li> <li><b>device</b> (<b>string</b>) -- The job identifier. Originally the device name but other values are allowed since QEMU 2.7</li> <li><b>len</b> (<b>int</b>) -- Estimated <b>offset</b> value at the completion of the job. This value can arbitrarily change while the job is running, in both directions.</li> <li><b>offset</b> (<b>int</b>) -- Progress made until now. The unit is arbitrary and the value can only meaningfully be used for the ratio of <b>offset</b> to <b>len</b>. The value is monotonically increasing.</li> <li><b>busy</b> (<b>boolean</b>) -- false if the job is known to be in a quiescent state, with no pending I/O. (Since 1.3)</li> <li><b>paused</b> (<b>boolean</b>) -- whether the job is paused or, if <b>busy</b> is true, will pause itself as soon as possible. (Since 1.3)</li> <li><b>speed</b> (<b>int</b>) -- the rate limit, bytes per second</li> <li><b>io-status</b> (<b>BlockDeviceIoStatus</b>) -- the status of the job (since 1.3)</li> <li><b>ready</b> (<b>boolean</b>) -- true if the job may be completed (since 2.2)</li> <li><b>status</b> (<b>JobStatus</b>) -- Current job state/status (since 2.12)</li> <li><b>auto-finalize</b> (<b>boolean</b>) -- Job will finalize itself when PENDING, moving to the CONCLUDED state. (since 2.12)</li> <li><b>auto-dismiss</b> (<b>boolean</b>) -- Job will dismiss itself when CONCLUDED, and disappear. (since 2.12)</li> <li><b>error</b> (<b>string</b>, <i>optional</i>) -- Error information if the job did not complete successfully. Not set if the job completed successfully. (since 2.12.1)</li> <li>When <b>type</b> is <b>mirror</b>: The members of <b>BlockJobInfoMirror</b>.</li>
</ul>
<dl> 
<dt><b>Command query-block-jobs (Since: 1.1)</b></dt> 
<dd>Return information about long-running block device operations.</dd>
</dl> <dl> 
<dt><b>Return</b></dt> 
<dd><b>[</b><b>BlockJobInfo</b><b>]</b> -- a list of job info for each active block job</dd>
</dl>
<dl> 
<dt><b>Command block_resize (Since: 0.14)</b></dt> 
<dd>Resize a block image while a guest is running. <p>Either <b>device</b> or <b>node-name</b> must be set but not both.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>device</b> (<b>string</b>, <i>optional</i>) -- the name of the device to get the image resized</li> <li><b>node-name</b> (<b>string</b>, <i>optional</i>) -- graph node name to get the image resized (Since 2.0)</li> <li><b>size</b> (<b>int</b>) -- new image size in bytes</li>
</ul>
<dl> 
<dt><b>Errors</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>If <b>device</b> is not a valid block device, DeviceNotFound</dd>
</dl>

 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;block_resize&quot;,
     &quot;arguments&quot;: { &quot;device&quot;: &quot;scratch&quot;, &quot;size&quot;: 1073741824 } }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Enum NewImageMode (Since: 1.1)</b></dt> 
<dd>An enumeration that tells QEMU how to set the backing file path in a new image file.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>existing</b> -- QEMU should look for an existing image file.</li> <li><b>absolute-paths</b> -- QEMU should create a new image with absolute paths for the backing file. If there is no backing file available, the new image will not be backed either.</li>
</ul>
<dl> 
<dt><b>Object BlockdevSnapshotSync</b></dt> 
<dd>Either <b>device</b> or <b>node-name</b> must be set but not both.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>device</b> (<b>string</b>, <i>optional</i>) -- the name of the device to take a snapshot of.</li> <li><b>node-name</b> (<b>string</b>, <i>optional</i>) -- graph node name to generate the snapshot from (Since 2.0)</li> <li><b>snapshot-file</b> (<b>string</b>) -- the target of the new overlay image. If the file exists, or if it is a device, the overlay will be created in the existing file/device. Otherwise, a new file will be created.</li> <li><b>snapshot-node-name</b> (<b>string</b>, <i>optional</i>) -- the graph node name of the new image (Since 2.0)</li> <li><b>format</b> (<b>string</b>, <i>optional</i>) -- the format of the overlay image, default is 'qcow2'.</li> <li><b>mode</b> (<b>NewImageMode</b>, <i>optional</i>) -- whether and how QEMU should create a new image, default is 'absolute-paths'.</li>
</ul>
<dl> 
<dt><b>Object BlockdevSnapshot (Since: 2.5)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>node</b> (<b>string</b>) -- device or node name that will have a snapshot taken.</li> <li><b>overlay</b> (<b>string</b>) -- reference to the existing block device that will become the overlay of <b>node</b>, as part of taking the snapshot. It must not have a current backing file (this can be achieved by passing &quot;backing&quot;: null to <b>blockdev-add</b>).</li>
</ul>
<dl> 
<dt><b>Object BackupPerf (Since: 6.0)</b></dt> 
<dd>Optional parameters for backup. These parameters don't affect functionality, but may significantly affect performance.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>use-copy-range</b> (<b>boolean</b>, <i>optional</i>) -- Use copy offloading. Default false.</li> <li><b>max-workers</b> (<b>int</b>, <i>optional</i>) -- Maximum number of parallel requests for the sustained background copying process. Doesn't influence copy-before-write operations. Default 64.</li> <li><b>max-chunk</b> (<b>int</b>, <i>optional</i>) -- Maximum request length for the sustained background copying process. Doesn't influence copy-before-write operations. 0 means unlimited. If max-chunk is non-zero then it should not be less than job cluster size which is calculated as maximum of target image cluster size and 64k. Default 0.</li> <li><b>min-cluster-size</b> (<b>int</b>, <i>optional</i>) -- Minimum size of blocks used by copy-before-write and background copy operations. Has to be a power of 2. No effect if smaller than the maximum of the target's cluster size and 64 KiB. Default 0. (Since 9.2)</li>
</ul>
<dl> 
<dt><b>Object BackupCommon (Since: 4.2)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>job-id</b> (<b>string</b>, <i>optional</i>) -- identifier for the newly-created block job. If omitted, the device name will be used. (Since 2.7)</li> <li><b>device</b> (<b>string</b>) -- the device name or node-name of a root node which should be copied.</li> <li><b>sync</b> (<b>MirrorSyncMode</b>) -- what parts of the disk image should be copied to the destination (all the disk, only the sectors allocated in the topmost image, from a dirty bitmap, or only new I/O).</li> <li><b>speed</b> (<b>int</b>, <i>optional</i>) -- the maximum speed, in bytes per second. The default is 0, for unlimited.</li> <li><b>bitmap</b> (<b>string</b>, <i>optional</i>) -- The name of a dirty bitmap to use. Must be present if sync is &quot;bitmap&quot; or &quot;incremental&quot;. Can be present if sync is &quot;full&quot; or &quot;top&quot;. Must not be present otherwise. (Since 2.4 (<b>drive-backup</b>), 3.1 (<b>blockdev-backup</b>))</li> <li><b>bitmap-mode</b> (<b>BitmapSyncMode</b>, <i>optional</i>) -- Specifies the type of data the bitmap should contain after the operation concludes. Must be present if a bitmap was provided, must <b>not</b> be present otherwise. (Since 4.2)</li> <li><b>compress</b> (<b>boolean</b>, <i>optional</i>) -- true to compress data, if the target format supports it. (default: false) (since 2.8)</li> <li><b>on-source-error</b> (<b>BlockdevOnError</b>, <i>optional</i>) -- the action to take on an error on the source, default 'report'. 'stop' and 'enospc' can only be used if the block device supports io-status (see <b>BlockInfo</b>).</li> <li><b>on-target-error</b> (<b>BlockdevOnError</b>, <i>optional</i>) -- the action to take on an error on the target, default 'report' (no limitations, since this applies to a different block device than <b>device</b>).</li> <li><b>on-cbw-error</b> (<b>OnCbwError</b>, <i>optional</i>) -- policy defining behavior on I/O errors in copy-before-write jobs; defaults to break-guest-write. (Since 10.1)</li> <li><b>auto-finalize</b> (<b>boolean</b>, <i>optional</i>) -- When false, this job will wait in a PENDING state after it has finished its work, waiting for <b>job-finalize</b> before making any block graph changes. When true, this job will automatically perform its abort or commit actions. Defaults to true. (Since 2.12)</li> <li><b>auto-dismiss</b> (<b>boolean</b>, <i>optional</i>) -- When false, this job will wait in a CONCLUDED state after it has completely ceased all work, and awaits <b>job-dismiss</b>. When true, this job will automatically disappear without user intervention. Defaults to true. (Since 2.12)</li> <li><b>filter-node-name</b> (<b>string</b>, <i>optional</i>) -- the node name that should be assigned to the filter driver that the backup job inserts into the graph above node specified by <b>drive</b>. If this option is not given, a node name is autogenerated. (Since: 4.2)</li> <li><b>discard-source</b> (<b>boolean</b>, <i>optional</i>) -- Discard blocks on source which have already been copied to the target. (Since 9.1)</li> <li><b>x-perf</b> (<b>BackupPerf</b>, <i>optional</i>) -- Performance options. (Since 6.0)</li>
</ul>
<dl> 
<dt><b>Features</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>unstable</b> -- Member <b>x-perf</b> is experimental.</dd>
</dl>
<p><b>Note:</b></p> <p><b>on-source-error</b> and <b>on-target-error</b> only affect background I/O. If an error occurs during a guest write request, the device's rerror/werror actions will be used.</p><dl> 
<dt><b>Object DriveBackup (Since: 1.6)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>target</b> (<b>string</b>) -- the target of the new image. If the file exists, or if it is a device, the existing file/device will be used as the new destination. If it does not exist, a new file will be created.</li> <li><b>format</b> (<b>string</b>, <i>optional</i>) -- the format of the new destination, default is to probe if <b>mode</b> is 'existing', else the format of the source</li> <li><b>mode</b> (<b>NewImageMode</b>, <i>optional</i>) -- whether and how QEMU should create a new image, default is 'absolute-paths'.</li> <li>The members of <b>BackupCommon</b>.</li>
</ul>
<dl> 
<dt><b>Object BlockdevBackup (Since: 2.3)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>target</b> (<b>string</b>) -- the device name or node-name of the backup target node.</li> <li>The members of <b>BackupCommon</b>.</li>
</ul>
<dl> 
<dt><b>Command blockdev-snapshot-sync (Since: 0.14)</b></dt> 
<dd>Takes a synchronous snapshot of a block device.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>The members of <b>BlockdevSnapshotSync</b>.</dd>
</dl>
<dl> 
<dt><b>Errors</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>If <b>device</b> is not a valid block device, DeviceNotFound</dd>
</dl>

 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;blockdev-snapshot-sync&quot;,
     &quot;arguments&quot;: { &quot;device&quot;: &quot;ide-hd0&quot;,
                    &quot;snapshot-file&quot;:
                    &quot;/some/place/my-image&quot;,
                    &quot;format&quot;: &quot;qcow2&quot; } }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Command blockdev-snapshot (Since: 2.5)</b></dt> 
<dd>Takes a snapshot of a block device. <p>Take a snapshot, by installing 'node' as the backing image of 'overlay'. Additionally, if 'node' is associated with a block device, the block device changes to using 'overlay' as its new active image.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>The members of <b>BlockdevSnapshot</b>.</dd>
</dl>
<dl> 
<dt><b>Features</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>allow-write-only-overlay</b> -- If present, the check whether this operation is safe was relaxed so that it can be used to change backing file of a destination of a <b>blockdev-mirror</b>. (since 5.0)</dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;blockdev-add&quot;,
     &quot;arguments&quot;: { &quot;driver&quot;: &quot;qcow2&quot;,
                    &quot;node-name&quot;: &quot;node1534&quot;,
                    &quot;file&quot;: { &quot;driver&quot;: &quot;file&quot;,
                              &quot;filename&quot;: &quot;hd1.qcow2&quot; },
                    &quot;backing&quot;: null } }
&lt;- { &quot;return&quot;: {} }
-&gt; { &quot;execute&quot;: &quot;blockdev-snapshot&quot;,
     &quot;arguments&quot;: { &quot;node&quot;: &quot;ide-hd0&quot;,
                    &quot;overlay&quot;: &quot;node1534&quot; } }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Command change-backing-file (Since: 2.1)</b></dt> 
<dd>Change the backing file in the image file metadata. This does not cause QEMU to reopen the image file to reparse the backing filename (it may, however, perform a reopen to change permissions from r/o -&gt; r/w -&gt; r/o, if needed). The new backing file string is written into the image file metadata, and the QEMU internal strings are updated.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>image-node-name</b> (<b>string</b>) -- The name of the block driver state node of the image to modify. The &quot;device&quot; argument is used to verify &quot;image-node-name&quot; is in the chain described by &quot;device&quot;.</li> <li><b>device</b> (<b>string</b>) -- The device name or node-name of the root node that owns image-node-name.</li> <li><b>backing-file</b> (<b>string</b>) -- The string to write as the backing file. This string is not validated, so care should be taken when specifying the string or the image chain may not be able to be reopened again.</li>
</ul>
<dl> 
<dt><b>Errors</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>If &quot;device&quot; does not exist or cannot be determined, DeviceNotFound</dd>
</dl>

<dl> 
<dt><b>Command block-commit (Since: 1.3)</b></dt> 
<dd>Live commit of data from overlay image nodes into backing nodes - i.e., writes data between 'top' and 'base' into 'base'. <p>If top == base, that is an error. If top has no overlays on top of it, or if it is in use by a writer, the job will not be completed by itself. The user needs to complete the job with the <b>job-complete</b> command after getting the ready event. (Since 2.0)</p> <p>If the base image is smaller than top, then the base image will be resized to be the same size as top. If top is smaller than the base image, the base will not be truncated. If you want the base image size to match the size of the smaller top, you can safely truncate it yourself once the commit operation successfully completes.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>job-id</b> (<b>string</b>, <i>optional</i>) -- identifier for the newly-created block job. If omitted, the device name will be used. (Since 2.7)</li> <li><b>device</b> (<b>string</b>) -- the device name or node-name of a root node</li> <li><b>base-node</b> (<b>string</b>, <i>optional</i>) -- The node name of the backing image to write data into. If not specified, this is the deepest backing image. (since: 3.1)</li> <li><b>base</b> (<b>string</b>, <i>optional</i>) -- Same as <b>base-node</b>, except that it is a file name rather than a node name. This must be the exact filename string that was used to open the node; other strings, even if addressing the same file, are not accepted</li> <li><b>top-node</b> (<b>string</b>, <i>optional</i>) -- The node name of the backing image within the image chain which contains the topmost data to be committed down. If not specified, this is the active layer. (since: 3.1)</li> <li><b>top</b> (<b>string</b>, <i>optional</i>) -- Same as <b>top-node</b>, except that it is a file name rather than a node name. This must be the exact filename string that was used to open the node; other strings, even if addressing the same file, are not accepted</li> <li><b>backing-file</b> (<b>string</b>, <i>optional</i>) -- <p>The backing file string to write into the overlay image of 'top'. If 'top' does not have an overlay image, or if 'top' is in use by a writer, specifying a backing file string is an error.</p> <p>This filename is not validated. If a pathname string is such that it cannot be resolved by QEMU, that means that subsequent QMP or HMP commands must use node-names for the image in question, as filename lookup methods will fail.</p> <p>If not specified, QEMU will automatically determine the backing file string to use, or error out if there is no obvious choice. Care should be taken when specifying the string, to specify a valid filename or protocol. (Since 2.1)</p>  </li> <li><b>backing-mask-protocol</b> (<b>boolean</b>, <i>optional</i>) -- If true, replace any protocol mentioned in the 'backing file format' with 'raw', rather than storing the protocol name as the backing format. Can be used even when no image header will be updated (default false; since 9.0).</li> <li><b>speed</b> (<b>int</b>, <i>optional</i>) -- the maximum speed, in bytes per second</li> <li><b>on-error</b> (<b>BlockdevOnError</b>, <i>optional</i>) -- the action to take on an error. 'ignore' means that the request should be retried. (default: report; since: 5.0)</li> <li><b>filter-node-name</b> (<b>string</b>, <i>optional</i>) -- the node name that should be assigned to the filter driver that the commit job inserts into the graph above <b>top</b>. If this option is not given, a node name is autogenerated. (Since: 2.9)</li> <li><b>auto-finalize</b> (<b>boolean</b>, <i>optional</i>) -- When false, this job will wait in a PENDING state after it has finished its work, waiting for <b>job-finalize</b> before making any block graph changes. When true, this job will automatically perform its abort or commit actions. Defaults to true. (Since 3.1)</li> <li><b>auto-dismiss</b> (<b>boolean</b>, <i>optional</i>) -- When false, this job will wait in a CONCLUDED state after it has completely ceased all work, and awaits <b>job-dismiss</b>. When true, this job will automatically disappear without user intervention. Defaults to true. (Since 3.1)</li>
</ul>
<dl> 
<dt><b>Features</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>deprecated</b> -- Members <b>base</b> and <b>top</b> are deprecated. Use <b>base-node</b> and <b>top-node</b> instead.</dd>
</dl>
<dl> 
<dt><b>Errors</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>If <b>device</b> does not exist, DeviceNotFound</dd>
</dl>

 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;block-commit&quot;,
     &quot;arguments&quot;: { &quot;device&quot;: &quot;virtio0&quot;,
                    &quot;top&quot;: &quot;/tmp/snap1.qcow2&quot; } }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Command drive-backup (Since: 1.6)</b></dt> 
<dd>This command is deprecated. <p>Start a point-in-time copy of a block device to a new destination. The status of ongoing <b>drive-backup</b> operations can be checked with <b>query-block-jobs</b> where the <b>BlockJobInfo</b>.type field has the value 'backup'. The operation can be stopped before it has completed using the <b>job-cancel</b> or <b>block-job-cancel</b> command.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>The members of <b>DriveBackup</b>.</dd>
</dl>
<dl> 
<dt><b>Features</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>deprecated</b> -- This command is deprecated. Use <b>blockdev-backup</b> instead.</dd>
</dl>
<dl> 
<dt><b>Errors</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>If <b>device</b> is not a valid block device, GenericError</dd>
</dl>

 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;drive-backup&quot;,
     &quot;arguments&quot;: { &quot;device&quot;: &quot;drive0&quot;,
                    &quot;sync&quot;: &quot;full&quot;,
                    &quot;target&quot;: &quot;backup.img&quot; } }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Command blockdev-backup (Since: 2.3)</b></dt> 
<dd>Start a point-in-time copy of a block device to a new destination. The status of ongoing <b>blockdev-backup</b> operations can be checked with <b>query-block-jobs</b> where the <b>BlockJobInfo</b>.type field has the value 'backup'. The operation can be stopped before it has completed using the <b>job-cancel</b> or <b>block-job-cancel</b> command.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>The members of <b>BlockdevBackup</b>.</dd>
</dl>
<dl> 
<dt><b>Errors</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>If <b>device</b> is not a valid block device, DeviceNotFound</dd>
</dl>

 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;blockdev-backup&quot;,
     &quot;arguments&quot;: { &quot;device&quot;: &quot;src-id&quot;,
                    &quot;sync&quot;: &quot;full&quot;,
                    &quot;target&quot;: &quot;tgt-id&quot; } }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Command query-named-block-nodes (Since: 2.0)</b></dt> 
<dd>Get the named block driver list</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>flat</b> (<b>boolean</b>, <i>optional</i>) -- Omit the nested data about backing image (&quot;backing-image&quot; key) if true. Default is false (Since 5.0)</dd>
</dl>
<dl> 
<dt><b>Return</b></dt> 
<dd><b>[</b><b>BlockDeviceInfo</b><b>]</b></dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;query-named-block-nodes&quot; }
&lt;- { &quot;return&quot;: [ { &quot;ro&quot;:false,
                   &quot;drv&quot;:&quot;qcow2&quot;,
                   &quot;encrypted&quot;:false,
                   &quot;file&quot;:&quot;disks/test.qcow2&quot;,
                   &quot;node-name&quot;: &quot;my-node&quot;,
                   &quot;backing_file_depth&quot;:1,
                   &quot;detect_zeroes&quot;:&quot;off&quot;,
                   &quot;bps&quot;:1000000,
                   &quot;bps_rd&quot;:0,
                   &quot;bps_wr&quot;:0,
                   &quot;iops&quot;:1000000,
                   &quot;iops_rd&quot;:0,
                   &quot;iops_wr&quot;:0,
                   &quot;bps_max&quot;: 8000000,
                   &quot;bps_rd_max&quot;: 0,
                   &quot;bps_wr_max&quot;: 0,
                   &quot;iops_max&quot;: 0,
                   &quot;iops_rd_max&quot;: 0,
                   &quot;iops_wr_max&quot;: 0,
                   &quot;iops_size&quot;: 0,
                   &quot;write_threshold&quot;: 0,
                   &quot;image&quot;:{
                      &quot;filename&quot;:&quot;disks/test.qcow2&quot;,
                      &quot;format&quot;:&quot;qcow2&quot;,
                      &quot;virtual-size&quot;:2048000,
                      &quot;backing_file&quot;:&quot;base.qcow2&quot;,
                      &quot;full-backing-filename&quot;:&quot;disks/base.qcow2&quot;,
                      &quot;backing-filename-format&quot;:&quot;qcow2&quot;,
                      &quot;snapshots&quot;:[
                         {
                            &quot;id&quot;: &quot;1&quot;,
                            &quot;name&quot;: &quot;snapshot1&quot;,
                            &quot;vm-state-size&quot;: 0,
                            &quot;date-sec&quot;: 10000200,
                            &quot;date-nsec&quot;: 12,
                            &quot;vm-clock-sec&quot;: 206,
                            &quot;vm-clock-nsec&quot;: 30
                         }
                      ],
                      &quot;backing-image&quot;:{
                          &quot;filename&quot;:&quot;disks/base.qcow2&quot;,
                          &quot;format&quot;:&quot;qcow2&quot;,
                          &quot;virtual-size&quot;:2048000
                      }
                   } } ] }
</pre>
<dl> 
<dt><b>Enum XDbgBlockGraphNodeType (Since: 4.0)</b></dt> 

</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>block-backend</b> -- corresponds to BlockBackend</li> <li><b>block-job</b> -- corresponds to BlockJob</li> <li><b>block-driver</b> -- corresponds to BlockDriverState</li>
</ul>
<dl> 
<dt><b>Object XDbgBlockGraphNode (Since: 4.0)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>id</b> (<b>int</b>) -- Block graph node identifier. This <b>id</b> is generated only for <b>x-debug-query-block-graph</b> and does not relate to any other identifiers in QEMU.</li> <li><b>type</b> (<b>XDbgBlockGraphNodeType</b>) -- Type of graph node. Can be one of block-backend, block-job or block-driver-state.</li> <li><b>name</b> (<b>string</b>) -- Human readable name of the node. Corresponds to node-name for block-driver-state nodes; is not guaranteed to be unique in the whole graph (with block-jobs and block-backends).</li>
</ul>
<dl> 
<dt><b>Enum BlockPermission (Since: 4.0)</b></dt> 
<dd>Enum of base block permissions.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>consistent-read</b> -- A user that has the &quot;permission&quot; of consistent reads is guaranteed that their view of the contents of the block device is complete and self-consistent, representing the contents of a disk at a specific point. For most block devices (including their backing files) this is true, but the property cannot be maintained in a few situations like for intermediate nodes of a commit block job.</li> <li><b>write</b> -- This permission is required to change the visible disk contents.</li> <li><b>write-unchanged</b> -- This permission (which is weaker than BLK_PERM_WRITE) is both enough and required for writes to the block node when the caller promises that the visible disk content doesn't change. As the BLK_PERM_WRITE permission is strictly stronger, either is sufficient to perform an unchanging write.</li> <li><b>resize</b> -- This permission is required to change the size of a block node.</li>
</ul>
<dl> 
<dt><b>Object XDbgBlockGraphEdge (Since: 4.0)</b></dt> 
<dd>Block Graph edge description for <b>x-debug-query-block-graph</b>.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>parent</b> (<b>int</b>) -- parent id</li> <li><b>child</b> (<b>int</b>) -- child id</li> <li><b>name</b> (<b>string</b>) -- name of the relation (examples are 'file' and 'backing')</li> <li><b>perm</b> (<b>[</b><b>BlockPermission</b><b>]</b>) -- granted permissions for the parent operating on the child</li> <li><b>shared-perm</b> (<b>[</b><b>BlockPermission</b><b>]</b>) -- permissions that can still be granted to other users of the child while it is still attached to this parent</li>
</ul>
<dl> 
<dt><b>Object XDbgBlockGraph (Since: 4.0)</b></dt> 
<dd>Block Graph - list of nodes and list of edges.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>nodes</b> (<b>[</b><b>XDbgBlockGraphNode</b><b>]</b>) -- Not documented</li> <li><b>edges</b> (<b>[</b><b>XDbgBlockGraphEdge</b><b>]</b>) -- Not documented</li>
</ul>
<dl> 
<dt><b>Command x-debug-query-block-graph (Since: 4.0)</b></dt> 
<dd>This command is unstable/experimental. <p>Get the block graph.</p> </dd>
</dl> <dl> 
<dt><b>Return</b></dt> 
<dd><b>XDbgBlockGraph</b></dd> 
<dt><b>Features</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>unstable</b> -- This command is meant for debugging.</dd>
</dl>
<dl> 
<dt><b>Command drive-mirror (Since: 1.3)</b></dt> 
<dd>Start mirroring a block device's writes to a new destination. target specifies the target of the new image. If the file exists, or if it is a device, it will be used as the new destination for writes. If it does not exist, a new file will be created. <b>format</b> specifies the format of the mirror image, default is to probe if mode='existing', else the format of the source.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>The members of <b>DriveMirror</b>.</dd>
</dl>
<dl> 
<dt><b>Errors</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>If <b>device</b> is not a valid block device, GenericError</dd>
</dl>

 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;drive-mirror&quot;,
     &quot;arguments&quot;: { &quot;device&quot;: &quot;ide-hd0&quot;,
                    &quot;target&quot;: &quot;/some/place/my-image&quot;,
                    &quot;sync&quot;: &quot;full&quot;,
                    &quot;format&quot;: &quot;qcow2&quot; } }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Object DriveMirror (Since: 1.3)</b></dt> 
<dd>A set of parameters describing drive mirror setup.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>job-id</b> (<b>string</b>, <i>optional</i>) -- identifier for the newly-created block job. If omitted, the device name will be used. (Since 2.7)</li> <li><b>device</b> (<b>string</b>) -- the device name or node-name of a root node whose writes should be mirrored.</li> <li><b>target</b> (<b>string</b>) -- the target of the new image. If the file exists, or if it is a device, the existing file/device will be used as the new destination. If it does not exist, a new file will be created.</li> <li><b>format</b> (<b>string</b>, <i>optional</i>) -- the format of the new destination, default is to probe if <b>mode</b> is 'existing', else the format of the source</li> <li><b>node-name</b> (<b>string</b>, <i>optional</i>) -- the new block driver state node name in the graph (Since 2.1)</li> <li><b>replaces</b> (<b>string</b>, <i>optional</i>) -- with sync=full graph node name to be replaced by the new image when a whole image copy is done. This can be used to repair broken Quorum files. By default, <b>device</b> is replaced, although implicitly created filters on it are kept. (Since 2.1)</li> <li><b>mode</b> (<b>NewImageMode</b>, <i>optional</i>) -- whether and how QEMU should create a new image, default is 'absolute-paths'.</li> <li><b>speed</b> (<b>int</b>, <i>optional</i>) -- the maximum speed, in bytes per second</li> <li><b>sync</b> (<b>MirrorSyncMode</b>) -- what parts of the disk image should be copied to the destination (all the disk, only the sectors allocated in the topmost image, or only new I/O).</li> <li><b>granularity</b> (<b>int</b>, <i>optional</i>) -- granularity of the dirty bitmap, default is 64K if the image format doesn't have clusters, 4K if the clusters are smaller than that, else the cluster size. Must be a power of 2 between 512 and 64M (since 1.4).</li> <li><b>buf-size</b> (<b>int</b>, <i>optional</i>) -- maximum amount of data in flight from source to target (since 1.4).</li> <li><b>on-source-error</b> (<b>BlockdevOnError</b>, <i>optional</i>) -- the action to take on an error on the source, default 'report'. 'stop' and 'enospc' can only be used if the block device supports io-status (see <b>BlockInfo</b>).</li> <li><b>on-target-error</b> (<b>BlockdevOnError</b>, <i>optional</i>) -- the action to take on an error on the target, default 'report' (no limitations, since this applies to a different block device than <b>device</b>).</li> <li><b>unmap</b> (<b>boolean</b>, <i>optional</i>) -- Whether to try to unmap target sectors where source has only zero. If true, and target unallocated sectors will read as zero, target image sectors will be unmapped; otherwise, zeroes will be written. Both will result in identical contents. Default is true. (Since 2.4)</li> <li><b>copy-mode</b> (<b>MirrorCopyMode</b>, <i>optional</i>) -- when to copy data to the destination; defaults to 'background' (Since: 3.0)</li> <li><b>auto-finalize</b> (<b>boolean</b>, <i>optional</i>) -- When false, this job will wait in a PENDING state after it has finished its work, waiting for <b>job-finalize</b> before making any block graph changes. When true, this job will automatically perform its abort or commit actions. Defaults to true. (Since 3.1)</li> <li><b>auto-dismiss</b> (<b>boolean</b>, <i>optional</i>) -- When false, this job will wait in a CONCLUDED state after it has completely ceased all work, and awaits <b>job-dismiss</b>. When true, this job will automatically disappear without user intervention. Defaults to true. (Since 3.1)</li>
</ul>
<dl> 
<dt><b>Object BlockDirtyBitmap (Since: 2.4)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>node</b> (<b>string</b>) -- name of device/node which the bitmap is tracking</li> <li><b>name</b> (<b>string</b>) -- name of the dirty bitmap</li>
</ul>
<dl> 
<dt><b>Object BlockDirtyBitmapAdd (Since: 2.4)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>node</b> (<b>string</b>) -- name of device/node which the bitmap is tracking</li> <li><b>name</b> (<b>string</b>) -- name of the dirty bitmap (must be less than 1024 bytes)</li> <li><b>granularity</b> (<b>int</b>, <i>optional</i>) -- the bitmap granularity, default is 64k for <b>block-dirty-bitmap-add</b></li> <li><b>persistent</b> (<b>boolean</b>, <i>optional</i>) -- the bitmap is persistent, i.e. it will be saved to the corresponding block device image file on its close. For now only Qcow2 disks support persistent bitmaps. Default is false for <b>block-dirty-bitmap-add</b>. (Since: 2.10)</li> <li><b>disabled</b> (<b>boolean</b>, <i>optional</i>) -- the bitmap is created in the disabled state, which means that it will not track drive changes. The bitmap may be enabled with <b>block-dirty-bitmap-enable</b>. Default is false. (Since: 4.0)</li>
</ul>
<dl> 
<dt><b>Alternate BlockDirtyBitmapOrStr (Since: 4.1)</b></dt> 

</dl> <dl> 
<dt><b>Alternatives</b></dt> 

</dl> <ul> <li><b>local</b> (<b>string</b>) -- name of the bitmap, attached to the same node as target bitmap.</li> <li><b>external</b> (<b>BlockDirtyBitmap</b>) -- bitmap with specified node</li>
</ul>
<dl> 
<dt><b>Object BlockDirtyBitmapMerge (Since: 4.0)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>node</b> (<b>string</b>) -- name of device/node which the <b>target</b> bitmap is tracking</li> <li><b>target</b> (<b>string</b>) -- name of the destination dirty bitmap</li> <li><b>bitmaps</b> (<b>[</b><b>BlockDirtyBitmapOrStr</b><b>]</b>) -- name(s) of the source dirty bitmap(s) at <b>node</b> and/or fully specified <b>BlockDirtyBitmap</b> elements. The latter are supported since 4.1.</li>
</ul>
<dl> 
<dt><b>Command block-dirty-bitmap-add (Since: 2.4)</b></dt> 
<dd>Create a dirty bitmap with a name on the node, and start tracking the writes.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>The members of <b>BlockDirtyBitmapAdd</b>.</dd>
</dl>
<dl> 
<dt><b>Errors</b></dt> 

</dl> <ul> <li>If <b>node</b> is not a valid block device or node, DeviceNotFound</li> <li>If <b>name</b> is already taken, GenericError</li>
</ul>

 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;block-dirty-bitmap-add&quot;,
     &quot;arguments&quot;: { &quot;node&quot;: &quot;drive0&quot;, &quot;name&quot;: &quot;bitmap0&quot; } }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Command block-dirty-bitmap-remove (Since: 2.4)</b></dt> 
<dd>Stop write tracking and remove the dirty bitmap that was created with <b>block-dirty-bitmap-add</b>. If the bitmap is persistent, remove it from its storage too.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>The members of <b>BlockDirtyBitmap</b>.</dd>
</dl>
<dl> 
<dt><b>Errors</b></dt> 

</dl> <ul> <li>If <b>node</b> is not a valid block device or node, DeviceNotFound</li> <li>If <b>name</b> is not found, GenericError</li> <li>if <b>name</b> is frozen by an operation, GenericError</li>
</ul>

 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;block-dirty-bitmap-remove&quot;,
     &quot;arguments&quot;: { &quot;node&quot;: &quot;drive0&quot;, &quot;name&quot;: &quot;bitmap0&quot; } }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Command block-dirty-bitmap-clear (Since: 2.4)</b></dt> 
<dd>Clear (reset) a dirty bitmap on the device, so that an incremental backup from this point in time forward will only backup clusters modified after this clear operation.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>The members of <b>BlockDirtyBitmap</b>.</dd>
</dl>
<dl> 
<dt><b>Errors</b></dt> 

</dl> <ul> <li>If <b>node</b> is not a valid block device, DeviceNotFound</li> <li>If <b>name</b> is not found, GenericError</li>
</ul>

 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;block-dirty-bitmap-clear&quot;,
     &quot;arguments&quot;: { &quot;node&quot;: &quot;drive0&quot;, &quot;name&quot;: &quot;bitmap0&quot; } }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Command block-dirty-bitmap-enable (Since: 4.0)</b></dt> 
<dd>Enables a dirty bitmap so that it will begin tracking disk changes.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>The members of <b>BlockDirtyBitmap</b>.</dd>
</dl>
<dl> 
<dt><b>Errors</b></dt> 

</dl> <ul> <li>If <b>node</b> is not a valid block device, DeviceNotFound</li> <li>If <b>name</b> is not found, GenericError</li>
</ul>

 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;block-dirty-bitmap-enable&quot;,
     &quot;arguments&quot;: { &quot;node&quot;: &quot;drive0&quot;, &quot;name&quot;: &quot;bitmap0&quot; } }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Command block-dirty-bitmap-disable (Since: 4.0)</b></dt> 
<dd>Disables a dirty bitmap so that it will stop tracking disk changes.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>The members of <b>BlockDirtyBitmap</b>.</dd>
</dl>
<dl> 
<dt><b>Errors</b></dt> 

</dl> <ul> <li>If <b>node</b> is not a valid block device, DeviceNotFound</li> <li>If <b>name</b> is not found, GenericError</li>
</ul>

 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;block-dirty-bitmap-disable&quot;,
     &quot;arguments&quot;: { &quot;node&quot;: &quot;drive0&quot;, &quot;name&quot;: &quot;bitmap0&quot; } }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Command block-dirty-bitmap-merge (Since: 4.0)</b></dt> 
<dd>Merge dirty bitmaps listed in <b>bitmaps</b> to the <b>target</b> dirty bitmap. Dirty bitmaps in <b>bitmaps</b> will be unchanged, except if it also appears as the <b>target</b> bitmap. Any bits already set in <b>target</b> will still be set after the merge, i.e., this operation does not clear the target. On error, <b>target</b> is unchanged. <p>The resulting bitmap will count as dirty any clusters that were dirty in any of the source bitmaps. This can be used to achieve backup checkpoints, or in simpler usages, to copy bitmaps.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>The members of <b>BlockDirtyBitmapMerge</b>.</dd>
</dl>
<dl> 
<dt><b>Errors</b></dt> 

</dl> <ul> <li>If <b>node</b> is not a valid block device, DeviceNotFound</li> <li>If any bitmap in <b>bitmaps</b> or <b>target</b> is not found, GenericError</li> <li>If any of the bitmaps have different sizes or granularities, GenericError</li>
</ul>

 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;block-dirty-bitmap-merge&quot;,
     &quot;arguments&quot;: { &quot;node&quot;: &quot;drive0&quot;, &quot;target&quot;: &quot;bitmap0&quot;,
                    &quot;bitmaps&quot;: [&quot;bitmap1&quot;] } }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Object BlockDirtyBitmapSha256 (Since: 2.10)</b></dt> 
<dd>SHA256 hash of dirty bitmap data</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>sha256</b> (<b>string</b>) -- ASCII representation of SHA256 bitmap hash</dd>
</dl>
<dl> 
<dt><b>Command x-debug-block-dirty-bitmap-sha256 (Since: 2.10)</b></dt> 
<dd>This command is unstable/experimental. <p>Get bitmap SHA256.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>The members of <b>BlockDirtyBitmap</b>.</dd>
</dl>
<dl> 
<dt><b>Features</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>unstable</b> -- This command is meant for debugging.</dd>
</dl>
<dl> 
<dt><b>Return</b></dt> 
<dd><b>BlockDirtyBitmapSha256</b></dd> 
<dt><b>Errors</b></dt> 

</dl> <ul> <li>If <b>node</b> is not a valid block device, DeviceNotFound</li> <li>If <b>name</b> is not found or if hashing has failed, GenericError</li>
</ul>

<dl> 
<dt><b>Command blockdev-mirror (Since: 2.6)</b></dt> 
<dd>Start mirroring a block device's writes to a new destination.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>job-id</b> (<b>string</b>, <i>optional</i>) -- identifier for the newly-created block job. If omitted, the device name will be used. (Since 2.7)</li> <li><b>device</b> (<b>string</b>) -- The device name or node-name of a root node whose writes should be mirrored.</li> <li><b>target</b> (<b>string</b>) -- the id or node-name of the block device to mirror to. This mustn't be attached to guest.</li> <li><b>replaces</b> (<b>string</b>, <i>optional</i>) -- with sync=full graph node name to be replaced by the new image when a whole image copy is done. This can be used to repair broken Quorum files. By default, <b>device</b> is replaced, although implicitly created filters on it are kept.</li> <li><b>speed</b> (<b>int</b>, <i>optional</i>) -- the maximum speed, in bytes per second</li> <li><b>sync</b> (<b>MirrorSyncMode</b>) -- what parts of the disk image should be copied to the destination (all the disk, only the sectors allocated in the topmost image, or only new I/O).</li> <li><b>granularity</b> (<b>int</b>, <i>optional</i>) -- granularity of the dirty bitmap, default is 64K if the image format doesn't have clusters, 4K if the clusters are smaller than that, else the cluster size. Must be a power of 2 between 512 and 64M</li> <li><b>buf-size</b> (<b>int</b>, <i>optional</i>) -- maximum amount of data in flight from source to target</li> <li><b>on-source-error</b> (<b>BlockdevOnError</b>, <i>optional</i>) -- the action to take on an error on the source, default 'report'. 'stop' and 'enospc' can only be used if the block device supports io-status (see <b>BlockInfo</b>).</li> <li><b>on-target-error</b> (<b>BlockdevOnError</b>, <i>optional</i>) -- the action to take on an error on the target, default 'report' (no limitations, since this applies to a different block device than <b>device</b>).</li> <li><b>filter-node-name</b> (<b>string</b>, <i>optional</i>) -- the node name that should be assigned to the filter driver that the mirror job inserts into the graph above <b>device</b>. If this option is not given, a node name is autogenerated. (Since: 2.9)</li> <li><b>copy-mode</b> (<b>MirrorCopyMode</b>, <i>optional</i>) -- when to copy data to the destination; defaults to 'background' (Since: 3.0)</li> <li><b>auto-finalize</b> (<b>boolean</b>, <i>optional</i>) -- When false, this job will wait in a PENDING state after it has finished its work, waiting for <b>job-finalize</b> before making any block graph changes. When true, this job will automatically perform its abort or commit actions. Defaults to true. (Since 3.1)</li> <li><b>auto-dismiss</b> (<b>boolean</b>, <i>optional</i>) -- When false, this job will wait in a CONCLUDED state after it has completely ceased all work, and awaits <b>job-dismiss</b>. When true, this job will automatically disappear without user intervention. Defaults to true. (Since 3.1)</li> <li><b>target-is-zero</b> (<b>boolean</b>, <i>optional</i>) -- Assume the destination reads as all zeroes before the mirror started. Setting this to true can speed up the mirror. Setting this to true when the destination is not actually all zero can corrupt the destination. (Since 10.1)</li>
</ul>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;blockdev-mirror&quot;,
     &quot;arguments&quot;: { &quot;device&quot;: &quot;ide-hd0&quot;,
                    &quot;target&quot;: &quot;target0&quot;,
                    &quot;sync&quot;: &quot;full&quot; } }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Object BlockIOThrottle (Since: 1.1)</b></dt> 
<dd>A set of parameters describing block throttling.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>device</b> (<b>string</b>, <i>optional</i>) -- Block device name</li> <li><b>id</b> (<b>string</b>, <i>optional</i>) -- The name or QOM path of the guest device (since: 2.8)</li> <li><b>bps</b> (<b>int</b>) -- total throughput limit in bytes per second</li> <li><b>bps_rd</b> (<b>int</b>) -- read throughput limit in bytes per second</li> <li><b>bps_wr</b> (<b>int</b>) -- write throughput limit in bytes per second</li> <li><b>iops</b> (<b>int</b>) -- total I/O operations per second</li> <li><b>iops_rd</b> (<b>int</b>) -- read I/O operations per second</li> <li><b>iops_wr</b> (<b>int</b>) -- write I/O operations per second</li> <li><b>bps_max</b> (<b>int</b>, <i>optional</i>) -- total throughput limit during bursts, in bytes (Since 1.7)</li> <li><b>bps_rd_max</b> (<b>int</b>, <i>optional</i>) -- read throughput limit during bursts, in bytes (Since 1.7)</li> <li><b>bps_wr_max</b> (<b>int</b>, <i>optional</i>) -- write throughput limit during bursts, in bytes (Since 1.7)</li> <li><b>iops_max</b> (<b>int</b>, <i>optional</i>) -- total I/O operations per second during bursts, in bytes (Since 1.7)</li> <li><b>iops_rd_max</b> (<b>int</b>, <i>optional</i>) -- read I/O operations per second during bursts, in bytes (Since 1.7)</li> <li><b>iops_wr_max</b> (<b>int</b>, <i>optional</i>) -- write I/O operations per second during bursts, in bytes (Since 1.7)</li> <li><b>bps_max_length</b> (<b>int</b>, <i>optional</i>) -- maximum length of the <b>bps_max</b> burst period, in seconds. It must only be set if <b>bps_max</b> is set as well. Defaults to 1. (Since 2.6)</li> <li><b>bps_rd_max_length</b> (<b>int</b>, <i>optional</i>) -- maximum length of the <b>bps_rd_max</b> burst period, in seconds. It must only be set if <b>bps_rd_max</b> is set as well. Defaults to 1. (Since 2.6)</li> <li><b>bps_wr_max_length</b> (<b>int</b>, <i>optional</i>) -- maximum length of the <b>bps_wr_max</b> burst period, in seconds. It must only be set if <b>bps_wr_max</b> is set as well. Defaults to 1. (Since 2.6)</li> <li><b>iops_max_length</b> (<b>int</b>, <i>optional</i>) -- maximum length of the <b>iops</b> burst period, in seconds. It must only be set if <b>iops_max</b> is set as well. Defaults to 1. (Since 2.6)</li> <li><b>iops_rd_max_length</b> (<b>int</b>, <i>optional</i>) -- maximum length of the <b>iops_rd_max</b> burst period, in seconds. It must only be set if <b>iops_rd_max</b> is set as well. Defaults to 1. (Since 2.6)</li> <li><b>iops_wr_max_length</b> (<b>int</b>, <i>optional</i>) -- maximum length of the <b>iops_wr_max</b> burst period, in seconds. It must only be set if <b>iops_wr_max</b> is set as well. Defaults to 1. (Since 2.6)</li> <li><b>iops_size</b> (<b>int</b>, <i>optional</i>) -- an I/O size in bytes (Since 1.7)</li> <li><b>group</b> (<b>string</b>, <i>optional</i>) -- throttle group name (Since 2.4)</li>
</ul>
<dl> 
<dt><b>Features</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>deprecated</b> -- Member <b>device</b> is deprecated. Use <b>id</b> instead.</dd>
</dl>
<dl> 
<dt><b>Object ThrottleLimits (Since: 2.11)</b></dt> 
<dd>Limit parameters for throttling. Since some limit combinations are illegal, limits should always be set in one transaction. All fields are optional. When setting limits, if a field is missing the current value is not changed.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>iops-total</b> (<b>int</b>, <i>optional</i>) -- limit total I/O operations per second</li> <li><b>iops-total-max</b> (<b>int</b>, <i>optional</i>) -- I/O operations burst</li> <li><b>iops-total-max-length</b> (<b>int</b>, <i>optional</i>) -- length of the iops-total-max burst period, in seconds. It must only be set if <b>iops-total-max</b> is set as well.</li> <li><b>iops-read</b> (<b>int</b>, <i>optional</i>) -- limit read operations per second</li> <li><b>iops-read-max</b> (<b>int</b>, <i>optional</i>) -- I/O operations read burst</li> <li><b>iops-read-max-length</b> (<b>int</b>, <i>optional</i>) -- length of the iops-read-max burst period, in seconds. It must only be set if <b>iops-read-max</b> is set as well.</li> <li><b>iops-write</b> (<b>int</b>, <i>optional</i>) -- limit write operations per second</li> <li><b>iops-write-max</b> (<b>int</b>, <i>optional</i>) -- I/O operations write burst</li> <li><b>iops-write-max-length</b> (<b>int</b>, <i>optional</i>) -- length of the iops-write-max burst period, in seconds. It must only be set if <b>iops-write-max</b> is set as well.</li> <li><b>bps-total</b> (<b>int</b>, <i>optional</i>) -- limit total bytes per second</li> <li><b>bps-total-max</b> (<b>int</b>, <i>optional</i>) -- total bytes burst</li> <li><b>bps-total-max-length</b> (<b>int</b>, <i>optional</i>) -- length of the bps-total-max burst period, in seconds. It must only be set if <b>bps-total-max</b> is set as well.</li> <li><b>bps-read</b> (<b>int</b>, <i>optional</i>) -- limit read bytes per second</li> <li><b>bps-read-max</b> (<b>int</b>, <i>optional</i>) -- total bytes read burst</li> <li><b>bps-read-max-length</b> (<b>int</b>, <i>optional</i>) -- length of the bps-read-max burst period, in seconds. It must only be set if <b>bps-read-max</b> is set as well.</li> <li><b>bps-write</b> (<b>int</b>, <i>optional</i>) -- limit write bytes per second</li> <li><b>bps-write-max</b> (<b>int</b>, <i>optional</i>) -- total bytes write burst</li> <li><b>bps-write-max-length</b> (<b>int</b>, <i>optional</i>) -- length of the bps-write-max burst period, in seconds. It must only be set if <b>bps-write-max</b> is set as well.</li> <li><b>iops-size</b> (<b>int</b>, <i>optional</i>) -- when limiting by iops max size of an I/O in bytes</li>
</ul>
<dl> 
<dt><b>Object ThrottleGroupProperties (Since: 2.11)</b></dt> 
<dd>Properties for throttle-group objects.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>limits</b> (<b>ThrottleLimits</b>, <i>optional</i>) -- limits to apply for this throttle group</li> <li><b>x-iops-total</b> (<b>int</b>, <i>optional</i>) -- Not documented</li> <li><b>x-iops-total-max</b> (<b>int</b>, <i>optional</i>) -- Not documented</li> <li><b>x-iops-total-max-length</b> (<b>int</b>, <i>optional</i>) -- Not documented</li> <li><b>x-iops-read</b> (<b>int</b>, <i>optional</i>) -- Not documented</li> <li><b>x-iops-read-max</b> (<b>int</b>, <i>optional</i>) -- Not documented</li> <li><b>x-iops-read-max-length</b> (<b>int</b>, <i>optional</i>) -- Not documented</li> <li><b>x-iops-write</b> (<b>int</b>, <i>optional</i>) -- Not documented</li> <li><b>x-iops-write-max</b> (<b>int</b>, <i>optional</i>) -- Not documented</li> <li><b>x-iops-write-max-length</b> (<b>int</b>, <i>optional</i>) -- Not documented</li> <li><b>x-bps-total</b> (<b>int</b>, <i>optional</i>) -- Not documented</li> <li><b>x-bps-total-max</b> (<b>int</b>, <i>optional</i>) -- Not documented</li> <li><b>x-bps-total-max-length</b> (<b>int</b>, <i>optional</i>) -- Not documented</li> <li><b>x-bps-read</b> (<b>int</b>, <i>optional</i>) -- Not documented</li> <li><b>x-bps-read-max</b> (<b>int</b>, <i>optional</i>) -- Not documented</li> <li><b>x-bps-read-max-length</b> (<b>int</b>, <i>optional</i>) -- Not documented</li> <li><b>x-bps-write</b> (<b>int</b>, <i>optional</i>) -- Not documented</li> <li><b>x-bps-write-max</b> (<b>int</b>, <i>optional</i>) -- Not documented</li> <li><b>x-bps-write-max-length</b> (<b>int</b>, <i>optional</i>) -- Not documented</li> <li><b>x-iops-size</b> (<b>int</b>, <i>optional</i>) -- Not documented</li>
</ul>
<dl> 
<dt><b>Features</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>unstable</b> -- All members starting with x- are aliases for the same key without x- in the <b>limits</b> object. This is not a stable interface and may be removed or changed incompatibly in the future. Use <b>limits</b> for a supported stable interface.</dd>
</dl>
<dl> 
<dt><b>Command block-stream (Since: 1.1)</b></dt> 
<dd>Copy data from a backing file into a block device. <p>The block streaming operation is performed in the background until the entire backing file has been copied. This command returns immediately once streaming has started. The status of ongoing block streaming operations can be checked with <b>query-block-jobs</b>. The operation can be stopped before it has completed using the <b>job-cancel</b> or <b>block-job-cancel</b> command.</p> <p>The node that receives the data is called the top image, can be located in any part of the chain (but always above the base image; see below) and can be specified using its device or node name. Earlier QEMU versions only allowed 'device' to name the top level node; presence of the 'base-node' parameter during introspection can be used as a witness of the enhanced semantics of 'device'.</p> <p>If a base file is specified then sectors are not copied from that base file and its backing chain. This can be used to stream a subset of the backing file chain instead of flattening the entire image. When streaming completes the image file will have the base file as its backing file, unless that node was changed while the job was running. In that case, base's parent's backing (or filtered, whichever exists) child (i.e., base at the beginning of the job) will be the new backing file.</p> <p>On successful completion the image file is updated to drop the backing file and the <b>BLOCK_JOB_COMPLETED</b> event is emitted.</p> <p>In case <b>device</b> is a filter node, <b>block-stream</b> modifies the first non-filter overlay node below it to point to the new backing node instead of modifying <b>device</b> itself.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>job-id</b> (<b>string</b>, <i>optional</i>) -- identifier for the newly-created block job. If omitted, the device name will be used. (Since 2.7)</li> <li><b>device</b> (<b>string</b>) -- the device or node name of the top image</li> <li><b>base</b> (<b>string</b>, <i>optional</i>) -- the common backing file name. It cannot be set if <b>base-node</b> or <b>bottom</b> is also set.</li> <li><b>base-node</b> (<b>string</b>, <i>optional</i>) -- the node name of the backing file. It cannot be set if <b>base</b> or <b>bottom</b> is also set. (Since 2.8)</li> <li><b>bottom</b> (<b>string</b>, <i>optional</i>) -- the last node in the chain that should be streamed into top. It cannot be set if <b>base</b> or <b>base-node</b> is also set. It cannot be filter node. (Since 6.0)</li> <li><b>backing-file</b> (<b>string</b>, <i>optional</i>) -- <p>The backing file string to write into the top image. This filename is not validated.</p> <p>If a pathname string is such that it cannot be resolved by QEMU, that means that subsequent QMP or HMP commands must use node-names for the image in question, as filename lookup methods will fail.</p> <p>If not specified, QEMU will automatically determine the backing file string to use, or error out if there is no obvious choice. Care should be taken when specifying the string, to specify a valid filename or protocol. (Since 2.1)</p>  </li> <li><b>backing-mask-protocol</b> (<b>boolean</b>, <i>optional</i>) -- If true, replace any protocol mentioned in the 'backing file format' with 'raw', rather than storing the protocol name as the backing format. Can be used even when no image header will be updated (default false; since 9.0).</li> <li><b>speed</b> (<b>int</b>, <i>optional</i>) -- the maximum speed, in bytes per second</li> <li><b>on-error</b> (<b>BlockdevOnError</b>, <i>optional</i>) -- the action to take on an error (default report). 'stop' and 'enospc' can only be used if the block device supports io-status (see <b>BlockInfo</b>). (Since 1.3)</li> <li><b>filter-node-name</b> (<b>string</b>, <i>optional</i>) -- the node name that should be assigned to the filter driver that the stream job inserts into the graph above <b>device</b>. If this option is not given, a node name is autogenerated. (Since: 6.0)</li> <li><b>auto-finalize</b> (<b>boolean</b>, <i>optional</i>) -- When false, this job will wait in a PENDING state after it has finished its work, waiting for <b>job-finalize</b> before making any block graph changes. When true, this job will automatically perform its abort or commit actions. Defaults to true. (Since 3.1)</li> <li><b>auto-dismiss</b> (<b>boolean</b>, <i>optional</i>) -- When false, this job will wait in a CONCLUDED state after it has completely ceased all work, and awaits <b>job-dismiss</b>. When true, this job will automatically disappear without user intervention. Defaults to true. (Since 3.1)</li>
</ul>
<dl> 
<dt><b>Errors</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>If <b>device</b> does not exist, DeviceNotFound.</dd>
</dl>

 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;block-stream&quot;,
     &quot;arguments&quot;: { &quot;device&quot;: &quot;virtio0&quot;,
                    &quot;base&quot;: &quot;/tmp/master.qcow2&quot; } }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Command block-job-set-speed (Since: 1.1)</b></dt> 
<dd>Set maximum speed for a background block operation. <p>This command can only be issued when there is an active block job.</p> <p>Throttling can be disabled by setting the speed to 0.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>device</b> (<b>string</b>) -- The job identifier. This used to be a device name (hence the name of the parameter), but since QEMU 2.7 it can have other values.</li> <li><b>speed</b> (<b>int</b>) -- the maximum speed, in bytes per second, or 0 for unlimited. Defaults to 0.</li>
</ul>
<dl> 
<dt><b>Errors</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>If no background operation is active on this device, DeviceNotActive</dd>
</dl>

<dl> 
<dt><b>Command block-job-cancel (Since: 1.1)</b></dt> 
<dd>Stop an active background block operation. <p>This command returns immediately after marking the active background block operation for cancellation. It is an error to call this command if no operation is in progress.</p> <p>The operation will cancel as soon as possible and then emit the <b>BLOCK_JOB_CANCELLED</b> event. Before that happens the job is still visible when enumerated using <b>query-block-jobs</b>.</p> <p>Note that if you issue <b>block-job-cancel</b> after <b>drive-mirror</b> has indicated (via the event <b>BLOCK_JOB_READY</b>) that the source and destination are synchronized, then the event triggered by this command changes to <b>BLOCK_JOB_COMPLETED</b>, to indicate that the mirroring has ended and the destination now has a point-in-time copy tied to the time of the cancellation.</p> <p>For streaming, the image file retains its backing file unless the streaming operation happens to complete just as it is being cancelled. A new streaming operation can be started at a later time to finish copying all data from the backing file.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>device</b> (<b>string</b>) -- The job identifier. This used to be a device name (hence the name of the parameter), but since QEMU 2.7 it can have other values.</li> <li><b>force</b> (<b>boolean</b>, <i>optional</i>) -- If true, and the job has already emitted the event <b>BLOCK_JOB_READY</b>, abandon the job immediately (even if it is paused) instead of waiting for the destination to complete its final synchronization (since 1.3)</li>
</ul>
<dl> 
<dt><b>Errors</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>If no background operation is active on this device, DeviceNotActive</dd>
</dl>

<dl> 
<dt><b>Command block-job-pause (Since: 1.3)</b></dt> 
<dd>This command is deprecated. <p>Pause an active background block operation.</p> <p>This command returns immediately after marking the active job for pausing. Pausing an already paused job is an error.</p> <p>The job will pause as soon as possible, which means transitioning into the PAUSED state if it was RUNNING, or into STANDBY if it was READY. The corresponding <b>JOB_STATUS_CHANGE</b> event will be emitted.</p> <p>Cancelling a paused job automatically resumes it.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>device</b> (<b>string</b>) -- The job identifier. This used to be a device name (hence the name of the parameter), but since QEMU 2.7 it can have other values.</dd>
</dl>
<dl> 
<dt><b>Features</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>deprecated</b> -- This command is deprecated. Use <b>job-pause</b> instead.</dd>
</dl>
<dl> 
<dt><b>Errors</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>If no background operation is active on this device, DeviceNotActive</dd>
</dl>

<dl> 
<dt><b>Command block-job-resume (Since: 1.3)</b></dt> 
<dd>This command is deprecated. <p>Resume an active background block operation.</p> <p>This command returns immediately after resuming a paused job. Resuming an already running job is an error.</p> <p>This command also clears the error status of the job.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>device</b> (<b>string</b>) -- The job identifier. This used to be a device name (hence the name of the parameter), but since QEMU 2.7 it can have other values.</dd>
</dl>
<dl> 
<dt><b>Features</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>deprecated</b> -- This command is deprecated. Use <b>job-resume</b> instead.</dd>
</dl>
<dl> 
<dt><b>Errors</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>If no background operation is active on this device, DeviceNotActive</dd>
</dl>

<dl> 
<dt><b>Command block-job-complete (Since: 1.3)</b></dt> 
<dd>This command is deprecated. <p>Manually trigger completion of an active job in the READY or STANDBY state. Completing the job in any other state is an error.</p> <p>This is supported only for drive mirroring, where it also switches the device to write to the target path only. Note that drive mirroring includes <b>drive-mirror</b>, <b>blockdev-mirror</b> and <b>block-commit</b> job (only in case of &quot;active commit&quot;, when the node being committed is used by the guest). The ability to complete is signaled with a <b>BLOCK_JOB_READY</b> event.</p> <p>This command completes an active background block operation synchronously. The ordering of this command's return with the <b>BLOCK_JOB_COMPLETED</b> event is not defined. Note that if an I/O error occurs during the processing of this command: 1) the command itself will fail; 2) the error will be processed according to the rerror/werror arguments that were specified when starting the operation.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>device</b> (<b>string</b>) -- The job identifier. This used to be a device name (hence the name of the parameter), but since QEMU 2.7 it can have other values.</dd>
</dl>
<dl> 
<dt><b>Features</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>deprecated</b> -- This command is deprecated. Use <b>job-complete</b> instead.</dd>
</dl>
<dl> 
<dt><b>Errors</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>If no background operation is active on this device, DeviceNotActive</dd>
</dl>

<dl> 
<dt><b>Command block-job-dismiss (Since: 2.12)</b></dt> 
<dd>This command is deprecated. <p>Deletes a job that is in the CONCLUDED state. This command only needs to be run explicitly for jobs that don't have automatic dismiss enabled. In turn, automatic dismiss may be enabled only for jobs that have <b>auto-dismiss</b> option, which are <b>drive-backup</b>, <b>blockdev-backup</b>, <b>drive-mirror</b>, <b>blockdev-mirror</b>, <b>block-commit</b> and <b>block-stream</b>. <b>auto-dismiss</b> is enabled by default for these jobs.</p> <p>This command will refuse to operate on any job that has not yet reached its terminal state, CONCLUDED. For jobs that make use of the <b>BLOCK_JOB_READY</b> event, <b>job-cancel</b>, <b>block-job-cancel</b> or <b>job-complete</b> will still need to be used as appropriate.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>id</b> (<b>string</b>) -- The job identifier.</dd>
</dl>
<dl> 
<dt><b>Features</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>deprecated</b> -- This command is deprecated. Use <b>job-dismiss</b> instead.</dd>
</dl>
<dl> 
<dt><b>Command block-job-finalize (Since: 2.12)</b></dt> 
<dd>This command is deprecated. <p>Instructs all jobs in a transaction (or a single job if it is not part of any transaction) to finalize any graph changes and do any necessary cleanup. This command requires that all involved jobs are in the PENDING state.</p> <p>For jobs in a transaction, instructing one job to finalize will force ALL jobs in the transaction to finalize, so it is only necessary to instruct a single member job to finalize.</p> <p>The command is applicable only to jobs which have <b>auto-finalize</b> option and only when this option is set to false.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>id</b> (<b>string</b>) -- The job identifier.</dd>
</dl>
<dl> 
<dt><b>Features</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>deprecated</b> -- This command is deprecated. Use <b>job-finalize</b> instead.</dd>
</dl>
<dl> 
<dt><b>Object BlockJobChangeOptionsMirror (Since: 8.2)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>copy-mode</b> (<b>MirrorCopyMode</b>) -- Switch to this copy mode. Currently, only the switch from 'background' to 'write-blocking' is implemented.</dd>
</dl>
<dl> 
<dt><b>Object BlockJobChangeOptions (Since: 8.2)</b></dt> 
<dd>Block job options that can be changed after job creation.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>id</b> (<b>string</b>) -- The job identifier</li> <li><b>type</b> (<b>JobType</b>) -- The job type</li> <li>When <b>type</b> is <b>mirror</b>: The members of <b>BlockJobChangeOptionsMirror</b>.</li>
</ul>
<dl> 
<dt><b>Command block-job-change (Since: 8.2)</b></dt> 
<dd>Change the block job's options.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>The members of <b>BlockJobChangeOptions</b>.</dd>
</dl>
<dl> 
<dt><b>Enum BlockdevDiscardOptions (Since: 2.9)</b></dt> 
<dd>Determines how to handle discard requests.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>ignore</b> -- Ignore the request</li> <li><b>unmap</b> -- Forward as an unmap request</li>
</ul>
<dl> 
<dt><b>Enum BlockdevDetectZeroesOptions (Since: 2.1)</b></dt> 
<dd>Describes the operation mode for the automatic conversion of plain zero writes by the OS to driver specific optimized zero write commands.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>off</b> -- Disabled (default)</li> <li><b>on</b> -- Enabled</li> <li><b>unmap</b> -- Enabled and even try to unmap blocks if possible. This requires also that <b>BlockdevDiscardOptions</b> is set to unmap for this device.</li>
</ul>
<dl> 
<dt><b>Enum BlockdevAioOptions (Since: 2.9)</b></dt> 
<dd>Selects the AIO backend to handle I/O requests</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>threads</b> -- Use QEMU's thread pool</li> <li><b>native</b> -- Use native AIO backend (only Linux and Windows)</li> <li><b>io_uring</b> -- Use linux io_uring (since 5.0)</li>
</ul>
<dl> 
<dt><b>Object BlockdevCacheOptions (Since: 2.9)</b></dt> 
<dd>Includes cache-related options for block devices</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>direct</b> (<b>boolean</b>, <i>optional</i>) -- enables use of O_DIRECT (bypass the host page cache; default: false)</li> <li><b>no-flush</b> (<b>boolean</b>, <i>optional</i>) -- ignore any flush requests for the device (default: false)</li>
</ul>
<dl> 
<dt><b>Enum BlockdevDriver (Since: 2.9)</b></dt> 
<dd>Drivers that are supported in block device operations.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>throttle</b> -- Since 2.11</li> <li><b>nvme</b> -- Since 2.12</li> <li><b>copy-on-read</b> -- Since 3.0</li> <li><b>blklogwrites</b> -- Since 3.0</li> <li><b>blkreplay</b> -- Since 4.2</li> <li><b>compress</b> -- Since 5.0</li> <li><b>copy-before-write</b> -- Since 6.2</li> <li><b>snapshot-access</b> -- Since 7.0</li> <li><b>blkdebug</b> -- Not documented</li> <li><b>blkverify</b> -- Not documented</li> <li><b>bochs</b> -- Not documented</li> <li><b>cloop</b> -- Not documented</li> <li><b>dmg</b> -- Not documented</li> <li><b>file</b> -- Not documented</li> <li><b>ftp</b> -- Not documented</li> <li><b>ftps</b> -- Not documented</li> <li><b>gluster</b> -- Not documented</li> <li><b>host_cdrom</b> -- Not documented</li> <li><b>host_device</b> -- Not documented</li> <li><b>http</b> -- Not documented</li> <li><b>https</b> -- Not documented</li> <li><b>io_uring</b> -- Not documented</li> <li><b>iscsi</b> -- Not documented</li> <li><b>luks</b> -- Not documented</li> <li><b>nbd</b> -- Not documented</li> <li><b>nfs</b> -- Not documented</li> <li><b>null-aio</b> -- Not documented</li> <li><b>null-co</b> -- Not documented</li> <li><b>nvme-io_uring</b> -- Not documented</li> <li><b>parallels</b> -- Not documented</li> <li><b>preallocate</b> -- Not documented</li> <li><b>qcow</b> -- Not documented</li> <li><b>qcow2</b> -- Not documented</li> <li><b>qed</b> -- Not documented</li> <li><b>quorum</b> -- Not documented</li> <li><b>raw</b> -- Not documented</li> <li><b>rbd</b> -- Not documented</li> <li><b>replication</b> -- Not documented</li> <li><b>ssh</b> -- Not documented</li> <li><b>vdi</b> -- Not documented</li> <li><b>vhdx</b> -- Not documented</li> <li><b>virtio-blk-vfio-pci</b> -- Not documented</li> <li><b>virtio-blk-vhost-user</b> -- Not documented</li> <li><b>virtio-blk-vhost-vdpa</b> -- Not documented</li> <li><b>vmdk</b> -- Not documented</li> <li><b>vpc</b> -- Not documented</li> <li><b>vvfat</b> -- Not documented</li>
</ul>
<dl> 
<dt><b>Features</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>deprecated</b> -- Member <b>gluster</b> is deprecated because GlusterFS development ceased.</dd>
</dl>
<dl> 
<dt><b>Object BlockdevOptionsFile (Since: 2.9)</b></dt> 
<dd>Driver specific block device options for the file backend.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>filename</b> (<b>string</b>) -- path to the image file</li> <li><b>pr-manager</b> (<b>string</b>, <i>optional</i>) -- the id for the object that will handle persistent reservations for this device (default: none, forward the commands via SG_IO; since 2.11)</li> <li><b>aio</b> (<b>BlockdevAioOptions</b>, <i>optional</i>) -- AIO backend (default: threads) (since: 2.8)</li> <li><b>aio-max-batch</b> (<b>int</b>, <i>optional</i>) -- maximum number of requests to batch together into a single submission in the AIO backend. The smallest value between this and the aio-max-batch value of the IOThread object is chosen. 0 means that the AIO backend will handle it automatically. (default: 0, since 6.2)</li> <li><b>locking</b> (<b>OnOffAuto</b>, <i>optional</i>) -- whether to enable file locking. If set to 'auto', only enable when Open File Descriptor (OFD) locking API is available (default: auto, since 2.10)</li> <li><b>drop-cache</b> (<b>boolean</b>, <i>optional</i>) -- invalidate page cache during live migration. This prevents stale data on the migration destination with cache.direct=off. Currently only supported on Linux hosts. (default: on, since: 4.0)</li> <li><b>x-check-cache-dropped</b> (<b>boolean</b>, <i>optional</i>) -- whether to check that page cache was dropped on live migration. May cause noticeable delays if the image file is large, do not use in production. (default: off) (since: 3.0)</li>
</ul>
<dl> 
<dt><b>Features</b></dt> 

</dl> <ul> <li><b>dynamic-auto-read-only</b> -- If present, enabled auto-read-only means that the driver will open the image read-only at first, dynamically reopen the image file read-write when the first writer is attached to the node and reopen read-only when the last writer is detached. This allows giving QEMU write permissions only on demand when an operation actually needs write access.</li> <li><b>unstable</b> -- Member x-check-cache-dropped is meant for debugging.</li>
</ul>
<dl> 
<dt><b>Object BlockdevOptionsNull (Since: 2.9)</b></dt> 
<dd>Driver specific block device options for the null backend.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>size</b> (<b>int</b>, <i>optional</i>) -- size of the device in bytes.</li> <li><b>latency-ns</b> (<b>int</b>, <i>optional</i>) -- emulated latency (in nanoseconds) in processing requests. Default to zero which completes requests immediately. (Since 2.4)</li> <li><b>read-zeroes</b> (<b>boolean</b>, <i>optional</i>) -- if true, reads from the device produce zeroes; if false, the buffer is left unchanged. (default: false; since: 4.1)</li>
</ul>
<dl> 
<dt><b>Object BlockdevOptionsNVMe (Since: 2.12)</b></dt> 
<dd>Driver specific block device options for the NVMe backend.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>device</b> (<b>string</b>) -- PCI controller address of the NVMe device in format hhhh:bb:ss.f (host:bus:slot.function)</li> <li><b>namespace</b> (<b>int</b>) -- namespace number of the device, starting from 1.</li>
</ul>
<p>Note that the PCI <b>device</b> must have been unbound from any host kernel driver before instructing QEMU to add the blockdev.</p><dl> 
<dt><b>Object BlockdevOptionsVVFAT (Since: 2.9)</b></dt> 
<dd>Driver specific block device options for the vvfat protocol.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>dir</b> (<b>string</b>) -- directory to be exported as FAT image</li> <li><b>fat-type</b> (<b>int</b>, <i>optional</i>) -- FAT type: 12, 16 or 32</li> <li><b>floppy</b> (<b>boolean</b>, <i>optional</i>) -- whether to export a floppy image (true) or partitioned hard disk (false; default)</li> <li><b>label</b> (<b>string</b>, <i>optional</i>) -- set the volume label, limited to 11 bytes. FAT16 and FAT32 traditionally have some restrictions on labels, which are ignored by most operating systems. Defaults to &quot;QEMU VVFAT&quot;. (since 2.4)</li> <li><b>rw</b> (<b>boolean</b>, <i>optional</i>) -- whether to allow write operations (default: false)</li>
</ul>
<dl> 
<dt><b>Object BlockdevOptionsGenericFormat (Since: 2.9)</b></dt> 
<dd>Driver specific block device options for image format that have no option besides their data source.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>file</b> (<b>BlockdevRef</b>) -- reference to or definition of the data source block device</dd>
</dl>
<dl> 
<dt><b>Object BlockdevOptionsLUKS (Since: 2.9)</b></dt> 
<dd>Driver specific block device options for LUKS.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>key-secret</b> (<b>string</b>, <i>optional</i>) -- the ID of a QCryptoSecret object providing the decryption key. Mandatory except when doing a metadata-only probe of the image. (since 2.6)</li> <li><b>header</b> (<b>BlockdevRef</b>, <i>optional</i>) -- block device holding a detached LUKS header. (since 9.0)</li> <li>The members of <b>BlockdevOptionsGenericFormat</b>.</li>
</ul>
<dl> 
<dt><b>Object BlockdevOptionsGenericCOWFormat (Since: 2.9)</b></dt> 
<dd>Driver specific block device options for image format that have no option besides their data source and an optional backing file.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>backing</b> (<b>BlockdevRefOrNull</b>, <i>optional</i>) -- reference to or definition of the backing file block device, null disables the backing file entirely. Defaults to the backing file stored the image file.</li> <li>The members of <b>BlockdevOptionsGenericFormat</b>.</li>
</ul>
<dl> 
<dt><b>Enum Qcow2OverlapCheckMode (Since: 2.9)</b></dt> 
<dd>General overlap check modes.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>none</b> -- Do not perform any checks</li> <li><b>constant</b> -- Perform only checks which can be done in constant time and without reading anything from disk</li> <li><b>cached</b> -- Perform only checks which can be done without reading anything from disk</li> <li><b>all</b> -- Perform all available overlap checks</li>
</ul>
<dl> 
<dt><b>Object Qcow2OverlapCheckFlags (Since: 2.9)</b></dt> 
<dd>Structure of flags for each metadata structure. Setting a field to 'true' makes QEMU guard that Qcow2 format structure against unintended overwriting. See Qcow2 format specification for detailed information on these structures. The default value is chosen according to the template given.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>template</b> (<b>Qcow2OverlapCheckMode</b>, <i>optional</i>) -- Specifies a template mode which can be adjusted using the other flags, defaults to 'cached'</li> <li><b>main-header</b> (<b>boolean</b>, <i>optional</i>) -- Qcow2 format header</li> <li><b>active-l1</b> (<b>boolean</b>, <i>optional</i>) -- Qcow2 active L1 table</li> <li><b>active-l2</b> (<b>boolean</b>, <i>optional</i>) -- Qcow2 active L2 table</li> <li><b>refcount-table</b> (<b>boolean</b>, <i>optional</i>) -- Qcow2 refcount table</li> <li><b>refcount-block</b> (<b>boolean</b>, <i>optional</i>) -- Qcow2 refcount blocks</li> <li><b>snapshot-table</b> (<b>boolean</b>, <i>optional</i>) -- Qcow2 snapshot table</li> <li><b>inactive-l1</b> (<b>boolean</b>, <i>optional</i>) -- Qcow2 inactive L1 tables</li> <li><b>inactive-l2</b> (<b>boolean</b>, <i>optional</i>) -- Qcow2 inactive L2 tables</li> <li><b>bitmap-directory</b> (<b>boolean</b>, <i>optional</i>) -- Qcow2 bitmap directory (since 3.0)</li>
</ul>
<dl> 
<dt><b>Alternate Qcow2OverlapChecks (Since: 2.9)</b></dt> 
<dd>Specifies which metadata structures should be guarded against unintended overwriting.</dd>
</dl> <dl> 
<dt><b>Alternatives</b></dt> 

</dl> <ul> <li><b>flags</b> (<b>Qcow2OverlapCheckFlags</b>) -- set of flags for separate specification of each metadata structure type</li> <li><b>mode</b> (<b>Qcow2OverlapCheckMode</b>) -- named mode which chooses a specific set of flags</li>
</ul>
<dl> 
<dt><b>Enum BlockdevQcowEncryptionFormat (Since: 2.10)</b></dt> 

</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>aes</b> -- AES-CBC with plain64 initialization vectors</dd>
</dl>
<dl> 
<dt><b>Object BlockdevQcowEncryption (Since: 2.10)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>format</b> (<b>BlockdevQcowEncryptionFormat</b>) -- encryption format</li> <li>When <b>format</b> is <b>aes</b>: The members of <b>QCryptoBlockOptionsQCow</b>.</li>
</ul>
<dl> 
<dt><b>Object BlockdevOptionsQcow (Since: 2.10)</b></dt> 
<dd>Driver specific block device options for qcow.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>encrypt</b> (<b>BlockdevQcowEncryption</b>, <i>optional</i>) -- Image decryption options. Mandatory for encrypted images, except when doing a metadata-only probe of the image.</li> <li>The members of <b>BlockdevOptionsGenericCOWFormat</b>.</li>
</ul>
<dl> 
<dt><b>Enum BlockdevQcow2EncryptionFormat (Since: 2.10)</b></dt> 

</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>aes</b> -- AES-CBC with plain64 initialization vectors</li> <li><b>luks</b> -- Not documented</li>
</ul>
<dl> 
<dt><b>Object BlockdevQcow2Encryption (Since: 2.10)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>format</b> (<b>BlockdevQcow2EncryptionFormat</b>) -- encryption format</li> <li>When <b>format</b> is <b>aes</b>: The members of <b>QCryptoBlockOptionsQCow</b>.</li> <li>When <b>format</b> is <b>luks</b>: The members of <b>QCryptoBlockOptionsLUKS</b>.</li>
</ul>
<dl> 
<dt><b>Object BlockdevOptionsPreallocate (Since: 6.0)</b></dt> 
<dd>Filter driver intended to be inserted between format and protocol node and do preallocation in protocol node on write.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>prealloc-align</b> (<b>int</b>, <i>optional</i>) -- on preallocation, align file length to this number, default 1048576 (1M)</li> <li><b>prealloc-size</b> (<b>int</b>, <i>optional</i>) -- how much to preallocate, default 134217728 (128M)</li> <li>The members of <b>BlockdevOptionsGenericFormat</b>.</li>
</ul>
<dl> 
<dt><b>Object BlockdevOptionsQcow2 (Since: 2.9)</b></dt> 
<dd>Driver specific block device options for qcow2.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>lazy-refcounts</b> (<b>boolean</b>, <i>optional</i>) -- whether to enable the lazy refcounts feature (default is taken from the image file)</li> <li><b>pass-discard-request</b> (<b>boolean</b>, <i>optional</i>) -- whether discard requests to the qcow2 device should be forwarded to the data source</li> <li><b>pass-discard-snapshot</b> (<b>boolean</b>, <i>optional</i>) -- whether discard requests for the data source should be issued when a snapshot operation (e.g. deleting a snapshot) frees clusters in the qcow2 file</li> <li><b>pass-discard-other</b> (<b>boolean</b>, <i>optional</i>) -- whether discard requests for the data source should be issued on other occasions where a cluster gets freed</li> <li><b>discard-no-unref</b> (<b>boolean</b>, <i>optional</i>) -- when enabled, data clusters will remain preallocated when they are no longer used, e.g. because they are discarded or converted to zero clusters. As usual, whether the old data is discarded or kept on the protocol level (i.e. in the image file) depends on the setting of the pass-discard-request option. Keeping the clusters preallocated prevents qcow2 fragmentation that would otherwise be caused by freeing and re-allocating them later. Besides potential performance degradation, such fragmentation can lead to increased allocation of clusters past the end of the image file, resulting in image files whose file length can grow much larger than their guest disk size would suggest. If image file length is of concern (e.g. when storing qcow2 images directly on block devices), you should consider enabling this option. (since 8.1)</li> <li><b>overlap-check</b> (<b>Qcow2OverlapChecks</b>, <i>optional</i>) -- which overlap checks to perform for writes to the image, defaults to 'cached' (since 2.2)</li> <li><b>cache-size</b> (<b>int</b>, <i>optional</i>) -- the maximum total size of the L2 table and refcount block caches in bytes (since 2.2)</li> <li><b>l2-cache-size</b> (<b>int</b>, <i>optional</i>) -- the maximum size of the L2 table cache in bytes (since 2.2)</li> <li><b>l2-cache-entry-size</b> (<b>int</b>, <i>optional</i>) -- the size of each entry in the L2 cache in bytes. It must be a power of two between 512 and the cluster size. The default value is the cluster size (since 2.12)</li> <li><b>refcount-cache-size</b> (<b>int</b>, <i>optional</i>) -- the maximum size of the refcount block cache in bytes (since 2.2)</li> <li><b>cache-clean-interval</b> (<b>int</b>, <i>optional</i>) -- clean unused entries in the L2 and refcount caches. The interval is in seconds. The default value is 600 on supporting platforms, and 0 on other platforms. 0 disables this feature. (since 2.5)</li> <li><b>encrypt</b> (<b>BlockdevQcow2Encryption</b>, <i>optional</i>) -- Image decryption options. Mandatory for encrypted images, except when doing a metadata-only probe of the image. (since 2.10)</li> <li><b>data-file</b> (<b>BlockdevRef</b>, <i>optional</i>) -- reference to or definition of the external data file. This may only be specified for images that require an external data file. If it is not specified for such an image, the data file name is loaded from the image file. (since 4.0)</li> <li>The members of <b>BlockdevOptionsGenericCOWFormat</b>.</li>
</ul>
<dl> 
<dt><b>Enum SshHostKeyCheckMode (Since: 2.12)</b></dt> 

</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>none</b> -- Don't check the host key at all</li> <li><b>hash</b> -- Compare the host key with a given hash</li> <li><b>known_hosts</b> -- Check the host key against the known_hosts file</li>
</ul>
<dl> 
<dt><b>Enum SshHostKeyCheckHashType (Since: 2.12)</b></dt> 

</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>md5</b> -- The given hash is an md5 hash</li> <li><b>sha1</b> -- The given hash is an sha1 hash</li> <li><b>sha256</b> -- The given hash is an sha256 hash</li>
</ul>
<dl> 
<dt><b>Object SshHostKeyHash (Since: 2.12)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>type</b> (<b>SshHostKeyCheckHashType</b>) -- The hash algorithm used for the hash</li> <li><b>hash</b> (<b>string</b>) -- The expected hash value</li>
</ul>
<dl> 
<dt><b>Object SshHostKeyCheck (Since: 2.12)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>mode</b> (<b>SshHostKeyCheckMode</b>) -- How to check the host key</li> <li>When <b>mode</b> is <b>hash</b>: The members of <b>SshHostKeyHash</b>.</li>
</ul>
<dl> 
<dt><b>Object BlockdevOptionsSsh (Since: 2.9)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>server</b> (<b>InetSocketAddress</b>) -- host address</li> <li><b>path</b> (<b>string</b>) -- path to the image on the host</li> <li><b>user</b> (<b>string</b>, <i>optional</i>) -- user as which to connect, defaults to current local user name</li> <li><b>host-key-check</b> (<b>SshHostKeyCheck</b>, <i>optional</i>) -- Defines how and what to check the host key against (default: known_hosts)</li>
</ul>
<dl> 
<dt><b>Enum BlkdebugEvent (Since: 2.9)</b></dt> 
<dd>Trigger events supported by blkdebug.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>l1_shrink_write_table</b> -- write zeros to the l1 table to shrink image. (since 2.11)</li> <li><b>l1_shrink_free_l2_clusters</b> -- discard the l2 tables. (since 2.11)</li> <li><b>cor_write</b> -- a write due to copy-on-read (since 2.11)</li> <li><b>cluster_alloc_space</b> -- an allocation of file space for a cluster (since 4.1)</li> <li><b>none</b> -- triggers once at creation of the blkdebug node (since 4.1)</li> <li><b>l1_update</b> -- Not documented</li> <li><b>l1_grow_alloc_table</b> -- Not documented</li> <li><b>l1_grow_write_table</b> -- Not documented</li> <li><b>l1_grow_activate_table</b> -- Not documented</li> <li><b>l2_load</b> -- Not documented</li> <li><b>l2_update</b> -- Not documented</li> <li><b>l2_update_compressed</b> -- Not documented</li> <li><b>l2_alloc_cow_read</b> -- Not documented</li> <li><b>l2_alloc_write</b> -- Not documented</li> <li><b>read_aio</b> -- Not documented</li> <li><b>read_backing_aio</b> -- Not documented</li> <li><b>read_compressed</b> -- Not documented</li> <li><b>write_aio</b> -- Not documented</li> <li><b>write_compressed</b> -- Not documented</li> <li><b>vmstate_load</b> -- Not documented</li> <li><b>vmstate_save</b> -- Not documented</li> <li><b>cow_read</b> -- Not documented</li> <li><b>cow_write</b> -- Not documented</li> <li><b>reftable_load</b> -- Not documented</li> <li><b>reftable_grow</b> -- Not documented</li> <li><b>reftable_update</b> -- Not documented</li> <li><b>refblock_load</b> -- Not documented</li> <li><b>refblock_update</b> -- Not documented</li> <li><b>refblock_update_part</b> -- Not documented</li> <li><b>refblock_alloc</b> -- Not documented</li> <li><b>refblock_alloc_hookup</b> -- Not documented</li> <li><b>refblock_alloc_write</b> -- Not documented</li> <li><b>refblock_alloc_write_blocks</b> -- Not documented</li> <li><b>refblock_alloc_write_table</b> -- Not documented</li> <li><b>refblock_alloc_switch_table</b> -- Not documented</li> <li><b>cluster_alloc</b> -- Not documented</li> <li><b>cluster_alloc_bytes</b> -- Not documented</li> <li><b>cluster_free</b> -- Not documented</li> <li><b>flush_to_os</b> -- Not documented</li> <li><b>flush_to_disk</b> -- Not documented</li> <li><b>pwritev_rmw_head</b> -- Not documented</li> <li><b>pwritev_rmw_after_head</b> -- Not documented</li> <li><b>pwritev_rmw_tail</b> -- Not documented</li> <li><b>pwritev_rmw_after_tail</b> -- Not documented</li> <li><b>pwritev</b> -- Not documented</li> <li><b>pwritev_zero</b> -- Not documented</li> <li><b>pwritev_done</b> -- Not documented</li> <li><b>empty_image_prepare</b> -- Not documented</li>
</ul>
<dl> 
<dt><b>Enum BlkdebugIOType (Since: 4.1)</b></dt> 
<dd>Kinds of I/O that blkdebug can inject errors in.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>read</b> -- .bdrv_co_preadv()</li> <li><b>write</b> -- .bdrv_co_pwritev()</li> <li><b>write-zeroes</b> -- .bdrv_co_pwrite_zeroes()</li> <li><b>discard</b> -- .bdrv_co_pdiscard()</li> <li><b>flush</b> -- .bdrv_co_flush_to_disk()</li> <li><b>block-status</b> -- .bdrv_co_block_status()</li>
</ul>
<dl> 
<dt><b>Object BlkdebugInjectErrorOptions (Since: 2.9)</b></dt> 
<dd>Describes a single error injection for blkdebug.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>event</b> (<b>BlkdebugEvent</b>) -- trigger event</li> <li><b>state</b> (<b>int</b>, <i>optional</i>) -- the state identifier blkdebug needs to be in to actually trigger the event; defaults to &quot;any&quot;</li> <li><b>iotype</b> (<b>BlkdebugIOType</b>, <i>optional</i>) -- the type of I/O operations on which this error should be injected; defaults to &quot;all read, write, write-zeroes, discard, and flush operations&quot; (since: 4.1)</li> <li><b>errno</b> (<b>int</b>, <i>optional</i>) -- error identifier (errno) to be returned; defaults to EIO</li> <li><b>delay-ns</b> (<b>int</b>, <i>optional</i>) -- request delay before completion in nanoseconds (default: 0, since: 11.1)</li> <li><b>sector</b> (<b>int</b>, <i>optional</i>) -- specifies the sector index which has to be affected in order to actually trigger the event; defaults to &quot;any sector&quot;</li> <li><b>once</b> (<b>boolean</b>, <i>optional</i>) -- disables further events after this one has been triggered; defaults to false</li> <li><b>immediately</b> (<b>boolean</b>, <i>optional</i>) -- fail immediately; defaults to false</li>
</ul>
<dl> 
<dt><b>Object BlkdebugSetStateOptions (Since: 2.9)</b></dt> 
<dd>Describes a single state-change event for blkdebug.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>event</b> (<b>BlkdebugEvent</b>) -- trigger event</li> <li><b>state</b> (<b>int</b>, <i>optional</i>) -- the current state identifier blkdebug needs to be in; defaults to &quot;any&quot;</li> <li><b>new_state</b> (<b>int</b>) -- the state identifier blkdebug is supposed to assume if this event is triggered</li>
</ul>
<dl> 
<dt><b>Object BlockdevOptionsBlkdebug (Since: 2.9)</b></dt> 
<dd>Driver specific block device options for blkdebug.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>image</b> (<b>BlockdevRef</b>) -- underlying raw block device (or image file)</li> <li><b>config</b> (<b>string</b>, <i>optional</i>) -- filename of the configuration file</li> <li><b>align</b> (<b>int</b>, <i>optional</i>) -- required alignment for requests in bytes, must be positive power of 2, or 0 for default</li> <li><b>max-transfer</b> (<b>int</b>, <i>optional</i>) -- maximum size for I/O transfers in bytes, must be positive multiple of <b>align</b> and of the underlying file's request alignment (but need not be a power of 2), or 0 for default (since 2.10)</li> <li><b>opt-write-zero</b> (<b>int</b>, <i>optional</i>) -- preferred alignment for write zero requests in bytes, must be positive multiple of <b>align</b> and of the underlying file's request alignment (but need not be a power of 2), or 0 for default (since 2.10)</li> <li><b>max-write-zero</b> (<b>int</b>, <i>optional</i>) -- maximum size for write zero requests in bytes, must be positive multiple of <b>align</b>, of <b>opt-write-zero</b>, and of the underlying file's request alignment (but need not be a power of 2), or 0 for default (since 2.10)</li> <li><b>opt-discard</b> (<b>int</b>, <i>optional</i>) -- preferred alignment for discard requests in bytes, must be positive multiple of <b>align</b> and of the underlying file's request alignment (but need not be a power of 2), or 0 for default (since 2.10)</li> <li><b>max-discard</b> (<b>int</b>, <i>optional</i>) -- maximum size for discard requests in bytes, must be positive multiple of <b>align</b>, of <b>opt-discard</b>, and of the underlying file's request alignment (but need not be a power of 2), or 0 for default (since 2.10)</li> <li><b>inject-error</b> (<b>[</b><b>BlkdebugInjectErrorOptions</b><b>]</b>, <i>optional</i>) -- array of error injection descriptions</li> <li><b>set-state</b> (<b>[</b><b>BlkdebugSetStateOptions</b><b>]</b>, <i>optional</i>) -- array of state-change descriptions</li> <li><b>take-child-perms</b> (<b>[</b><b>BlockPermission</b><b>]</b>, <i>optional</i>) -- Permissions to take on <b>image</b> in addition to what is necessary anyway (which depends on how the blkdebug node is used). Defaults to none. (since 5.0)</li> <li><b>unshare-child-perms</b> (<b>[</b><b>BlockPermission</b><b>]</b>, <i>optional</i>) -- Permissions not to share on <b>image</b> in addition to what cannot be shared anyway (which depends on how the blkdebug node is used). Defaults to none. (since 5.0)</li>
</ul>
<dl> 
<dt><b>Object BlockdevOptionsBlklogwrites (Since: 3.0)</b></dt> 
<dd>Driver specific block device options for blklogwrites.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>file</b> (<b>BlockdevRef</b>) -- block device</li> <li><b>log</b> (<b>BlockdevRef</b>) -- block device used to log writes to <b>file</b></li> <li><b>log-sector-size</b> (<b>int</b>, <i>optional</i>) -- sector size used in logging writes to <b>file</b>, determines granularity of offsets and sizes of writes (default: 512)</li> <li><b>log-append</b> (<b>boolean</b>, <i>optional</i>) -- append to an existing log (default: false)</li> <li><b>log-super-update-interval</b> (<b>int</b>, <i>optional</i>) -- interval of write requests after which the log super block is updated to disk (default: 4096)</li>
</ul>
<dl> 
<dt><b>Object BlockdevOptionsBlkverify (Since: 2.9)</b></dt> 
<dd>Driver specific block device options for blkverify.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>test</b> (<b>BlockdevRef</b>) -- block device to be tested</li> <li><b>raw</b> (<b>BlockdevRef</b>) -- raw image used for verification</li>
</ul>
<dl> 
<dt><b>Object BlockdevOptionsBlkreplay (Since: 4.2)</b></dt> 
<dd>Driver specific block device options for blkreplay.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>image</b> (<b>BlockdevRef</b>) -- disk image which should be controlled with blkreplay</dd>
</dl>
<dl> 
<dt><b>Enum QuorumReadPattern (Since: 2.9)</b></dt> 
<dd>An enumeration of quorum read patterns.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>quorum</b> -- read all the children and do a quorum vote on reads</li> <li><b>fifo</b> -- read only from the first child that has not failed</li>
</ul>
<dl> 
<dt><b>Object BlockdevOptionsQuorum (Since: 2.9)</b></dt> 
<dd>Driver specific block device options for Quorum</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>blkverify</b> (<b>boolean</b>, <i>optional</i>) -- true if the driver must print content mismatch set to false by default</li> <li><b>children</b> (<b>[</b><b>BlockdevRef</b><b>]</b>) -- the children block devices to use</li> <li><b>vote-threshold</b> (<b>int</b>) -- the vote limit under which a read will fail</li> <li><b>rewrite-corrupted</b> (<b>boolean</b>, <i>optional</i>) -- rewrite corrupted data when quorum is reached (Since 2.1)</li> <li><b>read-pattern</b> (<b>QuorumReadPattern</b>, <i>optional</i>) -- choose read pattern and set to quorum by default (Since 2.2)</li>
</ul>
<dl> 
<dt><b>Object BlockdevOptionsGluster (Since: 2.9)</b></dt> 
<dd>Driver specific block device options for Gluster</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>volume</b> (<b>string</b>) -- name of gluster volume where VM image resides</li> <li><b>path</b> (<b>string</b>) -- absolute path to image file in gluster volume</li> <li><b>server</b> (<b>[</b><b>SocketAddress</b><b>]</b>) -- gluster servers description</li> <li><b>debug</b> (<b>int</b>, <i>optional</i>) -- libgfapi log level (default '4' which is Error) (Since 2.8)</li> <li><b>logfile</b> (<b>string</b>, <i>optional</i>) -- libgfapi log file (default /dev/stderr) (Since 2.8)</li>
</ul>
<dl> 
<dt><b>Object BlockdevOptionsIoUring (Since: 7.2)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_BLKIO</b> <p>Driver specific block device options for the io_uring backend.</p> </dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>filename</b> (<b>string</b>) -- path to the image file</dd>
</dl>
<dl> 
<dt><b>Object BlockdevOptionsNvmeIoUring (Since: 7.2)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_BLKIO</b> <p>Driver specific block device options for the nvme-io_uring backend.</p> </dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>path</b> (<b>string</b>) -- path to the NVMe namespace's character device (e.g. /dev/ng0n1).</dd>
</dl>
<dl> 
<dt><b>Object BlockdevOptionsVirtioBlkVfioPci (Since: 7.2)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_BLKIO</b> <p>Driver specific block device options for the virtio-blk-vfio-pci backend.</p> </dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>path</b> (<b>string</b>) -- path to the PCI device's sysfs directory (e.g. /sys/bus/pci/devices/0000:00:01.0).</dd>
</dl>
<dl> 
<dt><b>Object BlockdevOptionsVirtioBlkVhostUser (Since: 7.2)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_BLKIO</b> <p>Driver specific block device options for the virtio-blk-vhost-user backend.</p> </dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>path</b> (<b>string</b>) -- path to the vhost-user UNIX domain socket.</dd>
</dl>
<dl> 
<dt><b>Object BlockdevOptionsVirtioBlkVhostVdpa (Since: 7.2)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_BLKIO</b> <p>Driver specific block device options for the virtio-blk-vhost-vdpa backend.</p> </dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>path</b> (<b>string</b>) -- path to the vhost-vdpa character device.</dd>
</dl>
<dl> 
<dt><b>Features</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>fdset</b> -- Member <b>path</b> supports the special &quot;/dev/fdset/N&quot; path (since 8.1)</dd>
</dl>
<dl> 
<dt><b>Enum IscsiTransport (Since: 2.9)</b></dt> 
<dd>An enumeration of libiscsi transport types</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>tcp</b> -- Not documented</li> <li><b>iser</b> -- Not documented</li>
</ul>
<dl> 
<dt><b>Enum IscsiHeaderDigest (Since: 2.9)</b></dt> 
<dd>An enumeration of header digests supported by libiscsi</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>crc32c</b> -- Not documented</li> <li><b>none</b> -- Not documented</li> <li><b>crc32c-none</b> -- Not documented</li> <li><b>none-crc32c</b> -- Not documented</li>
</ul>
<dl> 
<dt><b>Object BlockdevOptionsIscsi (Since: 2.9)</b></dt> 
<dd>Driver specific block device options for iscsi</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>transport</b> (<b>IscsiTransport</b>) -- The iscsi transport type</li> <li><b>portal</b> (<b>string</b>) -- The address of the iscsi portal</li> <li><b>target</b> (<b>string</b>) -- The target iqn name</li> <li><b>lun</b> (<b>int</b>, <i>optional</i>) -- LUN to connect to. Defaults to 0.</li> <li><b>user</b> (<b>string</b>, <i>optional</i>) -- User name to log in with. If omitted, no CHAP authentication is performed.</li> <li><b>password-secret</b> (<b>string</b>, <i>optional</i>) -- The ID of a QCryptoSecret object providing the password for the login. This option is required if <b>user</b> is specified.</li> <li><b>initiator-name</b> (<b>string</b>, <i>optional</i>) -- The iqn name we want to identify to the target as. If this option is not specified, an initiator name is generated automatically.</li> <li><b>header-digest</b> (<b>IscsiHeaderDigest</b>, <i>optional</i>) -- The desired header digest. Defaults to none-crc32c.</li> <li><b>timeout</b> (<b>int</b>, <i>optional</i>) -- Timeout in seconds after which a request will timeout. 0 means no timeout and is the default.</li>
</ul>
<dl> 
<dt><b>Enum RbdAuthMode (Since: 3.0)</b></dt> 

</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>cephx</b> -- Not documented</li> <li><b>none</b> -- Not documented</li>
</ul>
<dl> 
<dt><b>Enum RbdImageEncryptionFormat (Since: 6.1)</b></dt> 

</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>luks-any</b> -- Used for opening either luks or luks2 (Since 8.0)</li> <li><b>luks</b> -- Not documented</li> <li><b>luks2</b> -- Not documented</li>
</ul>
<dl> 
<dt><b>Object RbdEncryptionOptionsLUKSBase (Since: 6.1)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>key-secret</b> (<b>string</b>) -- ID of a QCryptoSecret object providing a passphrase for unlocking the encryption</dd>
</dl>
<dl> 
<dt><b>Object RbdEncryptionCreateOptionsLUKSBase (Since: 6.1)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>cipher-alg</b> (<b>QCryptoCipherAlgo</b>, <i>optional</i>) -- The encryption algorithm</li> <li>The members of <b>RbdEncryptionOptionsLUKSBase</b>.</li>
</ul>
<dl> 
<dt><b>Object RbdEncryptionOptionsLUKS (Since: 6.1)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>The members of <b>RbdEncryptionOptionsLUKSBase</b>.</dd>
</dl>
<dl> 
<dt><b>Object RbdEncryptionOptionsLUKS2 (Since: 6.1)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>The members of <b>RbdEncryptionOptionsLUKSBase</b>.</dd>
</dl>
<dl> 
<dt><b>Object RbdEncryptionOptionsLUKSAny (Since: 8.0)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>The members of <b>RbdEncryptionOptionsLUKSBase</b>.</dd>
</dl>
<dl> 
<dt><b>Object RbdEncryptionCreateOptionsLUKS (Since: 6.1)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>The members of <b>RbdEncryptionCreateOptionsLUKSBase</b>.</dd>
</dl>
<dl> 
<dt><b>Object RbdEncryptionCreateOptionsLUKS2 (Since: 6.1)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>The members of <b>RbdEncryptionCreateOptionsLUKSBase</b>.</dd>
</dl>
<dl> 
<dt><b>Object RbdEncryptionOptions (Since: 6.1)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>format</b> (<b>RbdImageEncryptionFormat</b>) -- Encryption format.</li> <li><b>parent</b> (<b>RbdEncryptionOptions</b>, <i>optional</i>) -- Parent image encryption options (for cloned images). Can be left unspecified if this cloned image is encrypted using the same format and secret as its parent image (i.e. not explicitly formatted) or if its parent image is not encrypted. (Since 8.0)</li> <li>When <b>format</b> is <b>luks</b>: The members of <b>RbdEncryptionOptionsLUKS</b>.</li> <li>When <b>format</b> is <b>luks2</b>: The members of <b>RbdEncryptionOptionsLUKS2</b>.</li> <li>When <b>format</b> is <b>luks-any</b>: The members of <b>RbdEncryptionOptionsLUKSAny</b>.</li>
</ul>
<dl> 
<dt><b>Object RbdEncryptionCreateOptions (Since: 6.1)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>format</b> (<b>RbdImageEncryptionFormat</b>) -- Encryption format.</li> <li>When <b>format</b> is <b>luks</b>: The members of <b>RbdEncryptionCreateOptionsLUKS</b>.</li> <li>When <b>format</b> is <b>luks2</b>: The members of <b>RbdEncryptionCreateOptionsLUKS2</b>.</li>
</ul>
<dl> 
<dt><b>Object BlockdevOptionsRbd (Since: 2.9)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>pool</b> (<b>string</b>) -- Ceph pool name.</li> <li><b>namespace</b> (<b>string</b>, <i>optional</i>) -- Rados namespace name in the Ceph pool. (Since 5.0)</li> <li><b>image</b> (<b>string</b>) -- Image name in the Ceph pool.</li> <li><b>conf</b> (<b>string</b>, <i>optional</i>) -- path to Ceph configuration file. Values in the configuration file will be overridden by options specified via QAPI.</li> <li><b>snapshot</b> (<b>string</b>, <i>optional</i>) -- Ceph snapshot name.</li> <li><b>encrypt</b> (<b>RbdEncryptionOptions</b>, <i>optional</i>) -- Image encryption options. (Since 6.1)</li> <li><b>user</b> (<b>string</b>, <i>optional</i>) -- Ceph id name.</li> <li><b>auth-client-required</b> (<b>[</b><b>RbdAuthMode</b><b>]</b>, <i>optional</i>) -- Acceptable authentication modes. This maps to Ceph configuration option &quot;auth_client_required&quot;. (Since 3.0)</li> <li><b>key-secret</b> (<b>string</b>, <i>optional</i>) -- ID of a QCryptoSecret object providing a key for cephx authentication. This maps to Ceph configuration option &quot;key&quot;. (Since 3.0)</li> <li><b>server</b> (<b>[</b><b>InetSocketAddressBase</b><b>]</b>, <i>optional</i>) -- Monitor host address and port. This maps to the &quot;mon_host&quot; Ceph option.</li>
</ul>
<dl> 
<dt><b>Enum ReplicationMode (Since: 2.9)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_REPLICATION</b> <p>An enumeration of replication modes.</p> </dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>primary</b> -- Primary mode, the vm's state will be sent to secondary QEMU.</li> <li><b>secondary</b> -- Secondary mode, receive the vm's state from primary QEMU.</li>
</ul>
<dl> 
<dt><b>Object BlockdevOptionsReplication (Since: 2.9)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_REPLICATION</b> <p>Driver specific block device options for replication</p> </dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>mode</b> (<b>ReplicationMode</b>) -- the replication mode</li> <li><b>top-id</b> (<b>string</b>, <i>optional</i>) -- In secondary mode, node name or device ID of the root node who owns the replication node chain. Must not be given in primary mode.</li> <li>The members of <b>BlockdevOptionsGenericFormat</b>.</li>
</ul>
<dl> 
<dt><b>Enum NFSTransport (Since: 2.9)</b></dt> 
<dd>An enumeration of NFS transport types</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>inet</b> -- TCP transport</dd>
</dl>
<dl> 
<dt><b>Object NFSServer (Since: 2.9)</b></dt> 
<dd>Captures the address of the socket</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>type</b> (<b>NFSTransport</b>) -- transport type used for NFS (only TCP supported)</li> <li><b>host</b> (<b>string</b>) -- host address for NFS server</li>
</ul>
<dl> 
<dt><b>Object BlockdevOptionsNfs (Since: 2.9)</b></dt> 
<dd>Driver specific block device option for NFS</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>server</b> (<b>NFSServer</b>) -- host address</li> <li><b>path</b> (<b>string</b>) -- path of the image on the host</li> <li><b>user</b> (<b>int</b>, <i>optional</i>) -- UID value to use when talking to the server (defaults to 65534 on Windows and getuid() on unix)</li> <li><b>group</b> (<b>int</b>, <i>optional</i>) -- GID value to use when talking to the server (defaults to 65534 on Windows and getgid() in unix)</li> <li><b>tcp-syn-count</b> (<b>int</b>, <i>optional</i>) -- number of SYNs during the session establishment (defaults to libnfs default)</li> <li><b>readahead-size</b> (<b>int</b>, <i>optional</i>) -- set the readahead size in bytes (defaults to libnfs default)</li> <li><b>page-cache-size</b> (<b>int</b>, <i>optional</i>) -- set the pagecache size in bytes (defaults to libnfs default)</li> <li><b>debug</b> (<b>int</b>, <i>optional</i>) -- set the NFS debug level (max 2) (defaults to libnfs default)</li>
</ul>
<dl> 
<dt><b>Object BlockdevOptionsCurlBase (Since: 2.9)</b></dt> 
<dd>Driver specific block device options shared by all protocols supported by the curl backend.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>url</b> (<b>string</b>) -- URL of the image file</li> <li><b>readahead</b> (<b>int</b>, <i>optional</i>) -- Size of the read-ahead cache; must be a multiple of 512 (defaults to 256 kB)</li> <li><b>timeout</b> (<b>int</b>, <i>optional</i>) -- Timeout for connections, in seconds (defaults to 5)</li> <li><b>username</b> (<b>string</b>, <i>optional</i>) -- Username for authentication (defaults to none)</li> <li><b>password-secret</b> (<b>string</b>, <i>optional</i>) -- ID of a QCryptoSecret object providing a password for authentication (defaults to no password)</li> <li><b>proxy-username</b> (<b>string</b>, <i>optional</i>) -- Username for proxy authentication (defaults to none)</li> <li><b>proxy-password-secret</b> (<b>string</b>, <i>optional</i>) -- ID of a QCryptoSecret object providing a password for proxy authentication (defaults to no password)</li>
</ul>
<dl> 
<dt><b>Object BlockdevOptionsCurlHttp (Since: 2.9)</b></dt> 
<dd>Driver specific block device options for HTTP connections over the curl backend. URLs must start with &quot;&lt;http://&gt;&quot;.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>cookie</b> (<b>string</b>, <i>optional</i>) -- List of cookies to set; format is &quot;name1=content1; name2=content2;&quot; as explained by <a href="/docs/linux/man/3-curlopt_cookie/">CURLOPT_COOKIE</a>(3). Defaults to no cookies.</li> <li><b>cookie-secret</b> (<b>string</b>, <i>optional</i>) -- ID of a QCryptoSecret object providing the cookie data in a secure way. See <b>cookie</b> for the format. (since 2.10)</li> <li><b>force-range</b> (<b>boolean</b>, <i>optional</i>) -- Don't issue a HEAD HTTP request to discover if the http server supports range requests and rely only on GET requests. This is especially useful for S3 presigned URLs where HEAD requests are unauthorized. (default: false; since 11.0)</li> <li>The members of <b>BlockdevOptionsCurlBase</b>.</li>
</ul>
<dl> 
<dt><b>Object BlockdevOptionsCurlHttps (Since: 2.9)</b></dt> 
<dd>Driver specific block device options for HTTPS connections over the curl backend. URLs must start with &quot;&lt;https://&gt;&quot;.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>sslverify</b> (<b>boolean</b>, <i>optional</i>) -- Whether to verify the SSL certificate's validity (defaults to true)</li> <li>The members of <b>BlockdevOptionsCurlHttp</b>.</li>
</ul>
<dl> 
<dt><b>Object BlockdevOptionsCurlFtp (Since: 2.9)</b></dt> 
<dd>Driver specific block device options for FTP connections over the curl backend. URLs must start with &quot;&lt;ftp://&gt;&quot;.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>The members of <b>BlockdevOptionsCurlBase</b>.</dd>
</dl>
<dl> 
<dt><b>Object BlockdevOptionsCurlFtps (Since: 2.9)</b></dt> 
<dd>Driver specific block device options for FTPS connections over the curl backend. URLs must start with &quot;ftps://&quot;.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>sslverify</b> (<b>boolean</b>, <i>optional</i>) -- Whether to verify the SSL certificate's validity (defaults to true)</li> <li>The members of <b>BlockdevOptionsCurlBase</b>.</li>
</ul>
<dl> 
<dt><b>Object BlockdevOptionsNbd (Since: 2.9)</b></dt> 
<dd>Driver specific block device options for NBD.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>server</b> (<b>SocketAddress</b>) -- NBD server address</li> <li><b>export</b> (<b>string</b>, <i>optional</i>) -- export name</li> <li><b>tls-creds</b> (<b>string</b>, <i>optional</i>) -- TLS credentials ID</li> <li><b>tls-hostname</b> (<b>string</b>, <i>optional</i>) -- TLS hostname override for certificate validation (Since 7.0)</li> <li><b>x-dirty-bitmap</b> (<b>string</b>, <i>optional</i>) -- A metadata context name such as &quot;qemu:dirty-bitmap:NAME&quot; or &quot;qemu:allocation-depth&quot; to query in place of the traditional &quot;base:allocation&quot; block status (see NBD_OPT_LIST_META_CONTEXT in the NBD protocol; and yes, naming this option x-context would have made more sense) (since 3.0)</li> <li><b>reconnect-delay</b> (<b>int</b>, <i>optional</i>) -- On an unexpected disconnect, the nbd client tries to connect again until succeeding or encountering a serious error. During the first <b>reconnect-delay</b> seconds, all requests are paused and will be rerun on a successful reconnect. After that time, any delayed requests and all future requests before a successful reconnect will immediately fail. Default 0 (Since 4.2)</li> <li><b>open-timeout</b> (<b>int</b>, <i>optional</i>) -- In seconds. If zero, the nbd driver tries the connection only once, and fails to open if the connection fails. If non-zero, the nbd driver will repeat connection attempts until successful or until <b>open-timeout</b> seconds have elapsed. Default 0 (Since 7.0)</li>
</ul>
<dl> 
<dt><b>Features</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>unstable</b> -- Member <b>x-dirty-bitmap</b> is experimental.</dd>
</dl>
<dl> 
<dt><b>Object BlockdevOptionsRaw (Since: 2.9)</b></dt> 
<dd>Driver specific block device options for the raw driver.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>offset</b> (<b>int</b>, <i>optional</i>) -- position where the block device starts</li> <li><b>size</b> (<b>int</b>, <i>optional</i>) -- the assumed size of the device</li> <li>The members of <b>BlockdevOptionsGenericFormat</b>.</li>
</ul>
<dl> 
<dt><b>Object BlockdevOptionsThrottle (Since: 2.11)</b></dt> 
<dd>Driver specific block device options for the throttle driver</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>throttle-group</b> (<b>string</b>) -- the name of the throttle-group object to use. It must already exist.</li> <li><b>file</b> (<b>BlockdevRef</b>) -- reference to or definition of the data source block device</li>
</ul>
<dl> 
<dt><b>Object BlockdevOptionsCor (Since: 6.0)</b></dt> 
<dd>Driver specific block device options for the copy-on-read driver.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>bottom</b> (<b>string</b>, <i>optional</i>) -- The name of a non-filter node (allocation-bearing layer) that limits the COR operations in the backing chain (inclusive), so that no data below this node will be copied by this filter. If option is absent, the limit is not applied, so that data from all backing layers may be copied.</li> <li>The members of <b>BlockdevOptionsGenericFormat</b>.</li>
</ul>
<dl> 
<dt><b>Enum OnCbwError (Since: 7.1)</b></dt> 
<dd>An enumeration of possible behaviors for copy-before-write operation failures.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>break-guest-write</b> -- report the error to the guest. This way, the guest will not be able to overwrite areas that cannot be backed up, so the backup process remains valid.</li> <li><b>break-snapshot</b> -- continue guest write. Doing so will make the provided snapshot state invalid and any backup or export process based on it will finally fail.</li>
</ul>
<dl> 
<dt><b>Object BlockdevOptionsCbw (Since: 6.2)</b></dt> 
<dd>Driver specific block device options for the copy-before-write driver, which does so called copy-before-write operations: when data is written to the filter, the filter first reads corresponding blocks from its file child and copies them to <b>target</b> child. After successfully copying, the write request is propagated to file child. If copying fails, the original write request is failed too and no data is written to file child.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>target</b> (<b>BlockdevRef</b>) -- The target for copy-before-write operations.</li> <li><b>bitmap</b> (<b>BlockDirtyBitmap</b>, <i>optional</i>) -- If specified, copy-before-write filter will do copy-before-write operations only for dirty regions of the bitmap. Bitmap size must be equal to length of file and target child of the filter. Note also, that bitmap is used only to initialize internal bitmap of the process, so further modifications (or removing) of specified bitmap doesn't influence the filter. (Since 7.0)</li> <li><b>on-cbw-error</b> (<b>OnCbwError</b>, <i>optional</i>) -- Behavior on failure of copy-before-write operation. Default is <b>break-guest-write</b>. (Since 7.1)</li> <li><b>cbw-timeout</b> (<b>int</b>, <i>optional</i>) -- Zero means no limit. Non-zero sets the timeout in seconds for copy-before-write operation. When a timeout occurs, the respective copy-before-write operation will fail, and the <b>on-cbw-error</b> parameter will decide how this failure is handled. Default 0. (Since 7.1)</li> <li><b>min-cluster-size</b> (<b>int</b>, <i>optional</i>) -- Minimum size of blocks used by copy-before-write operations. Has to be a power of 2. No effect if smaller than the maximum of the target's cluster size and 64 KiB. Default 0. (Since 9.2)</li> <li>The members of <b>BlockdevOptionsGenericFormat</b>.</li>
</ul>
<dl> 
<dt><b>Object BlockdevOptions (Since: 2.9)</b></dt> 
<dd>Options for creating a block device. Many options are available for all block devices, independent of the block driver:</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>driver</b> (<b>BlockdevDriver</b>) -- block driver name</li> <li><b>node-name</b> (<b>string</b>, <i>optional</i>) -- the node name of the new node. This option is required on the top level of <b>blockdev-add</b>. Valid node names start with an alphabetic character and may contain only alphanumeric characters, '-', '.' and '_'. Their maximum length is 31 characters. (Since 2.0)</li> <li><b>discard</b> (<b>BlockdevDiscardOptions</b>, <i>optional</i>) -- discard-related options (default: ignore)</li> <li><b>cache</b> (<b>BlockdevCacheOptions</b>, <i>optional</i>) -- cache-related options</li> <li><b>active</b> (<b>boolean</b>, <i>optional</i>) -- whether the block node should be activated (default: true). Having inactive block nodes is useful primarily for migration because it allows opening an image on the destination while the source is still holding locks for it. (Since 10.0)</li> <li><b>read-only</b> (<b>boolean</b>, <i>optional</i>) -- whether the block device should be read-only (default: false). Note that some block drivers support only read-only access, either generally or in certain configurations. In this case, the default value does not work and the option must be specified explicitly.</li> <li><b>auto-read-only</b> (<b>boolean</b>, <i>optional</i>) -- if true and <b>read-only</b> is false, QEMU may automatically decide not to open the image read-write as requested, but fall back to read-only instead (and switch between the modes later), e.g. depending on whether the image file is writable or whether a writing user is attached to the node (default: false, since 3.1)</li> <li><b>detect-zeroes</b> (<b>BlockdevDetectZeroesOptions</b>, <i>optional</i>) -- detect and optimize zero writes (Since 2.1) (default: off)</li> <li><b>force-share</b> (<b>boolean</b>, <i>optional</i>) -- force share all permission on added nodes. Requires read-only=true. (Since 2.10)</li> <li>When <b>driver</b> is <b>blkdebug</b>: The members of <b>BlockdevOptionsBlkdebug</b>.</li> <li>When <b>driver</b> is <b>blklogwrites</b>: The members of <b>BlockdevOptionsBlklogwrites</b>.</li> <li>When <b>driver</b> is <b>blkverify</b>: The members of <b>BlockdevOptionsBlkverify</b>.</li> <li>When <b>driver</b> is <b>blkreplay</b>: The members of <b>BlockdevOptionsBlkreplay</b>.</li> <li>When <b>driver</b> is <b>bochs</b>: The members of <b>BlockdevOptionsGenericFormat</b>.</li> <li>When <b>driver</b> is <b>cloop</b>: The members of <b>BlockdevOptionsGenericFormat</b>.</li> <li>When <b>driver</b> is <b>compress</b>: The members of <b>BlockdevOptionsGenericFormat</b>.</li> <li>When <b>driver</b> is <b>copy-before-write</b>: The members of <b>BlockdevOptionsCbw</b>.</li> <li>When <b>driver</b> is <b>copy-on-read</b>: The members of <b>BlockdevOptionsCor</b>.</li> <li>When <b>driver</b> is <b>dmg</b>: The members of <b>BlockdevOptionsGenericFormat</b>.</li> <li>When <b>driver</b> is <b>file</b>: The members of <b>BlockdevOptionsFile</b>.</li> <li>When <b>driver</b> is <b>ftp</b>: The members of <b>BlockdevOptionsCurlFtp</b>.</li> <li>When <b>driver</b> is <b>ftps</b>: The members of <b>BlockdevOptionsCurlFtps</b>.</li> <li>When <b>driver</b> is <b>gluster</b>: The members of <b>BlockdevOptionsGluster</b>.</li> <li>When <b>driver</b> is <b>host_cdrom</b>: The members of <b>BlockdevOptionsFile</b>.</li> <li>When <b>driver</b> is <b>host_device</b>: The members of <b>BlockdevOptionsFile</b>.</li> <li>When <b>driver</b> is <b>http</b>: The members of <b>BlockdevOptionsCurlHttp</b>.</li> <li>When <b>driver</b> is <b>https</b>: The members of <b>BlockdevOptionsCurlHttps</b>.</li> <li>When <b>driver</b> is <b>io_uring</b>: The members of <b>BlockdevOptionsIoUring</b>.</li> <li>When <b>driver</b> is <b>iscsi</b>: The members of <b>BlockdevOptionsIscsi</b>.</li> <li>When <b>driver</b> is <b>luks</b>: The members of <b>BlockdevOptionsLUKS</b>.</li> <li>When <b>driver</b> is <b>nbd</b>: The members of <b>BlockdevOptionsNbd</b>.</li> <li>When <b>driver</b> is <b>nfs</b>: The members of <b>BlockdevOptionsNfs</b>.</li> <li>When <b>driver</b> is <b>null-aio</b>: The members of <b>BlockdevOptionsNull</b>.</li> <li>When <b>driver</b> is <b>null-co</b>: The members of <b>BlockdevOptionsNull</b>.</li> <li>When <b>driver</b> is <b>nvme</b>: The members of <b>BlockdevOptionsNVMe</b>.</li> <li>When <b>driver</b> is <b>nvme-io_uring</b>: The members of <b>BlockdevOptionsNvmeIoUring</b>.</li> <li>When <b>driver</b> is <b>parallels</b>: The members of <b>BlockdevOptionsGenericFormat</b>.</li> <li>When <b>driver</b> is <b>preallocate</b>: The members of <b>BlockdevOptionsPreallocate</b>.</li> <li>When <b>driver</b> is <b>qcow2</b>: The members of <b>BlockdevOptionsQcow2</b>.</li> <li>When <b>driver</b> is <b>qcow</b>: The members of <b>BlockdevOptionsQcow</b>.</li> <li>When <b>driver</b> is <b>qed</b>: The members of <b>BlockdevOptionsGenericCOWFormat</b>.</li> <li>When <b>driver</b> is <b>quorum</b>: The members of <b>BlockdevOptionsQuorum</b>.</li> <li>When <b>driver</b> is <b>raw</b>: The members of <b>BlockdevOptionsRaw</b>.</li> <li>When <b>driver</b> is <b>rbd</b>: The members of <b>BlockdevOptionsRbd</b>.</li> <li>When <b>driver</b> is <b>replication</b>: The members of <b>BlockdevOptionsReplication</b>.</li> <li>When <b>driver</b> is <b>snapshot-access</b>: The members of <b>BlockdevOptionsGenericFormat</b>.</li> <li>When <b>driver</b> is <b>ssh</b>: The members of <b>BlockdevOptionsSsh</b>.</li> <li>When <b>driver</b> is <b>throttle</b>: The members of <b>BlockdevOptionsThrottle</b>.</li> <li>When <b>driver</b> is <b>vdi</b>: The members of <b>BlockdevOptionsGenericFormat</b>.</li> <li>When <b>driver</b> is <b>vhdx</b>: The members of <b>BlockdevOptionsGenericFormat</b>.</li> <li>When <b>driver</b> is <b>virtio-blk-vfio-pci</b>: The members of <b>BlockdevOptionsVirtioBlkVfioPci</b>.</li> <li>When <b>driver</b> is <b>virtio-blk-vhost-user</b>: The members of <b>BlockdevOptionsVirtioBlkVhostUser</b>.</li> <li>When <b>driver</b> is <b>virtio-blk-vhost-vdpa</b>: The members of <b>BlockdevOptionsVirtioBlkVhostVdpa</b>.</li> <li>When <b>driver</b> is <b>vmdk</b>: The members of <b>BlockdevOptionsGenericCOWFormat</b>.</li> <li>When <b>driver</b> is <b>vpc</b>: The members of <b>BlockdevOptionsGenericFormat</b>.</li> <li>When <b>driver</b> is <b>vvfat</b>: The members of <b>BlockdevOptionsVVFAT</b>.</li>
</ul>
<dl> 
<dt><b>Alternate BlockdevRef (Since: 2.9)</b></dt> 
<dd>Reference to a block device.</dd>
</dl> <dl> 
<dt><b>Alternatives</b></dt> 

</dl> <ul> <li><b>definition</b> (<b>BlockdevOptions</b>) -- defines a new block device inline</li> <li><b>reference</b> (<b>string</b>) -- references the ID of an existing block device</li>
</ul>
<dl> 
<dt><b>Alternate BlockdevRefOrNull (Since: 2.9)</b></dt> 
<dd>Reference to a block device.</dd>
</dl> <dl> 
<dt><b>Alternatives</b></dt> 

</dl> <ul> <li><b>definition</b> (<b>BlockdevOptions</b>) -- defines a new block device inline</li> <li><b>reference</b> (<b>string</b>) -- references the ID of an existing block device. An empty string means that no block device should be referenced. Deprecated; use null instead.</li> <li><b>null</b> (<b>null</b>) -- No block device should be referenced (since 2.10)</li>
</ul>
<dl> 
<dt><b>Command blockdev-add (Since: 2.9)</b></dt> 
<dd>Creates a new block device.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>The members of <b>BlockdevOptions</b>.</dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;blockdev-add&quot;,
     &quot;arguments&quot;: {
          &quot;driver&quot;: &quot;qcow2&quot;,
          &quot;node-name&quot;: &quot;test1&quot;,
          &quot;file&quot;: {
              &quot;driver&quot;: &quot;file&quot;,
              &quot;filename&quot;: &quot;test.qcow2&quot;
           }
      }
    }
&lt;- { &quot;return&quot;: {} }
</pre>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;blockdev-add&quot;,
     &quot;arguments&quot;: {
          &quot;driver&quot;: &quot;qcow2&quot;,
          &quot;node-name&quot;: &quot;node0&quot;,
          &quot;discard&quot;: &quot;unmap&quot;,
          &quot;cache&quot;: {
             &quot;direct&quot;: true
           },
           &quot;file&quot;: {
             &quot;driver&quot;: &quot;file&quot;,
             &quot;filename&quot;: &quot;/tmp/test.qcow2&quot;
           },
           &quot;backing&quot;: {
              &quot;driver&quot;: &quot;raw&quot;,
              &quot;file&quot;: {
                 &quot;driver&quot;: &quot;file&quot;,
                 &quot;filename&quot;: &quot;/dev/fdset/4&quot;
               }
           }
       }
     }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Command blockdev-reopen (Since: 6.1)</b></dt> 
<dd>Reopens one or more block devices using the given set of options. Any option not specified will be reset to its default value regardless of its previous status. If an option cannot be changed or a particular driver does not support reopening then the command will return an error. All devices in the list are reopened in one transaction, so if one of them fails then the whole transaction is cancelled. <p>The command receives a list of block devices to reopen. For each one of them, the top-level <b>node-name</b> option (from <b>BlockdevOptions</b>) must be specified and is used to select the block device to be reopened. Other <b>node-name</b> options must be either omitted or set to the current name of the appropriate node. This command won't change any node name and any attempt to do it will result in an error.</p> <p>In the case of options that refer to child nodes, the behavior of this command depends on the value:</p> </dd>
</dl> <dl> 
<dt>1.</dt> 
<dd>A set of options (<b>BlockdevOptions</b>): the child is reopened with the specified set of options.</dd> 
<dt>2.</dt> 
<dd>A reference to the current child: the child is reopened using its existing set of options.</dd> 
<dt>3.</dt> 
<dd>A reference to a different node: the current child is replaced with the specified one.</dd> 
<dt>4.</dt> 
<dd>null: the current child (if any) is detached.</dd>
</dl>
<p>Options (1) and (2) are supported in all cases. Option (3) is supported for <b>file</b> and <b>backing</b>, and option (4) for <b>backing</b> only.</p>
<p>Unlike with <b>blockdev-add</b>, the <b>backing</b> option must always be present unless the node being reopened does not have a backing file and its image does not have a default backing file name as part of its metadata.</p> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>options</b> (<b>[</b><b>BlockdevOptions</b><b>]</b>) -- Not documented</dd>
</dl>
<dl> 
<dt><b>Command blockdev-del (Since: 2.9)</b></dt> 
<dd>Deletes a block device that has been added using <b>blockdev-add</b>. The command will fail if the node is attached to a device or is otherwise being used.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>node-name</b> (<b>string</b>) -- Name of the graph node to delete.</dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;blockdev-add&quot;,
     &quot;arguments&quot;: {
          &quot;driver&quot;: &quot;qcow2&quot;,
          &quot;node-name&quot;: &quot;node0&quot;,
          &quot;file&quot;: {
              &quot;driver&quot;: &quot;file&quot;,
              &quot;filename&quot;: &quot;test.qcow2&quot;
          }
     }
   }
&lt;- { &quot;return&quot;: {} }
-&gt; { &quot;execute&quot;: &quot;blockdev-del&quot;,
     &quot;arguments&quot;: { &quot;node-name&quot;: &quot;node0&quot; }
   }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Command blockdev-set-active (Since: 10.0)</b></dt> 
<dd>Activate or deactivate a block device. Use this to manage the handover of block devices on migration with qemu-storage-daemon. <p>Activating a node automatically activates all of its child nodes first. Deactivating a node automatically deactivates any of its child nodes that are not in use by a still active node.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>node-name</b> (<b>string</b>, <i>optional</i>) -- Name of the graph node to activate or deactivate. By default, all nodes are affected by the operation.</li> <li><b>active</b> (<b>boolean</b>) -- true if the nodes should be active when the command returns success, false if they should be inactive.</li>
</ul>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;blockdev-set-active&quot;,
     &quot;arguments&quot;: {
          &quot;node-name&quot;: &quot;node0&quot;,
          &quot;active&quot;: false
     }
   }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Object BlockdevCreateOptionsFile (Since: 2.12)</b></dt> 
<dd>Driver specific image creation options for file.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>filename</b> (<b>string</b>) -- Filename for the new image file</li> <li><b>size</b> (<b>int</b>) -- Size of the virtual disk in bytes</li> <li><b>preallocation</b> (<b>PreallocMode</b>, <i>optional</i>) -- Preallocation mode for the new image (default: off; allowed values: off, falloc (if CONFIG_POSIX_FALLOCATE), full (if CONFIG_POSIX))</li> <li><b>nocow</b> (<b>boolean</b>, <i>optional</i>) -- Turn off copy-on-write (valid only on btrfs; default: off)</li> <li><b>extent-size-hint</b> (<b>int</b>, <i>optional</i>) -- Extent size hint to add to the image file; 0 for not adding an extent size hint (default: 1 MB, since 5.1)</li>
</ul>
<dl> 
<dt><b>Object BlockdevCreateOptionsGluster (Since: 2.12)</b></dt> 
<dd>Driver specific image creation options for gluster.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>location</b> (<b>BlockdevOptionsGluster</b>) -- Where to store the new image file</li> <li><b>size</b> (<b>int</b>) -- Size of the virtual disk in bytes</li> <li><b>preallocation</b> (<b>PreallocMode</b>, <i>optional</i>) -- Preallocation mode for the new image (default: off; allowed values: off, falloc (if CONFIG_GLUSTERFS_FALLOCATE), full (if CONFIG_GLUSTERFS_ZEROFILL))</li>
</ul>
<dl> 
<dt><b>Object BlockdevCreateOptionsLUKS (Since: 2.12)</b></dt> 
<dd>Driver specific image creation options for LUKS.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>file</b> (<b>BlockdevRef</b>, <i>optional</i>) -- Node to create the image format on, mandatory except when 'preallocation' is not requested</li> <li><b>header</b> (<b>BlockdevRef</b>, <i>optional</i>) -- Block device holding a detached LUKS header. (since 9.0)</li> <li><b>size</b> (<b>int</b>) -- Size of the virtual disk in bytes</li> <li><b>preallocation</b> (<b>PreallocMode</b>, <i>optional</i>) -- Preallocation mode for the new image (since: 4.2) (default: off; allowed values: off, metadata, falloc, full)</li> <li>The members of <b>QCryptoBlockCreateOptionsLUKS</b>.</li>
</ul>
<dl> 
<dt><b>Object BlockdevCreateOptionsNfs (Since: 2.12)</b></dt> 
<dd>Driver specific image creation options for NFS.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>location</b> (<b>BlockdevOptionsNfs</b>) -- Where to store the new image file</li> <li><b>size</b> (<b>int</b>) -- Size of the virtual disk in bytes</li>
</ul>
<dl> 
<dt><b>Object BlockdevCreateOptionsParallels (Since: 2.12)</b></dt> 
<dd>Driver specific image creation options for parallels.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>file</b> (<b>BlockdevRef</b>) -- Node to create the image format on</li> <li><b>size</b> (<b>int</b>) -- Size of the virtual disk in bytes</li> <li><b>cluster-size</b> (<b>int</b>, <i>optional</i>) -- Cluster size in bytes (default: 1 MB)</li>
</ul>
<dl> 
<dt><b>Object BlockdevCreateOptionsQcow (Since: 2.12)</b></dt> 
<dd>Driver specific image creation options for qcow.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>file</b> (<b>BlockdevRef</b>) -- Node to create the image format on</li> <li><b>size</b> (<b>int</b>) -- Size of the virtual disk in bytes</li> <li><b>backing-file</b> (<b>string</b>, <i>optional</i>) -- File name of the backing file if a backing file should be used</li> <li><b>encrypt</b> (<b>QCryptoBlockCreateOptions</b>, <i>optional</i>) -- Encryption options if the image should be encrypted</li>
</ul>
<dl> 
<dt><b>Enum BlockdevQcow2Version (Since: 2.12)</b></dt> 

</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>v2</b> -- The original QCOW2 format as introduced in QEMU 0.10 (version 2)</li> <li><b>v3</b> -- The extended QCOW2 format as introduced in QEMU 1.1 (version 3)</li>
</ul>
<dl> 
<dt><b>Enum Qcow2CompressionType (Since: 5.1)</b></dt> 
<dd>Compression type used in qcow2 image file</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>zlib</b> -- zlib compression, see &lt;&lt;http://zlib.net/&gt;&gt;</li> <li><b>zstd</b> -- zstd compression, see &lt;&lt;http://github.com/facebook/zstd&gt;&gt;</li>
</ul>
<dl> 
<dt><b>Object BlockdevCreateOptionsQcow2 (Since: 2.12)</b></dt> 
<dd>Driver specific image creation options for qcow2.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>file</b> (<b>BlockdevRef</b>) -- Node to create the image format on</li> <li><b>data-file</b> (<b>BlockdevRef</b>, <i>optional</i>) -- Node to use as an external data file in which all guest data is stored so that only metadata remains in the qcow2 file (since: 4.0)</li> <li><b>data-file-raw</b> (<b>boolean</b>, <i>optional</i>) -- True if the external data file must stay valid as a standalone (read-only) raw image without looking at qcow2 metadata (default: false; since: 4.0)</li> <li><b>extended-l2</b> (<b>boolean</b>, <i>optional</i>) -- True to make the image have extended L2 entries (default: false; since 5.2)</li> <li><b>size</b> (<b>int</b>) -- Size of the virtual disk in bytes</li> <li><b>version</b> (<b>BlockdevQcow2Version</b>, <i>optional</i>) -- Compatibility level (default: v3)</li> <li><b>backing-file</b> (<b>string</b>, <i>optional</i>) -- File name of the backing file if a backing file should be used</li> <li><b>backing-fmt</b> (<b>BlockdevDriver</b>, <i>optional</i>) -- Name of the block driver to use for the backing file</li> <li><b>encrypt</b> (<b>QCryptoBlockCreateOptions</b>, <i>optional</i>) -- Encryption options if the image should be encrypted</li> <li><b>cluster-size</b> (<b>int</b>, <i>optional</i>) -- qcow2 cluster size in bytes (default: 65536)</li> <li><b>preallocation</b> (<b>PreallocMode</b>, <i>optional</i>) -- Preallocation mode for the new image (default: off; allowed values: off, falloc, full, metadata)</li> <li><b>lazy-refcounts</b> (<b>boolean</b>, <i>optional</i>) -- True if refcounts may be updated lazily (default: off)</li> <li><b>refcount-bits</b> (<b>int</b>, <i>optional</i>) -- Width of reference counts in bits (default: 16)</li> <li><b>compression-type</b> (<b>Qcow2CompressionType</b>, <i>optional</i>) -- The image cluster compression method (default: zlib, since 5.1)</li>
</ul>
<dl> 
<dt><b>Object BlockdevCreateOptionsQed (Since: 2.12)</b></dt> 
<dd>Driver specific image creation options for qed.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>file</b> (<b>BlockdevRef</b>) -- Node to create the image format on</li> <li><b>size</b> (<b>int</b>) -- Size of the virtual disk in bytes</li> <li><b>backing-file</b> (<b>string</b>, <i>optional</i>) -- File name of the backing file if a backing file should be used</li> <li><b>backing-fmt</b> (<b>BlockdevDriver</b>, <i>optional</i>) -- Name of the block driver to use for the backing file</li> <li><b>cluster-size</b> (<b>int</b>, <i>optional</i>) -- Cluster size in bytes (default: 65536)</li> <li><b>table-size</b> (<b>int</b>, <i>optional</i>) -- L1/L2 table size (in clusters)</li>
</ul>
<dl> 
<dt><b>Object BlockdevCreateOptionsRbd (Since: 2.12)</b></dt> 
<dd>Driver specific image creation options for rbd/Ceph.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>location</b> (<b>BlockdevOptionsRbd</b>) -- Where to store the new image file. This location cannot point to a snapshot.</li> <li><b>size</b> (<b>int</b>) -- Size of the virtual disk in bytes</li> <li><b>cluster-size</b> (<b>int</b>, <i>optional</i>) -- RBD object size</li> <li><b>encrypt</b> (<b>RbdEncryptionCreateOptions</b>, <i>optional</i>) -- Image encryption options. (Since 6.1)</li>
</ul>
<dl> 
<dt><b>Enum BlockdevVmdkSubformat (Since: 4.0)</b></dt> 
<dd>Subformat options for VMDK images</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>monolithicSparse</b> -- Single file image with sparse cluster allocation</li> <li><b>monolithicFlat</b> -- Single flat data image and a descriptor file</li> <li><b>twoGbMaxExtentSparse</b> -- Data is split into 2GB (per virtual LBA) sparse extent files, in addition to a descriptor file</li> <li><b>twoGbMaxExtentFlat</b> -- Data is split into 2GB (per virtual LBA) flat extent files, in addition to a descriptor file</li> <li><b>streamOptimized</b> -- Single file image sparse cluster allocation, optimized for streaming over network.</li>
</ul>
<dl> 
<dt><b>Enum BlockdevVmdkAdapterType (Since: 4.0)</b></dt> 
<dd>Adapter type info for VMDK images</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>ide</b> -- Not documented</li> <li><b>buslogic</b> -- Not documented</li> <li><b>lsilogic</b> -- Not documented</li> <li><b>legacyESX</b> -- Not documented</li>
</ul>
<dl> 
<dt><b>Object BlockdevCreateOptionsVmdk (Since: 4.0)</b></dt> 
<dd>Driver specific image creation options for VMDK.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>file</b> (<b>BlockdevRef</b>) -- Where to store the new image file. This refers to the image file for monolithcSparse and streamOptimized format, or the descriptor file for other formats.</li> <li><b>size</b> (<b>int</b>) -- Size of the virtual disk in bytes</li> <li><b>extents</b> (<b>[</b><b>BlockdevRef</b><b>]</b>, <i>optional</i>) -- Where to store the data extents. Required for monolithcFlat, twoGbMaxExtentSparse and twoGbMaxExtentFlat formats. For monolithicFlat, only one entry is required; for twoGbMaxExtent* formats, the number of entries required is calculated as extent_number = virtual_size / 2GB. Providing more extents than will be used is an error.</li> <li><b>subformat</b> (<b>BlockdevVmdkSubformat</b>, <i>optional</i>) -- The subformat of the VMDK image. Default: &quot;monolithicSparse&quot;.</li> <li><b>backing-file</b> (<b>string</b>, <i>optional</i>) -- The path of backing file. Default: no backing file is used.</li> <li><b>adapter-type</b> (<b>BlockdevVmdkAdapterType</b>, <i>optional</i>) -- The adapter type used to fill in the descriptor. Default: ide.</li> <li><b>hwversion</b> (<b>string</b>, <i>optional</i>) -- Hardware version. The meaningful options are &quot;4&quot; or &quot;6&quot;. Default: &quot;4&quot;.</li> <li><b>toolsversion</b> (<b>string</b>, <i>optional</i>) -- VMware guest tools version. Default: &quot;2147483647&quot; (Since 6.2)</li> <li><b>zeroed-grain</b> (<b>boolean</b>, <i>optional</i>) -- Whether to enable zeroed-grain feature for sparse subformats. Default: false.</li>
</ul>
<dl> 
<dt><b>Object BlockdevCreateOptionsSsh (Since: 2.12)</b></dt> 
<dd>Driver specific image creation options for SSH.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>location</b> (<b>BlockdevOptionsSsh</b>) -- Where to store the new image file</li> <li><b>size</b> (<b>int</b>) -- Size of the virtual disk in bytes</li>
</ul>
<dl> 
<dt><b>Object BlockdevCreateOptionsVdi (Since: 2.12)</b></dt> 
<dd>Driver specific image creation options for VDI.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>file</b> (<b>BlockdevRef</b>) -- Node to create the image format on</li> <li><b>size</b> (<b>int</b>) -- Size of the virtual disk in bytes</li> <li><b>preallocation</b> (<b>PreallocMode</b>, <i>optional</i>) -- Preallocation mode for the new image (default: off; allowed values: off, metadata)</li>
</ul>
<dl> 
<dt><b>Enum BlockdevVhdxSubformat (Since: 2.12)</b></dt> 

</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>dynamic</b> -- Growing image file</li> <li><b>fixed</b> -- Preallocated fixed-size image file</li>
</ul>
<dl> 
<dt><b>Object BlockdevCreateOptionsVhdx (Since: 2.12)</b></dt> 
<dd>Driver specific image creation options for vhdx.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>file</b> (<b>BlockdevRef</b>) -- Node to create the image format on</li> <li><b>size</b> (<b>int</b>) -- Size of the virtual disk in bytes</li> <li><b>log-size</b> (<b>int</b>, <i>optional</i>) -- Log size in bytes, must be a multiple of 1 MB (default: 1 MB)</li> <li><b>block-size</b> (<b>int</b>, <i>optional</i>) -- Block size in bytes, must be a multiple of 1 MB and not larger than 256 MB (default: automatically choose a block size depending on the image size)</li> <li><b>subformat</b> (<b>BlockdevVhdxSubformat</b>, <i>optional</i>) -- vhdx subformat (default: dynamic)</li> <li><b>block-state-zero</b> (<b>boolean</b>, <i>optional</i>) -- Force use of payload blocks of type 'ZERO'. Non-standard, but default. Do not set to 'off' when using 'qemu-img convert' with subformat=dynamic.</li>
</ul>
<dl> 
<dt><b>Enum BlockdevVpcSubformat (Since: 2.12)</b></dt> 

</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>dynamic</b> -- Growing image file</li> <li><b>fixed</b> -- Preallocated fixed-size image file</li>
</ul>
<dl> 
<dt><b>Object BlockdevCreateOptionsVpc (Since: 2.12)</b></dt> 
<dd>Driver specific image creation options for vpc (VHD).</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>file</b> (<b>BlockdevRef</b>) -- Node to create the image format on</li> <li><b>size</b> (<b>int</b>) -- Size of the virtual disk in bytes</li> <li><b>subformat</b> (<b>BlockdevVpcSubformat</b>, <i>optional</i>) -- vhdx subformat (default: dynamic)</li> <li><b>force-size</b> (<b>boolean</b>, <i>optional</i>) -- Force use of the exact byte size instead of rounding to the next size that can be represented in CHS geometry (default: false)</li>
</ul>
<dl> 
<dt><b>Object BlockdevCreateOptions (Since: 2.12)</b></dt> 
<dd>Options for creating an image format on a given node.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>driver</b> (<b>BlockdevDriver</b>) -- block driver to create the image format</li> <li>When <b>driver</b> is <b>file</b>: The members of <b>BlockdevCreateOptionsFile</b>.</li> <li>When <b>driver</b> is <b>gluster</b>: The members of <b>BlockdevCreateOptionsGluster</b>.</li> <li>When <b>driver</b> is <b>luks</b>: The members of <b>BlockdevCreateOptionsLUKS</b>.</li> <li>When <b>driver</b> is <b>nfs</b>: The members of <b>BlockdevCreateOptionsNfs</b>.</li> <li>When <b>driver</b> is <b>parallels</b>: The members of <b>BlockdevCreateOptionsParallels</b>.</li> <li>When <b>driver</b> is <b>qcow</b>: The members of <b>BlockdevCreateOptionsQcow</b>.</li> <li>When <b>driver</b> is <b>qcow2</b>: The members of <b>BlockdevCreateOptionsQcow2</b>.</li> <li>When <b>driver</b> is <b>qed</b>: The members of <b>BlockdevCreateOptionsQed</b>.</li> <li>When <b>driver</b> is <b>rbd</b>: The members of <b>BlockdevCreateOptionsRbd</b>.</li> <li>When <b>driver</b> is <b>ssh</b>: The members of <b>BlockdevCreateOptionsSsh</b>.</li> <li>When <b>driver</b> is <b>vdi</b>: The members of <b>BlockdevCreateOptionsVdi</b>.</li> <li>When <b>driver</b> is <b>vhdx</b>: The members of <b>BlockdevCreateOptionsVhdx</b>.</li> <li>When <b>driver</b> is <b>vmdk</b>: The members of <b>BlockdevCreateOptionsVmdk</b>.</li> <li>When <b>driver</b> is <b>vpc</b>: The members of <b>BlockdevCreateOptionsVpc</b>.</li>
</ul>
<dl> 
<dt><b>Command blockdev-create (Since: 3.0)</b></dt> 
<dd>Starts a job to create an image format on a given node. The job is automatically finalized, but a manual <b>job-dismiss</b> is required.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>job-id</b> (<b>string</b>) -- Identifier for the newly created job.</li> <li><b>options</b> (<b>BlockdevCreateOptions</b>) -- Options for the image creation.</li>
</ul>
<dl> 
<dt><b>Object BlockdevAmendOptionsLUKS (Since: 5.1)</b></dt> 
<dd>Driver specific image amend options for LUKS.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>The members of <b>QCryptoBlockAmendOptionsLUKS</b>.</dd>
</dl>
<dl> 
<dt><b>Object BlockdevAmendOptionsQcow2 (Since: 5.1)</b></dt> 
<dd>Driver specific image amend options for qcow2. For now, only encryption options can be amended</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>encrypt</b> (<b>QCryptoBlockAmendOptions</b>, <i>optional</i>) -- Encryption options to be amended</dd>
</dl>
<dl> 
<dt><b>Object BlockdevAmendOptions (Since: 5.1)</b></dt> 
<dd>Options for amending an image format</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>driver</b> (<b>BlockdevDriver</b>) -- Block driver of the node to amend.</li> <li>When <b>driver</b> is <b>luks</b>: The members of <b>BlockdevAmendOptionsLUKS</b>.</li> <li>When <b>driver</b> is <b>qcow2</b>: The members of <b>BlockdevAmendOptionsQcow2</b>.</li>
</ul>
<dl> 
<dt><b>Command x-blockdev-amend (Since: 5.1)</b></dt> 
<dd>This command is unstable/experimental. <p>Starts a job to amend format specific options of an existing open block device. The job is automatically finalized, but a manual <b>job-dismiss</b> is required.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>job-id</b> (<b>string</b>) -- Identifier for the newly created job.</li> <li><b>node-name</b> (<b>string</b>) -- Name of the block node to work on</li> <li><b>options</b> (<b>BlockdevAmendOptions</b>) -- Options (driver specific)</li> <li><b>force</b> (<b>boolean</b>, <i>optional</i>) -- Allow unsafe operations, format specific. For luks that allows erase of the last active keyslot (permanent loss of data), and replacement of an active keyslot (possible loss of data if IO error happens)</li>
</ul>
<dl> 
<dt><b>Features</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>unstable</b> -- This command is experimental.</dd>
</dl>
<dl> 
<dt><b>Enum BlockErrorAction (Since: 2.1)</b></dt> 
<dd>An enumeration of action that has been taken when a DISK I/O occurs</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>ignore</b> -- error has been ignored</li> <li><b>report</b> -- error has been reported to the device</li> <li><b>stop</b> -- error caused VM to be stopped</li>
</ul>
<dl> 
<dt><b>Event BLOCK_IMAGE_CORRUPTED (Since: 1.7)</b></dt> 
<dd>Emitted when a disk image is being marked corrupt. The image can be identified by its device or node name. The 'device' field is always present for compatibility reasons, but it can be empty (&quot;&quot;) if the image does not have a device name associated.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>device</b> (<b>string</b>) -- device name. This is always present for compatibility reasons, but it can be empty (&quot;&quot;) if the image does not have a device name associated.</li> <li><b>node-name</b> (<b>string</b>, <i>optional</i>) -- node name (Since: 2.4)</li> <li><b>msg</b> (<b>string</b>) -- informative message for human consumption, such as the kind of corruption being detected. It should not be parsed by machine as it is not guaranteed to be stable</li> <li><b>offset</b> (<b>int</b>, <i>optional</i>) -- if the corruption resulted from an image access, this is the host's access offset into the image</li> <li><b>size</b> (<b>int</b>, <i>optional</i>) -- if the corruption resulted from an image access, this is the access size</li> <li><b>fatal</b> (<b>boolean</b>) -- if set, the image is marked corrupt and therefore unusable after this event and must be repaired (Since 2.2; before, every <b>BLOCK_IMAGE_CORRUPTED</b> event was fatal)</li>
</ul>
<p><b>Note:</b></p> <p>If action is &quot;stop&quot;, a <b>STOP</b> event will eventually follow the <b>BLOCK_IO_ERROR</b> event.</p> <dl> 
<dt>Example:</dt> 

</dl> 
<pre>&lt;- { &quot;event&quot;: &quot;BLOCK_IMAGE_CORRUPTED&quot;,
     &quot;data&quot;: { &quot;device&quot;: &quot;&quot;, &quot;node-name&quot;: &quot;drive&quot;, &quot;fatal&quot;: false,
               &quot;msg&quot;: &quot;L2 table offset 0x2a2a2a00 unaligned (L1 index: 0)&quot; },
     &quot;timestamp&quot;: { &quot;seconds&quot;: 1648243240, &quot;microseconds&quot;: 906060 } }
</pre>
<dl> 
<dt><b>Event BLOCK_IO_ERROR (Since: 0.13)</b></dt> 
<dd>Emitted when a disk I/O error occurs</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>qom-path</b> (<b>string</b>) -- path to the device object in the QOM tree (since 9.2)</li> <li><b>device</b> (<b>string</b>) -- device name. This is always present for compatibility reasons, but it can be empty (&quot;&quot;) if the image does not have a device name associated.</li> <li><b>node-name</b> (<b>string</b>, <i>optional</i>) -- node name. Note that errors may be reported for the root node that is directly attached to a guest device rather than for the node where the error occurred. The node name is not present if the drive is empty. (Since: 2.8)</li> <li><b>operation</b> (<b>IoOperationType</b>) -- I/O operation</li> <li><b>action</b> (<b>BlockErrorAction</b>) -- action that has been taken</li> <li><b>nospace</b> (<b>boolean</b>, <i>optional</i>) -- true if I/O error was caused due to a no-space condition. This key is only present if query-block's io-status is present, please see <b>query-block</b> documentation for more information (since: 2.2)</li> <li><b>reason</b> (<b>string</b>) -- human readable string describing the error cause. (This field is a debugging aid for humans, it should not be parsed by applications) (since: 2.2)</li>
</ul>
<p><b>Note:</b></p> <p>If action is &quot;stop&quot;, a <b>STOP</b> event will eventually follow the <b>BLOCK_IO_ERROR</b> event.</p><p><b>Note:</b></p> <p>This event is rate-limited, except if action is &quot;stop&quot;.</p> <dl> 
<dt>Example:</dt> 

</dl> 
<pre>&lt;- { &quot;event&quot;: &quot;BLOCK_IO_ERROR&quot;,
     &quot;data&quot;: { &quot;qom-path&quot;: &quot;/machine/unattached/device[0]&quot;,
               &quot;device&quot;: &quot;ide0-hd1&quot;,
               &quot;node-name&quot;: &quot;#block212&quot;,
               &quot;operation&quot;: &quot;write&quot;,
               &quot;action&quot;: &quot;stop&quot;,
               &quot;reason&quot;: &quot;No space left on device&quot; },
     &quot;timestamp&quot;: { &quot;seconds&quot;: 1265044230, &quot;microseconds&quot;: 450486 } }
</pre>
<dl> 
<dt><b>Event BLOCK_JOB_COMPLETED (Since: 1.1)</b></dt> 
<dd>Emitted when a block job has completed</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>type</b> (<b>JobType</b>) -- job type</li> <li><b>device</b> (<b>string</b>) -- The job identifier. Originally the device name but other values are allowed since QEMU 2.7</li> <li><b>len</b> (<b>int</b>) -- maximum progress value</li> <li><b>offset</b> (<b>int</b>) -- current progress value. On success this is equal to len. On failure this is less than len</li> <li><b>speed</b> (<b>int</b>) -- rate limit, bytes per second</li> <li><b>error</b> (<b>string</b>, <i>optional</i>) -- error message. Only present on failure. This field contains a human-readable error message. There are no semantics other than that streaming has failed and clients should not try to interpret the error string</li>
</ul>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>&lt;- { &quot;event&quot;: &quot;BLOCK_JOB_COMPLETED&quot;,
     &quot;data&quot;: { &quot;type&quot;: &quot;stream&quot;, &quot;device&quot;: &quot;virtio-disk0&quot;,
               &quot;len&quot;: 10737418240, &quot;offset&quot;: 10737418240,
               &quot;speed&quot;: 0 },
     &quot;timestamp&quot;: { &quot;seconds&quot;: 1267061043, &quot;microseconds&quot;: 959568 } }
</pre>
<dl> 
<dt><b>Event BLOCK_JOB_CANCELLED (Since: 1.1)</b></dt> 
<dd>Emitted when a block job has been cancelled</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>type</b> (<b>JobType</b>) -- job type</li> <li><b>device</b> (<b>string</b>) -- The job identifier. Originally the device name but other values are allowed since QEMU 2.7</li> <li><b>len</b> (<b>int</b>) -- maximum progress value</li> <li><b>offset</b> (<b>int</b>) -- current progress value. On success this is equal to len. On failure this is less than len</li> <li><b>speed</b> (<b>int</b>) -- rate limit, bytes per second</li>
</ul>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>&lt;- { &quot;event&quot;: &quot;BLOCK_JOB_CANCELLED&quot;,
     &quot;data&quot;: { &quot;type&quot;: &quot;stream&quot;, &quot;device&quot;: &quot;virtio-disk0&quot;,
               &quot;len&quot;: 10737418240, &quot;offset&quot;: 134217728,
               &quot;speed&quot;: 0 },
     &quot;timestamp&quot;: { &quot;seconds&quot;: 1267061043, &quot;microseconds&quot;: 959568 } }
</pre>
<dl> 
<dt><b>Event BLOCK_JOB_ERROR (Since: 1.3)</b></dt> 
<dd>Emitted when a block job encounters an error</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>device</b> (<b>string</b>) -- The job identifier. Originally the device name but other values are allowed since QEMU 2.7</li> <li><b>operation</b> (<b>IoOperationType</b>) -- I/O operation</li> <li><b>action</b> (<b>BlockErrorAction</b>) -- action that has been taken</li>
</ul>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>&lt;- { &quot;event&quot;: &quot;BLOCK_JOB_ERROR&quot;,
     &quot;data&quot;: { &quot;device&quot;: &quot;ide0-hd1&quot;,
               &quot;operation&quot;: &quot;write&quot;,
               &quot;action&quot;: &quot;stop&quot; },
     &quot;timestamp&quot;: { &quot;seconds&quot;: 1265044230, &quot;microseconds&quot;: 450486 } }
</pre>
<dl> 
<dt><b>Event BLOCK_JOB_READY (Since: 1.3)</b></dt> 
<dd>Emitted when a block job is ready to complete</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>type</b> (<b>JobType</b>) -- job type</li> <li><b>device</b> (<b>string</b>) -- The job identifier. Originally the device name but other values are allowed since QEMU 2.7</li> <li><b>len</b> (<b>int</b>) -- maximum progress value</li> <li><b>offset</b> (<b>int</b>) -- current progress value. On success this is equal to len. On failure this is less than len</li> <li><b>speed</b> (<b>int</b>) -- rate limit, bytes per second</li>
</ul>
<p><b>Note:</b></p> <p>The &quot;ready to complete&quot; status is always reset by a <b>BLOCK_JOB_ERROR</b> event.</p> <dl> 
<dt>Example:</dt> 

</dl> 
<pre>&lt;- { &quot;event&quot;: &quot;BLOCK_JOB_READY&quot;,
     &quot;data&quot;: { &quot;device&quot;: &quot;drive0&quot;, &quot;type&quot;: &quot;mirror&quot;, &quot;speed&quot;: 0,
               &quot;len&quot;: 2097152, &quot;offset&quot;: 2097152 },
     &quot;timestamp&quot;: { &quot;seconds&quot;: 1265044230, &quot;microseconds&quot;: 450486 } }
</pre>
<dl> 
<dt><b>Event BLOCK_JOB_PENDING (Since: 2.12)</b></dt> 
<dd>Emitted when a block job is awaiting explicit authorization to finalize graph changes via <b>job-finalize</b>. If this job is part of a transaction, it will not emit this event until the transaction has converged first.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>type</b> (<b>JobType</b>) -- job type</li> <li><b>id</b> (<b>string</b>) -- The job identifier.</li>
</ul>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>&lt;- { &quot;event&quot;: &quot;BLOCK_JOB_PENDING&quot;,
     &quot;data&quot;: { &quot;type&quot;: &quot;mirror&quot;, &quot;id&quot;: &quot;backup_1&quot; },
     &quot;timestamp&quot;: { &quot;seconds&quot;: 1265044230, &quot;microseconds&quot;: 450486 } }
</pre>
<dl> 
<dt><b>Enum PreallocMode (Since: 2.2)</b></dt> 
<dd>Preallocation mode of QEMU image file</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>off</b> -- no preallocation</li> <li><b>metadata</b> -- preallocate only for metadata</li> <li><b>falloc</b> -- like <b>full</b> preallocation but allocate disk space by posix_fallocate() rather than writing data.</li> <li><b>full</b> -- preallocate all data by writing it to the device to ensure disk space is really available. This data may or may not be zero, depending on the image format and storage. <b>full</b> preallocation also sets up metadata correctly.</li>
</ul>
<dl> 
<dt><b>Event BLOCK_WRITE_THRESHOLD (Since: 2.3)</b></dt> 
<dd>Emitted when writes on block device reaches or exceeds the configured write threshold. For thin-provisioned devices, this means the device should be extended to avoid pausing for disk exhaustion. The event is one shot. Once triggered, it needs to be re-registered with another <b>block-set-write-threshold</b> command.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>node-name</b> (<b>string</b>) -- graph node name on which the threshold was exceeded.</li> <li><b>amount-exceeded</b> (<b>int</b>) -- amount of data which exceeded the threshold, in bytes.</li> <li><b>write-threshold</b> (<b>int</b>) -- last configured threshold, in bytes.</li>
</ul>
<dl> 
<dt><b>Command block-set-write-threshold (Since: 2.3)</b></dt> 
<dd>Change the write threshold for a block drive. An event will be delivered if a write to this block drive crosses the configured threshold. The threshold is an offset, thus must be non-negative. Default is no write threshold. Setting the threshold to zero disables it. <p>This is useful to transparently resize thin-provisioned drives without the guest OS noticing.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>node-name</b> (<b>string</b>) -- graph node name on which the threshold must be set.</li> <li><b>write-threshold</b> (<b>int</b>) -- configured threshold for the block device, bytes. Use 0 to disable the threshold.</li>
</ul>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;block-set-write-threshold&quot;,
     &quot;arguments&quot;: { &quot;node-name&quot;: &quot;mydev&quot;,
                    &quot;write-threshold&quot;: 17179869184 } }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Command x-blockdev-change (Since: 2.7)</b></dt> 
<dd>This command is unstable/experimental. <p>Dynamically reconfigure the block driver state graph.</p> <p>Currently only supports adding and deleting quorum children. A child will be added at the end of the list of children. Its contents <i>must</i> be consistent with the other childrens' contents. Deleting a child that is not last in the list of children is problematic, because it &quot;renumbers&quot; the children following it.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>parent</b> (<b>string</b>) -- the id or name of the parent node.</li> <li><b>child</b> (<b>string</b>, <i>optional</i>) -- the name of a child to be deleted. Mutually exclusive with <b>node</b>.</li> <li><b>node</b> (<b>string</b>, <i>optional</i>) -- the name of the node to be added. Mutually exclusive with <b>child</b>.</li>
</ul>
<dl> 
<dt><b>Features</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>unstable</b> -- This command is experimental.</dd>
</dl>
 <dl> 
<dt>Example: Add a new node to a quorum</dt> 

</dl> 
<pre> -&gt; { &quot;execute&quot;: &quot;blockdev-add&quot;,
      &quot;arguments&quot;: {
          &quot;driver&quot;: &quot;raw&quot;,
          &quot;node-name&quot;: &quot;new_node&quot;,
          &quot;file&quot;: { &quot;driver&quot;: &quot;file&quot;,
                    &quot;filename&quot;: &quot;test.raw&quot; } } }
 &lt;- { &quot;return&quot;: {} }
 -&gt; { &quot;execute&quot;: &quot;x-blockdev-change&quot;,
      &quot;arguments&quot;: { &quot;parent&quot;: &quot;disk1&quot;,
                     &quot;node&quot;: &quot;new_node&quot; } }
 &lt;- { &quot;return&quot;: {} }
</pre>
 <dl> 
<dt>Example: Delete a quorum's node</dt> 

</dl> 
<pre> -&gt; { &quot;execute&quot;: &quot;x-blockdev-change&quot;,
      &quot;arguments&quot;: { &quot;parent&quot;: &quot;disk1&quot;,
                     &quot;child&quot;: &quot;children.1&quot; } }
 &lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Command x-blockdev-set-iothread (Since: 2.12)</b></dt> 
<dd>This command is unstable/experimental. <p>Move <b>node</b> and its children into the <b>iothread</b>. If <b>iothread</b> is null then move <b>node</b> and its children into the main loop.</p> <p>The node must not be attached to a BlockBackend.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>node-name</b> (<b>string</b>) -- the name of the block driver node</li> <li><b>iothread</b> (<b>StrOrNull</b>) -- the name of the IOThread object or null for the main loop</li> <li><b>force</b> (<b>boolean</b>, <i>optional</i>) -- true if the node and its children should be moved when a BlockBackend is already attached</li>
</ul>
<dl> 
<dt><b>Features</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>unstable</b> -- This command is experimental and intended for test cases that need control over IOThreads only.</dd>
</dl>
 <dl> 
<dt>Example: Move a node into an IOThread</dt> 

</dl> 
<pre> -&gt; { &quot;execute&quot;: &quot;x-blockdev-set-iothread&quot;,
      &quot;arguments&quot;: { &quot;node-name&quot;: &quot;disk1&quot;,
                     &quot;iothread&quot;: &quot;iothread0&quot; } }
 &lt;- { &quot;return&quot;: {} }
</pre>
 <dl> 
<dt>Example: Move a node into the main loop</dt> 

</dl> 
<pre> -&gt; { &quot;execute&quot;: &quot;x-blockdev-set-iothread&quot;,
      &quot;arguments&quot;: { &quot;node-name&quot;: &quot;disk1&quot;,
                     &quot;iothread&quot;: null } }
 &lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Enum QuorumOpType (Since: 2.6)</b></dt> 
<dd>An enumeration of the quorum operation types</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>read</b> -- read operation</li> <li><b>write</b> -- write operation</li> <li><b>flush</b> -- flush operation</li>
</ul>
<dl> 
<dt><b>Event QUORUM_FAILURE (Since: 2.0)</b></dt> 
<dd>Emitted by the Quorum block driver if it fails to establish a quorum</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>reference</b> (<b>string</b>) -- device name if defined else node name</li> <li><b>sector-num</b> (<b>int</b>) -- number of the first sector of the failed read operation</li> <li><b>sectors-count</b> (<b>int</b>) -- failed read operation sector count</li>
</ul>
<p><b>Note:</b></p> <p>This event is rate-limited.</p> <dl> 
<dt>Example:</dt> 

</dl> 
<pre>&lt;- { &quot;event&quot;: &quot;QUORUM_FAILURE&quot;,
     &quot;data&quot;: { &quot;reference&quot;: &quot;usr1&quot;, &quot;sector-num&quot;: 345435, &quot;sectors-count&quot;: 5 },
     &quot;timestamp&quot;: { &quot;seconds&quot;: 1344522075, &quot;microseconds&quot;: 745528 } }
</pre>
<dl> 
<dt><b>Event QUORUM_REPORT_BAD (Since: 2.0)</b></dt> 
<dd>Emitted to report a corruption of a Quorum file</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>type</b> (<b>QuorumOpType</b>) -- quorum operation type (Since 2.6)</li> <li><b>error</b> (<b>string</b>, <i>optional</i>) -- error message. Only present on failure. This field contains a human-readable error message. There are no semantics other than that the block layer reported an error and clients should not try to interpret the error string.</li> <li><b>node-name</b> (<b>string</b>) -- the graph node name of the block driver state</li> <li><b>sector-num</b> (<b>int</b>) -- number of the first sector of the failed read operation</li> <li><b>sectors-count</b> (<b>int</b>) -- failed read operation sector count</li>
</ul>
<p><b>Note:</b></p> <p>This event is rate-limited.</p> <dl> 
<dt>Example: Read operation</dt> 

</dl> 
<pre> &lt;- { &quot;event&quot;: &quot;QUORUM_REPORT_BAD&quot;,
      &quot;data&quot;: { &quot;node-name&quot;: &quot;node0&quot;, &quot;sector-num&quot;: 345435, &quot;sectors-count&quot;: 5,
                &quot;type&quot;: &quot;read&quot; },
      &quot;timestamp&quot;: { &quot;seconds&quot;: 1344522075, &quot;microseconds&quot;: 745528 } }
</pre>
 <dl> 
<dt>Example: Flush operation</dt> 

</dl> 
<pre> &lt;- { &quot;event&quot;: &quot;QUORUM_REPORT_BAD&quot;,
      &quot;data&quot;: { &quot;node-name&quot;: &quot;node0&quot;, &quot;sector-num&quot;: 0, &quot;sectors-count&quot;: 2097120,
                &quot;type&quot;: &quot;flush&quot;, &quot;error&quot;: &quot;Broken pipe&quot; },
      &quot;timestamp&quot;: { &quot;seconds&quot;: 1456406829, &quot;microseconds&quot;: 291763 } }
</pre>
<dl> 
<dt><b>Object BlockdevSnapshotInternal (Since: 1.7)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>device</b> (<b>string</b>) -- the device name or node-name of a root node to generate the snapshot from</li> <li><b>name</b> (<b>string</b>) -- the name of the internal snapshot to be created</li>
</ul>
<dl> 
<dt><b>Command blockdev-snapshot-internal-sync (Since: 1.7)</b></dt> 
<dd>Synchronously take an internal snapshot of a block device, when the format of the image used supports it. If the name is an empty string, or a snapshot with name already exists, the operation will fail.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>The members of <b>BlockdevSnapshotInternal</b>.</dd>
</dl>
<dl> 
<dt><b>Errors</b></dt> 

</dl> <ul> <li>If <b>device</b> is not a valid block device, GenericError</li> <li>If any snapshot matching <b>name</b> exists, or <b>name</b> is empty, GenericError</li> <li>If the format of the image used does not support it, GenericError</li>
</ul>

<p><b>Note:</b></p> <p>Only some image formats such as qcow2 and rbd support internal snapshots.</p> <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;blockdev-snapshot-internal-sync&quot;,
     &quot;arguments&quot;: { &quot;device&quot;: &quot;ide-hd0&quot;,
                    &quot;name&quot;: &quot;snapshot0&quot; }
   }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Command blockdev-snapshot-delete-internal-sync (Since: 1.7)</b></dt> 
<dd>Synchronously delete an internal snapshot of a block device, when the format of the image used support it. The snapshot is identified by name or id or both. One of the name or id is required. Return <b>SnapshotInfo</b> for the successfully deleted snapshot.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>device</b> (<b>string</b>) -- the device name or node-name of a root node to delete the snapshot from</li> <li><b>id</b> (<b>string</b>, <i>optional</i>) -- optional the snapshot's ID to be deleted</li> <li><b>name</b> (<b>string</b>, <i>optional</i>) -- optional the snapshot's name to be deleted</li>
</ul>
<dl> 
<dt><b>Return</b></dt> 
<dd><b>SnapshotInfo</b></dd> 
<dt><b>Errors</b></dt> 

</dl> <ul> <li>If <b>device</b> is not a valid block device, GenericError</li> <li>If snapshot not found, GenericError</li> <li>If the format of the image used does not support it, GenericError</li> <li>If <b>id</b> and <b>name</b> are both not specified, GenericError</li>
</ul>

 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;blockdev-snapshot-delete-internal-sync&quot;,
     &quot;arguments&quot;: { &quot;device&quot;: &quot;ide-hd0&quot;,
                    &quot;name&quot;: &quot;snapshot0&quot; }
   }
&lt;- { &quot;return&quot;: {
                   &quot;id&quot;: &quot;1&quot;,
                   &quot;name&quot;: &quot;snapshot0&quot;,
                   &quot;vm-state-size&quot;: 0,
                   &quot;date-sec&quot;: 1000012,
                   &quot;date-nsec&quot;: 10,
                   &quot;vm-clock-sec&quot;: 100,
                   &quot;vm-clock-nsec&quot;: 20,
                   &quot;icount&quot;: 220414
     }
   }
</pre>
<dl> 
<dt><b>Object DummyBlockCoreForceArrays (Since: 8.0)</b></dt> 
<dd>Not used by QMP; hack to let us use BlockGraphInfoList internally</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>unused-block-graph-info</b> (<b>[</b><b>BlockGraphInfo</b><b>]</b>) -- Not documented</dd>
</dl>
<h3>Block device exports</h3> <dl> 
<dt><b>Object NbdServerOptionsBase</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>handshake-max-seconds</b> (<b>int</b>, <i>optional</i>) -- Time limit, in seconds, at which a client that has not completed the negotiation handshake will be disconnected, or 0 for no limit (since 10.0; default: 10).</li> <li><b>tls-creds</b> (<b>string</b>, <i>optional</i>) -- ID of the TLS credentials object (since 2.6).</li> <li><b>tls-authz</b> (<b>string</b>, <i>optional</i>) -- ID of the QAuthZ authorization object used to validate the client's x509 distinguished name. This object is is only resolved at time of use, so can be deleted and recreated on the fly while the NBD server is active. If missing, it will default to denying access (since 4.0).</li> <li><b>max-connections</b> (<b>int</b>, <i>optional</i>) -- The maximum number of connections to allow at the same time, 0 for unlimited. Setting this to 1 also stops the server from advertising multiple client support (since 5.2; default: 100).</li>
</ul>
<dl> 
<dt><b>Object NbdServerOptions</b></dt> 
<dd>Keep this type consistent with the <b>NbdServerOptionsLegacy</b> type. The only intended difference is using <b>SocketAddress</b> instead of <b>SocketAddressLegacy</b>.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>addr</b> (<b>SocketAddress</b>) -- Address on which to listen (since 4.2).</li> <li>The members of <b>NbdServerOptionsBase</b>.</li>
</ul>
<dl> 
<dt><b>Object NbdServerOptionsLegacy</b></dt> 
<dd>Keep this type consistent with the <b>NbdServerOptions</b> type. The only intended difference is using <b>SocketAddressLegacy</b> instead of <b>SocketAddress</b>.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>addr</b> (<b>SocketAddressLegacy</b>) -- Address on which to listen (since 1.3).</li> <li>The members of <b>NbdServerOptionsBase</b>.</li>
</ul>
<dl> 
<dt><b>Command nbd-server-start (Since: 1.3)</b></dt> 
<dd>Start an NBD server listening on the given host and port. Block devices can then be exported using <b>nbd-server-add</b>. The NBD server will present them as named exports; for example, another QEMU instance could refer to them as &quot;nbd:HOST:PORT:exportname=NAME&quot;.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>The members of <b>NbdServerOptionsLegacy</b>.</dd>
</dl>
<dl> 
<dt><b>Errors</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>if the server is already running</dd>
</dl>

<dl> 
<dt><b>Object BlockExportOptionsNbdBase (Since: 5.0)</b></dt> 
<dd>An NBD block export (common options shared between <b>nbd-server-add</b> and the NBD branch of <b>block-export-add</b>).</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>name</b> (<b>string</b>, <i>optional</i>) -- Export name. If unspecified, the <b>device</b> parameter is used as the export name. (Since 2.12)</li> <li><b>description</b> (<b>string</b>, <i>optional</i>) -- Free-form description of the export, up to 4096 bytes. (Since 5.0)</li>
</ul>
<dl> 
<dt><b>Object BlockExportOptionsNbd (Since: 5.2)</b></dt> 
<dd>An NBD block export (distinct options used in the NBD branch of <b>block-export-add</b>).</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>bitmaps</b> (<b>[</b><b>BlockDirtyBitmapOrStr</b><b>]</b>, <i>optional</i>) -- Also export each of the named dirty bitmaps reachable from <b>device</b>, so the NBD client can use NBD_OPT_SET_META_CONTEXT with the metadata context name &quot;qemu:dirty-bitmap:BITMAP&quot; to inspect each bitmap. Since 7.1 bitmap may be specified by node/name pair.</li> <li><b>allocation-depth</b> (<b>boolean</b>, <i>optional</i>) -- Also export the allocation depth map for <b>device</b>, so the NBD client can use NBD_OPT_SET_META_CONTEXT with the metadata context name &quot;qemu:allocation-depth&quot; to inspect allocation details. (since 5.2)</li> <li>The members of <b>BlockExportOptionsNbdBase</b>.</li>
</ul>
<dl> 
<dt><b>Object BlockExportOptionsVhostUserBlk (Since: 5.2)</b></dt> 
<dd>A vhost-user-blk block export.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>addr</b> (<b>SocketAddress</b>) -- The vhost-user socket on which to listen. Both 'unix' and 'fd' <b>SocketAddress</b> types are supported. Passed fds must be UNIX domain sockets.</li> <li><b>logical-block-size</b> (<b>int</b>, <i>optional</i>) -- Logical block size in bytes. Defaults to 512 bytes.</li> <li><b>num-queues</b> (<b>int</b>, <i>optional</i>) -- Number of request virtqueues. Must be greater than 0. Defaults to 1.</li>
</ul>
<dl> 
<dt><b>Enum FuseExportAllowOther (Since: 6.1)</b></dt> 
<dd>Possible allow_other modes for FUSE exports.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>off</b> -- Do not pass allow_other as a mount option.</li> <li><b>on</b> -- Pass allow_other as a mount option.</li> <li><b>auto</b> -- Try mounting with allow_other first, and if that fails, retry without allow_other.</li>
</ul>
<dl> 
<dt><b>Object BlockExportOptionsFuse (Since: 6.0)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_FUSE</b> <p>Options for exporting a block graph node on some (file) mountpoint as a raw image.</p> <p>Multi-threading note: The FUSE export supports multi-threading. Currently, requests are distributed across these threads in a round-robin fashion, i.e. independently of the CPU core from which a request originates.</p> </dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>mountpoint</b> (<b>string</b>) -- Path on which to export the block device via FUSE. This must point to an existing regular file.</li> <li><b>growable</b> (<b>boolean</b>, <i>optional</i>) -- Whether writes beyond the EOF should grow the block node accordingly. (default: false)</li> <li><b>allow-other</b> (<b>FuseExportAllowOther</b>, <i>optional</i>) -- If this is off, only QEMU's user is allowed access to this export. That cannot be changed even with chmod or chown. Enabling this option will allow other users access to the export with the FUSE mount option &quot;allow_other&quot;. Note that using allow_other as a non-root user requires user_allow_other to be enabled in the global fuse.conf configuration file. In auto mode (the default), the FUSE export driver will first attempt to mount the export with allow_other, and if that fails, try again without. (since 6.1; default: auto)</li>
</ul>
<dl> 
<dt><b>Object BlockExportOptionsVduseBlk (Since: 7.1)</b></dt> 
<dd>A vduse-blk block export.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>name</b> (<b>string</b>) -- the name of VDUSE device (must be unique across the host).</li> <li><b>num-queues</b> (<b>int</b>, <i>optional</i>) -- the number of virtqueues. Defaults to 1.</li> <li><b>queue-size</b> (<b>int</b>, <i>optional</i>) -- the size of virtqueue. Defaults to 256.</li> <li><b>logical-block-size</b> (<b>int</b>, <i>optional</i>) -- Logical block size in bytes. Range [512, PAGE_SIZE] and must be power of 2. Defaults to 512 bytes.</li> <li><b>serial</b> (<b>string</b>, <i>optional</i>) -- the serial number of virtio block device. Defaults to empty string.</li>
</ul>
<dl> 
<dt><b>Object NbdServerAddOptions (Since: 5.0)</b></dt> 
<dd>An NBD block export, per legacy <b>nbd-server-add</b> command.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>device</b> (<b>string</b>) -- The device name or node name of the node to be exported</li> <li><b>writable</b> (<b>boolean</b>, <i>optional</i>) -- Whether clients should be able to write to the device via the NBD connection (default false).</li> <li><b>bitmap</b> (<b>string</b>, <i>optional</i>) -- Also export a single dirty bitmap reachable from <b>device</b>, so the NBD client can use NBD_OPT_SET_META_CONTEXT with the metadata context name &quot;qemu:dirty-bitmap:BITMAP&quot; to inspect the bitmap (since 4.0).</li> <li>The members of <b>BlockExportOptionsNbdBase</b>.</li>
</ul>
<dl> 
<dt><b>Command nbd-server-add (Since: 1.3)</b></dt> 
<dd>This command is deprecated. <p>Export a block node to QEMU's embedded NBD server.</p> <p>The export name will be used as the id for the resulting block export.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>The members of <b>NbdServerAddOptions</b>.</dd>
</dl>
<dl> 
<dt><b>Features</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>deprecated</b> -- This command is deprecated. Use <b>block-export-add</b> instead.</dd>
</dl>
<dl> 
<dt><b>Errors</b></dt> 

</dl> <ul> <li>if the server is not running</li> <li>if an export with the same name already exists</li>
</ul>

<dl> 
<dt><b>Enum BlockExportRemoveMode (Since: 2.12)</b></dt> 
<dd>Mode for removing a block export.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>safe</b> -- Remove export if there are no existing connections, fail otherwise.</li> <li><b>hard</b> -- Drop all connections immediately and remove export.</li>
</ul>
<dl> 
<dt><b>Command nbd-server-remove (Since: 2.12)</b></dt> 
<dd>This command is deprecated. <p>Remove NBD export by name.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>name</b> (<b>string</b>) -- Block export id.</li> <li><b>mode</b> (<b>BlockExportRemoveMode</b>, <i>optional</i>) -- Mode of command operation. See <b>BlockExportRemoveMode</b> description. Default is 'safe'.</li>
</ul>
<dl> 
<dt><b>Features</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>deprecated</b> -- This command is deprecated. Use <b>block-export-del</b> instead.</dd>
</dl>
<dl> 
<dt><b>Errors</b></dt> 

</dl> <ul> <li>if the server is not running</li> <li>if export is not found</li> <li>if mode is 'safe' and there are existing connections</li>
</ul>

<dl> 
<dt><b>Command nbd-server-stop (Since: 1.3)</b></dt> 
<dd>Stop QEMU's embedded NBD server, and unregister all devices previously added via <b>nbd-server-add</b>.</dd>
</dl><dl> 
<dt><b>Enum BlockExportType (Since: 4.2)</b></dt> 
<dd>An enumeration of block export types</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>nbd</b> -- NBD export</li> <li><b>vhost-user-blk</b> -- vhost-user-blk export (since 5.2)</li> <li><b>fuse</b> -- FUSE export (since: 6.0)</li> <li><b>vduse-blk</b> -- vduse-blk export (since 7.1)</li>
</ul>
<dl> 
<dt><b>Object BlockExportOptions (Since: 4.2)</b></dt> 
<dd>Describes a block export, i.e. how single node should be exported on an external interface.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>type</b> (<b>BlockExportType</b>) -- Block export type</li> <li><b>id</b> (<b>string</b>) -- A unique identifier for the block export (across all export types)</li> <li><b>node-name</b> (<b>string</b>) -- The node name of the block node to be exported (since: 5.2)</li> <li><b>writable</b> (<b>boolean</b>, <i>optional</i>) -- True if clients should be able to write to the export (default false)</li> <li><b>writethrough</b> (<b>boolean</b>, <i>optional</i>) -- If true, caches are flushed after every write request to the export before completion is signalled. (since: 5.2; default: false)</li> <li><b>iothread</b> (<b>BlockExportIothreads</b>, <i>optional</i>) -- The name(s) of one or more iothread object(s) where the export will run. The default is to use the thread currently associated with the block node. (since: 5.2; multi-threading since 10.1)</li> <li><b>fixed-iothread</b> (<b>boolean</b>, <i>optional</i>) -- True prevents the block node from being moved to another thread while the export is active. If true and <b>iothread</b> is given, export creation fails if the block node cannot be moved to the iothread. Must not be true when giving multiple iothreads for <b>iothread</b>. The default is false. (since: 5.2)</li> <li><b>allow-inactive</b> (<b>boolean</b>, <i>optional</i>) -- If true, the export allows the exported node to be inactive. If it is created for an inactive block node, the node remains inactive. If the export type doesn't support running on an inactive node, an error is returned. If false, inactive block nodes are automatically activated before creating the export and trying to inactivate them later fails. (since: 10.0; default: false)</li> <li>When <b>type</b> is <b>nbd</b>: The members of <b>BlockExportOptionsNbd</b>.</li> <li>When <b>type</b> is <b>vhost-user-blk</b>: The members of <b>BlockExportOptionsVhostUserBlk</b>.</li> <li>When <b>type</b> is <b>fuse</b>: The members of <b>BlockExportOptionsFuse</b>.</li> <li>When <b>type</b> is <b>vduse-blk</b>: The members of <b>BlockExportOptionsVduseBlk</b>.</li>
</ul>
<dl> 
<dt><b>Alternate BlockExportIothreads (Since: 10.1)</b></dt> 
<dd>Specify a single or multiple I/O threads in which to run a block export's I/O.</dd>
</dl> <dl> 
<dt><b>Alternatives</b></dt> 

</dl> <ul> <li><b>single</b> (<b>string</b>) -- Run the export's I/O in the given single I/O thread.</li> <li><b>multi</b> (<b>[</b><b>string</b><b>]</b>) -- Use multi-threading across the given set of I/O threads, which must not be empty. Note: Passing a single I/O thread via this variant is still treated as multi-threading, which is different from using the <b>single</b> variant. In particular, even if there only is a single I/O thread in the set, export types that do not support multi-threading will generally reject this variant, and BlockExportOptions.fixed-iothread is always incompatible with it.</li>
</ul>
<dl> 
<dt><b>Command block-export-add (Since: 5.2)</b></dt> 
<dd>Creates a new block export.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>The members of <b>BlockExportOptions</b>.</dd>
</dl>
<dl> 
<dt><b>Command block-export-del (Since: 5.2)</b></dt> 
<dd>Request to remove a block export. This drops the user's reference to the export, but the export may still stay around after this command returns until the shutdown of the export has completed.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>id</b> (<b>string</b>) -- Block export id.</li> <li><b>mode</b> (<b>BlockExportRemoveMode</b>, <i>optional</i>) -- Mode of command operation. See <b>BlockExportRemoveMode</b> description. Default is 'safe'.</li>
</ul>
<dl> 
<dt><b>Errors</b></dt> 

</dl> <ul> <li>if the export is not found</li> <li>if <b>mode</b> is 'safe' and the export is still in use (e.g. by existing client connections)</li>
</ul>

<dl> 
<dt><b>Event BLOCK_EXPORT_DELETED (Since: 5.2)</b></dt> 
<dd>Emitted when a block export is removed and its id can be reused.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>id</b> (<b>string</b>) -- Block export id.</dd>
</dl>
<dl> 
<dt><b>Object BlockExportInfo (Since: 5.2)</b></dt> 
<dd>Information about a single block export.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>id</b> (<b>string</b>) -- The unique identifier for the block export</li> <li><b>type</b> (<b>BlockExportType</b>) -- The block export type</li> <li><b>node-name</b> (<b>string</b>) -- The node name of the block node that is exported</li> <li><b>shutting-down</b> (<b>boolean</b>) -- True if the export is shutting down (e.g. after a <b>block-export-del</b> command, but before the shutdown has completed)</li>
</ul>
<dl> 
<dt><b>Command query-block-exports (Since: 5.2)</b></dt> 

</dl> <dl> 
<dt><b>Return</b></dt> 
<dd><b>[</b><b>BlockExportInfo</b><b>]</b> -- A list describing all block exports</dd>
</dl>
<h2>CHARACTER DEVICES</h2> <dl> 
<dt><b>Object ChardevInfo (Since: 0.14)</b></dt> 
<dd>Information about a character device.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>label</b> (<b>string</b>) -- the label of the character device</li> <li><b>filename</b> (<b>string</b>) -- the filename of the character device</li> <li><b>frontend-open</b> (<b>boolean</b>) -- shows whether the frontend device attached to this backend (e.g. with the chardev=... option) is in open or closed state (since 2.1)</li>
</ul>
<p><b>Note:</b></p> <p><b>filename</b> is encoded using the QEMU command line character device encoding. See the QEMU man page for details.</p><dl> 
<dt><b>Command query-chardev (Since: 0.14)</b></dt> 
<dd>Return information about current character devices.</dd>
</dl> <dl> 
<dt><b>Return</b></dt> 
<dd><b>[</b><b>ChardevInfo</b><b>]</b></dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;query-chardev&quot; }
&lt;- {
      &quot;return&quot;: [
         {
            &quot;label&quot;: &quot;charchannel0&quot;,
            &quot;filename&quot;: &quot;unix:/var/lib/libvirt/qemu/seabios.rhel6.agent,server=on&quot;,
            &quot;frontend-open&quot;: false
         },
         {
            &quot;label&quot;: &quot;charmonitor&quot;,
            &quot;filename&quot;: &quot;unix:/var/lib/libvirt/qemu/seabios.rhel6.monitor,server=on&quot;,
            &quot;frontend-open&quot;: true
         },
         {
            &quot;label&quot;: &quot;charserial0&quot;,
            &quot;filename&quot;: &quot;pty:/dev/pts/2&quot;,
            &quot;frontend-open&quot;: true
         }
      ]
   }
</pre>
<dl> 
<dt><b>Object ChardevBackendInfo (Since: 2.0)</b></dt> 
<dd>Information about a character device backend</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>name</b> (<b>string</b>) -- The backend name</dd>
</dl>
<dl> 
<dt><b>Command query-chardev-backends (Since: 2.0)</b></dt> 
<dd>Return information about character device backends.</dd>
</dl> <dl> 
<dt><b>Return</b></dt> 
<dd><b>[</b><b>ChardevBackendInfo</b><b>]</b></dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;query-chardev-backends&quot; }
&lt;- {
      &quot;return&quot;:[
         {
            &quot;name&quot;:&quot;udp&quot;
         },
         {
            &quot;name&quot;:&quot;tcp&quot;
         },
         {
            &quot;name&quot;:&quot;unix&quot;
         },
         {
            &quot;name&quot;:&quot;spiceport&quot;
         }
      ]
   }
</pre>
<dl> 
<dt><b>Enum DataFormat (Since: 1.4)</b></dt> 
<dd>An enumeration of data format.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>utf8</b> -- Data is a UTF-8 string (RFC 3629)</li> <li><b>base64</b> -- Data is Base64 encoded binary (RFC 3548)</li>
</ul>
<dl> 
<dt><b>Command ringbuf-write (Since: 1.4)</b></dt> 
<dd>Write to a ring buffer character device.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>device</b> (<b>string</b>) -- the ring buffer character device name</li> <li><b>data</b> (<b>string</b>) -- data to write</li> <li><b>format</b> (<b>DataFormat</b>, <i>optional</i>) -- <p>data encoding (default 'utf8').</p> </li>
</ul> <ul> <li>base64: data must be base64 encoded text. Its binary decoding gets written.</li> <li>utf8: data's UTF-8 encoding is written</li> <li>data itself is always Unicode regardless of format, like any other string.</li>
</ul>

 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;ringbuf-write&quot;,
     &quot;arguments&quot;: { &quot;device&quot;: &quot;foo&quot;,
                    &quot;data&quot;: &quot;abcdefgh&quot;,
                    &quot;format&quot;: &quot;utf8&quot; } }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Command ringbuf-read (Since: 1.4)</b></dt> 
<dd>Read from a ring buffer character device.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>device</b> (<b>string</b>) -- the ring buffer character device name</li> <li><b>size</b> (<b>int</b>) -- how many bytes to read at most</li> <li><b>format</b> (<b>DataFormat</b>, <i>optional</i>) -- <p>data encoding (default 'utf8').</p> </li>
</ul> <ul> <li>base64: the data read is returned in base64 encoding.</li> <li>utf8: the data read is interpreted as UTF-8. Bug: can screw up when the buffer contains invalid UTF-8 sequences, NUL characters, after the ring buffer lost data, and when reading stops because the size limit is reached.</li> <li>The return value is always Unicode regardless of format, like any other string.</li>
</ul>

<dl> 
<dt><b>Return</b></dt> 
<dd><b>string</b> -- data read from the device</dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;ringbuf-read&quot;,
     &quot;arguments&quot;: { &quot;device&quot;: &quot;foo&quot;,
                    &quot;size&quot;: 1000,
                    &quot;format&quot;: &quot;utf8&quot; } }
&lt;- { &quot;return&quot;: &quot;abcdefgh&quot; }
</pre>
<dl> 
<dt><b>Object ChardevCommon (Since: 2.6)</b></dt> 
<dd>Configuration shared across all chardev backends</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>logfile</b> (<b>string</b>, <i>optional</i>) -- The name of a logfile to save output</li> <li><b>logappend</b> (<b>boolean</b>, <i>optional</i>) -- true to append instead of truncate (default to false to truncate)</li> <li><b>logtimestamp</b> (<b>boolean</b>, <i>optional</i>) -- true to insert timestamps into logfile (default false) (since 11.0)</li>
</ul>
<dl> 
<dt><b>Object ChardevFile (Since: 1.4)</b></dt> 
<dd>Configuration info for file chardevs.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>in</b> (<b>string</b>, <i>optional</i>) -- The name of the input file</li> <li><b>out</b> (<b>string</b>) -- The name of the output file</li> <li><b>append</b> (<b>boolean</b>, <i>optional</i>) -- Open the file in append mode (default false to truncate) (Since 2.6)</li> <li>The members of <b>ChardevCommon</b>.</li>
</ul>
<dl> 
<dt><b>Object ChardevHostdev (Since: 1.4)</b></dt> 
<dd>Configuration info for device and pipe chardevs.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>device</b> (<b>string</b>) -- The name of the special file for the device, i.e. /dev/ttyS0 on Unix or COM1: on Windows</li> <li>The members of <b>ChardevCommon</b>.</li>
</ul>
<dl> 
<dt><b>Object ChardevSocket (Since: 1.4)</b></dt> 
<dd>Configuration info for (stream) socket chardevs.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>addr</b> (<b>SocketAddressLegacy</b>) -- socket address to listen on (server=true) or connect to (server=false)</li> <li><b>tls-creds</b> (<b>string</b>, <i>optional</i>) -- the ID of the TLS credentials object (since 2.6)</li> <li><b>tls-authz</b> (<b>string</b>, <i>optional</i>) -- the ID of the QAuthZ authorization object against which the client's x509 distinguished name will be validated. This object is only resolved at time of use, so can be deleted and recreated on the fly while the chardev server is active. If missing, it will default to denying access (since 4.0)</li> <li><b>server</b> (<b>boolean</b>, <i>optional</i>) -- create server socket (default: true)</li> <li><b>wait</b> (<b>boolean</b>, <i>optional</i>) -- wait for incoming connection on server sockets (default: false). Silently ignored with server: false. This use is deprecated.</li> <li><b>nodelay</b> (<b>boolean</b>, <i>optional</i>) -- set TCP_NODELAY socket option (default: false)</li> <li><b>telnet</b> (<b>boolean</b>, <i>optional</i>) -- enable telnet protocol on server sockets (default: false)</li> <li><b>tn3270</b> (<b>boolean</b>, <i>optional</i>) -- enable tn3270 protocol on server sockets (default: false) (Since: 2.10)</li> <li><b>websocket</b> (<b>boolean</b>, <i>optional</i>) -- enable websocket protocol on server sockets (default: false) (Since: 3.1)</li> <li><b>reconnect-ms</b> (<b>int</b>, <i>optional</i>) -- For a client socket, if a socket is disconnected, then attempt a reconnect after the given number of milliseconds. Setting this to zero disables this function. (default: 0) (Since: 9.2)</li> <li>The members of <b>ChardevCommon</b>.</li>
</ul>
<dl> 
<dt><b>Object ChardevUdp (Since: 1.5)</b></dt> 
<dd>Configuration info for datagram socket chardevs.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>remote</b> (<b>SocketAddressLegacy</b>) -- remote address</li> <li><b>local</b> (<b>SocketAddressLegacy</b>, <i>optional</i>) -- local address</li> <li>The members of <b>ChardevCommon</b>.</li>
</ul>
<dl> 
<dt><b>Object ChardevMux (Since: 1.5)</b></dt> 
<dd>Configuration info for mux chardevs.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>chardev</b> (<b>string</b>) -- name of the base chardev.</li> <li>The members of <b>ChardevCommon</b>.</li>
</ul>
<dl> 
<dt><b>Object ChardevHub (Since: 10.0)</b></dt> 
<dd>Configuration info for hub chardevs.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>chardevs</b> (<b>[</b><b>string</b><b>]</b>) -- IDs to be added to this hub (maximum 4 devices).</li> <li>The members of <b>ChardevCommon</b>.</li>
</ul>
<dl> 
<dt><b>Object ChardevStdio (Since: 1.5)</b></dt> 
<dd>Configuration info for stdio chardevs.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>signal</b> (<b>boolean</b>, <i>optional</i>) -- Allow signals (such as SIGINT triggered by ^C) be delivered to QEMU. Default: true.</li> <li>The members of <b>ChardevCommon</b>.</li>
</ul>
<dl> 
<dt><b>Object ChardevSpiceChannel (Since: 1.5)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_SPICE</b> <p>Configuration info for spice vm channel chardevs.</p> </dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>type</b> (<b>string</b>) -- kind of channel (for example vdagent).</li> <li>The members of <b>ChardevCommon</b>.</li>
</ul>
<dl> 
<dt><b>Object ChardevSpicePort (Since: 1.5)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_SPICE</b> <p>Configuration info for spice port chardevs.</p> </dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>fqdn</b> (<b>string</b>) -- name of the channel (see docs/spice-port-fqdn.txt)</li> <li>The members of <b>ChardevCommon</b>.</li>
</ul>
<dl> 
<dt><b>Object ChardevDBus (Since: 7.0)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_DBUS_DISPLAY</b> <p>Configuration info for DBus chardevs.</p> </dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>name</b> (<b>string</b>) -- name of the channel (following docs/spice-port-fqdn.txt)</li> <li>The members of <b>ChardevCommon</b>.</li>
</ul>
<dl> 
<dt><b>Object ChardevVC (Since: 1.5)</b></dt> 
<dd>Configuration info for virtual console chardevs.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>width</b> (<b>int</b>, <i>optional</i>) -- console width, in pixels</li> <li><b>height</b> (<b>int</b>, <i>optional</i>) -- console height, in pixels</li> <li><b>cols</b> (<b>int</b>, <i>optional</i>) -- console width, in chars</li> <li><b>rows</b> (<b>int</b>, <i>optional</i>) -- console height, in chars</li> <li>The members of <b>ChardevCommon</b>.</li>
</ul>
<p><b>Note:</b></p> <p>The options are only effective when the VNC or SDL graphical display backend is active. They are ignored with the GTK, Spice, VNC and D-Bus display backends.</p><dl> 
<dt><b>Object ChardevRingbuf (Since: 1.5)</b></dt> 
<dd>Configuration info for ring buffer chardevs.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>size</b> (<b>int</b>, <i>optional</i>) -- ring buffer size, must be power of two, default is 65536</li> <li>The members of <b>ChardevCommon</b>.</li>
</ul>
<dl> 
<dt><b>Object ChardevQemuVDAgent (Since: 6.1)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_SPICE_PROTOCOL</b> <p>Configuration info for QEMU vdagent implementation.</p> </dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>mouse</b> (<b>boolean</b>, <i>optional</i>) -- enable/disable mouse, default is enabled.</li> <li><b>clipboard</b> (<b>boolean</b>, <i>optional</i>) -- enable/disable clipboard, default is disabled.</li> <li>The members of <b>ChardevCommon</b>.</li>
</ul>
<dl> 
<dt><b>Object ChardevPty (Since: 9.2)</b></dt> 
<dd>Configuration info for pty implementation.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>path</b> (<b>string</b>, <i>optional</i>) -- optional path to create a symbolic link that points to the allocated PTY</li> <li>The members of <b>ChardevCommon</b>.</li>
</ul>
<dl> 
<dt><b>Enum ChardevBackendKind (Since: 1.4)</b></dt> 

</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>file</b> -- regular files</li> <li><b>serial</b> -- serial host device</li> <li><b>parallel</b> -- parallel host device</li> <li><b>pipe</b> -- pipes (since 1.5)</li> <li><b>socket</b> -- stream socket</li> <li><b>udp</b> -- datagram socket (since 1.5)</li> <li><b>pty</b> -- pseudo-terminal</li> <li><b>null</b> -- provides no input, throws away output</li> <li><b>mux</b> -- (since 1.5)</li> <li><b>hub</b> -- (since 10.0)</li> <li><b>msmouse</b> -- emulated Microsoft serial mouse (since 1.5)</li> <li><b>wctablet</b> -- emulated Wacom Penpartner serial tablet (since 2.9)</li> <li><b>braille</b> -- Baum Braille device (since 1.5)</li> <li><b>testdev</b> -- device for test-suite control (since 2.2)</li> <li><b>stdio</b> -- standard I/O (since 1.5)</li> <li><b>console</b> -- Windows console (since 1.5)</li> <li><b>spicevmc</b> -- spice vm channel (since 1.5)</li> <li><b>spiceport</b> -- Spice port channel (since 1.5)</li> <li><b>qemu-vdagent</b> -- Spice vdagent (since 6.1)</li> <li><b>dbus</b> -- D-Bus channel (since 7.0)</li> <li><b>vc</b> -- virtual console (since 1.5)</li> <li><b>ringbuf</b> -- memory ring buffer (since 1.6)</li> <li><b>memory</b> -- synonym for <b>ringbuf</b> (since 1.5)</li>
</ul>
<dl> 
<dt><b>Features</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>deprecated</b> -- Member <b>memory</b> is deprecated. Use <b>ringbuf</b> instead.</dd>
</dl>
<dl> 
<dt><b>Object ChardevFileWrapper (Since: 1.4)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>data</b> (<b>ChardevFile</b>) -- Configuration info for file chardevs</dd>
</dl>
<dl> 
<dt><b>Object ChardevHostdevWrapper (Since: 1.4)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>data</b> (<b>ChardevHostdev</b>) -- Configuration info for device and pipe chardevs</dd>
</dl>
<dl> 
<dt><b>Object ChardevSocketWrapper (Since: 1.4)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>data</b> (<b>ChardevSocket</b>) -- Configuration info for (stream) socket chardevs</dd>
</dl>
<dl> 
<dt><b>Object ChardevUdpWrapper (Since: 1.5)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>data</b> (<b>ChardevUdp</b>) -- Configuration info for datagram socket chardevs</dd>
</dl>
<dl> 
<dt><b>Object ChardevCommonWrapper (Since: 2.6)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>data</b> (<b>ChardevCommon</b>) -- Configuration shared across all chardev backends</dd>
</dl>
<dl> 
<dt><b>Object ChardevMuxWrapper (Since: 1.5)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>data</b> (<b>ChardevMux</b>) -- Configuration info for mux chardevs</dd>
</dl>
<dl> 
<dt><b>Object ChardevHubWrapper (Since: 10.0)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>data</b> (<b>ChardevHub</b>) -- Configuration info for hub chardevs</dd>
</dl>
<dl> 
<dt><b>Object ChardevStdioWrapper (Since: 1.5)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>data</b> (<b>ChardevStdio</b>) -- Configuration info for stdio chardevs</dd>
</dl>
<dl> 
<dt><b>Object ChardevSpiceChannelWrapper (Since: 1.5)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_SPICE</b>.INDENT 7.0</dd> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>data</b> (<b>ChardevSpiceChannel</b>) -- Configuration info for spice vm channel chardevs</dd>
</dl>
<dl> 
<dt><b>Object ChardevSpicePortWrapper (Since: 1.5)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_SPICE</b>.INDENT 7.0</dd> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>data</b> (<b>ChardevSpicePort</b>) -- Configuration info for spice port chardevs</dd>
</dl>
<dl> 
<dt><b>Object ChardevQemuVDAgentWrapper (Since: 6.1)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_SPICE_PROTOCOL</b>.INDENT 7.0</dd> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>data</b> (<b>ChardevQemuVDAgent</b>) -- Configuration info for QEMU vdagent implementation</dd>
</dl>
<dl> 
<dt><b>Object ChardevDBusWrapper (Since: 7.0)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_DBUS_DISPLAY</b>.INDENT 7.0</dd> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>data</b> (<b>ChardevDBus</b>) -- Configuration info for DBus chardevs</dd>
</dl>
<dl> 
<dt><b>Object ChardevVCWrapper (Since: 1.5)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>data</b> (<b>ChardevVC</b>) -- Configuration info for virtual console chardevs</dd>
</dl>
<dl> 
<dt><b>Object ChardevRingbufWrapper (Since: 1.5)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>data</b> (<b>ChardevRingbuf</b>) -- Configuration info for ring buffer chardevs</dd>
</dl>
<dl> 
<dt><b>Object ChardevPtyWrapper (Since: 9.2)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>data</b> (<b>ChardevPty</b>) -- Configuration info for pty chardevs</dd>
</dl>
<dl> 
<dt><b>Object ChardevBackend (Since: 1.4)</b></dt> 
<dd>Configuration info for the new chardev backend.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>type</b> (<b>ChardevBackendKind</b>) -- backend type</li> <li>When <b>type</b> is <b>file</b>: The members of <b>ChardevFileWrapper</b>.</li> <li>When <b>type</b> is <b>serial</b>: The members of <b>ChardevHostdevWrapper</b>.</li> <li>When <b>type</b> is <b>parallel</b>: The members of <b>ChardevHostdevWrapper</b>.</li> <li>When <b>type</b> is <b>pipe</b>: The members of <b>ChardevHostdevWrapper</b>.</li> <li>When <b>type</b> is <b>socket</b>: The members of <b>ChardevSocketWrapper</b>.</li> <li>When <b>type</b> is <b>udp</b>: The members of <b>ChardevUdpWrapper</b>.</li> <li>When <b>type</b> is <b>pty</b>: The members of <b>ChardevPtyWrapper</b>.</li> <li>When <b>type</b> is <b>null</b>: The members of <b>ChardevCommonWrapper</b>.</li> <li>When <b>type</b> is <b>mux</b>: The members of <b>ChardevMuxWrapper</b>.</li> <li>When <b>type</b> is <b>hub</b>: The members of <b>ChardevHubWrapper</b>.</li> <li>When <b>type</b> is <b>msmouse</b>: The members of <b>ChardevCommonWrapper</b>.</li> <li>When <b>type</b> is <b>wctablet</b>: The members of <b>ChardevCommonWrapper</b>.</li> <li>When <b>type</b> is <b>braille</b>: The members of <b>ChardevCommonWrapper</b>.</li> <li>When <b>type</b> is <b>testdev</b>: The members of <b>ChardevCommonWrapper</b>.</li> <li>When <b>type</b> is <b>stdio</b>: The members of <b>ChardevStdioWrapper</b>.</li> <li>When <b>type</b> is <b>console</b>: The members of <b>ChardevCommonWrapper</b>.</li> <li>When <b>type</b> is <b>spicevmc</b>: The members of <b>ChardevSpiceChannelWrapper</b>.</li> <li>When <b>type</b> is <b>spiceport</b>: The members of <b>ChardevSpicePortWrapper</b>.</li> <li>When <b>type</b> is <b>qemu-vdagent</b>: The members of <b>ChardevQemuVDAgentWrapper</b>.</li> <li>When <b>type</b> is <b>dbus</b>: The members of <b>ChardevDBusWrapper</b>.</li> <li>When <b>type</b> is <b>vc</b>: The members of <b>ChardevVCWrapper</b>.</li> <li>When <b>type</b> is <b>ringbuf</b>: The members of <b>ChardevRingbufWrapper</b>.</li> <li>When <b>type</b> is <b>memory</b>: The members of <b>ChardevRingbufWrapper</b>.</li>
</ul>
<dl> 
<dt><b>Object ChardevReturn (Since: 1.4)</b></dt> 
<dd>Return info about the chardev backend just created.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>pty</b> (<b>string</b>, <i>optional</i>) -- name of the slave pseudoterminal device, present if and only if a chardev of type 'pty' was created</dd>
</dl>
<dl> 
<dt><b>Command chardev-add (Since: 1.4)</b></dt> 
<dd>Add a character device backend</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>id</b> (<b>string</b>) -- the chardev's ID, must be unique</li> <li><b>backend</b> (<b>ChardevBackend</b>) -- backend type and parameters</li>
</ul>
<dl> 
<dt><b>Return</b></dt> 
<dd><b>ChardevReturn</b></dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot; : &quot;chardev-add&quot;,
     &quot;arguments&quot; : { &quot;id&quot; : &quot;foo&quot;,
                     &quot;backend&quot; : { &quot;type&quot; : &quot;null&quot;, &quot;data&quot; : {} } } }
&lt;- { &quot;return&quot;: {} }
</pre>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot; : &quot;chardev-add&quot;,
     &quot;arguments&quot; : { &quot;id&quot; : &quot;bar&quot;,
                     &quot;backend&quot; : { &quot;type&quot; : &quot;file&quot;,
                                   &quot;data&quot; : { &quot;out&quot; : &quot;/tmp/bar.log&quot; } } } }
&lt;- { &quot;return&quot;: {} }
</pre>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot; : &quot;chardev-add&quot;,
     &quot;arguments&quot; : { &quot;id&quot; : &quot;baz&quot;,
                     &quot;backend&quot; : { &quot;type&quot; : &quot;pty&quot;, &quot;data&quot; : {} } } }
&lt;- { &quot;return&quot;: { &quot;pty&quot; : &quot;/dev/pty/42&quot; } }
</pre>
<dl> 
<dt><b>Command chardev-change (Since: 2.10)</b></dt> 
<dd>Change a character device backend</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>id</b> (<b>string</b>) -- the chardev's ID, must exist</li> <li><b>backend</b> (<b>ChardevBackend</b>) -- new backend type and parameters</li>
</ul>
<dl> 
<dt><b>Return</b></dt> 
<dd><b>ChardevReturn</b></dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot; : &quot;chardev-change&quot;,
     &quot;arguments&quot; : { &quot;id&quot; : &quot;baz&quot;,
                     &quot;backend&quot; : { &quot;type&quot; : &quot;pty&quot;, &quot;data&quot; : {} } } }
&lt;- { &quot;return&quot;: { &quot;pty&quot; : &quot;/dev/pty/42&quot; } }
</pre>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; {&quot;execute&quot; : &quot;chardev-change&quot;,
    &quot;arguments&quot; : {
        &quot;id&quot; : &quot;charchannel2&quot;,
        &quot;backend&quot; : {
            &quot;type&quot; : &quot;socket&quot;,
            &quot;data&quot; : {
                &quot;addr&quot; : {
                    &quot;type&quot; : &quot;unix&quot; ,
                    &quot;data&quot; : {
                        &quot;path&quot; : &quot;/tmp/charchannel2.socket&quot;
                    }
                 },
                 &quot;server&quot; : true,
                 &quot;wait&quot; : false }}}}
&lt;- {&quot;return&quot;: {}}
</pre>
<dl> 
<dt><b>Command chardev-remove (Since: 1.4)</b></dt> 
<dd>Remove a character device backend</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>id</b> (<b>string</b>) -- the chardev's ID, must exist and not be in use</dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;chardev-remove&quot;, &quot;arguments&quot;: { &quot;id&quot; : &quot;foo&quot; } }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Command chardev-send-break (Since: 2.10)</b></dt> 
<dd>Send a break to a character device</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>id</b> (<b>string</b>) -- the chardev's ID, must exist</dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;chardev-send-break&quot;, &quot;arguments&quot;: { &quot;id&quot; : &quot;foo&quot; } }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Event VSERPORT_CHANGE (Since: 2.1)</b></dt> 
<dd>Emitted when the guest opens or closes a virtio-serial port.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>id</b> (<b>string</b>) -- device identifier of the virtio-serial port</li> <li><b>open</b> (<b>boolean</b>) -- true if the guest has opened the virtio-serial port</li>
</ul>
<p><b>Note:</b></p> <p>This event is rate-limited.</p> <dl> 
<dt>Example:</dt> 

</dl> 
<pre>&lt;- { &quot;event&quot;: &quot;VSERPORT_CHANGE&quot;,
     &quot;data&quot;: { &quot;id&quot;: &quot;channel0&quot;, &quot;open&quot;: true },
     &quot;timestamp&quot;: { &quot;seconds&quot;: 1401385907, &quot;microseconds&quot;: 422329 } }
</pre>
<h2>USER AUTHORIZATION</h2> <dl> 
<dt><b>Enum QAuthZListPolicy (Since: 4.0)</b></dt> 
<dd>The authorization policy result</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>deny</b> -- deny access</li> <li><b>allow</b> -- allow access</li>
</ul>
<dl> 
<dt><b>Enum QAuthZListFormat (Since: 4.0)</b></dt> 
<dd>The authorization policy match format</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>exact</b> -- an exact string match</li> <li><b>glob</b> -- string with ? and * shell wildcard support</li>
</ul>
<dl> 
<dt><b>Object QAuthZListRule (Since: 4.0)</b></dt> 
<dd>A single authorization rule.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>match</b> (<b>string</b>) -- a string or glob to match against a user identity</li> <li><b>policy</b> (<b>QAuthZListPolicy</b>) -- the result to return if <b>match</b> evaluates to true</li> <li><b>format</b> (<b>QAuthZListFormat</b>, <i>optional</i>) -- the format of the <b>match</b> rule (default 'exact')</li>
</ul>
<dl> 
<dt><b>Object AuthZListProperties (Since: 4.0)</b></dt> 
<dd>Properties for authz-list objects.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>policy</b> (<b>QAuthZListPolicy</b>, <i>optional</i>) -- Default policy to apply when no rule matches (default: deny)</li> <li><b>rules</b> (<b>[</b><b>QAuthZListRule</b><b>]</b>, <i>optional</i>) -- Authorization rules based on matching user</li>
</ul>
<dl> 
<dt><b>Object AuthZListFileProperties (Since: 4.0)</b></dt> 
<dd>Properties for authz-listfile objects.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>filename</b> (<b>string</b>) -- File name to load the configuration from. The file must contain valid JSON for <b>AuthZListProperties</b>.</li> <li><b>refresh</b> (<b>boolean</b>, <i>optional</i>) -- If true, inotify is used to monitor the file, automatically reloading changes. If an error occurs during reloading, all authorizations will fail until the file is next successfully loaded. (default: true if the binary was built with CONFIG_INOTIFY1, false otherwise)</li>
</ul>
<dl> 
<dt><b>Object AuthZPAMProperties (Since: 4.0)</b></dt> 
<dd>Properties for authz-pam objects.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>service</b> (<b>string</b>) -- PAM service name to use for authorization</dd>
</dl>
<dl> 
<dt><b>Object AuthZSimpleProperties (Since: 4.0)</b></dt> 
<dd>Properties for authz-simple objects.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>identity</b> (<b>string</b>) -- Identifies the allowed user. Its format depends on the network service that authorization object is associated with. For authorizing based on TLS x509 certificates, the identity must be the x509 distinguished name.</dd>
</dl>
<h2>TRANSACTIONS</h2> <dl> 
<dt><b>Object Abort (Since: 1.6)</b></dt> 
<dd>This action can be used to test transaction failure.</dd>
</dl><dl> 
<dt><b>Enum ActionCompletionMode (Since: 2.5)</b></dt> 
<dd>An enumeration of transactional completion modes.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>individual</b> -- Do not attempt to cancel any other Actions if any Actions fail after the Transaction request succeeds. All Actions that can complete successfully will do so without waiting on others. This is the default.</li> <li><b>grouped</b> -- If any Action fails after the Transaction succeeds, cancel all Actions. Actions do not complete until all Actions are ready to complete. May be rejected by Actions that do not support this completion mode.</li>
</ul>
<dl> 
<dt><b>Enum TransactionActionKind (Since: 1.1)</b></dt> 

</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>abort</b> -- Since 1.6</li> <li><b>block-dirty-bitmap-add</b> -- Since 2.5</li> <li><b>block-dirty-bitmap-remove</b> -- Since 4.2</li> <li><b>block-dirty-bitmap-clear</b> -- Since 2.5</li> <li><b>block-dirty-bitmap-enable</b> -- Since 4.0</li> <li><b>block-dirty-bitmap-disable</b> -- Since 4.0</li> <li><b>block-dirty-bitmap-merge</b> -- Since 4.0</li> <li><b>blockdev-backup</b> -- Since 2.3</li> <li><b>blockdev-snapshot</b> -- Since 2.5</li> <li><b>blockdev-snapshot-internal-sync</b> -- Since 1.7</li> <li><b>blockdev-snapshot-sync</b> -- since 1.1</li> <li><b>drive-backup</b> -- Since 1.6</li>
</ul>
<dl> 
<dt><b>Features</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>deprecated</b> -- Member <b>drive-backup</b> is deprecated. Use member <b>blockdev-backup</b> instead.</dd>
</dl>
<dl> 
<dt><b>Object AbortWrapper (Since: 1.6)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>data</b> (<b>Abort</b>) -- Not documented</dd>
</dl>
<dl> 
<dt><b>Object BlockDirtyBitmapAddWrapper (Since: 2.5)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>data</b> (<b>BlockDirtyBitmapAdd</b>) -- Not documented</dd>
</dl>
<dl> 
<dt><b>Object BlockDirtyBitmapWrapper (Since: 2.5)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>data</b> (<b>BlockDirtyBitmap</b>) -- Not documented</dd>
</dl>
<dl> 
<dt><b>Object BlockDirtyBitmapMergeWrapper (Since: 4.0)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>data</b> (<b>BlockDirtyBitmapMerge</b>) -- Not documented</dd>
</dl>
<dl> 
<dt><b>Object BlockdevBackupWrapper (Since: 2.3)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>data</b> (<b>BlockdevBackup</b>) -- Not documented</dd>
</dl>
<dl> 
<dt><b>Object BlockdevSnapshotWrapper (Since: 2.5)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>data</b> (<b>BlockdevSnapshot</b>) -- Not documented</dd>
</dl>
<dl> 
<dt><b>Object BlockdevSnapshotInternalWrapper (Since: 1.7)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>data</b> (<b>BlockdevSnapshotInternal</b>) -- Not documented</dd>
</dl>
<dl> 
<dt><b>Object BlockdevSnapshotSyncWrapper (Since: 1.1)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>data</b> (<b>BlockdevSnapshotSync</b>) -- Not documented</dd>
</dl>
<dl> 
<dt><b>Object DriveBackupWrapper (Since: 1.6)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>data</b> (<b>DriveBackup</b>) -- Not documented</dd>
</dl>
<dl> 
<dt><b>Object TransactionAction (Since: 1.1)</b></dt> 
<dd>A discriminated record of operations that can be performed with <b>transaction</b>.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>type</b> (<b>TransactionActionKind</b>) -- the operation to be performed</li> <li>When <b>type</b> is <b>abort</b>: The members of <b>AbortWrapper</b>.</li> <li>When <b>type</b> is <b>block-dirty-bitmap-add</b>: The members of <b>BlockDirtyBitmapAddWrapper</b>.</li> <li>When <b>type</b> is <b>block-dirty-bitmap-remove</b>: The members of <b>BlockDirtyBitmapWrapper</b>.</li> <li>When <b>type</b> is <b>block-dirty-bitmap-clear</b>: The members of <b>BlockDirtyBitmapWrapper</b>.</li> <li>When <b>type</b> is <b>block-dirty-bitmap-enable</b>: The members of <b>BlockDirtyBitmapWrapper</b>.</li> <li>When <b>type</b> is <b>block-dirty-bitmap-disable</b>: The members of <b>BlockDirtyBitmapWrapper</b>.</li> <li>When <b>type</b> is <b>block-dirty-bitmap-merge</b>: The members of <b>BlockDirtyBitmapMergeWrapper</b>.</li> <li>When <b>type</b> is <b>blockdev-backup</b>: The members of <b>BlockdevBackupWrapper</b>.</li> <li>When <b>type</b> is <b>blockdev-snapshot</b>: The members of <b>BlockdevSnapshotWrapper</b>.</li> <li>When <b>type</b> is <b>blockdev-snapshot-internal-sync</b>: The members of <b>BlockdevSnapshotInternalWrapper</b>.</li> <li>When <b>type</b> is <b>blockdev-snapshot-sync</b>: The members of <b>BlockdevSnapshotSyncWrapper</b>.</li> <li>When <b>type</b> is <b>drive-backup</b>: The members of <b>DriveBackupWrapper</b>.</li>
</ul>
<dl> 
<dt><b>Object TransactionProperties (Since: 2.5)</b></dt> 
<dd>Optional arguments to modify the behavior of a Transaction.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>completion-mode</b> (<b>ActionCompletionMode</b>, <i>optional</i>) -- Controls how jobs launched asynchronously by Actions will complete or fail as a group. See <b>ActionCompletionMode</b> for details.</dd>
</dl>
<dl> 
<dt><b>Command transaction (Since: 1.1)</b></dt> 
<dd>Executes a number of transactionable QMP commands atomically. If any operation fails, then the entire set of actions will be abandoned and the appropriate error returned. <p>For external snapshots, the dictionary contains the device, the file to use for the new snapshot, and the format. The default format, if not specified, is qcow2.</p> <p>Each new snapshot defaults to being created by QEMU (wiping any contents if the file already exists), but it is also possible to reuse an externally-created file. In the latter case, you should ensure that the new image file has the same contents as the current one; QEMU cannot perform any meaningful check. Typically this is achieved by using the current image file as the backing file for the new image.</p> <p>On failure, the original disks pre-snapshot attempt will be used.</p> <p>For internal snapshots, the dictionary contains the device and the snapshot's name. If an internal snapshot matching name already exists, the request will be rejected. Only some image formats support it, for example, qcow2, and rbd,</p> <p>On failure, QEMU will try delete the newly created internal snapshot in the transaction. When an I/O error occurs during deletion, the user needs to fix it later with qemu-img or other command.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>actions</b> (<b>[</b><b>TransactionAction</b><b>]</b>) -- List of <b>TransactionAction</b>; information needed for the respective operations.</li> <li><b>properties</b> (<b>TransactionProperties</b>, <i>optional</i>) -- structure of additional options to control the execution of the transaction. See <b>TransactionProperties</b> for additional detail.</li>
</ul>
<dl> 
<dt><b>Errors</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>Any errors from commands in the transaction</dd>
</dl>

<p><b>Note:</b></p> <p>The transaction aborts on the first failure. Therefore, there will be information on only one failed operation returned in an error condition, and subsequent actions will not have been attempted.</p> <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;transaction&quot;,
     &quot;arguments&quot;: { &quot;actions&quot;: [
         { &quot;type&quot;: &quot;blockdev-snapshot-sync&quot;, &quot;data&quot; : { &quot;device&quot;: &quot;ide-hd0&quot;,
                                     &quot;snapshot-file&quot;: &quot;/some/place/my-image&quot;,
                                     &quot;format&quot;: &quot;qcow2&quot; } },
         { &quot;type&quot;: &quot;blockdev-snapshot-sync&quot;, &quot;data&quot; : { &quot;node-name&quot;: &quot;myfile&quot;,
                                     &quot;snapshot-file&quot;: &quot;/some/place/my-image2&quot;,
                                     &quot;snapshot-node-name&quot;: &quot;node3432&quot;,
                                     &quot;mode&quot;: &quot;existing&quot;,
                                     &quot;format&quot;: &quot;qcow2&quot; } },
         { &quot;type&quot;: &quot;blockdev-snapshot-sync&quot;, &quot;data&quot; : { &quot;device&quot;: &quot;ide-hd1&quot;,
                                     &quot;snapshot-file&quot;: &quot;/some/place/my-image2&quot;,
                                     &quot;mode&quot;: &quot;existing&quot;,
                                     &quot;format&quot;: &quot;qcow2&quot; } },
         { &quot;type&quot;: &quot;blockdev-snapshot-internal-sync&quot;, &quot;data&quot; : {
                                     &quot;device&quot;: &quot;ide-hd2&quot;,
                                     &quot;name&quot;: &quot;snapshot0&quot; } } ] } }
&lt;- { &quot;return&quot;: {} }
</pre>
<h2>QMP MONITOR CONTROL</h2> <dl> 
<dt><b>Command qmp_capabilities (Since: 0.13)</b></dt> 
<dd>Enable QMP capabilities.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>enable</b> (<b>[</b><b>QMPCapability</b><b>]</b>, <i>optional</i>) -- An optional list of <b>QMPCapability</b> values to enable. The client must not enable any capability that is not mentioned in the QMP greeting message. If the field is not provided, it means no QMP capabilities will be enabled. (since 2.12)</dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;qmp_capabilities&quot;,
     &quot;arguments&quot;: { &quot;enable&quot;: [ &quot;oob&quot; ] } }
&lt;- { &quot;return&quot;: {} }
</pre>
<p><b>Note:</b></p> <p>This command is valid exactly when first connecting: it must be issued before any other command will be accepted, and will fail once the monitor is accepting other commands. (see QEMU Machine Protocol Specification)</p><p><b>Note:</b></p> <p>The QMP client needs to explicitly enable QMP capabilities, otherwise all the QMP capabilities will be turned off by default.</p><dl> 
<dt><b>Enum QMPCapability (Since: 2.12)</b></dt> 
<dd>Enumeration of capabilities to be advertised during initial client connection, used for agreeing on particular QMP extension behaviors.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>oob</b> -- QMP ability to support out-of-band requests. (Please refer to qmp-spec.rst for more information on OOB)</dd>
</dl>
<dl> 
<dt><b>Object VersionTriple (Since: 2.4)</b></dt> 
<dd>A three-part version number.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>major</b> (<b>int</b>) -- The major version number.</li> <li><b>minor</b> (<b>int</b>) -- The minor version number.</li> <li><b>micro</b> (<b>int</b>) -- The micro version number.</li>
</ul>
<dl> 
<dt><b>Object VersionInfo (Since: 0.14)</b></dt> 
<dd>A description of QEMU's version.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>qemu</b> (<b>VersionTriple</b>) -- The version of QEMU. By current convention, a micro version of 50 signifies a development branch. A micro version greater than or equal to 90 signifies a release candidate for the next minor version. A micro version of less than 50 signifies a stable release.</li> <li><b>package</b> (<b>string</b>) -- QEMU will always set this field to an empty string. Downstream versions of QEMU should set this to a non-empty string. The exact format depends on the downstream however it highly recommended that a unique name is used.</li>
</ul>
<dl> 
<dt><b>Command query-version (Since: 0.14)</b></dt> 
<dd>Return the current version of QEMU.</dd>
</dl> <dl> 
<dt><b>Return</b></dt> 
<dd><b>VersionInfo</b> -- An object describing the current version of QEMU.</dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;query-version&quot; }
&lt;- {
      &quot;return&quot;:{
         &quot;qemu&quot;:{
            &quot;major&quot;:0,
            &quot;minor&quot;:11,
            &quot;micro&quot;:5
         },
         &quot;package&quot;:&quot;&quot;
      }
   }
</pre>
<dl> 
<dt><b>Object CommandInfo (Since: 0.14)</b></dt> 
<dd>Information about a QMP command</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>name</b> (<b>string</b>) -- The command name</dd>
</dl>
<dl> 
<dt><b>Command query-commands (Since: 0.14)</b></dt> 
<dd>Return a list of supported QMP commands by this server</dd>
</dl> <dl> 
<dt><b>Return</b></dt> 
<dd><b>[</b><b>CommandInfo</b><b>]</b> -- A list of all supported commands</dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;query-commands&quot; }
&lt;- {
     &quot;return&quot;:[
        {
           &quot;name&quot;:&quot;query-balloon&quot;
        },
        {
           &quot;name&quot;:&quot;system_powerdown&quot;
        },
        ...
     ]
   }
</pre>
<p>This example has been shortened as the real response is too long.</p><dl> 
<dt><b>Command quit (Since: 0.14)</b></dt> 
<dd>Request graceful QEMU process termination. <p>While every attempt is made to send the QMP response before terminating, this is not guaranteed. When using this interface, a premature EOF would not be unexpected.</p> </dd>
</dl> <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;quit&quot; }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Enum MonitorMode (Since: 5.0)</b></dt> 
<dd>An enumeration of monitor modes.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>readline</b> -- HMP monitor (human-oriented command line interface)</li> <li><b>control</b> -- QMP monitor (JSON-based machine interface)</li>
</ul>
<dl> 
<dt><b>Object MonitorOptions (Since: 5.0)</b></dt> 
<dd>Options to be used for adding a new monitor.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>id</b> (<b>string</b>, <i>optional</i>) -- Name of the monitor</li> <li><b>mode</b> (<b>MonitorMode</b>, <i>optional</i>) -- Selects the monitor mode (default: readline in the system emulator, control in qemu-storage-daemon)</li> <li><b>pretty</b> (<b>boolean</b>, <i>optional</i>) -- Enables pretty printing (QMP only)</li> <li><b>chardev</b> (<b>string</b>) -- Name of a character device to expose the monitor on</li>
</ul>
<h2>QMP INTROSPECTION</h2> <dl> 
<dt><b>Command query-qmp-schema (Since: 2.5)</b></dt> 
<dd>Command <b>query-qmp-schema</b> exposes the QMP wire ABI as an array of <b>SchemaInfo</b>. This lets QMP clients figure out what commands and events are available in this QEMU, and their parameters and results. <p>However, the <b>SchemaInfo</b> can't reflect all the rules and restrictions that apply to QMP. It's interface introspection (figuring out what's there), not interface specification. The specification is in the QAPI schema.</p> <p>Furthermore, while we strive to keep the QMP wire format backwards-compatible across QEMU versions, the introspection output is not guaranteed to have the same stability. For example, one version of QEMU may list an object member as an optional non-variant, while another lists the same member only through the object's variants; or the type of a member may change from a generic string into a specific enum or from one specific type into an alternate that includes the original type alongside something else.</p> </dd>
</dl> <dl> 
<dt><b>Return</b></dt> 
<dd><b>[</b><b>SchemaInfo</b><b>]</b> -- <p>an array where each element describes an entity in the ABI: command, event, type, ...</p> <p>The order of the various elements is unspecified; however, all names are guaranteed to be unique (no name will be duplicated with different meta-types).</p>  </dd>
</dl>
<p><b>Note:</b></p> <p>The QAPI schema is also used to help define <i>internal</i> interfaces, by defining QAPI types. These are not part of the QMP wire ABI, and therefore not returned by this command.</p><dl> 
<dt><b>Enum SchemaMetaType (Since: 2.5)</b></dt> 
<dd>This is a <b>SchemaInfo</b>'s meta type, i.e. the kind of entity it describes.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>builtin</b> -- a predefined type such as 'int' or 'bool'.</li> <li><b>enum</b> -- an enumeration type</li> <li><b>array</b> -- an array type</li> <li><b>object</b> -- an object type (struct or union)</li> <li><b>alternate</b> -- an alternate type</li> <li><b>command</b> -- a QMP command</li> <li><b>event</b> -- a QMP event</li>
</ul>
<dl> 
<dt><b>Object SchemaInfo (Since: 2.5)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>name</b> (<b>string</b>) -- the entity's name, inherited from <b>base</b>. The <b>SchemaInfo</b> is always referenced by this name. Commands and events have the name defined in the QAPI schema. Unlike command and event names, type names are not part of the wire ABI. Consequently, type names are meaningless strings here, although they are still guaranteed unique regardless of <b>meta-type</b>.</li> <li><b>meta-type</b> (<b>SchemaMetaType</b>) -- the entity's meta type, inherited from <b>base</b>.</li> <li><b>features</b> (<b>[</b><b>string</b><b>]</b>, <i>optional</i>) -- names of features associated with the entity, in no particular order. (since 4.1 for object types, 4.2 for commands, 5.0 for the rest)</li> <li>When <b>meta-type</b> is <b>builtin</b>: The members of <b>SchemaInfoBuiltin</b>.</li> <li>When <b>meta-type</b> is <b>enum</b>: The members of <b>SchemaInfoEnum</b>.</li> <li>When <b>meta-type</b> is <b>array</b>: The members of <b>SchemaInfoArray</b>.</li> <li>When <b>meta-type</b> is <b>object</b>: The members of <b>SchemaInfoObject</b>.</li> <li>When <b>meta-type</b> is <b>alternate</b>: The members of <b>SchemaInfoAlternate</b>.</li> <li>When <b>meta-type</b> is <b>command</b>: The members of <b>SchemaInfoCommand</b>.</li> <li>When <b>meta-type</b> is <b>event</b>: The members of <b>SchemaInfoEvent</b>.</li>
</ul>
<dl> 
<dt><b>Object SchemaInfoBuiltin (Since: 2.5)</b></dt> 
<dd>Additional <b>SchemaInfo</b> members for meta-type 'builtin'.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>json-type</b> (<b>JSONType</b>) -- the JSON type used for this type on the wire.</dd>
</dl>
<dl> 
<dt><b>Enum JSONType (Since: 2.5)</b></dt> 
<dd>The four primitive and two structured types according to RFC 8259 section 1, plus 'int' (split off 'number'), plus the obvious top type 'value'.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>string</b> -- JSON string</li> <li><b>number</b> -- JSON number</li> <li><b>int</b> -- JSON number that is an integer</li> <li><b>boolean</b> -- literal <b>false</b> or <b>true</b></li> <li><b>null</b> -- literal <b>null</b></li> <li><b>object</b> -- JSON object</li> <li><b>array</b> -- JSON array</li> <li><b>value</b> -- any JSON value</li>
</ul>
<dl> 
<dt><b>Object SchemaInfoEnum (Since: 2.5)</b></dt> 
<dd>Additional <b>SchemaInfo</b> members for meta-type 'enum'.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>members</b> (<b>[</b><b>SchemaInfoEnumMember</b><b>]</b>) -- the enum type's members, in no particular order. (since 6.2)</li> <li><b>values</b> (<b>[</b><b>string</b><b>]</b>) -- the enumeration type's member names, in no particular order. Redundant with <b>members</b>. Just for backward compatibility.</li>
</ul>
<dl> 
<dt><b>Features</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>deprecated</b> -- Member <b>values</b> is deprecated. Use <b>members</b> instead.</dd>
</dl>
<p>Values of this type are JSON string on the wire.</p><dl> 
<dt><b>Object SchemaInfoEnumMember (Since: 6.2)</b></dt> 
<dd>An object member.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>name</b> (<b>string</b>) -- the member's name, as defined in the QAPI schema.</li> <li><b>features</b> (<b>[</b><b>string</b><b>]</b>, <i>optional</i>) -- names of features associated with the member, in no particular order.</li>
</ul>
<dl> 
<dt><b>Object SchemaInfoArray (Since: 2.5)</b></dt> 
<dd>Additional <b>SchemaInfo</b> members for meta-type 'array'.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>element-type</b> (<b>string</b>) -- the array type's element type.</dd>
</dl>
<p>Values of this type are JSON array on the wire.</p><dl> 
<dt><b>Object SchemaInfoObject (Since: 2.5)</b></dt> 
<dd>Additional <b>SchemaInfo</b> members for meta-type 'object'.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>members</b> (<b>[</b><b>SchemaInfoObjectMember</b><b>]</b>) -- the object type's (non-variant) members, in no particular order.</li> <li><b>tag</b> (<b>string</b>, <i>optional</i>) -- the name of the member serving as type tag. An element of <b>members</b> with this name must exist.</li> <li><b>variants</b> (<b>[</b><b>SchemaInfoObjectVariant</b><b>]</b>, <i>optional</i>) -- variant members, i.e. additional members that depend on the type tag's value. Present exactly when <b>tag</b> is present. The variants are in no particular order, and may even differ from the order of the values of the enum type of the <b>tag</b>.</li>
</ul>
<p>Values of this type are JSON object on the wire.</p><dl> 
<dt><b>Object SchemaInfoObjectMember (Since: 2.5)</b></dt> 
<dd>An object member.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>name</b> (<b>string</b>) -- the member's name, as defined in the QAPI schema.</li> <li><b>type</b> (<b>string</b>) -- the name of the member's type.</li> <li><b>default</b> (<b>value</b>, <i>optional</i>) -- default when used as command parameter. If absent, the parameter is mandatory. If present, the value must be null. The parameter is optional, and behavior when it's missing is not specified here. Future extension: if present and non-null, the parameter is optional, and defaults to this value.</li> <li><b>features</b> (<b>[</b><b>string</b><b>]</b>, <i>optional</i>) -- names of features associated with the member, in no particular order. (since 5.0)</li>
</ul>
<dl> 
<dt><b>Object SchemaInfoObjectVariant (Since: 2.5)</b></dt> 
<dd>The variant members for a value of the type tag.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>case</b> (<b>string</b>) -- a value of the type tag.</li> <li><b>type</b> (<b>string</b>) -- the name of the object type that provides the variant members when the type tag has value <b>case</b>.</li>
</ul>
<dl> 
<dt><b>Object SchemaInfoAlternate (Since: 2.5)</b></dt> 
<dd>Additional <b>SchemaInfo</b> members for meta-type 'alternate'.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>members</b> (<b>[</b><b>SchemaInfoAlternateMember</b><b>]</b>) -- the alternate type's members, in no particular order. The members' wire encoding is distinct, see How to use the QAPI code generator section Alternate types.</dd>
</dl>
<p>On the wire, this can be any of the members.</p><dl> 
<dt><b>Object SchemaInfoAlternateMember (Since: 2.5)</b></dt> 
<dd>An alternate member.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>type</b> (<b>string</b>) -- the name of the member's type.</dd>
</dl>
<dl> 
<dt><b>Object SchemaInfoCommand (Since: 2.5)</b></dt> 
<dd>Additional <b>SchemaInfo</b> members for meta-type 'command'.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>arg-type</b> (<b>string</b>) -- the name of the object type that provides the command's parameters.</li> <li><b>ret-type</b> (<b>string</b>) -- the name of the command's result type.</li> <li><b>allow-oob</b> (<b>boolean</b>, <i>optional</i>) -- whether the command allows out-of-band execution, defaults to false (Since: 2.12)</li>
</ul>
<dl> 
<dt><b>Object SchemaInfoEvent (Since: 2.5)</b></dt> 
<dd>Additional <b>SchemaInfo</b> members for meta-type 'event'.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>arg-type</b> (<b>string</b>) -- the name of the object type that provides the event's parameters.</dd>
</dl>
<h2>QEMU OBJECT MODEL (QOM)</h2> <dl> 
<dt><b>Object ObjectPropertyInfo (Since: 1.2)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>name</b> (<b>string</b>) -- the name of the property</li> <li><b>type</b> (<b>string</b>) -- <p>the type of the property. This will typically come in one of four forms:</p> </li>
</ul> <dl> 
<dt>1.</dt> 
<dd>A primitive type such as 'u8', 'u16', 'bool', 'str', or 'double'. These types are mapped to the appropriate JSON type.</dd> 
<dt>2.</dt> 
<dd>A child type in the form 'child&lt;subtype&gt;' where subtype is a qdev device type name. Child properties create the composition tree.</dd> 
<dt>3.</dt> 
<dd>A link type in the form 'link&lt;subtype&gt;' where subtype is a qdev device type name. Link properties form the device model graph.</dd>
</dl>

<ul> <li><b>description</b> (<b>string</b>, <i>optional</i>) -- if specified, the description of the property.</li> <li><b>default-value</b> (<b>value</b>, <i>optional</i>) -- the default value, if any (since 5.0)</li>
</ul>
<dl> 
<dt><b>Object ObjectPropertyValue</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>name</b> (<b>string</b>) -- the name of the property.</li> <li><b>type</b> (<b>string</b>) -- the type of the property, as described in <b>ObjectPropertyInfo</b>.</li> <li><b>value</b> (<b>value</b>, <i>optional</i>) -- the value of the property. Absent when the property cannot be read.</li>
</ul>
<p>Since 10.1</p><dl> 
<dt><b>Object ObjectPropertiesValues</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>properties</b> (<b>[</b><b>ObjectPropertyValue</b><b>]</b>) -- a list of properties.</dd>
</dl>
<p>Since 10.1</p><dl> 
<dt><b>Command qom-list (Since: 1.2)</b></dt> 
<dd>List properties of a object given a path in the object model.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>path</b> (<b>string</b>) -- the path within the object model. See <b>qom-get</b> for a description of this parameter.</dd>
</dl>
<dl> 
<dt><b>Return</b></dt> 
<dd><b>[</b><b>ObjectPropertyInfo</b><b>]</b> -- a list that describe the properties of the object.</dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;qom-list&quot;,
     &quot;arguments&quot;: { &quot;path&quot;: &quot;/chardevs&quot; } }
&lt;- { &quot;return&quot;: [ { &quot;name&quot;: &quot;type&quot;, &quot;type&quot;: &quot;string&quot; },
                 { &quot;name&quot;: &quot;parallel0&quot;, &quot;type&quot;: &quot;child&lt;chardev-vc&gt;&quot; },
                 { &quot;name&quot;: &quot;serial0&quot;, &quot;type&quot;: &quot;child&lt;chardev-vc&gt;&quot; },
                 { &quot;name&quot;: &quot;mon0&quot;, &quot;type&quot;: &quot;child&lt;chardev-stdio&gt;&quot; } ] }
</pre>
<dl> 
<dt><b>Command qom-get (Since: 1.2)</b></dt> 
<dd>Get a property value.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>path</b> (<b>string</b>) -- <p>The path within the object model. There are two forms of supported paths--absolute and partial paths.</p> <p>Absolute paths are derived from the root object and can follow child&lt;&gt; or link&lt;&gt; properties. Since they can follow link&lt;&gt; properties, they can be arbitrarily long. Absolute paths look like absolute filenames and are prefixed with a leading slash.</p> <p>Partial paths look like relative filenames. They do not begin with a prefix. The matching rules for partial paths are subtle but designed to make specifying objects easy. At each level of the composition tree, the partial path is matched as an absolute path. The first match is not returned. At least two matches are searched for. A successful result is only returned if only one match is found. If more than one match is found, a flag is return to indicate that the match was ambiguous.</p>  </li> <li><b>property</b> (<b>string</b>) -- The property name to read</li>
</ul>
<dl> 
<dt><b>Return</b></dt> 
<dd><b>value</b> -- The property value. The type depends on the property type. child&lt;&gt; and link&lt;&gt; properties are returned as #str pathnames. All integer property types (u8, u16, etc) are returned as #int.</dd>
</dl>
 <dl> 
<dt>Example: Use absolute path</dt> 

</dl> 
<pre> -&gt; { &quot;execute&quot;: &quot;qom-get&quot;,
      &quot;arguments&quot;: { &quot;path&quot;: &quot;/machine/unattached/device[0]&quot;,
                     &quot;property&quot;: &quot;hotplugged&quot; } }
 &lt;- { &quot;return&quot;: false }
</pre>
 <dl> 
<dt>Example: Use partial path</dt> 

</dl> 
<pre> -&gt; { &quot;execute&quot;: &quot;qom-get&quot;,
      &quot;arguments&quot;: { &quot;path&quot;: &quot;unattached/sysbus&quot;,
                     &quot;property&quot;: &quot;type&quot; } }
 &lt;- { &quot;return&quot;: &quot;System&quot; }
</pre>
<dl> 
<dt><b>Command qom-list-get</b></dt> 
<dd>List properties and their values for each object path in the input list.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>paths</b> (<b>[</b><b>string</b><b>]</b>) -- The absolute or partial path for each object, as described in <b>qom-get</b>.</dd>
</dl>
<dl> 
<dt><b>Errors</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>If any path is not valid or is ambiguous</dd>
</dl>

<dl> 
<dt><b>Return</b></dt> 
<dd><b>[</b><b>ObjectPropertiesValues</b><b>]</b> -- A list where each element is the result for the corresponding element of <b>paths</b>.</dd>
</dl>
<p>Since 10.1</p><dl> 
<dt><b>Command qom-set (Since: 1.2)</b></dt> 
<dd>Set a property value.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>path</b> (<b>string</b>) -- see <b>qom-get</b> for a description of this parameter</li> <li><b>property</b> (<b>string</b>) -- the property name to set</li> <li><b>value</b> (<b>value</b>) -- a value who's type is appropriate for the property type. See <b>qom-get</b> for a description of type mapping.</li>
</ul>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;qom-set&quot;,
     &quot;arguments&quot;: { &quot;path&quot;: &quot;/machine&quot;,
                    &quot;property&quot;: &quot;graphics&quot;,
                    &quot;value&quot;: false } }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Object ObjectTypeInfo (Since: 1.1)</b></dt> 
<dd>This structure describes a search result from <b>qom-list-types</b></dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>name</b> (<b>string</b>) -- the type name found in the search</li> <li><b>abstract</b> (<b>boolean</b>, <i>optional</i>) -- the type is abstract and can't be directly instantiated. Omitted if false. (since 2.10)</li> <li><b>parent</b> (<b>string</b>, <i>optional</i>) -- Name of parent type, if any (since 2.10)</li>
</ul>
<dl> 
<dt><b>Command qom-list-types (Since: 1.1)</b></dt> 
<dd>Return a list of types given search parameters.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>implements</b> (<b>string</b>, <i>optional</i>) -- if specified, only return types that implement this type name</li> <li><b>abstract</b> (<b>boolean</b>, <i>optional</i>) -- if true, include abstract types in the results</li>
</ul>
<dl> 
<dt><b>Return</b></dt> 
<dd><b>[</b><b>ObjectTypeInfo</b><b>]</b> -- a list of types, or an empty list if no results are found</dd>
</dl>
<dl> 
<dt><b>Command qom-list-properties (Since: 2.12)</b></dt> 
<dd>List properties associated with a QOM object.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>typename</b> (<b>string</b>) -- the type name of an object</dd>
</dl>
<p><b>Note:</b></p> <p>Objects can create properties at runtime, for example to describe links between different devices and/or objects. These properties are not included in the output of this command.</p>
<dl> 
<dt><b>Return</b></dt> 
<dd><b>[</b><b>ObjectPropertyInfo</b><b>]</b> -- a list describing object properties</dd>
</dl>
<dl> 
<dt><b>Object CanHostSocketcanProperties (Since: 2.12)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_LINUX</b> <p>Properties for can-host-socketcan objects.</p> </dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>if</b> (<b>string</b>) -- interface name of the host system CAN bus to connect to</li> <li><b>canbus</b> (<b>string</b>) -- object ID of the can-bus object to connect to the host interface</li>
</ul>
<dl> 
<dt><b>Object ColoCompareProperties (Since: 2.8)</b></dt> 
<dd>Properties for colo-compare objects.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>primary_in</b> (<b>string</b>) -- name of the character device backend to use for the primary input (incoming packets are redirected to <b>outdev</b>)</li> <li><b>secondary_in</b> (<b>string</b>) -- name of the character device backend to use for secondary input (incoming packets are only compared to the input on <b>primary_in</b> and then dropped)</li> <li><b>outdev</b> (<b>string</b>) -- name of the character device backend to use for output</li> <li><b>iothread</b> (<b>string</b>) -- name of the iothread to run in</li> <li><b>notify_dev</b> (<b>string</b>, <i>optional</i>) -- name of the character device backend to be used to communicate with the remote colo-frame (only for Xen COLO)</li> <li><b>compare_timeout</b> (<b>int</b>, <i>optional</i>) -- the maximum time to hold a packet from <b>primary_in</b> for comparison with an incoming packet on <b>secondary_in</b> in milliseconds (default: 3000)</li> <li><b>expired_scan_cycle</b> (<b>int</b>, <i>optional</i>) -- the interval at which colo-compare checks whether packets from <b>primary</b> have timed out, in milliseconds (default: 3000)</li> <li><b>max_queue_size</b> (<b>int</b>, <i>optional</i>) -- the maximum number of packets to keep in the queue for comparing with incoming packets from <b>secondary_in</b>. If the queue is full and additional packets are received, the additional packets are dropped. (default: 1024)</li> <li><b>vnet_hdr_support</b> (<b>boolean</b>, <i>optional</i>) -- if true, vnet header support is enabled (default: false)</li>
</ul>
<dl> 
<dt><b>Object CryptodevBackendProperties (Since: 2.8)</b></dt> 
<dd>Properties for cryptodev-backend and cryptodev-backend-builtin objects.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>queues</b> (<b>int</b>, <i>optional</i>) -- the number of queues for the cryptodev backend. Ignored for cryptodev-backend and must be 1 for cryptodev-backend-builtin. (default: 1)</li> <li><b>throttle-bps</b> (<b>int</b>, <i>optional</i>) -- limit total bytes per second (Since 8.0)</li> <li><b>throttle-ops</b> (<b>int</b>, <i>optional</i>) -- limit total operations per second (Since 8.0)</li>
</ul>
<dl> 
<dt><b>Object CryptodevVhostUserProperties (Since: 2.12)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_VHOST_CRYPTO</b> <p>Properties for cryptodev-vhost-user objects.</p> </dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>chardev</b> (<b>string</b>) -- the name of a Unix domain socket character device that connects to the vhost-user server</li> <li>The members of <b>CryptodevBackendProperties</b>.</li>
</ul>
<dl> 
<dt><b>Object DBusVMStateProperties (Since: 5.0)</b></dt> 
<dd>Properties for dbus-vmstate objects.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>addr</b> (<b>string</b>) -- the name of the DBus bus to connect to</li> <li><b>id-list</b> (<b>string</b>, <i>optional</i>) -- a comma separated list of DBus IDs of helpers whose data should be included in the VM state on migration</li>
</ul>
<dl> 
<dt><b>Enum NetfilterInsert (Since: 5.0)</b></dt> 
<dd>Indicates where to insert a netfilter relative to a given other filter.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>before</b> -- insert before the specified filter</li> <li><b>behind</b> -- insert behind the specified filter</li>
</ul>
<dl> 
<dt><b>Object NetfilterProperties (Since: 2.5)</b></dt> 
<dd>Properties for objects of classes derived from netfilter.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>netdev</b> (<b>string</b>) -- id of the network device backend to filter</li> <li><b>queue</b> (<b>NetFilterDirection</b>, <i>optional</i>) -- indicates which queue(s) to filter (default: all)</li> <li><b>status</b> (<b>string</b>, <i>optional</i>) -- indicates whether the filter is enabled (&quot;on&quot;) or disabled (&quot;off&quot;) (default: &quot;on&quot;)</li> <li><b>position</b> (<b>string</b>, <i>optional</i>) -- specifies where the filter should be inserted in the filter list. &quot;head&quot; means the filter is inserted at the head of the filter list, before any existing filters. &quot;tail&quot; means the filter is inserted at the tail of the filter list, behind any existing filters (default). &quot;id=&lt;id&gt;&quot; means the filter is inserted before or behind the filter specified by &lt;id&gt;, depending on the <b>insert</b> property. (default: &quot;tail&quot;)</li> <li><b>insert</b> (<b>NetfilterInsert</b>, <i>optional</i>) -- where to insert the filter relative to the filter given in <b>position</b>. Ignored if <b>position</b> is &quot;head&quot; or &quot;tail&quot;. (default: behind)</li>
</ul>
<dl> 
<dt><b>Object FilterBufferProperties (Since: 2.5)</b></dt> 
<dd>Properties for filter-buffer objects.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>interval</b> (<b>int</b>) -- a non-zero interval in microseconds. All packets arriving in the given interval are delayed until the end of the interval.</li> <li>The members of <b>NetfilterProperties</b>.</li>
</ul>
<dl> 
<dt><b>Object FilterDumpProperties (Since: 2.5)</b></dt> 
<dd>Properties for filter-dump objects.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>file</b> (<b>string</b>) -- the filename where the dumped packets should be stored</li> <li><b>maxlen</b> (<b>int</b>, <i>optional</i>) -- maximum number of bytes in a packet that are stored (default: 65536)</li> <li>The members of <b>NetfilterProperties</b>.</li>
</ul>
<dl> 
<dt><b>Object FilterMirrorProperties (Since: 2.6)</b></dt> 
<dd>Properties for filter-mirror objects.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>outdev</b> (<b>string</b>) -- the name of a character device backend to which all incoming packets are mirrored</li> <li><b>vnet_hdr_support</b> (<b>boolean</b>, <i>optional</i>) -- if true, vnet header support is enabled (default: false)</li> <li>The members of <b>NetfilterProperties</b>.</li>
</ul>
<dl> 
<dt><b>Object FilterRedirectorProperties (Since: 2.6)</b></dt> 
<dd>Properties for filter-redirector objects. <p>At least one of <b>indev</b> or <b>outdev</b> must be present. If both are present, they must not refer to the same character device backend.</p> </dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>indev</b> (<b>string</b>, <i>optional</i>) -- the name of a character device backend from which packets are received and redirected to the filtered network device</li> <li><b>outdev</b> (<b>string</b>, <i>optional</i>) -- the name of a character device backend to which all incoming packets are redirected</li> <li><b>vnet_hdr_support</b> (<b>boolean</b>, <i>optional</i>) -- if true, vnet header support is enabled (default: false)</li> <li>The members of <b>NetfilterProperties</b>.</li>
</ul>
<dl> 
<dt><b>Object FilterRewriterProperties (Since: 2.8)</b></dt> 
<dd>Properties for filter-rewriter objects.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>vnet_hdr_support</b> (<b>boolean</b>, <i>optional</i>) -- if true, vnet header support is enabled (default: false)</li> <li>The members of <b>NetfilterProperties</b>.</li>
</ul>
<dl> 
<dt><b>Object InputBarrierProperties (Since: 4.2)</b></dt> 
<dd>Properties for input-barrier objects.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>name</b> (<b>string</b>) -- the screen name as declared in the screens section of barrier.conf</li> <li><b>server</b> (<b>string</b>, <i>optional</i>) -- hostname of the Barrier server (default: &quot;localhost&quot;)</li> <li><b>port</b> (<b>string</b>, <i>optional</i>) -- TCP port of the Barrier server (default: &quot;24800&quot;)</li> <li><b>x-origin</b> (<b>string</b>, <i>optional</i>) -- x coordinate of the leftmost pixel on the guest screen (default: &quot;0&quot;)</li> <li><b>y-origin</b> (<b>string</b>, <i>optional</i>) -- y coordinate of the topmost pixel on the guest screen (default: &quot;0&quot;)</li> <li><b>width</b> (<b>string</b>, <i>optional</i>) -- the width of secondary screen in pixels (default: &quot;1920&quot;)</li> <li><b>height</b> (<b>string</b>, <i>optional</i>) -- the height of secondary screen in pixels (default: &quot;1080&quot;)</li>
</ul>
<dl> 
<dt><b>Object InputLinuxProperties (Since: 2.6)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_LINUX</b> <p>Properties for input-linux objects.</p> </dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>evdev</b> (<b>string</b>) -- the path of the host evdev device to use</li> <li><b>grab_all</b> (<b>boolean</b>, <i>optional</i>) -- if true, grab is toggled for all devices (e.g. both keyboard and mouse) instead of just one device (default: false)</li> <li><b>repeat</b> (<b>boolean</b>, <i>optional</i>) -- enables auto-repeat events (default: false)</li> <li><b>grab-toggle</b> (<b>GrabToggleKeys</b>, <i>optional</i>) -- the key or key combination that toggles device grab (default: ctrl-ctrl)</li>
</ul>
<dl> 
<dt><b>Object EventLoopBaseProperties (Since: 7.1)</b></dt> 
<dd>Common properties for event loops</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>aio-max-batch</b> (<b>int</b>, <i>optional</i>) -- maximum number of requests in a batch for the AIO engine, 0 means that the engine will use its default. (default: 0)</li> <li><b>thread-pool-min</b> (<b>int</b>, <i>optional</i>) -- minimum number of threads reserved in the thread pool (default:0)</li> <li><b>thread-pool-max</b> (<b>int</b>, <i>optional</i>) -- maximum number of threads the thread pool can contain (default:64)</li>
</ul>
<dl> 
<dt><b>Object IothreadProperties (Since: 2.0)</b></dt> 
<dd>Properties for iothread objects.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>poll-max-ns</b> (<b>int</b>, <i>optional</i>) -- the maximum number of nanoseconds to busy wait for events. 0 means polling is disabled (default: 32768 on POSIX hosts, 0 otherwise)</li> <li><b>poll-grow</b> (<b>int</b>, <i>optional</i>) -- the multiplier used to increase the polling time when the algorithm detects it is missing events due to not polling long enough. 0 selects a default behaviour (default: 0)</li> <li><b>poll-shrink</b> (<b>int</b>, <i>optional</i>) -- the divisor used to decrease the polling time when the algorithm detects it is spending too long polling without encountering events. 0 selects a default behaviour (default: 0)</li> <li>The members of <b>EventLoopBaseProperties</b>.</li>
</ul>
<p>The <b>aio-max-batch</b> option is available since 6.1.</p><dl> 
<dt><b>Object MainLoopProperties (Since: 7.1)</b></dt> 
<dd>Properties for the main-loop object.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>The members of <b>EventLoopBaseProperties</b>.</dd>
</dl>
<dl> 
<dt><b>Object MemoryBackendProperties (Since: 2.1)</b></dt> 
<dd>Properties for objects of classes derived from memory-backend.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>merge</b> (<b>boolean</b>, <i>optional</i>) -- if true, mark the memory as mergeable (default depends on the machine type)</li> <li><b>dump</b> (<b>boolean</b>, <i>optional</i>) -- if true, include the memory in core dumps (default depends on the machine type)</li> <li><b>host-nodes</b> (<b>[</b><b>int</b><b>]</b>, <i>optional</i>) -- the list of NUMA host nodes to bind the memory to</li> <li><b>policy</b> (<b>HostMemPolicy</b>, <i>optional</i>) -- the NUMA policy (default: 'default')</li> <li><b>prealloc</b> (<b>boolean</b>, <i>optional</i>) -- if true, preallocate memory (default: false)</li> <li><b>prealloc-threads</b> (<b>int</b>, <i>optional</i>) -- number of CPU threads to use for prealloc (default: 1)</li> <li><b>prealloc-context</b> (<b>string</b>, <i>optional</i>) -- thread context to use for creation of preallocation threads (default: none) (since 7.2)</li> <li><b>share</b> (<b>boolean</b>, <i>optional</i>) -- if false, the memory is private to QEMU; if true, it is shared (default false for backends memory-backend-file and memory-backend-ram, true for backends memory-backend-epc, memory-backend-memfd, and memory-backend-shm)</li> <li><b>reserve</b> (<b>boolean</b>, <i>optional</i>) -- if true, reserve swap space (or huge pages) if applicable (default: true) (since 6.1)</li> <li><b>size</b> (<b>int</b>) -- size of the memory region in bytes</li> <li><b>x-use-canonical-path-for-ramblock-id</b> (<b>boolean</b>, <i>optional</i>) -- if true, the canonical path is used for ramblock-id. Disable this for 4.0 machine types or older to allow migration with newer QEMU versions. (default: false generally, but true for machine types &lt;= 4.0)</li>
</ul>
<p><b>Note:</b></p> <p>prealloc=true and reserve=false cannot be set at the same time. With reserve=true, the behavior depends on the operating system: for example, Linux will not reserve swap space for shared file mappings -- &quot;not applicable&quot;. In contrast, reserve=false will bail out if it cannot be configured accordingly.</p><dl> 
<dt><b>Object MemoryBackendFileProperties (Since: 2.1)</b></dt> 
<dd>Properties for memory-backend-file objects.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>align</b> (<b>int</b>, <i>optional</i>) -- the base address alignment when QEMU <a href="/docs/linux/man/2-mmap/">mmap</a>(2)s <b>mem-path</b>. Some backend stores specified by <b>mem-path</b> require an alignment different than the default one used by QEMU, e.g. the device DAX /dev/dax0.0 requires 2M alignment rather than 4K. In such cases, users can specify the required alignment via this option. 0 selects a default alignment (currently the page size). (default: 0)</li> <li><b>offset</b> (<b>int</b>, <i>optional</i>) -- the offset into the target file that the region starts at. You can use this option to back multiple regions with a single file. Must be a multiple of the page size. (default: 0) (since 8.1)</li> <li><b>discard-data</b> (<b>boolean</b>, <i>optional</i>) -- if true, the file contents can be destroyed when QEMU exits, to avoid unnecessarily flushing data to the backing file. Note that <b>discard-data</b> is only an optimization, and QEMU might not discard file contents if it aborts unexpectedly or is terminated using SIGKILL. (default: false)</li> <li><b>mem-path</b> (<b>string</b>) -- the path to either a shared memory or huge page filesystem mount</li> <li><b>pmem</b> (<b>boolean</b>, <i>optional</i>) -- specifies whether the backing file specified by <b>mem-path</b> is in host persistent memory that can be accessed using the SNIA NVM programming model (e.g. Intel NVDIMM).</li> <li><b>readonly</b> (<b>boolean</b>, <i>optional</i>) -- if true, the backing file is opened read-only; if false, it is opened read-write. (default: false)</li> <li><b>rom</b> (<b>OnOffAuto</b>, <i>optional</i>) -- whether to create Read Only Memory (ROM) that cannot be modified by the VM. Any write attempts to such ROM will be denied. Most use cases want writable RAM instead of ROM. However, selected use cases, like R/O NVDIMMs, can benefit from ROM. If set to 'on', create ROM; if set to 'off', create writable RAM; if set to 'auto', the value of the <b>readonly</b> property is used. This property is primarily helpful when we want to have proper RAM in configurations that would traditionally create ROM before this property was introduced: VM templating, where we want to open a file readonly (<b>readonly</b> set to true) and mark the memory to be private for QEMU (<b>share</b> set to false). For this use case, we need writable RAM instead of ROM, and want to set this property to 'off'. (default: auto, since 8.2)</li> <li>The members of <b>MemoryBackendProperties</b>.</li>
</ul>
<dl> 
<dt><b>Object MemoryBackendMemfdProperties (Since: 2.12)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_LINUX</b> <p>Properties for memory-backend-memfd objects.</p> </dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>hugetlb</b> (<b>boolean</b>, <i>optional</i>) -- if true, the file to be created resides in the hugetlbfs filesystem (default: false)</li> <li><b>hugetlbsize</b> (<b>int</b>, <i>optional</i>) -- the hugetlb page size on systems that support multiple hugetlb page sizes (it must be a power of 2 value supported by the system). 0 selects a default page size. This option is ignored if <b>hugetlb</b> is false. (default: 0)</li> <li><b>seal</b> (<b>boolean</b>, <i>optional</i>) -- if true, create a sealed-file, which will block further resizing of the memory (default: true)</li> <li>The members of <b>MemoryBackendProperties</b>.</li>
</ul>
<dl> 
<dt><b>Object MemoryBackendShmProperties (Since: 9.1)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_POSIX</b> <p>Properties for memory-backend-shm objects.</p> <p>This memory backend supports only shared memory, which is the default.</p> </dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>The members of <b>MemoryBackendProperties</b>.</dd>
</dl>
<dl> 
<dt><b>Object MemoryBackendEpcProperties (Since: 6.2)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_LINUX</b> <p>Properties for memory-backend-epc objects.</p> <p>The <b>merge</b> boolean option is false by default with epc</p> <p>The <b>dump</b> boolean option is false by default with epc</p> </dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>The members of <b>MemoryBackendProperties</b>.</dd>
</dl>
<dl> 
<dt><b>Object PrManagerHelperProperties (Since: 2.11)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_LINUX</b> <p>Properties for pr-manager-helper objects.</p> </dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>path</b> (<b>string</b>) -- the path to a Unix domain socket for connecting to the external helper</dd>
</dl>
<dl> 
<dt><b>Object QtestProperties (Since: 6.0)</b></dt> 
<dd>Properties for qtest objects.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>chardev</b> (<b>string</b>) -- the chardev to be used to receive qtest commands on.</li> <li><b>log</b> (<b>string</b>, <i>optional</i>) -- the path to a log file</li>
</ul>
<dl> 
<dt><b>Object RemoteObjectProperties (Since: 6.0)</b></dt> 
<dd>Properties for x-remote-object objects.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>fd</b> (<b>string</b>) -- file descriptor name previously passed via <b>getfd</b> command</li> <li><b>devid</b> (<b>string</b>) -- the id of the device to be associated with the file descriptor</li>
</ul>
<dl> 
<dt><b>Object VfioUserServerProperties (Since: 7.1)</b></dt> 
<dd>Properties for x-vfio-user-server objects.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>socket</b> (<b>SocketAddress</b>) -- socket to be used by the libvfio-user library</li> <li><b>device</b> (<b>string</b>) -- the ID of the device to be emulated at the server</li>
</ul>
<dl> 
<dt><b>Object IOMMUFDProperties (Since: 9.0)</b></dt> 
<dd>Properties for iommufd objects.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>fd</b> (<b>string</b>, <i>optional</i>) -- file descriptor name previously passed via <b>getfd</b> command, which represents a pre-opened /dev/iommu. This allows the iommufd object to be shared across several subsystems (VFIO, VDPA, ...), and the file descriptor to be shared with other process, e.g. DPDK. (default: QEMU opens /dev/iommu by itself)</dd>
</dl>
<dl> 
<dt><b>Object AcpiGenericInitiatorProperties (Since: 9.0)</b></dt> 
<dd>Properties for acpi-generic-initiator objects.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>pci-dev</b> (<b>string</b>) -- PCI device ID to be associated with the node</li> <li><b>node</b> (<b>int</b>) -- NUMA node associated with the PCI device</li>
</ul>
<dl> 
<dt><b>Object AcpiGenericPortProperties (Since: 9.2)</b></dt> 
<dd>Properties for acpi-generic-port objects.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>pci-bus</b> (<b>string</b>) -- QOM path of the PCI bus of the hostbridge associated with this SRAT Generic Port Affinity Structure. This is the same as the bus parameter for the root ports attached to this host bridge. The resulting SRAT Generic Port Affinity Structure will refer to the ACPI object in DSDT that represents the host bridge (e.g. ACPI0016 for CXL host bridges). See ACPI 6.5 Section 5.2.16.7 for more information.</li> <li><b>node</b> (<b>int</b>) -- Similar to a NUMA node ID, but instead of providing a reference point used for defining NUMA distances and access characteristics to memory or from an initiator (e.g. CPU), this node defines the boundary point between non-discoverable system buses which must be described by firmware, and a discoverable bus. NUMA distances and access characteristics are defined to and from that point. For system software to establish full initiator to target characteristics this information must be combined with information retrieved from the discoverable part of the path. An example would use CDAT (see UEFI.org) information read from devices and switches in conjunction with link characteristics read from PCIe Configuration space. To get the full path latency from CPU to CXL attached DRAM CXL device: Add the latency from CPU to Generic Port (from HMAT indexed via the node ID in this SRAT structure) to that for CXL bus links, the latency across intermediate switches and from the EP port to the actual memory. Bandwidth is more complex as there may be interleaving across multiple devices and shared links in the path.</li>
</ul>
<dl> 
<dt><b>Object RngProperties (Since: 1.3)</b></dt> 
<dd>Properties for objects of classes derived from rng.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>opened</b> (<b>boolean</b>, <i>optional</i>) -- if true, the device is opened immediately when applying this option and will probably fail when processing the next option. Don't use; only provided for compatibility. (default: false)</dd>
</dl>
<dl> 
<dt><b>Features</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>deprecated</b> -- Member <b>opened</b> is deprecated. Setting true doesn't make sense, and false is already the default.</dd>
</dl>
<dl> 
<dt><b>Object RngEgdProperties (Since: 1.3)</b></dt> 
<dd>Properties for rng-egd objects.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>chardev</b> (<b>string</b>) -- the name of a character device backend that provides the connection to the RNG daemon</li> <li>The members of <b>RngProperties</b>.</li>
</ul>
<dl> 
<dt><b>Object RngRandomProperties (Since: 1.3)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_POSIX</b> <p>Properties for rng-random objects.</p> </dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>filename</b> (<b>string</b>, <i>optional</i>) -- the filename of the device on the host to obtain entropy from (default: &quot;/dev/urandom&quot;)</li> <li>The members of <b>RngProperties</b>.</li>
</ul>
<dl> 
<dt><b>Object IgvmCfgProperties (Since: 10.1)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_IGVM</b> <p>Properties common to objects that handle IGVM files.</p> </dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>file</b> (<b>string</b>) -- IGVM file to use to configure guest</dd>
</dl>
<dl> 
<dt><b>Object SevCommonProperties (Since: 9.1)</b></dt> 
<dd>Properties common to objects that are derivatives of sev-common.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>sev-device</b> (<b>string</b>, <i>optional</i>) -- SEV device to use (default: &quot;/dev/sev&quot;)</li> <li><b>cbitpos</b> (<b>int</b>, <i>optional</i>) -- C-bit location in page table entry (default: 0)</li> <li><b>reduced-phys-bits</b> (<b>int</b>) -- number of bits in physical addresses that become unavailable when SEV is enabled</li> <li><b>kernel-hashes</b> (<b>boolean</b>, <i>optional</i>) -- if true, add hashes of kernel/initrd/cmdline to a designated guest firmware page for measured boot with -kernel (default: false) (since 6.2)</li>
</ul>
<dl> 
<dt><b>Features</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>confidential-guest-reset</b> -- If present, the hypervisor supports confidential guest resets (since 11.0).</dd>
</dl>
<dl> 
<dt><b>Object SevGuestProperties (Since: 2.12)</b></dt> 
<dd>Properties for sev-guest objects.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>dh-cert-file</b> (<b>string</b>, <i>optional</i>) -- guest owners DH certificate (encoded with base64)</li> <li><b>session-file</b> (<b>string</b>, <i>optional</i>) -- guest owners session parameters (encoded with base64)</li> <li><b>policy</b> (<b>int</b>, <i>optional</i>) -- SEV policy value (default: 0x1)</li> <li><b>handle</b> (<b>int</b>, <i>optional</i>) -- SEV firmware handle (default: 0)</li> <li><b>legacy-vm-type</b> (<b>OnOffAuto</b>, <i>optional</i>) -- Use legacy KVM_SEV_INIT KVM interface for creating the VM. The newer KVM_SEV_INIT2 interface, from Linux &gt;= 6.10, syncs additional vCPU state when initializing the VMSA structures, which will result in a different guest measurement. Set this to 'on' to force compatibility with older QEMU or kernel versions that rely on legacy KVM_SEV_INIT behavior. 'auto' will behave identically to 'on', but will automatically switch to using KVM_SEV_INIT2 if the user specifies any additional options that require it. If set to 'off', QEMU will require KVM_SEV_INIT2 unconditionally. (default: off) (since 9.1)</li> <li>The members of <b>SevCommonProperties</b>.</li>
</ul>
<dl> 
<dt><b>Object SevSnpGuestProperties (Since: 9.1)</b></dt> 
<dd>Properties for sev-snp-guest objects. Most of these are direct arguments for the KVM_SNP_* interfaces documented in the Linux kernel source under Documentation/arch/x86/amd-memory-encryption.rst, which are in turn closely coupled with the SNP_INIT/SNP_LAUNCH_* firmware commands documented in the SEV-SNP Firmware ABI Specification (Rev 0.9). <p>More usage information is also available in the QEMU source tree under docs/amd-memory-encryption.</p> </dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>policy</b> (<b>int</b>, <i>optional</i>) -- the 'POLICY' parameter to the SNP_LAUNCH_START command, as defined in the SEV-SNP firmware ABI (default: 0x30000)</li> <li><b>guest-visible-workarounds</b> (<b>string</b>, <i>optional</i>) -- 16-byte, base64-encoded blob to report hypervisor-defined workarounds, corresponding to the 'GOSVW' parameter of the SNP_LAUNCH_START command defined in the SEV-SNP firmware ABI (default: all-zero)</li> <li><b>id-block</b> (<b>string</b>, <i>optional</i>) -- 96-byte, base64-encoded blob to provide the 'ID Block' structure for the SNP_LAUNCH_FINISH command defined in the SEV-SNP firmware ABI (default: all-zero)</li> <li><b>id-auth</b> (<b>string</b>, <i>optional</i>) -- 4096-byte, base64-encoded blob to provide the 'ID Authentication Information Structure' for the SNP_LAUNCH_FINISH command defined in the SEV-SNP firmware ABI (default: all-zero)</li> <li><b>author-key-enabled</b> (<b>boolean</b>, <i>optional</i>) -- true if 'id-auth' blob contains the 'AUTHOR_KEY' field defined SEV-SNP firmware ABI (default: false)</li> <li><b>host-data</b> (<b>string</b>, <i>optional</i>) -- 32-byte, base64-encoded, user-defined blob to provide to the guest, as documented for the 'HOST_DATA' parameter of the SNP_LAUNCH_FINISH command in the SEV-SNP firmware ABI (default: all-zero)</li> <li><b>vcek-disabled</b> (<b>boolean</b>, <i>optional</i>) -- Guests are by default allowed to choose between VLEK (Versioned Loaded Endorsement Key) or VCEK (Versioned Chip Endorsement Key) when requesting attestation reports from firmware. Set this to true to disable the use of VCEK. (default: false) (since: 9.1)</li> <li>The members of <b>SevCommonProperties</b>.</li>
</ul>
<dl> 
<dt><b>Object TdxGuestProperties (Since: 10.1)</b></dt> 
<dd>Properties for tdx-guest objects.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>attributes</b> (<b>int</b>, <i>optional</i>) -- The 'attributes' of a TD guest that is passed to KVM_TDX_INIT_VM</li> <li><b>sept-ve-disable</b> (<b>boolean</b>, <i>optional</i>) -- toggle bit 28 of TD attributes to control disabling of EPT violation conversion to #VE on guest TD access of PENDING pages. Some guest OS (e.g., Linux TD guest) may require this to be set, otherwise they refuse to boot.</li> <li><b>mrconfigid</b> (<b>string</b>, <i>optional</i>) -- ID for non-owner-defined configuration of the guest TD, e.g., run-time or OS configuration (base64 encoded SHA384 digest). Defaults to all zeros.</li> <li><b>mrowner</b> (<b>string</b>, <i>optional</i>) -- ID for the guest TD’s owner (base64 encoded SHA384 digest). Defaults to all zeros.</li> <li><b>mrownerconfig</b> (<b>string</b>, <i>optional</i>) -- ID for owner-defined configuration of the guest TD, e.g., specific to the workload rather than the run-time or OS (base64 encoded SHA384 digest). Defaults to all zeros.</li> <li><b>quote-generation-socket</b> (<b>SocketAddress</b>, <i>optional</i>) -- socket address for Quote Generation Service (QGS). QGS is a daemon running on the host. Without it, the guest will not be able to get a TD quote for attestation.</li>
</ul>
<dl> 
<dt><b>Features</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>confidential-guest-reset</b> -- If present, the hypervisor supports confidential guest resets (since 11.0).</dd>
</dl>
<dl> 
<dt><b>Object ThreadContextProperties (Since: 7.2)</b></dt> 
<dd>Properties for thread context objects.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>cpu-affinity</b> (<b>[</b><b>int</b><b>]</b>, <i>optional</i>) -- the list of host CPU numbers used as CPU affinity for all threads created in the thread context (default: QEMU main thread CPU affinity)</li> <li><b>node-affinity</b> (<b>[</b><b>int</b><b>]</b>, <i>optional</i>) -- the list of host node numbers that will be resolved to a list of host CPU numbers used as CPU affinity. This is a shortcut for specifying the list of host CPU numbers belonging to the host nodes manually by setting <b>cpu-affinity</b>. (default: QEMU main thread affinity)</li>
</ul>
<dl> 
<dt><b>Enum ObjectType (Since: 6.0)</b></dt> 

</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>acpi-generic-initiator</b> -- Not documented</li> <li><b>acpi-generic-port</b> -- Not documented</li> <li><b>authz-list</b> -- Not documented</li> <li><b>authz-listfile</b> -- Not documented</li> <li><b>authz-pam</b> -- Not documented</li> <li><b>authz-simple</b> -- Not documented</li> <li><b>can-bus</b> -- Not documented</li> <li><b>can-host-socketcan</b> -- Not documented</li> <li><b>colo-compare</b> -- Not documented</li> <li><b>cryptodev-backend</b> -- Not documented</li> <li><b>cryptodev-backend-builtin</b> -- Not documented</li> <li><b>cryptodev-backend-lkcf</b> -- Not documented</li> <li><b>cryptodev-vhost-user</b> -- Not documented</li> <li><b>dbus-vmstate</b> -- Not documented</li> <li><b>filter-buffer</b> -- Not documented</li> <li><b>filter-dump</b> -- Not documented</li> <li><b>filter-mirror</b> -- Not documented</li> <li><b>filter-redirector</b> -- Not documented</li> <li><b>filter-replay</b> -- Not documented</li> <li><b>filter-rewriter</b> -- Not documented</li> <li><b>igvm-cfg</b> -- Not documented</li> <li><b>input-barrier</b> -- Not documented</li> <li><b>input-linux</b> -- Not documented</li> <li><b>iommufd</b> -- Not documented</li> <li><b>iothread</b> -- Not documented</li> <li><b>main-loop</b> -- Not documented</li> <li><b>memory-backend-epc</b> -- Not documented</li> <li><b>memory-backend-file</b> -- Not documented</li> <li><b>memory-backend-memfd</b> -- Not documented</li> <li><b>memory-backend-ram</b> -- Not documented</li> <li><b>memory-backend-shm</b> -- Not documented</li> <li><b>pef-guest</b> -- Not documented</li> <li><b>pr-manager-helper</b> -- Not documented</li> <li><b>qtest</b> -- Not documented</li> <li><b>rng-builtin</b> -- Not documented</li> <li><b>rng-egd</b> -- Not documented</li> <li><b>rng-random</b> -- Not documented</li> <li><b>secret</b> -- Not documented</li> <li><b>secret_keyring</b> -- Not documented</li> <li><b>sev-guest</b> -- Not documented</li> <li><b>sev-snp-guest</b> -- Not documented</li> <li><b>thread-context</b> -- Not documented</li> <li><b>s390-pv-guest</b> -- Not documented</li> <li><b>tdx-guest</b> -- Not documented</li> <li><b>throttle-group</b> -- Not documented</li> <li><b>tls-creds-anon</b> -- Not documented</li> <li><b>tls-creds-psk</b> -- Not documented</li> <li><b>tls-creds-x509</b> -- Not documented</li> <li><b>tls-cipher-suites</b> -- Not documented</li> <li><b>x-remote-object</b> -- Not documented</li> <li><b>x-vfio-user-server</b> -- Not documented</li>
</ul>
<dl> 
<dt><b>Features</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>unstable</b> -- Members <b>x-remote-object</b> and <b>x-vfio-user-server</b> are experimental.</dd>
</dl>
<dl> 
<dt><b>Object ObjectOptions (Since: 6.0)</b></dt> 
<dd>Describes the options of a user creatable QOM object.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>qom-type</b> (<b>ObjectType</b>) -- the class name for the object to be created</li> <li><b>id</b> (<b>string</b>) -- the name of the new object</li> <li>When <b>qom-type</b> is <b>acpi-generic-initiator</b>: The members of <b>AcpiGenericInitiatorProperties</b>.</li> <li>When <b>qom-type</b> is <b>acpi-generic-port</b>: The members of <b>AcpiGenericPortProperties</b>.</li> <li>When <b>qom-type</b> is <b>authz-list</b>: The members of <b>AuthZListProperties</b>.</li> <li>When <b>qom-type</b> is <b>authz-listfile</b>: The members of <b>AuthZListFileProperties</b>.</li> <li>When <b>qom-type</b> is <b>authz-pam</b>: The members of <b>AuthZPAMProperties</b>.</li> <li>When <b>qom-type</b> is <b>authz-simple</b>: The members of <b>AuthZSimpleProperties</b>.</li> <li>When <b>qom-type</b> is <b>can-host-socketcan</b>: The members of <b>CanHostSocketcanProperties</b>.</li> <li>When <b>qom-type</b> is <b>colo-compare</b>: The members of <b>ColoCompareProperties</b>.</li> <li>When <b>qom-type</b> is <b>cryptodev-backend</b>: The members of <b>CryptodevBackendProperties</b>.</li> <li>When <b>qom-type</b> is <b>cryptodev-backend-builtin</b>: The members of <b>CryptodevBackendProperties</b>.</li> <li>When <b>qom-type</b> is <b>cryptodev-backend-lkcf</b>: The members of <b>CryptodevBackendProperties</b>.</li> <li>When <b>qom-type</b> is <b>cryptodev-vhost-user</b>: The members of <b>CryptodevVhostUserProperties</b>.</li> <li>When <b>qom-type</b> is <b>dbus-vmstate</b>: The members of <b>DBusVMStateProperties</b>.</li> <li>When <b>qom-type</b> is <b>filter-buffer</b>: The members of <b>FilterBufferProperties</b>.</li> <li>When <b>qom-type</b> is <b>filter-dump</b>: The members of <b>FilterDumpProperties</b>.</li> <li>When <b>qom-type</b> is <b>filter-mirror</b>: The members of <b>FilterMirrorProperties</b>.</li> <li>When <b>qom-type</b> is <b>filter-redirector</b>: The members of <b>FilterRedirectorProperties</b>.</li> <li>When <b>qom-type</b> is <b>filter-replay</b>: The members of <b>NetfilterProperties</b>.</li> <li>When <b>qom-type</b> is <b>filter-rewriter</b>: The members of <b>FilterRewriterProperties</b>.</li> <li>When <b>qom-type</b> is <b>igvm-cfg</b>: The members of <b>IgvmCfgProperties</b>.</li> <li>When <b>qom-type</b> is <b>input-barrier</b>: The members of <b>InputBarrierProperties</b>.</li> <li>When <b>qom-type</b> is <b>input-linux</b>: The members of <b>InputLinuxProperties</b>.</li> <li>When <b>qom-type</b> is <b>iommufd</b>: The members of <b>IOMMUFDProperties</b>.</li> <li>When <b>qom-type</b> is <b>iothread</b>: The members of <b>IothreadProperties</b>.</li> <li>When <b>qom-type</b> is <b>main-loop</b>: The members of <b>MainLoopProperties</b>.</li> <li>When <b>qom-type</b> is <b>memory-backend-epc</b>: The members of <b>MemoryBackendEpcProperties</b>.</li> <li>When <b>qom-type</b> is <b>memory-backend-file</b>: The members of <b>MemoryBackendFileProperties</b>.</li> <li>When <b>qom-type</b> is <b>memory-backend-memfd</b>: The members of <b>MemoryBackendMemfdProperties</b>.</li> <li>When <b>qom-type</b> is <b>memory-backend-ram</b>: The members of <b>MemoryBackendProperties</b>.</li> <li>When <b>qom-type</b> is <b>memory-backend-shm</b>: The members of <b>MemoryBackendShmProperties</b>.</li> <li>When <b>qom-type</b> is <b>pr-manager-helper</b>: The members of <b>PrManagerHelperProperties</b>.</li> <li>When <b>qom-type</b> is <b>qtest</b>: The members of <b>QtestProperties</b>.</li> <li>When <b>qom-type</b> is <b>rng-builtin</b>: The members of <b>RngProperties</b>.</li> <li>When <b>qom-type</b> is <b>rng-egd</b>: The members of <b>RngEgdProperties</b>.</li> <li>When <b>qom-type</b> is <b>rng-random</b>: The members of <b>RngRandomProperties</b>.</li> <li>When <b>qom-type</b> is <b>secret</b>: The members of <b>SecretProperties</b>.</li> <li>When <b>qom-type</b> is <b>secret_keyring</b>: The members of <b>SecretKeyringProperties</b>.</li> <li>When <b>qom-type</b> is <b>sev-guest</b>: The members of <b>SevGuestProperties</b>.</li> <li>When <b>qom-type</b> is <b>sev-snp-guest</b>: The members of <b>SevSnpGuestProperties</b>.</li> <li>When <b>qom-type</b> is <b>tdx-guest</b>: The members of <b>TdxGuestProperties</b>.</li> <li>When <b>qom-type</b> is <b>thread-context</b>: The members of <b>ThreadContextProperties</b>.</li> <li>When <b>qom-type</b> is <b>throttle-group</b>: The members of <b>ThrottleGroupProperties</b>.</li> <li>When <b>qom-type</b> is <b>tls-creds-anon</b>: The members of <b>TlsCredsAnonProperties</b>.</li> <li>When <b>qom-type</b> is <b>tls-creds-psk</b>: The members of <b>TlsCredsPskProperties</b>.</li> <li>When <b>qom-type</b> is <b>tls-creds-x509</b>: The members of <b>TlsCredsX509Properties</b>.</li> <li>When <b>qom-type</b> is <b>tls-cipher-suites</b>: The members of <b>TlsCredsProperties</b>.</li> <li>When <b>qom-type</b> is <b>x-remote-object</b>: The members of <b>RemoteObjectProperties</b>.</li> <li>When <b>qom-type</b> is <b>x-vfio-user-server</b>: The members of <b>VfioUserServerProperties</b>.</li>
</ul>
<dl> 
<dt><b>Command object-add (Since: 2.0)</b></dt> 
<dd>Create a QOM object.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>The members of <b>ObjectOptions</b>.</dd>
</dl>
<dl> 
<dt><b>Errors</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>If <b>qom-type</b> is not a valid class name</dd>
</dl>

 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;object-add&quot;,
     &quot;arguments&quot;: { &quot;qom-type&quot;: &quot;rng-random&quot;, &quot;id&quot;: &quot;rng1&quot;,
                    &quot;filename&quot;: &quot;/dev/hwrng&quot; } }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Command object-del (Since: 2.0)</b></dt> 
<dd>Remove a QOM object.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>id</b> (<b>string</b>) -- the name of the QOM object to remove</dd>
</dl>
<dl> 
<dt><b>Errors</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>If <b>id</b> is not a valid id for a QOM object</dd>
</dl>

 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;object-del&quot;, &quot;arguments&quot;: { &quot;id&quot;: &quot;rng1&quot; } }
&lt;- { &quot;return&quot;: {} }
</pre>
<h2>Copyright</h2>
<p>2026, The QEMU Project Developers</p>
