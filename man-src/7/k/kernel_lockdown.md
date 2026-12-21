---
title: "kernel_lockdown(7)"
name: "kernel_lockdown"
section: "7"
letter: "k"
url: "/docs/linux/man/7-kernel_lockdown/"
description: "kernel_lockdown – kernel image access prevention feature"
---

<p>kernel_lockdown – kernel image access prevention feature</p> <h2>DESCRIPTION</h2>
<p>The Kernel Lockdown feature is designed to prevent both direct and indirect access to a running kernel image, attempting to protect against unauthorized modification of the kernel image and to prevent access to security and cryptographic data located in kernel memory, whilst still permitting driver modules to be loaded.</p>
<p>If a prohibited or restricted feature is accessed or used, the kernel will emit a message that looks like:</p>

<pre>Lockdown: X: Y is restricted, see man kernel_lockdown.7
</pre><p>where X indicates the process name and Y indicates what is restricted.</p> <h3>Coverage</h3>
<p>When lockdown is in effect, a number of features are disabled or have their use restricted. This includes special device files and kernel services that allow direct access of the kernel image:</p>

<p>/dev/mem
<br/>
/dev/kmem
<br/>
/dev/kcore
<br/>
/dev/ioports
<br/>
BPF
<br/>
kprobes</p>
<p>and the ability to directly configure and control devices, so as to prevent the use of a device to access or modify a kernel image:</p>
<dl> 
<dt>•</dt> 
<dd>The use of module parameters that directly specify hardware parameters to drivers through the kernel command line or when loading a module.</dd> 
<dt>•</dt> 
<dd>The use of direct PCI BAR access.</dd> 
<dt>•</dt> 
<dd>The use of the ioperm and iopl instructions on x86.</dd> 
<dt>•</dt> 
<dd>The use of the KD*IO console ioctls.</dd> 
<dt>•</dt> 
<dd>The use of the TIOCSSERIAL serial ioctl.</dd> 
<dt>•</dt> 
<dd>The alteration of MSR registers on x86.</dd> 
<dt>•</dt> 
<dd>The replacement of the PCMCIA CIS.</dd> 
<dt>•</dt> 
<dd>The overriding of ACPI tables.</dd> 
<dt>•</dt> 
<dd>The use of ACPI error injection.</dd> 
<dt>•</dt> 
<dd>The specification of the ACPI RDSP address.</dd> 
<dt>•</dt> 
<dd>The use of ACPI custom methods.</dd>
</dl>
<p>Certain facilities are restricted:</p>
<dl> 
<dt>•</dt> 
<dd>Only validly signed modules may be loaded (waived if the module file being loaded is vouched for by IMA appraisal).</dd> 
<dt>•</dt> 
<dd>Only validly signed binaries may be kexec'd (waived if the binary image file to be executed is vouched for by IMA appraisal).</dd> 
<dt>•</dt> 
<dd>Unencrypted hibernation/suspend to swap are disallowed as the kernel image is saved to a medium that can then be accessed.</dd> 
<dt>•</dt> 
<dd>Use of debugfs is not permitted as this allows a whole range of actions including direct configuration of, access to and driving of hardware.</dd> 
<dt>•</dt> 
<dd>IMA requires the addition of the &quot;secure_boot&quot; rules to the policy, whether or not they are specified on the command line, for both the built-in and custom policies in secure boot lockdown mode.</dd>
</dl> <h2>VERSIONS</h2>
<p>The Kernel Lockdown feature was added in Linux 5.4.</p> <h2>NOTES</h2>
<p>The Kernel Lockdown feature is enabled by CONFIG_SECURITY_LOCKDOWN_LSM. The <i>lsm=lsm1,...,lsmN</i> command line parameter controls the sequence of the initialization of Linux Security Modules. It must contain the string <i>lockdown</i> to enable the Kernel Lockdown feature. If the command line parameter is not specified, the initialization falls back to the value of the deprecated <i>security=</i> command line parameter and further to the value of CONFIG_LSM.</p>
