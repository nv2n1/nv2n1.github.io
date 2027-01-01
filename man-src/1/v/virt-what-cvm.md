---
title: "virt-what-cvm(1)"
name: "virt-what-cvm"
section: "1"
letter: "v"
url: "/docs/linux/man/1-virt-what-cvm/"
description: "virt-what-cvm – detect if we are running in a confidential virtual machine"
---

<p>virt-what-cvm – detect if we are running in a confidential virtual machine</p> <h2>SUMMARY</h2>
<p>virt-what-cvm [options]</p> <h2>DESCRIPTION</h2>
<p>&quot;virt-what-cvm&quot; is a tool which can be used to detect if the program is running in a confidential virtual machine.</p>
<p>The program prints out a list of &quot;facts&quot; about the confidential virtual machine, derived from heuristics. One fact is printed per line.</p>
<p>If nothing is printed and the script exits with code 0 (no error), then it can mean <i>either</i> that the program is running on bare-metal <i>or</i> the program is running inside a non-confidential virtual machine, <i>or</i> inside a type of confidential virtual machine which we don't know about or cannot detect.</p> <h2>FACTS</h2>
<dl> 
<dt><b>amd-sev</b></dt> 
<dd>This is a confidential guest running with AMD SEV technology <p>Status: tested on Fedora 37 QEMU+KVM</p> </dd> 
<dt><b>amd-sev-es</b></dt> 
<dd>This is a confidential guest running with AMD SEV-ES technology <p>Status: tested on Fedora 37 QEMU+KVM</p> </dd> 
<dt><b>amd-sev-snp</b></dt> 
<dd>This is a confidential guest running with AMD SEV-SNP technology <p>Status: tested on Microsoft Azure SEV-SNP CVM</p> <p>Status: tested on Fedora 38 QEMU+KVM SEV-SNP (devel snapshot)</p> </dd> 
<dt><b>intel-tdx</b></dt> 
<dd>This is a confidential guest running with Intel TDX technology <p>Status: tested on Microsoft Azure TDX CVM</p> </dd> 
<dt><b>hyperv-hcl</b></dt> 
<dd>This is a confidential guest running unenlightened under the HyperV (Azure) HCL (Host Compatibility Layer). This will be paired with <b>amd-sev-snp</b>. <p>Status: tested on Microsoft Azure SEV-SNP &amp; TDX CVM</p> </dd> 
<dt><b>s390-protvirt</b></dt> 
<dd>This is a confidential guest running on s390x with the Protected Virtualization (Secure Execution) technology</dd>
</dl> <h2>EXIT STATUS</h2>
<p>Programs that use or wrap &quot;virt-what-cvm&quot; should check that the exit status is 0 before they attempt to parse the output of the command.</p>
<p>A non-zero exit status indicates some error, for example, an unrecognized command line argument. If the exit status is non-zero then the output &quot;facts&quot; (if any were printed) cannot be guaranteed and should be ignored.</p>
<p>The exit status does <i>not</i> have anything to do with whether the program is running on baremetal or under confidential virtualization, nor with whether &quot;virt-what-cvm&quot; managed detection &quot;correctly&quot; (which is basically unknowable given the large variety of virtualization systems out there)</p> <h2>RUNNING VIRT-WHAT-CVM FROM OTHER PROGRAMS</h2>
<p>&quot;virt-what-cvm&quot; is designed so that you can easily run it from other programs or wrap it up in a library.</p>
<p>Your program should check the exit status (see the section above).</p> <h2>IMPORTANT NOTE</h2>
<p>This program detects whether it is likely to be running within a known confidential VM, but does <i>NOT</i> prove that the environment is trustworthy. To attain trust in the environment requires an attestation report for the virtual machine, which is then verified by an already trusted 3rd party.</p>
<p>The hardware features that this program relies on to establish facts about the confidential virtualization environment, are those features whose behaviour will be proved by verification of an attestation report.</p>
<p>This program <i>MAY</i> have false positives. ie it may report that it is a confidential VM when it is in fact a non-confidential VM faking it.</p>
<p>This program <i>SHOULD NOT</i> have false negatives. ie it should not fail to report existance of a confidential VM. Caveat that this only applies to environments which have been explicitly tested.</p>
<p>If this program does print a fact, this can be used for enabling or disabling use of certain features, according to whether they are appropriate for a confidential environment. None the less, the VM <i>MUST NOT</i> be trusted until an attestation report is verified.</p>
<p>As a protection against false negatives from this tool, environments requiring high assurance should take one or more of these measures:</p>

<pre> * The facts reported by this program I&lt;SHOULD&gt; should be measured
   into one of the TPM PCRs
 * The attestation report I&lt;SHOULD&gt; cover the facts reported by
   this program
 * The attestation report I&lt;SHOULD&gt; should cover the enablement
   status of any features affected by decisions involving facts
   reported by this tool
</pre> <h2>SEE ALSO</h2>
<p>&lt;http://people.redhat.com/~rjones/virt-what/&gt;, &lt;https://github.com/Azure/confidential-computing-cvm-guest-attestation&gt;, &lt;https://virtee.io/&gt;</p> <h2>AUTHORS</h2>
<p>Daniel P. Berrangé &lt;berrange @ redhat . com&gt;</p> <h2>COPYRIGHT</h2>
<p>(C) Copyright 2023 Red Hat Inc., &lt;http://people.redhat.com/~rjones/virt-what/&gt;</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 675 Mass Ave, Cambridge, MA 02139, USA.</p> <h2>REPORTING BUGS</h2>
<p>Bugs can be viewed on the Red Hat Bugzilla page: &lt;https://bugzilla.redhat.com/&gt;.</p>
<p>If you find a bug in virt-what-cvm, please follow these steps to report it:</p>
<dl> 
<dt>1. Check for existing bug reports</dt> 
<dd>Go to &lt;https://bugzilla.redhat.com/&gt; and search for similar bugs. Someone may already have reported the same bug, and they may even have fixed it.</dd> 
<dt>2. Capture debug and error messages</dt> 
<dd>Run  <pre> virt-what-cvm -d &gt; virt-what-cvm.log 2&gt;&amp;1
    </pre> <p>and keep <i>virt-what-cvm.log</i>. It may contain error messages which you should submit with your bug report.</p> </dd> 
<dt>3. Get version of virt-what-cvm.</dt> 
<dd>Run  <pre> virt-what-cvm --version
    </pre> </dd> 
<dt>4. Submit a bug report.</dt> 
<dd>Go to &lt;https://bugzilla.redhat.com/&gt; and enter a new bug. Please describe the problem in as much detail as possible. <p>Remember to include the version numbers (step 3) and the debug messages file (step 2) and as much other detail as possible.</p> </dd> 
<dt>5. Assign the bug to rjones @ redhat.com</dt> 
<dd>Assign or reassign the bug to <b>rjones @ redhat.com</b> (without the spaces). You can also send me an email with the bug number if you want a faster response.</dd>
</dl>
