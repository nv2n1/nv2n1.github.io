---
title: "mfsbdev(8)"
name: "mfsbdev"
section: "8"
letter: "m"
url: "/docs/linux/man/8-mfsbdev/"
description: "mfsbdev – MooseFS block device daemon/management tool"
---

<p>mfsbdev – <b>MooseFS</b> block device daemon/management tool</p> <h2>SYNOPSIS</h2>
<p>mfsbdev start [-H masterhost] [-P masterport] [-B masterbind] [-S masterpath] [-p masterpassword | -x passwordfile] [-l linksocket] [-i init_mappings_file] [-o options]</p><p>mfsbdev stop [-l linksocket]</p><p>mfsbdev map [-l linksocket] -f mfsfile [-d nbddevice] [-n linkname] [-s bdevsize] [-b blocksize | -5 | -1 | -2 | -4] [-r] [-i]</p><pre><code>mfsbdev unmap [-l linksocket] ( -f mfsfile | -d nbddevice | -n linkname )</code></pre><p>mfsbdev list [-l linksocket] [-t m|u|i]</p><p>mfsbdev resize [-l linksocket] ( -f mfsfile | -d nbddevice | -n linkname ) [-s bdevsize]</p><h2>DESCRIPTION</h2>
<p>This tool is used to manage block devices. This tool works in Linux ONLY. Kernel module nbd must be loaded for this tool to work properly.</p> <h3>COMMANDS</h3>
<p><b>start</b> - starts the daemon; the daemon only listens on a socket at this point; all the other commands use the socket to communicate with the daemon; if no socket is specified via -l option, the default is used: /dev/mfs/nbdsock</p>
<p><b>stop</b> - stops the daemon</p>
<p><b>map</b> - maps a file on mfs to be used as a block device</p>
<p><b>unmap</b> - removes a mapping</p>
<p><b>list</b> - lists current mappings</p>
<p><b>resize</b> - changes the size of a block device (requires kernel version 4.18 or higher)</p>
 <h2>OPTIONS</h2>
<p><b>-H</b> - master host; default is 'mfsmaster'</p>
<p><b>-P</b> - master port; default is '9421'</p>
<p><b>-S</b> - master path (subfolder in MFS that will be used as a root for all block device mappings); default is '/'</p>
<p><b>-p</b> - master password; mutually exclusive with -x option; if neither -p nor -x are supplied, the tool tries to connect without a password</p>
<p><b>-x</b> - path to a file containing master password; mutually exclusive with -p option; if neither -p nor -x are supplied, the tool tries to connect without a password</p>
<p><b>-l</b> - path to communication socket; default is /dev/mfs/nbdsock</p>
<p><b>-f</b> - path to mfs file used to map block device;</p>
<p><b>-d</b> - path to network block device ('/dev/nbdX'); by default (if this parameter is not supplied) first available device is used with the map command</p>
<p><b>-n</b> - name of symbolic link created in '/dev/mfs', pointing at the network block device created by the map command; default is a combination of master hostname, port and mfs file name</p>
<p><b>-s</b> - size of the block device, both SI and IEC suffixes can be used; default is the size of the file the block device is mapped to</p>
<p><b>-b</b> - block size in bytes</p>
<p><b>-5</b> - use block size 512 bytes (eq to -b 512)</p>
<p><b>-1</b> - use block size 1024 bytes (eq to -b 1024)</p>
<p><b>-2</b> - use block size 2048 bytes (eq to -b 2048)</p>
<p><b>-4</b> - use block size 4096 bytes (eq to -b 4096)</p>
<p><b>-r</b> - maps block device as readonly (allows multiple mappings of the same file)</p>
<p><b>-i (map)</b> - ignore locks; one file may be mapped to more than one block device, each map operation will try to obtain the appropriate lock (shared for ro, exclusive for rw) but will succeed even if the lock is not obtained</p>
<p><b>-t</b> - forces the list command to display information in a format ready to use with map (m parameter) or unmap (u parameter) command or with MooseFS mfsbdev.cfg file format (i parameter)</p>
<p><b>-i (start)</b> - use config file supplied in parameter to start initial block devices; for formatting of the config see <b>mfsbdev.cfg</b>(5)</p>
<p><b>-o</b> - additional params, mfsmount-style, many params can be defined, separated by comma:</p>
<dl> 
<dt><b>mfswritecachesize=</b><i>N</i></dt> 
<dd>specify write cache size in MiB (in range: 16..2048 - default: 128)</dd> 
<dt><b>mfsreadaheadsize=</b><i>N</i></dt> 
<dd>define size of all read ahead buffers in MiB (in range: 16..2048 - default: 128)</dd> 
<dt><b>mfsreadaheadleng=</b><i>N</i></dt> 
<dd>define amount of bytes to be additionally read (in range: 128KiB..2MiB - default: 2097152 = 2MiB)</dd> 
<dt><b>mfsreadaheadtrigger=</b><i>N</i></dt> 
<dd>define amount of bytes read sequentially that turns on read ahead (default: 20971520)</dd> 
<dt><b>mfserroronlostchunk</b></dt> 
<dd>when all known chunkservers are connected to the master and the required chunk is missing then immediately finish I/O and return an error</dd> 
<dt><b>mfserroronnospace</b></dt> 
<dd>when all known chunkservers are connected to the master and there is no free space then immediately finish I/O and return an error</dd> 
<dt><b>mfsioretries=</b><i>N</i></dt> 
<dd>specify number of retries before I/O error is returned (default: 30)</dd> 
<dt><b>mfstimeout=</b><i>N</i></dt> 
<dd>define maximum timeout in seconds before I/O error is returned (default: 0 - which means no timeout)</dd> 
<dt><b>mfslogretry=</b><i>N</i></dt> 
<dd>define minimal retry counter on which system will start log I/O messages (default: 5)</dd> 
<dt><b>mfsmaster=</b><i>HOST</i></dt> 
<dd>connect with MooseFS master on <i>HOST</i> (default is mfsmaster) - equivalent to <b>-H</b></dd> 
<dt><b>mfsport=</b><i>PORT</i></dt> 
<dd>connect with MooseFS master on <i>PORT</i> (default is 9421) - equivalent to <b>-P</b></dd> 
<dt><b>mfsbind=</b><i>IP</i></dt> 
<dd>local address to use for connecting with master instead of default one - equivalent to <b>-B</b></dd> 
<dt><b>mfssubfolder=</b><i>PATH</i></dt> 
<dd>mount specified MooseFS directory (default is /, i.e. whole filesystem) - equivalent to <b>-S</b></dd> 
<dt><b>mfspassword=</b><i>PASSWORD</i></dt> 
<dd>authenticate to MooseFS master with <i>PASSWORD</i></dd> 
<dt><b>mfspreflabels=</b><i>LABELEXPR</i></dt> 
<dd>specify preferred labels for choosing chunkservers during I/O</dd> 
<dt><b>mfsnbdtimeout=</b><i>N</i></dt> 
<dd>define maximum timeout in seconds before kernel gives up (default: 1800)</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>mfsbdev.cfg</b></dt> 
<dd>configuration file for MooseFS block device daemon; refer to <b>mfsbdev.cfg</b>(5) manual for details</dd>
</dl> <h2>EXAMPLES</h2>
<p><b>mfsbdev start</b> - start nbd daemon with default options (masterhost = <b>mfsmaster</b>, masterport = <b>9421</b>, linksocket = <b>/dev/mfs/nbdsock</b>, authentication without password)</p>
<p><b>mfsbdev start -H mfsmaster.my.domain -P 9521 -x /etc/mfs/mastersecret</b> - start nbd daemon that will connect to master <b>mfsmaster.my.domain</b> on port <b>9521</b> using password read from file <b>/etc/mfs/mastersecret</b></p>
<p><b>mfsbdev stop -l /tmp/mynbdinstance</b> - stop nbd daemon using for communication unix socket <b>/tmp/mynbdinstance</b></p>
<p><b>mfsbdev map -f devices/mybdev1.bin -s 2Ti -n mytestvm</b> - add mapping to daemon using for communication default socket (<b>/dev/mfs/nbdsock</b>). Device will be assigned automatically, file <b>devices/mybdev1.bin</b> will be mapped to this device, link '/dev/mfs/mytestvm' to this device will be created and block device will have size of 2TiB.</p>
<p><b>mfsbdev unmap -n mytestvm</b> - remove mapping that has link named <b>mytestvm</b> (uses link <b>/dev/mfs/mytestvm</b>).</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@moosefs.com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2026 Jakub Kruszona-Zawadzki, Saglabs SA</p>
<p>This file is part of MooseFS.</p>
<p>MooseFS is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, version 2 (only).</p>
<p>MooseFS is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, see &lt;https://www.gnu.org/licenses/&gt;.</p> <h2>SEE ALSO</h2>
<p><b>mfsmount</b>(8), <b>mfsbdev.cfg</b>(5)</p>
