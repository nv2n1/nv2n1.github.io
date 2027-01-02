---
title: "cdrestore(1)"
name: "cdrestore"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cdrestore/"
description: "cdrestore – Streaming restore from CD-R(W)/DVD-R(W)"
---

<p>cdrestore – Streaming restore from CD-R(W)/DVD-R(W)</p> <h2>SYNOPSIS</h2>
<pre><code>cdrestore [-qvDFRTV] [-d device] [-i image] [-l size]
[-t track] [-c command]</code></pre><h2>DESCRIPTION</h2>
<p>cdrestore is a utility to make streaming restores from CD-R(W)/DVD-R(W) disks. It's designed to work with any backup tool which is able to restore from stdin (like tar/cpio/afio).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b> <i>device</i></dt> 
<dd>The device name which is used for reading the backup. <br/> (default: /dev/cdrom)  </dd> 
<dt><b>-i</b> <i>image</i></dt> 
<dd>Enables virtual image mode. The backup stream is read from the given image file. You have to use this option, if you are restoring from a dumped image too. <br/> (default: none)  </dd> 
<dt><b>-l</b> <i>size</i></dt> 
<dd>Specifies the media size. This value is used to display the free space on the media only. <br/> By default the given value is taken as megabytes. You can append a single letter to the number to select: (k)ilobytes, (m)egabytes, (g)igabytes or (s)ectors (e.g. 170k, 4488m, 350000s). <br/> (default: 650m)  </dd> 
<dt><b>-t</b> <i>track</i></dt> 
<dd>The number of the data track on the media for reading the backup. <br/> (default: none)  </dd> 
<dt><b>-T</b></dt> 
<dd>Enables test mode. The complete restore process is done to test data integrity (includes CRC checksum test, if available), but no data is output. <br/> <i>NOTE:</i> This only verifies that the data is readable by cdrestore at all. This doesn't guarantee that your backup software will be able to do a real restore with the data.  </dd> 
<dt><b>-F</b></dt> 
<dd>Forces cdrestore to begin the restore in the middle of a multi-disk set. This may be useful if you have lost a disk or a disk is badly damaged. <br/> <i>NOTE:</i> This will most probably start the restore in the middle of a file. It's up to your backup software to sync to the beginning of the next file.  </dd> 
<dt><b>-R</b></dt> 
<dd>Disable the kernel readahead for the CDROM device during the restore process. (see <b>cdbackup</b>(1) Known problems)  </dd> 
<dt><b>-c</b> <i>command</i></dt> 
<dd>The command which is executed whenever cdrestore needs to request a new media for multi-disk backups. This command (or script) should prompt the user and return after the device is ready again. The command receives one argument, which is the device name passed with <b>-d</b>. This can be used to issue commands to the device like ejecting the media. <br/> (default: use internal diskchange prompt)  </dd> 
<dt><b>-q</b></dt> 
<dd>Queries the media, prints out the contents and exits.  </dd> 
<dt><b>-v</b></dt> 
<dd>Enables verbose mode.  </dd> 
<dt><b>-D</b></dt> 
<dd>Enables DEBUG output (probably not useful for normal use).  </dd> 
<dt><b>-V</b></dt> 
<dd>Prints out version information and exits.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Query the 700 MB media on /dev/sr0:</p>
<dl> 
 
<dd>cdrestore -d /dev/sr0 -l 700 -q  </dd>
</dl>
<p>Restore a tar archive to the current directory from track 2 of a 702 MB media on /dev/scd0:</p>
<dl> 
 
<dd>cdrestore -d /dev/scd0 -l 702 -t 2 | tar xf -  </dd>
</dl>
<p>Query the contents of a virtual image:</p>
<dl> 
 
<dd>cdrestore -i /tmp/vimage -l 4488m -q  </dd>
</dl>
<p>Check data integrity of track 3 in a virtual image after dumping it to DVD media:</p>
<dl> 
 
<dd>cdrestore -i /dev/dvd -t 3 -T</dd>
</dl> <h2>AUTHORS</h2>
<p>Stefan Huelswitt &lt;s.huelswitt@gmx.de&gt;</p> <h2>SEE ALSO</h2>
<p><b>cdbackup</b>(1)</p> <h2>LICENSE</h2>
<p>Copyright (c) 2000-2012 Craig Condit, Stefan Huelswitt.</p>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>

<dl> 
<dt>1.</dt> 
<dd>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</dd> 
<dt>2.</dt> 
<dd>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.  </dd>
</dl>
<p>THIS SOFTWARE IS PROVIDED BY THE AUTHOR ``AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL THE REGENTS OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
