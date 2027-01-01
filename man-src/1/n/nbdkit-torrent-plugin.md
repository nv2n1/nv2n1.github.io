---
title: "nbdkit-torrent-plugin(1)"
name: "nbdkit-torrent-plugin"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-torrent-plugin/"
description: "nbdkit-torrent-plugin – serve a BitTorrent file or magnet link over NBD"
---

<p>nbdkit-torrent-plugin – serve a BitTorrent file or magnet link over NBD</p> <h2>SYNOPSIS</h2>
<pre><code> nbdkit torrent FILE.torrent|'magnet:?xt=urn:...'
                [file=DISK.iso] [cache=DIR] ...</code></pre><h2>DESCRIPTION</h2>
<p>&quot;nbdkit-torrent-plugin&quot; is an <b>nbdkit</b>(1) plugin which lets you serve a single file from within a torrent read-only over NBD. The torrent to download can be a local <i>FILE.torrent</i> file, or a magnet link.</p>
<p>A single torrent contains a collection of files, and by default this plugin serves the largest file within the torrent. For operating system installers this is usually the large ISO file and ignores other small files like READMEs. You can also select a particular file by name to serve.</p>
<p>If you want to turn a file hosted on a web server into an NBD export use <b>nbdkit-curl-plugin</b>(1) instead. If you have a local ISO you can simply serve it using <b>nbdkit-file-plugin</b>(1). If you want to turn a local directory into an ISO use <b>nbdkit-iso-plugin</b>(1).</p> <h2>NOTES</h2>
<p>This plugin implements a full-featured BitTorrent client. BitTorrent clients form a peer-to-peer (p2p) network and upload the file to other clients as well as downloading.</p>
<p>By default the plugin will cache the downloaded torrent into $TMPDIR, potentially consuming a lot of disk space. See the &quot;cache=DIR&quot; parameter for how to control this.</p>
<p>By default the plugin will consume all available network bandwidth in both download and upload directions. To limit it, set &quot;download-rate-limit&quot; and &quot;upload-rate-limit&quot; appropriately.</p> <h2>EXAMPLES</h2> <h3>Boot the Fedora installer</h3>
<p>Choose the right URL from https://torrent.fedoraproject.org/:</p>

<pre> url=https://torrent.fedoraproject.org/torrents/Fedora-Server-dvd-x86_64-32.torrent
 wget $url
 nbdkit torrent Fedora-Server-*.torrent \
        --run 'qemu-system-x86_64 -m 2048 -cdrom &quot;$uri&quot; -boot d'
</pre> <h3>Boot the Debian installer</h3>
<p>Choose the right URL from https://www.debian.org/CD/torrent-cd/:</p>

<pre> url=https://cdimage.debian.org/debian-cd/current/amd64/bt-dvd/debian-10.4.0-amd64-DVD-1.iso.torrent
 wget $url
 nbdkit torrent debian-*.torrent \
        --run 'qemu-system-x86_64 -m 2048 -cdrom &quot;$uri&quot; -boot d'
</pre> <h2>PARAMETERS</h2>
<dl> 
<dt><b>cache=</b>DIR</dt> 
<dd>Set a directory which will be used to store the partially downloaded torrent between runs. <p>This parameter is optional. If <i>not</i> given then the plugin will create a randomly named temporary directory under $TMPDIR, and will attempt to ensure it is cleaned up on exit (thus unless you set &quot;cache&quot;, no state is saved between runs and the whole torrent must be downloaded each time).</p> </dd> 
<dt><b>connections-limit=</b>N</dt> 
<dd>Set limit on number of connections to other peers that this client will open (default 200).</dd> 
<dt><b>download-rate-limit=</b>BITS_PER_SEC</dt> 
<dd>Set the download rate limit in bits per second. Usual abbreviations can be used such as &quot;download-rate-limit=1M&quot; for 1 megabit per second. 0 means unlimited, which is the default.</dd> 
<dt><b>file=</b>DISK.iso</dt> 
<dd>Select the file from within the torrent to serve. <p>This parameter is optional. If not specified then the plugin searches the torrent for the largest file and serves that. This is usually the right thing to do for operating system installers and similar because it serves the large <i>.iso</i> file and ignores other files like READMEs.</p> <p>The parameter is actually a path relative to the root directory of the torrent, so if the torrent contains subdirectories you may need to use a path like &quot;file=SUBDIR/DISK&quot;. To list all the files within the torrent try running:</p>  <pre> $ nbdkit -fv torrent file.torrent
    </pre> <p>and examining the debug output. As an alternative you can use standard BitTorrent tools, eg:</p>  <pre> $ transmission-show file.torrent
    </pre> </dd> 
<dt><b>listen-interfaces=</b>IP_ADDRESS:PORT[,IP_ADDRESS:PORT[,...]]</dt> 
<dd>Listening ports that are opened for accepting incoming connections. The parameter is a comma-separated list of &quot;IP-address:port&quot;.</dd> 
<dt><b>outgoing-interfaces=</b>IP_ADDRESS[,IP_ADDRESS[,...]]</dt> 
<dd>Controls which IP address outgoing TCP connections are bound to. The parameter is a comma-separated list of IP addresses.</dd> 
<dt>[<b>torrent=</b>]FILE<b>.torrent</b></dt> 
<dd>Specify a local torrent file.</dd> 
<dt>[<b>torrent=</b>]magnet:?xt=urn:...</dt> 
<dd>Specify a magnet link. <p>&quot;torrent=&quot; prefix may be omitted in most cases. See &quot;Magic parameters&quot; in <b>nbdkit</b>(1).</p> </dd> 
<dt><b>upload-rate-limit=</b>BITS_PER_SEC</dt> 
<dd>Set the upload rate limit in bits per second. Usual abbreviations can be used such as &quot;upload-rate-limit=1M&quot; for 1 megabit per second. 0 means unlimited, which is the default.</dd> 
<dt><b>user-agent=</b>STRING</dt> 
<dd>Set the user-agent. The recommended format is &quot;client-name/client-version&quot;. The default user agent can be found using:  <pre> nbdkit torrent --dump-plugin
    </pre> </dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt>&quot;TMPDIR&quot;</dt> 
<dd>This directory is used to cache the downloaded torrent file (or <i>/var/tmp</i> if not set). See also the &quot;cache=DIR&quot; parameter above.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>$plugindir</i><i>/nbdkit-torrent-plugin.so</i></dt> 
<dd>The plugin. <p>Use &quot;nbdkit --dump-config&quot; to find the location of $plugindir.</p> </dd>
</dl> <h2>VERSION</h2>
<p>&quot;nbdkit-torrent-plugin&quot; first appeared in nbdkit 1.22.</p> <h2>SEE ALSO</h2>
<p><b>nbdkit</b>(1), <b>nbdkit-plugin</b>(3), <b>nbdkit-curl-plugin</b>(1), <b>nbdkit-file-plugin</b>(1), <b>nbdkit-iso-plugin</b>(1), <b>nbdkit-readahead-filter</b>(1), <b>nbdkit-scan-filter</b>(1), <b><a href="/docs/linux/man/1-transmission-show/">transmission-show</a></b>(1), https://en.wikipedia.org/wiki/BitTorrent, http://libtorrent.org/.</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
