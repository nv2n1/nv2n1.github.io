---
title: "dislocker-metadata(1)"
name: "dislocker-metadata"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dislocker-metadata/"
description: "dislocker-metadata – printing information about a BitLocker-encrypted volume"
---

<p><b>dislocker-metadata </b>- printing information about a BitLocker-encrypted volume</p> <h2>SYNOPSIS</h2>
<pre><code>dislocker-metadata [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>Dislocker has been designed to read BitLocker encrypted partitions under a Linux system. The driver used to read volumes encrypted in Windows system versions of the Vista to 10 and BitLocker-To-Go encrypted partitions,that's USB/FAT32 partitions.</p>
<p>The software works with driver composed of a library, with multiple binaries using this library. Decrypting the partition, you have to give it a mount point where, once keys are decrypted, a file named dislocker-file appears. This file is a virtual NTFS partition, so you can mount it as any NTFS partition and then read from or write to it. Writing to the NTFS virtual file will change the underlying BitLocker partition content.</p>
<p>This tool is useful in cryptography managing and forensics investigations.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b><b>-h</b></b></dt> 
<dd>print all options to help</dd> 
<dt><b><b>-o</b></b></dt> 
<dd>partition offset</dd> 
<dt><b><b>-v</b></b></dt> 
<dd>increase verbosity to debug level</dd> 
<dt><b><b>-V</b> VOLUME</b></dt> 
<dd>volume to get metadata from</dd>
</dl> <h2>AUTHOR</h2>
<p>The DISLOCKER was written by Romain Coltel &lt;romain.coltel@gmail.com&gt; and Hervé Schauer Consultants &lt;Secretariat@hsc.fr&gt;</p>
<p>This manual page was written by Giovani Augusto Ferreira &lt;giovani@debian.org&gt; for the Debian project (but may be used by others).</p>
