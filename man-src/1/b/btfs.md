---
title: "btfs(1)"
name: "btfs"
section: "1"
letter: "b"
url: "/docs/linux/man/1-btfs/"
description: "btfs – mount torrent files or magnet links as a file system"
---

<p>btfs – mount torrent files or magnet links as a file system</p> <h2>SYNOPSIS</h2>
<pre><code>btfs [options] metadata mountpoint</code></pre><h2>DESCRIPTION</h2>
<p><b>btfs</b> allows one to mount any torrent file or a magnet link as a file system. The contents of the files will be downloaded on-demand as they are read by applications.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b> <b>--version</b></dt> 
<dd>print version</dd> 
<dt><b>-h</b> <b>--help</b></dt> 
<dd>print help</dd> 
<dt><b>-b</b> <b>--browse-only</b></dt> 
<dd>download metadata only</dd> 
<dt><b>-k</b> <b>--keep</b></dt> 
<dd>keep files after unmount</dd> 
<dt><b>-s</b> <b>--silent</b></dt> 
<dd>do not create logs</dd> 
<dt><b>--utp-only</b></dt> 
<dd>do not use TCP</dd> 
<dt><b>--data-directory=</b><i>DIRECTORY</i></dt> 
<dd>directory in which to put btfs download data. will by default use $XDG_DATA_HOME if defined else use $HOME/btfs, or /tmp/btfs if the latter is unavailable</dd> 
<dt><b>--min-port=</b><i>PORT</i></dt> 
<dd>start of listen port range</dd> 
<dt><b>--max-port=</b><i>PORT</i></dt> 
<dd>end of listen port range</dd> 
<dt><b>--max-download-rate=</b><i>RATE</i></dt> 
<dd>maximum download rate (in kilobytes per second)</dd> 
<dt><b>--max-upload-rate=</b><i>RATE</i></dt> 
<dd>maximum upload rate (in kilobytes per second)</dd>
</dl> <h2>EXAMPLES</h2>
<p>mounting a torrent file: <br/> btfs video.torrent ~/mnt</p>
<p>mounting a magnet link: <br/> btfs 'magnet:?xt=urn:btih:...' ~/mnt</p>
<p>unmounting: <br/> fusermount -u ~/mnt</p> <h2>BUGS</h2>
<p>Please report any bugs to https://github.com/johang/btfs.</p> <h2>AUTHORS</h2>
<p>BTFS has been written by Johan Gunnarsson &lt;johan.gunnarsson@gmail.com&gt;</p>
<p>This man page was written by Donat Kh. &lt;donat@opmbx.org&gt;</p>
