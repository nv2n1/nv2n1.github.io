---
title: "nbdkit-vram-plugin(1)"
name: "nbdkit-vram-plugin"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-vram-plugin/"
description: "nbdkit-vram-plugin – use GPU Video RAM as a network block device"
---

<p>nbdkit-vram-plugin – use GPU Video RAM as a network block device</p> <h2>SYNOPSIS</h2>
<pre><code> nbdkit vram -f [device=NAME|N] [SIZE]
 nbdkit vram --dump-plugin</code></pre><h2>DESCRIPTION</h2>
<p>&quot;nbdkit-vram-plugin&quot; is a plugin for <b>nbdkit</b>(1) which uses Video RAM from an OpenCL-capable graphics card (GPU) as a block device.</p>
<p>You currently <b>must</b> run the plugin in the foreground (&quot;nbdkit -f&quot; option).</p>
<p>Video RAM is volatile. As soon as nbdkit exits or the machine is turned off, the disk and <b>all data on it is deleted</b>.</p> <h3>Checking for compatible GPUs</h3>
<p>To check that OpenCL is installed and sees your GPU, run <b>clinfo</b>(1):</p>

<pre> $ clinfo --list
 Platform #0: AMD Accelerated Parallel Processing
  +-- Device #0: gfx1101
  `-- Device #1: gfx1036
 $ clinfo
 Number of platforms    1
   Platform Name        AMD Accelerated Parallel Processing
   Platform Vendor      Advanced Micro Devices, Inc.
   Platform Version     OpenCL 2.1 AMD-APP (3649.0)
 ...
 Number of devices      2
  Device Name           gfx1101
  Device Vendor         Advanced Micro Devices, Inc.
  Device Vendor ID      0x1002
  Device Version        OpenCL 2.0
 ...
  Global memory size    17163091968 (15.98GiB)
 ...
  Device Name           gfx1036
  Device Vendor         Advanced Micro Devices, Inc.
  Device Vendor ID      0x1002
  Device Version        OpenCL 2.0
 ...
  Global memory size    33247174656 (30.96GiB)
</pre>
<p>If there is more than one device in the system, use the &quot;device&quot; parameter with the device name or index (counting from 0). For example:</p>

<pre> $ nbdkit -f vram device=gfx1101
</pre>

<pre> $ nbdkit -f vram device=0
</pre>
<p>To see what devices the plugin sees, use:</p>

<pre> $ nbdkit vram --dump-plugin
 ...
 vram_num_devices=2
 vram_device_index=0
 vram_device_name=gfx1101
 ...
 vram_device_index=1
 vram_device_name=gfx1036
</pre> <h3>Setting video RAM size</h3>
<p>By default, the plugin will try to use as much of the video RAM on the device as possible. You can limit the RAM to a smaller amount using the optional &quot;size&quot; parameter, eg:</p>

<pre> $ nbdkit -f vram 10G
</pre> <h3>Video RAM is lazily allocated</h3>
<p>The plugin allocates video RAM on demand as you fill it up with data. This means that if there are other users of the GPU (for example, you are running a game at the same time), it is possible to run out of space. In this case, writes will return ENOSPC &quot;No space left on device&quot; errors.</p>
<p>To limit the maximum amount of video RAM that will be used, use the optional &quot;size&quot; parameter.</p>
<p>If you trim the block device (see <b><a href="/docs/linux/man/8-blkdiscard/">blkdiscard</a></b>(8) and <b><a href="/docs/linux/man/8-fstrim/">fstrim</a></b>(8)), video RAM is given back to the system.</p>
<p>Currently you cannot limit the video RAM used independently of the virtual size of the disk (because it's not a good idea).</p> <h3>Integrated graphics</h3>
<p>Integrated graphics GPUs (where the GPU is part of the CPU) usually use system RAM as video RAM. Therefore there is no point using this plugin with integrated graphics. Use <b>nbdkit-memory-plugin</b>(1) to use system RAM as a RAM disk instead.</p> <h2>PARAMETERS</h2>
<dl> 
<dt><b>device=</b>NAME</dt> 
 
<dt><b>device=</b>N</dt> 
<dd>Choose the GPU by OpenCL name or by device index (counting from 0). <p>To list the devices known to OpenCL, use the <b>clinfo</b>(1) command.</p> <p>If you are not sure what device name or index to use, consult the output of &quot;nbdkit vram --dump-plugin&quot;</p> </dd> 
<dt>[<b>size=</b>]SIZE</dt> 
<dd>Limit the size of the video RAM disk. If omitted, the plugin will try to use all available video RAM on the device. <p>Note this may be rounded up by the plugin (currently to a multiple of 64K).</p> <p>&quot;size=&quot; prefix may be omitted in most cases. See &quot;Magic parameters&quot; in <b>nbdkit</b>(1).</p> </dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<p>Various environment variables are passed through to OpenCL and the OpenCL driver. Please consult documentation for your GPU.</p> <h2>FILES</h2>
<dl> 
<dt><i>$plugindir</i><i>/nbdkit-vram-plugin.so</i></dt> 
<dd>The plugin. <p>Use &quot;nbdkit --dump-config&quot; to find the location of $plugindir.</p> </dd>
</dl> <h2>VERSION</h2>
<p>&quot;nbdkit-vram-plugin&quot; first appeared in nbdkit 1.46.</p> <h2>SEE ALSO</h2>
<p><b>nbdkit</b>(1), <b>nbdkit-plugin</b>(3), <b>nbdkit-memory-plugin</b>(1), <b>clinfo</b>(1), <b><a href="/docs/linux/man/1-radeontop/">radeontop</a></b>(1), <b><a href="/docs/linux/man/8-blkdiscard/">blkdiscard</a></b>(8), <b><a href="/docs/linux/man/8-fstrim/">fstrim</a></b>(8).</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones</p>
<p>This plugin was heavily inspired by vramfs, a FUSE module written by Alexander Overvoorde (https://github.com/Overv/vramfs).</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
