---
title: "rshim(8)"
name: "rshim"
section: "8"
letter: "r"
url: "/docs/linux/man/8-rshim/"
description: "rshim – user-space rshim driver for BlueField SoC"
---

<p>rshim – user-space rshim driver for BlueField SoC</p> <h2>SYNOPSIS</h2>
<pre><code>rshim [options]</code></pre><h2>DESCRIPTION</h2>
<p>rshim is the user-space rshim driver for BlueField SoC. It provides ways to access the rshim resources on the BlueField target via USB or PCIe from external host machine. The current version implements virtual console, virtual network interface, boot stream push, register access and some utility commands.</p>
<p>This driver will probe the rshim backend and create directory /dev/rshim&lt;N&gt; for each of them with the following device files.</p>
 <h3>/dev/rshim&lt;N&gt;/boot</h3>
<p>Boot device file used to push boot stream to the target, for example,</p>

<pre>cat install.bfb &gt; /dev/rshim&lt;N&gt;/boot
</pre> <h3>/dev/rshim&lt;N&gt;/console</h3>
<p>Console device file, which can be used by console tools to connect to the target, such as</p>

<pre>screen /dev/rshim&lt;N&gt;/console
</pre> <h3>/dev/rshim&lt;N&gt;/rshim</h3>
<p>Device file used to access rshim register space. When reading/writing to this file, the offset is encoded as &quot;((rshim_channel &lt;&lt; 16) | register_offset)&quot;. This file can be used by tools like openocd to do CoreSight debugging.</p>
 <h3>/dev/rshim&lt;N&gt;/misc</h3>
<p>Key/Value pairs used to read/write misc information. For example</p>
<p>Display the output</p>

<pre>cat /dev/rshim0/misc
    DISPLAY_LEVEL   0 (0:basic, 1:advanced, 2:log)
    BF_MODE         DPU mode
    BOOT_MODE       1 (0:rshim, 1:emmc, 2:emmc-boot-swap)
    BOOT_TIMEOUT    150 (seconds)
    USB_TIMEOUT     20 (seconds)
    DROP_MODE       0 (0:normal, 1:drop)
    SW_RESET        0 (1: reset)
    DEV_NAME        usb-1.1
    DEV_INFO        BlueField-2(Rev 1)
    OPN_STR         N/A
    FORCE_CMD       0 (1: send Force command)</pre>
<p>Values for BF_MODE could be &quot;Unknown&quot;, &quot;DPU mode&quot;, &quot;NIC mode&quot;, or, &quot;Reserved&quot;</p>

<p>Initiate SW reset</p>

<pre>echo &quot;SW_RESET 1&quot; &gt; /dev/rshim&lt;N&gt;/misc</pre><p>Send a Force command to request the other rshim driver to release the rshim device</p>

<pre>echo &quot;FORCE_CMD 1&quot; &gt; /dev/rshim&lt;N&gt;/misc</pre><p>Enable the advanced options</p>

<pre>echo &quot;DISPLAY_LEVEL 1&quot; &gt; /dev/rshim&lt;N&gt;/misc
cat /dev/rshim0/misc
    DISPLAY_LEVEL   1 (0:basic, 1:advanced, 2:log)
    BF_MODE         DPU mode
    BOOT_MODE       1 (0:rshim, 1:emmc, 2:emmc-boot-swap)
    BOOT_TIMEOUT    100 (seconds)
    SW_RESET        0 (1: reset)
    DEV_NAME        pcie-04:00.2
    DEV_INFO        BlueField-1(Rev 0)
    PEER_MAC        00:1a:ca:ff:ff:01 (rw)
    PXE_ID          0x00000000 (rw)
    VLAN_ID         0 0 (rw)</pre><h2>OPTIONS</h2>
<p>-b, --backend <br/> Specify the backend to attach, which can be one of usb, pcie or pcie_lf. If not specified, the driver will scan all rshim backends unless the '-d' option is given with a device name specified. <br/>
</p>
<p>-c, --cmdmode <br/> Run rshim as command line rather than as driver. Run &quot;-c --help&quot; to see the sub-commands. <br/> Syntax: rshim -c --help <br/> OPTIONS: <br/> -g, --get-debug <br/> Get the debug code.</p>
<p> <br/> -m, --bfdump <br/> Start debug dump which is sent to the standard output.</p>
<p> <br/> -p, --get-config &lt;NAME | all&gt; <br/> Get configuration value by name or use 'all' to see the list.</p>
<p> <br/> -r, --reg &lt;addr.[32|64] [value]&gt; <br/> Read/write registers.</p>
<p> <br/> -s, --set-debug &lt;0 | 1&gt; set debug code <br/> Set the debug code.</p>
<p> <br/> If rshim driver is already running on the current host, use &quot;-i &lt;index&gt;&quot; to specify /dev/rshim&lt;index&gt; to use. <br/> If &quot;-i &lt;index&gt;&quot; is not specified, it'll try to connect to the first USB backend. <br/>
</p>
<p>-d, --device <br/> Specify the device name to attach with the format below. The backend driver can be deduced from the device name, thus the '-b' option is not needed.</p>
<p> <br/> PCIe backend: <br/> pcie-&lt;bus&gt;:&lt;device&gt;.&lt;function&gt;. Example: pcie-04:00.2 <br/> Devices can be found with command 'lspci -n'.</p>
<p> <br/> PCIe backend in livefish mode: <br/> pcie-lf-&lt;bus&gt;:&lt;device&gt;.&lt;function&gt;. Example: pcie-04:00.2 <br/> Devices can be found with command 'lspci -n'.</p>
<p> <br/> USB backend: <br/> usb-&lt;bus&gt;-xx.xx. Example: usb-2-1.7 <br/> Devices can be found under /sys/bus/usb/devices/. <br/>
</p>
<p>-f, --foreground <br/> Run in forground. <br/>
</p>
<p>-F, --force <br/> Put rshim driver in ownership-forceable mode (aka. force mode). In this mode, the driver will be put rshim driver in ownership-forceable mode (aka, Force Mode):</p>
<p>1. It also always enables &quot;/dev/rshim&lt;N&gt;/&quot; creation even when rshim is not attached, allowing user to manually send a ownership request to &quot;/dev/rshim&lt;N&gt;/misc&quot; interface at any time.</p>
<p>2. It will send a one time ownership request command to the other rshim backend upon start-up if the rshim interface is already attached by another backend. This one-time request is for each rshim device present (one request for rshim0, one for rshim1, etc) and will not be repeated until the next driver restart.</p>
<p>For example, if the current rshim driver is running from host via PCIe, but the rshim device is already in use by the other rshim driver running from BMC via USB, then the user can use this option to try to force the other rshim driver to release the rshim device. The success of this operation depends on the other rshim driver's implementation and behavior.</p>
<p>This option is equivalent to setting &quot;FORCE_MODE&quot; to 1 in rshim.conf. <br/>
</p>
<p>-i, --index <br/> Specify the index to create device path /dev/rshim&lt;index&gt;. It's also used to create network interface name tmfifo_net&lt;index&gt;. This option is needed when multiple rshim instances are running. <br/>
</p>
<p>-l, --log-level <br/> Log level (0:none, 1:error, 2:warning, 3:notice, 4:debug) Log messages will be printed to standard output when running in foreground, or in syslog when running as a daemon. <br/>
</p>
<p>-v, --version <br/> Display version <br/>
</p> <h2>CONFIGURATION FILE</h2>
<p>Rshim configuration file (/etc/rshim.conf) can be used to specify the static mapping between rshim devices and rshim names. It can also be used to ignore some rshim devices.</p>
<p>Example: <br/> # Map usb-2-1.7 to rshim0 <br/> rshim0 usb-2-1.7</p>
<p># Map pcie-0000:04:00.2 to rshim1 <br/> rshim1 pcie-0000:04:00.2</p>
<p># Ignore usb-1-1.4 <br/> none usb-1-1.4 <br/>
</p>
