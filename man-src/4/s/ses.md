---
title: "ses(4)"
name: "ses"
section: "4"
letter: "s"
url: "/docs/linux/man/4-ses/"
description: "ses – SCSI Environmental Services driver"
---

<p><code>ses</code> – SCSI Environmental Services driver</p> <h2>SYNOPSIS</h2>
<pre><code>device ses</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ses</code> driver provides support for all SCSI devices of the environmental services class that are attached to the system through a supported SCSI Host Adapter, as well as emulated support for SAF-TE (SCSI Accessible Fault Tolerant Enclosures). The environmental services class generally are enclosure devices that provide environmental information such as number of power supplies (and state), temperature, device slots, and so on.</p>
<p>A SCSI Host adapter must also be separately configured into the system before a SCSI Environmental Services device can be configured.</p> <h2>KERNEL CONFIGURATION</h2>
<p>It is only necessary to explicitly configure one <code>ses</code> device; data structures are dynamically allocated as devices are found on the SCSI bus.</p>
<p>A separate option, <var>SES_ENABLE_PASSTHROUGH</var>, may be specified to allow the <code>ses</code> driver to perform functions on devices of other classes that claim to also support <code>ses</code> functionality.</p> <h2>IOCTLS</h2>
<p>The following <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) calls apply to <code>ses</code> devices. They are defined in the header file <code>&lt;cam/scsi/scsi_enc.h&gt;</code> (<i>q.v.</i>).</p>
<dl> 
<dt><code>ENCIOC_GETNELM</code></dt> 
<dd>Used to find out how many <code>ses</code> elements are driven by this particular device instance.</dd> 
<dt><code>ENCIOC_GETELMMAP</code></dt> 
<dd>Read, from the kernel, an array of SES elements which contains the element identifier, which subenclosure it is in, and the <code>ses</code> type of the element.</dd> 
<dt><code>ENCIOC_GETENCSTAT</code></dt> 
<dd>Get the overall enclosure status.</dd> 
<dt><code>ENCIOC_SETENCSTAT</code></dt> 
<dd>Set the overall enclosure status.</dd> 
<dt><code>ENCIOC_GETELMSTAT</code></dt> 
<dd>Get the status of a particular element.</dd> 
<dt><code>ENCIOC_SETELMSTAT</code></dt> 
<dd>Set the status of a particular element.</dd> 
<dt><code>ENCIOC_GETTEXT</code></dt> 
<dd>Get the associated help text for an element (not yet implemented). <code>ses</code> devices often have descriptive text for an element which can tell you things like location (e.g., &quot;left power supply&quot;).</dd> 
<dt><code>ENCIOC_INIT</code></dt> 
<dd>Initialize the enclosure.</dd> 
<dt><code>ENCIOC_GETELMDESC</code></dt> 
<dd>Get the element's descriptor string.</dd> 
<dt><code>ENCIOC_GETELMDEVNAMES</code></dt> 
<dd>Get the device names, if any, associated with this element.</dd> 
<dt><code>ENCIOC_GETSTRING</code></dt> 
<dd>Used to read the SES String In Diagnostic Page. The contents of this page are device-specific.</dd> 
<dt><code>ENCIOC_SETSTRING</code></dt> 
<dd>Used to set the SES String Out Diagnostic Page. The contents of this page are device-specific.</dd> 
<dt><code>ENCIOC_GETENCNAME</code></dt> 
<dd>Used to get the name of the enclosure.</dd> 
<dt><code>ENCIOC_GETENCID</code></dt> 
<dd>Used to get the Enclosure Logical Identifier.</dd>
</dl> <h2>EXAMPLE USAGE</h2>
<p>The files contained in <code>&lt;/usr/share/examples/ses&gt;</code> show simple mechanisms for how to use these interfaces, as well as a very stupid simple monitoring daemon.</p> <h2>FILES</h2>
<dl> 
<dt>/dev/ses<var>N</var></dt> 
<dd>The <i>Nth</i> <code>SES</code> device.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>When the kernel is configured with DEBUG enabled, the first open to an SES device will spit out overall enclosure parameters to the console.</p> <h2>SEE ALSO</h2>
<p>sesutil(8)</p> <h2>HISTORY</h2>
<p>The <code>ses</code> driver was originally written for the CAM SCSI subsystem by Matthew Jacob and first released in FreeBSD 4.3. It was a functional equivalent of a similar driver available in Solaris, Release 7. It was largely rewritten by Alexander Motin, Justin Gibbs, and Will Andrews for FreeBSD 9.2.</p>
