---
title: "mac_biba(4)"
name: "mac_biba"
section: "4"
letter: "m"
url: "/docs/linux/man/4-mac_biba/"
description: "mac_biba – Biba data integrity policy"
---

<p><code>mac_biba</code> – Biba data integrity policy</p> <h2>SYNOPSIS</h2>
<p>To compile Biba into your kernel, place the following lines in your kernel configuration file:</p><p>options MAC options MAC_BIBA</p><p>Alternately, to load the Biba module at boot time, place the following line in your kernel configuration file:</p><p>options MAC</p><p>and in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>mac_biba_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>mac_biba</code> policy module implements the Biba integrity model, which protects the integrity of system objects and subjects by means of a strict information flow policy. In Biba, all system subjects and objects are assigned integrity labels, made up of hierarchal grades, and non-hierarchal components. Together, these label elements permit all labels to be placed in a partial order, with information flow protections based on a dominance operator describing the order. The hierarchal grade field is expressed as a value between 0 and 65535, with higher values reflecting higher integrity. The non-hierarchal compartment field is expressed as a set of up to 256 components, numbered from 0 to 255. A complete label consists of both hierarchal and non-hierarchal elements.</p>
<p>Three special label values exist:</p>
<table> <tr> <td><b>Label</b></td> <td><b>Comparison</b></td> </tr> <tr> <td><code>biba/low</code></td> <td>lower than all other labels</td> </tr> <tr> <td><code>biba/equal</code></td> <td>equal to all other labels</td> </tr> <tr> <td><code>biba/high</code></td> <td>higher than all other labels</td> </tr>
</table>
<p>The “<code>biba/high</code>” label is assigned to system objects which affect the integrity of the system as a whole. The “<code>biba/equal</code>” label may be used to indicate that a particular subject or object is exempt from the Biba protections. These special label values are not specified as containing any compartments, although in a label comparison, “<code>biba/high</code>” appears to contain all compartments, “<code>biba/equal</code>” the same compartments as the other label to which it is being compared, and “<code>biba/low</code>” none.</p>
<p>In general, Biba access control takes the following model:</p>
<ul> <li>A subject at the same integrity level as an object may both read from and write to the object as though Biba protections were not in place.</li> <li>A subject at a higher integrity level than an object may write to the object, but not read the object.</li> <li>A subject at a lower integrity level than an object may read the object, but not write to the object.</li> <li>If the subject and object labels may not be compared in the partial order, all access is restricted.</li>
</ul>
<p>These rules prevent subjects of lower integrity from influencing the behavior of higher integrity subjects by preventing the flow of information, and hence control, from allowing low integrity subjects to modify either a high integrity object or high integrity subjects acting on those objects. Biba integrity policies may be appropriate in a number of environments, both from the perspective of preventing corruption of the operating system, and corruption of user data if marked as higher integrity than the attacker. In traditional trusted operating systems, the Biba integrity model is used to protect the Trusted Code Base (TCB).</p>
<p>The Biba integrity model is similar to mac_lomac(4), with the exception that LOMAC permits access by a higher integrity subject to a lower integrity object, but downgrades the integrity level of the subject to prevent integrity rules from being violated. Biba is a fixed label policy in that all subject and object label changes are explicit, whereas LOMAC is a floating label policy.</p>
<p>The Biba integrity model is also similar to mac_mls(4), with the exception that the dominance operator and access rules are reversed, preventing the downward flow of information rather than the upward flow of information. Multi-Level Security (MLS) protects the confidentiality, rather than the integrity, of subjects and objects.</p> <h3>Label Format</h3>
<p>Almost all system objects are tagged with an effective, active label element, reflecting the integrity of the object, or integrity of the data contained in the object. In general, objects labels are represented in the following form:</p>

<p><code>biba/</code><var>grade</var>:<var>compartments</var></p>
<p>For example:</p> <pre>biba/10:2+3+6
biba/low</pre> <p>Subject labels consist of three label elements: an effective (active) label, as well as a range of available labels. This range is represented using two ordered Biba label elements, and when set on a process, permits the process to change its active label to any label of greater or equal integrity to the low end of the range, and lesser or equal integrity to the high end of the range. In general, subject labels are represented in the following form:</p>

<p><code>biba/</code><var>effectivegrade</var>:<var>effectivecompartments</var>(<var>lograde</var>:<var>locompartments-</var></p>
<p><var>higrade</var>:<var>hicompartments</var></p><p>)</p><p>For example:</p> <pre>biba/10:2+3+6(5:2+3-20:2+3+4+5+6)
biba/high(low-high)</pre> <p>Valid ranged labels must meet the following requirement regarding their elements:</p>

<p><var>rangehigh</var> ≥ <var>effective</var> ≥ <var>rangelow</var></p>
<p>One class of objects with ranges currently exists, the network interface. In the case of the network interface, the effective label element references the default label for packets received over the interface, and the range represents the range of acceptable labels of packets to be transmitted over the interface.</p> <h3>Runtime Configuration</h3>
<p>The following <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) MIBs are available for fine-tuning the enforcement of this MAC policy.</p>
<dl> 
<dt><var>security.mac.biba.enabled</var></dt> 
<dd>Enables enforcement of the Biba integrity policy. (Default: 1).</dd> 
<dt><var>security.mac.biba.ptys_equal</var></dt> 
<dd>Label pty(4)s as “<code>biba/equal</code>” upon creation. (Default: 0).</dd> 
<dt><var>security.mac.biba.revocation_enabled</var></dt> 
<dd>Revoke access to objects if the label is changed to dominate the subject. (Default: 0).</dd>
</dl> <h2>SEE ALSO</h2>
<p>mac(4), mac_bsdextended(4), mac_ifoff(4), mac_lomac(4), mac_mls(4), mac_none(4), mac_partition(4), mac_portacl(4), mac_seeotheruids(4), mac_test(4), maclabel(7), mac(9)</p> <h2>HISTORY</h2>
<p>The <code>mac_biba</code> policy module first appeared in FreeBSD 5.0 and was developed by the TrustedBSD Project.</p> <h2>AUTHORS</h2>
<p>This software was contributed to the FreeBSD Project by Network Associates Labs, the Security Research Division of Network Associates Inc. under DARPA/SPAWAR contract N66001-01-C-8035 (“CBOSS”), as part of the DARPA CHATS research program.</p>
