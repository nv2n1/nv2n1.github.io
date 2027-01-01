---
title: "xpt(4)"
name: "xpt"
section: "4"
letter: "x"
url: "/docs/linux/man/4-xpt/"
description: "xpt – CAM transport layer interface"
---

<p><code>xpt</code> – CAM transport layer interface</p> <h2>SYNOPSIS</h2>
<pre><code>None.</code></pre><h2>DESCRIPTION</h2>
<p>The <code>xpt</code> driver provides a way for userland applications to issue certain CAM CCBs to the kernel.</p>
<p>Since the <code>xpt</code> driver allows direct access to the CAM subsystem, system administrators should exercise caution when granting access to this driver. If used improperly, this driver can allow userland applications to crash a machine or cause data loss.</p> <h2>KERNEL CONFIGURATION</h2>
<p>There is no kernel configuration required for the <code>xpt</code> driver. It is enabled when SCSI support is enabled in the kernel. There is one instance of the xpt driver per CAM transport layer instance. Since there is currently only one CAM transport layer, there will only be one instance of this driver.</p> <h2>IOCTLS</h2>
<dl> 
<dt>CAMIOCOMMAND</dt> 
<dd>This ioctl takes certain kinds of CAM CCBs and passes them through to the CAM transport layer for action. Only the following CCB types are supported:  <dl> 
<dt>XPT_SCAN_BUS</dt> <dd style="width: auto;"> </dd> 
<dt>XPT_RESET_BUS</dt> <dd style="width: auto;"> </dd> 
<dt>XPT_SCAN_LUN</dt> <dd style="width: auto;"> </dd> 
<dt>XPT_ENG_INQ</dt> <dd style="width: auto;"> </dd> 
<dt>XPT_ENG_EXEC</dt> <dd style="width: auto;"> </dd> 
<dt>XPT_DEBUG</dt> <dd style="width: auto;"> </dd> 
<dt>XPT_DEV_MATCH</dt> <dd style="width: auto;"> </dd> 
<dt>XPT_PATH_INQ</dt> <dd style="width: auto;"> </dd> </dl> <p>The above CCBs are the only ones supported since it makes more sense to send them through a generic passthrough device rather than a passthrough device tied to a particular underlying SCSI device.</p> </dd> 
<dt>CAMGETPASSTHRU</dt> 
<dd>This ioctl takes an XPT_GDEVLIST CCB, and returns the passthrough device corresponding to the device in question.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/dev/xpt0</dt> 
<dd>Character device node for the <code>xpt</code> driver.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p>cam(3), cam_cdbparse(3), pass(4), camcontrol(8)</p> <h2>HISTORY</h2>
<p>The CAM transport layer driver first appeared in FreeBSD 3.0.</p> <h2>AUTHORS</h2>
<p>Kenneth Merry &lt;<a href="mailto:ken@FreeBSD.org">ken@FreeBSD.org</a>&gt;</p>
