---
title: "ips(4)"
name: "ips"
section: "4"
letter: "i"
url: "/docs/linux/man/4-ips/"
description: "ips – IBM/Adaptec ServeRAID controller driver"
---

<p><code>ips</code> – IBM/Adaptec ServeRAID controller driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device pci device scbus device ips</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>ips_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ips</code> driver claims to support the IBM (now Adaptec) ServeRAID series SCSI controller cards.</p>
<p>These cards come with a built in configuration utility stored in the firmware known as the ISPR. This utility is accessed with the ⟨<i>Ctrl+I</i>⟩ key combination during the initial card POST.</p>
<p>It is highly recommended that this utility be used to configure the card before attempting to diagnose the below error messages.</p>
<p>In some cases, the <code>ips</code> driver can have difficulties attaching during the system initialization period. To avoid these difficulties, set the <var>hw.ips.0.disable</var> tunable to 1. It will prevent the driver from attaching.</p> <h2>HARDWARE</h2>
<p>Controllers supported by the <code>ips</code> driver include:</p>

<ul> <li>IBM ServeRAID 3H</li> <li>ServeRAID 4L/4M/4H</li> <li>ServeRAID Series 5</li> <li>ServeRAID 6i/6M</li> <li>ServeRAID 7t/7k/7M</li>
</ul>
<p>Newer ServeRAID controllers are supported by the aac(4) or mfi(4) driver.</p> <h2>DIAGNOSTICS</h2>
<p>Several error codes may be shown when the card initializes the IBM ISPR utility and are independent of FreeBSD.</p>
<dl> 
<dt>ips%d: failed to get adapter configuration data from device</dt> 
 
<dt>ips%d: failed to get drive configuration data from device</dt> 
<dd> <p>Unable to obtain adapter or drive configuration.</p> </dd> 
<dt>ips%d iobuf error</dt> 
<dd> <p>A buffer input/output error has occurred. [<code>ENXIO</code>]</p> </dd>
</dl> <h3>General adapter errors:</h3>
<dl> 
<dt>Attaching bus failed</dt> 
<dd> <p>This message is undocumented.</p> </dd> 
<dt>WARNING: command timeout. Adapter is in toaster mode, resetting</dt> 
<dd> <p>A command timeout has caused the adapter to be reset.</p> </dd> 
<dt>AIEE! adapter reset failed, giving up and going home! Have a nice day</dt> 
<dd> <p>An error occurred while attempting to reset the adapter.</p> </dd> 
<dt>unable to get adapter configuration</dt> 
 
<dt>unable to get drive configuration</dt> 
<dd> <p>There was an error when attempting to get configuration information.</p> </dd> 
<dt>Adapter error during initialization.</dt> 
 
<dt>adapter initialization failed</dt> 
<dd> <p>There was an error while attempting to initialize the adapter.</p> </dd> 
<dt>adapter failed config check</dt> 
 
<dt>adapter clear failed</dt> 
<dd> <p>There was an error while checking the adapter.</p> </dd> 
<dt>device is disabled</dt> 
<dd> <p>The adapter is disabled.</p> </dd> 
<dt>resource allocation failed</dt> 
 
<dt>irq allocation failed</dt> 
 
<dt>irq setup failed</dt> 
<dd> <p>The driver was unable to allocate resources for the device.</p> </dd>
</dl> <h3>Error messages due to DMA:</h3>
<dl> 
<dt>can't alloc command dma tag</dt> 
 
<dt>can't alloc SG dma tag</dt> 
 
<dt>can't alloc dma tag for statue queue</dt> 
 
<dt>dmamap failed</dt> 
<dd> <p>Failure to map or allocate DMA resources.</p> </dd>
</dl> <h3>Cache, buffer, and command errors:</h3>
<dl> 
<dt>failed to initialize command buffers</dt> 
 
<dt>no mem for command slots!</dt> 
<dd> <p>The <code>ips</code> driver will return [<code>ENOMEM</code>] in such cases.</p> </dd> 
<dt>ERROR: unable to get a command! can't flush cache!</dt> 
 
<dt>ERROR: cache flush command failed!</dt> 
 
<dt>ERROR: unable to get a command! can't update nvram</dt> 
 
<dt>ERROR: nvram update command failed!</dt> 
 
<dt>ERROR: unable to get a command! can't sync cache!</dt> 
 
<dt>ERROR: cache sync command failed!</dt> 
 
<dt>ERROR: unable to get a command! can't sync cache!</dt> 
 
<dt>ERROR: etable command failed!</dt> 

</dl> <h2>COMPATIBILITY</h2>
<p>Unlike many of the other SCSI devices in FreeBSD, the <code>ips</code> driver does not use the cam(4) SCSI subsystem.</p> <h2>SEE ALSO</h2>
<p>aac(4), ch(4), da(4), mfi(4), <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8)</p> <h2>AUTHORS</h2>
<p>The <code>ips</code> driver was written by David Jefferys and Scott Long &lt;<a href="mailto:scottl@FreeBSD.org">scottl@FreeBSD.org</a>&gt;.</p>
<p>This manual page was written by Tom Rhodes &lt;<a href="mailto:trhodes@FreeBSD.org">trhodes@FreeBSD.org</a>&gt;.</p>
