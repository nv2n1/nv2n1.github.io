---
title: "refind-sb-healthcheck(8)"
name: "refind-sb-healthcheck"
section: "8"
letter: "r"
url: "/docs/linux/man/8-refind-sb-healthcheck/"
description: "refind-sb-healthcheck – Interactively check and update Shim and Secure Boot keys"
---

<p>any later version</p><h2>NAME</h2>
<p>refind-sb-healthcheck - Interactively check and update Shim and Secure Boot keys</p> <h2>SYNOPSIS</h2>
<pre><code>refind-sb-healthcheck</code></pre><h2>DESCRIPTION</h2>
<p>Booting via Secure Boot relies upon a number of keys and, in most cases under Linux, the an EFI binary known as Shim (typically <i>shimx64.efi</i> for x86-64 computers). This Shim binary, and the keys upon which the whole process relies, can age out of usefulness. Because most distributions are not rEFInd-centric, keeping the keys and Shim binary up-to-date falls on the individual system administrator. The <i>refind-sb-healthcheck</i> script helps with that; it performs a number of checks, and can optionally update binaries and key files (but not public keys stored in NVRAM):</p>

<dl> 
<dt><b>*</b></dt> 
<dd>The script first attempts to identify the Shim binary that launched the current boot session. The script then searches the EFI System Partition (ESP) and <i>/usr</i> for newer Shim binaries (as identified by the files' timestamps). If any newer Shim binaries are found, the script offers to update the currently-in-use Shim with the newer binary. The MokManager program (<i>mmx64.efi</i> on x86-64 systems) is updated along with Shim.  </dd> 
<dt><b>*</b></dt> 
<dd>The <i>refind-install</i> script generates local rEFInd keys, to be used when signing rEFInd binaries that are not signed or to override existing signatures. These keys have a 10-year lifespan by default. The <i>refind-sb-healthcheck</i> script checks the age of the current local rEFInd signing key and, if it's expired or within one year of expiration, offers to replace the existing key. Note that, even if the user opts to update the key, existing rEFInd binaries are not re-signed. The new key may be added to the MOK list, but if the rEFInd key was added to the Secure Boot db, updating the db is left to the user.  </dd> 
<dt><b>*</b></dt> 
<dd>The Machine Owner Key (MOK) list is stored in NVRAM. It can contain keys for rEFInd, Linux distributions, and other keys, all of which will eventually expire. The <i>refind-sb-healthcheck</i> script scans the MOK and reports if there are any expired keys or keys that will expire within a year. If the user wants to update such keys, the user must track down appropriate updates and install them manually with <i>mokutil</i> or <i>MokManager</i>. Note that keeping expired keys in the MOK is not necessarily a problem, although deleting expired keys is advisable from a security point of view. Also, expired keys have probably been updated by their maintainers, so their updates should probably be installed.  </dd> 
<dt><b>*</b></dt> 
<dd><i>refind-sb-healthcheck</i> scans the Secure Boot db, KEK, and PK for expired keys much as it scans the MOK list. The issues here are similar, except that these keys cannot be easily updated by the user without first taking full control of the Secure Boot subsystem. Updates provided by Microsoft, a Linux distribution, or a computer manufacturer may, however, include updates to one or more of these key sets.  </dd>
</dl> <h2>OPTIONS</h2>
<p><i>refind-sb-healthcheck</i> is an interactive program that provides no command-line options. Instead, the program scans for the information it needs, or occasionally asks the user for input depending on the environment it discovers.</p>
 <h2>LIMITATIONS</h2>
<p><i>refind-sb-healthcheck</i> is a tool to assist in maintaining a rEFInd installation that uses Secure Boot. It is not meant to completely and automatically handle all Secure Boot maintenance tasks. Some notable limitations include:</p>

<dl> 
<dt><b>*</b></dt> 
<dd><i>refind-sb-healthcheck</i> cannot update Secure Boot variables (except for the MOK). Even updating the MOK requires a reboot and manual interaction with MokManager at reboot.  </dd> 
<dt><b>*</b></dt> 
<dd><i>refind-sb-healthcheck</i> relies on files' timestamps to locate Shim binaries that are newer than the one currently in use. This is not completely reliable; a binary that was recently copied using the default <i>cp</i> flags will appear to be recent, even if it's very old by version number standards.  </dd> 
<dt><b>*</b></dt> 
<dd>The script does not attempt to maintain non-rEFInd key files, such as those a user might maintain to sign kernel binaries or kernel modules.  </dd> 
<dt><b>*</b></dt> 
<dd><i>refind-sb-healthcheck</i> incorporates a number of assumptions about the locations of rEFInd key files, the existence of common support programs, and the nature of the current installation. It may fail in unusual ways if these assumptions are violated.  </dd> 
<dt><b>*</b></dt> 
 
<dt><b>*</b></dt> 
<dd> <p>q</p>  </dd>
</dl> <h2>AUTHORS</h2>
<p>Primary author: Roderick W. Smith (rodsmith@rodsbooks.com)</p>
 <h2>SEE ALSO</h2>
<p><b>mvrefind</b>(8), <b>mkrlconf</b>(8), <b>refind-install</b>(8), <b>refind-mkdefault</b>(8), <b><a href="/docs/linux/man/8-efibootmgr/">efibootmgr</a></b>(8).</p>
<p><i>https://www.rodsbooks.com/refind/</i></p>
 <h2>AVAILABILITY</h2>
<p>The <b>refind-mkdefault</b> command is part of the <i>rEFInd</i> package and is available from Roderick W. Smith.</p>
