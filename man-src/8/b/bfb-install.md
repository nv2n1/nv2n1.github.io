---
title: "bfb-install(8)"
name: "bfb-install"
section: "8"
letter: "b"
url: "/docs/linux/man/8-bfb-install/"
description: "bfb-install – BFB installing script for BlueField SoC over rshim driver"
---

<p>bfb-install – BFB installing script for BlueField SoC over rshim driver</p>
 <h2>SYNOPSIS</h2>
<pre><code>bfb-install -b, --bfb &lt;bfb_file&gt; -r, --rshim [&lt;ip:&gt;[:port]:]rshim&lt;N&gt; [-a, --activate &lt;0 | 1&gt;] [-c, --config &lt;config_file&gt;] [-f, --rootfs &lt;rootfs_file&gt;] [-h, --help] [-k, --keep-log] [-l, --lfwp] [-m, --remote-mode &lt;scp|nc|ncpipe&gt;] [-R, --reverse-nc] [-u, --runtime] [-v, --verbose]</code></pre><h2>DESCRIPTION</h2>
<p>bfb-install is a utility script to install or activate BFB images on BlueField SoC over the rshim driver.</p>
<p>When the &quot;--rshim&quot; option doesn't provide an &quot;ip&quot; argument, the script will run in local mode and try to access the local rshim device and install the BFB image through it.</p>
<p>When the &quot;--rshim&quot; option provides an &quot;ip&quot; argument, the script will run in remote mode and try to access the remote rshim device and install the BFB image through it. There are three remote modes: &quot;scp&quot;, &quot;nc&quot;, and &quot;ncpipe&quot;. The default remote mode is &quot;scp&quot;. &quot;scp&quot; uses the scp command to transfer the BFB image to the remote rshim device. &quot;nc&quot; uses the nc command to transfer the BFB image to the remote rshim device. &quot;ncpipe&quot; is similar to &quot;nc&quot; but uses a named pipe on the remote device to help transfer the BFB image and achieve faster speed.</p>
<p>The &quot;--reverse-nc&quot; flag, used with &quot;nc&quot; or &quot;ncpipe&quot; remote modes, enables a reversed connection method where the remote host operates as a netcat server and the local host, as a client, initiates the connection. This method is particularly useful for environments with firewall restrictions on the local host side.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-a, --activate</dt> 
<dd> <p>This argument is used for upgrade activation. For now it's only used with LFWP (Live-Firmware-Patch). '--lfwp' enables LFWP and does activation by default unless '--activate=0' is specified.</p>  </dd> 
<dt>-b, --bfb</dt> 
<dd> <p>This is the BFB image to use, which is pushed as the boot stream. When doing runtime upgrade, bundle BFB with initramfs will be converted to flat bfb with FW images only before pushed as the boot stream.</p>  </dd> 
<dt>-c, --config</dt> 
<dd> <p>This is an optional configuration file to use, usually called bf.cfg.</p>  </dd> 
<dt>-f, --rootfs</dt> 
<dd> <p>This is the optional rootfs tar.xz file which is uaually used when installing Yocto.</p>  </dd> 
<dt>-h, --help</dt> 
<dd> <p>Show the help message.</p>  </dd> 
<dt>-k, --keep-log</dt> 
<dd> <p>Do not clear rshim log buffer after reading during bfb install.</p>  </dd> 
<dt>-l, --lfwp</dt> 
<dd> <p>This argument is used to enable LFWP (Live-Firmware-Patch).</p>  </dd> 
<dt>-m , --remote-mode</dt> 
<dd> <p>Specify the remote mode to use. The default mode is &quot;scp&quot;. The available modes are &quot;scp&quot;, &quot;nc&quot;, and &quot;ncpipe&quot;.</p>  </dd> 
<dt>-r, --rshim</dt> 
<dd> <p>This is the rshim device to use, in the format of [&lt;ip&gt;:&lt;port&gt;:]rshim&lt;N&gt;. The &quot;ip&quot; and &quot;port&quot; are optional and only used when the remote mode is specified. These two fields will be ignored when the remote mode is not specified. Both IP address and host name are supported for the &quot;ip&quot; field. If the port is not provided, the default port 9527 is used. The &quot;N&quot; is the rshim device number, usually 0 or 1.</p>  </dd> 
<dt>-R, --reverse-nc</dt> 
<dd> <p>Enables a reverse connection for &quot;nc&quot; and &quot;ncpipe&quot; modes, allowing the local host to initiate a connection to a netcat server running on the remote.</p>  </dd> 
<dt>-u, --runtime</dt> 
<dd> <p>Run upgrade in runtime mode (BF3 + local rshim only).</p>  </dd> 
<dt>-v, --verbose</dt> 
<dd>Show verbose output.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>To install a BFB image using the host rshim method:</p>

<p>bfb-install --bfb bluefield.bfb --rshim rshim0</p>
<p>To install a BFB image using the BMC rshim scp method:</p>

<p>bfb-install --bfb bluefield.bfb --rshim 10.15.8.200:rshim0</p>
<p>To install a BFB image using the BMC rshim nc method:</p>

<p>bfb-install --bfb bluefield.bfb --rshim 10.15.8.200:rshim0 --remote-mode nc</p>
<p>To install a BFB image using the BMC rshim ncpipe method with custom port number and verbose output:</p>

<p>bfb-install --bfb bluefield.bfb --rshim 10.15.8.200:9709:rshim0 --remote-mode ncpie --verbose</p>
<p>To install a BFB image in local mode with a custom configuration file:</p>

<p>bfb-install --bfb bluefield.bfb --rshim rshim0 --config bf.cfg</p>
<p>To install a BFB image with the BMC rshim using the netcat pipe method and a reverse connection, specifying a local port within the rshim value:</p>

<p>bfb-install --bfb bluefield.bfb --rshim 10.15.8.200:9709:rshim0 --remote-mode ncpipe --reverse-nc</p>
 <h2>KNOWN ISSUES</h2>
<p>When using remote mode nc or ncpipe, there's a short window of time when there is a netcat server running on the local or remote host on the specified TCP port (default 9527). This could be a potential security risk. So these two methods should only be used on a secure network and the security implications are understood.</p>
