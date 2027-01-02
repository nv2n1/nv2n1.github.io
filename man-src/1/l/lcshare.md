---
title: "lcshare(1)"
name: "lcshare"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lcshare/"
description: "lcsync – IPv6 multicast file sync tool"
---

<p>lcsync – IPv6 multicast file sync tool</p> <h2>SYNOPSIS</h2>
<pre><code>Serve a a single file:
    lcshare [OPTION...] FILENAME
Serve all files below a directory:
    lcshare [OPTION...] DIRECTORY
Sync remote file(s) with local:
    lcsync [OPTION...] REMOTEFILENAME LOCALFILENAME
Sync two local files (Path required. Can be ./):
    lcsync ./LOCALFILE1 ./LOCALFILE2</code></pre><h2>DESCRIPTION</h2>
<p>lcsync is a pair of tools to sync files over IPv6 multicast or the local filesystem. It splits the file into blocks, hashes them, and compares them in order to efficiently transfer a minimal amount of data.</p>
<p><b>lcshare</b> is the server-side component which indexes files and listens for MLD multicast group joins and sends the file and directory block data.</p>
<p><b>lcsync</b> is the client-side component which joins multicast groups to receive files and directories.</p>

<p>lcshare (server) Options:</p>
<dl> 
<dt><b>--loopback</b></dt> 
<dd>enable multicast loopback (sending host will receive sent data)  </dd>
</dl>
<p>lcsync (client) Options:</p>
<dl> 
<dt><b>-a</b>, <b>--archive</b></dt> 
<dd>set archive options [-g -o -p -r -t]</dd> 
<dt><b>-n</b>, <b>--dry-run</b></dt> 
<dd>don't copy any data</dd> 
<dt><b>-g</b>, <b>--group</b></dt> 
<dd>set group on destination</dd> 
<dt><b>-o</b>, <b>--owner</b></dt> 
<dd>set owner on destination</dd> 
<dt><b>-p</b>, <b>--perms</b></dt> 
<dd>set permissions on destination</dd> 
<dt><b>--remote</b></dt> 
<dd>source path is remote</dd> 
<dt><b>-t</b>, <b>--times</b></dt> 
<dd>set modification times on destination  </dd>
</dl>
<p>General Options:</p>
<dl> 
<dt><b>-b</b>, <b>--batch</b></dt> 
<dd>Batch mode. No prompting. NB: if you do not specify a keyfile for encryption, encryption will be disabled.</dd> 
<dt><b>--bwlimit INTEGER</b></dt> 
<dd>Set send rate limit (bps). An SI prefix of T, G, M or K may be added (eg. --bwlimit 10M)</dd> 
<dt><b>--hex</b></dt> 
<dd>print file hashes in hex</dd> 
<dt><b>-i</b>, <b>--interface</b> INTERFACE</dt> 
<dd>Set network interface to use (default: all)</dd> 
<dt><b>--keyfile keyfile</b></dt> 
<dd>Read symmetric key from <i>keyfile</i>, which must be the path to a file containing a 128 byte random key. This can be created with a command like:</dd>
</dl>
<p> <br/> dd if=/dev/random of=keyfile count=1 bs=128</p>
<dl> 
<dt><b>--loglevel INTEGER</b></dt> 
<dd>set loglevel</dd> 
<dt><b>-r</b>, <b>--recursive</b></dt> 
<dd>recurse into directories</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>shhh - we're hunting wabbits</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>increase verbosity</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>display version and exit</dd>
</dl>
<p>To sync remote files, each file is split into blocks and a merkle tree is built by hashing the blocks using BLAKE3. On the sending/server side, this tree is sent on Librecast Channel (IPv6 multicast group) that is formed from the hash of the filename. The receiver/client joins this channel, and receives the tree. If the client already has some data to compare, it builds a merkle tree of the destination file and uses this to quickly compare which blocks differ. It builds a bitmap with this information, and then joins the Channel(s) for the block(s) required which are sent by the server</p>
<p>Forward Error Correction (FEC) is enabled by default using RaptorQ (RFC 6330) from the Librecast LCRQ library.</p>
<p>Symmetric encryption is provided using the XSalsa20 stream cipher from libsodium with Poly1305 MAC authentication tags. A keyfile can be provided, or a key can be derived from a user-supplied password.</p>
<p>There is no unicast communication with the server. There are no requests sent, and the server can sit behind a firewall which is completely closed to inbound TCP and UDP traffic. Instead, the server listens on a raw socket for Multicast Listener Discovery (MLD2) reports. It compares any MLD multicast group JOINs against the index it built on startup and finds matches for file (tree) and blocks. In this way, the server only sends data when at least one client is subscribed. If more clients want to download the data, the server need take no further action. Thus, the load on the server does not change at all, regardless of whether there is one client or a billion.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>LCSYNC_PASSWORD</b></dt> 
<dd>the value of LCSYNC_PASSWORD will be used to derive the symmetric encryption key used for encryption and decryption.</dd>
</dl> <h2>BUGS</h2>
<p>If you find one, email <i>bugs@librecast.net</i></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-rsync/">rsync</a></b>(1), <b><a href="/docs/linux/man/7-ipv6/">ipv6</a></b>(7), <b>lcrq</b>(7)</p> <h2>AUTHOR</h2>
<p>lcsync was written by Brett Sheffield &lt;bacs@librecast.net&gt; and released under the terms of the GPL-2 or (at your option) GPL-3.</p>
<p><i>https://librecast.net/lcsync.html</i></p>
