---
title: "refind-mkdefault(8)"
name: "refind-mkdefault"
section: "8"
letter: "r"
url: "/docs/linux/man/8-refind-mkdefault/"
description: "refind-mkdefault – Set rEFInd as the default EFI boot option"
---

<p>any later version</p><h2>NAME</h2>
<p>refind-mkdefault - Set rEFInd as the default EFI boot option</p> <h2>SYNOPSIS</h2>
<pre><code>refind-mkdefault [ -L|--label &lt;name&gt; ]</code></pre><h2>DESCRIPTION</h2>
<p>EFI booting normally relies on boot manager entries stored in NVRAM, which describe the locations of EFI boot programs and the order in which the firmware will attempt to launch them. In Linux, these entries can be created, deleted, and manipulated with the <i>efibootmgr</i> utility.</p>
<p>Many OSes and Linux packages assume that they should control the boot process, and so both create NVRAM boot entries for themselves and set these entries first in the boot order. If you intend rEFInd to control the boot process, though, such changes are undesirable and require adjustment via <i>efibootmgr</i>. Such adjustments are annoying to make and can be intimidating to non-experts.</p>
<p>The <i>refind-mkdefault</i> script simplifies matters: Running this script with no options sets rEFInd as the default boot program. The details of what the script does depends on the current state of the boot order list and existing boot entries:</p>

<dl> 
<dt><b>*</b></dt> 
<dd>If a rEFInd entry already exists in the boot order and is already first in the list, no changes are made.  </dd> 
<dt><b>*</b></dt> 
<dd>If a rEFInd entry already exists in the boot order but is not first in the list, that entry is moved to the first position in the boot order.  </dd> 
<dt><b>*</b></dt> 
<dd>If more than one rEFInd entry exists in the boot order, <i>refind-mkdefault</i> moves the one that comes earliest to the front of the boot order list.  </dd> 
<dt><b>*</b></dt> 
<dd>If no rEFInd entry exists in the boot order but a rEFInd boot entry can be found in the list of <b>Boot####</b> entries, it is added to the boot order and placed at the front of the list.  </dd> 
<dt><b>*</b></dt> 
<dd>If multiple rEFInd boot entries exist but none is in the boot order, all the entries are added to the boot order, but which one is first is uncontrolled.  </dd>
</dl>
<p>A rEFInd entry is defined as one that contains the string <b>refind</b> (case-insensitive). This string could exist in the description or in the filename. The string used to define the rEFInd entry can be changed via the <i>--label</i> (<i>-L</i>) option.</p>
<p>The intent is that <i>refind-mkdefault</i> can be called after booting via GRUB or some other means to restore rEFInd as the default boot program. It can also be placed in a startup and/or shutdown script to restore rEFInd to its default position automatically. Because it does not re-write the boot order if rEFInd is listed as the first boot entry, this practice should be low in risk.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-L | --label <i>&lt;name&gt;</i></b></dt> 
<dd>Instead of searching for the string <b>refind</b> in <i>efibootmgr</i> output as a way to identify rEFInd, search for the string <b>name</b>.  </dd>
</dl> <h2>RETURN VALUES</h2>
<p><i>refind-mkdefault</i> returns the following values:</p>

<dl> 
<dt><b>0</b></dt> 
<dd>The script completed successfully, which can mean either that no change was necessary or that the call to <i>efibootmgr</i> returned a success code.  </dd> 
<dt><b>1</b></dt> 
<dd>EFI boot order variables are available, and a rEFInd entry was found, but the call to <i>efibootmgr</i> returned a failure code.  </dd> 
<dt><b>2</b></dt> 
<dd>EFI boot entries are not available. This condition is often an indication of a buggy EFI or badly damaged NVRAM contents.  </dd> 
<dt><b>3</b></dt> 
<dd>No rEFInd entry could be found in the list of boot options, and so no changes were made to the boot order list.  </dd> 
<dt><b>4</b></dt> 
<dd>The script could not run because of OS issues -- the OS was not Linux, the <i>efibootmgr</i> utility was not available, or the script was not run as <i>root</i>.  </dd>
</dl> <h2>LIMITATIONS</h2>
<dl> 
<dt><b>*</b></dt> 
<dd><i>refind-mkdefault</i> does not work when booted in BIOS mode (including via a Compatibility Support Module, or CSM, on an EFI-based computer). Similarly, it does not work if <i>efibootmgr</i> is not installed or fails to work for any reason.  </dd> 
<dt><b>*</b></dt> 
<dd>The script uses a very simple algorithm to determine what to move to the start of the boot order list. This algorithm may fail if the system has redundant or non-functional rEFInd boot entries or if those entries are not named in an expected fashion. Cleaning up the boot entries by manual use of <i>efibootmgr</i> may be necessary in such cases.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Primary author: Roderick W. Smith (rodsmith@rodsbooks.com)</p>
 <h2>SEE ALSO</h2>
<p><b>mvrefind</b>(8), <b>mkrlconf</b>(8), <b>refind-install</b>(8), <b>refind-sb-healthcheck</b>(8), <b><a href="/docs/linux/man/8-efibootmgr/">efibootmgr</a></b>(8).</p>
<p><i>https://www.rodsbooks.com/refind/</i></p>
 <h2>AVAILABILITY</h2>
<p>The <b>refind-mkdefault</b> command is part of the <i>rEFInd</i> package and is available from Roderick W. Smith.</p>
