---
title: "systemd.image-policy(7)"
name: "systemd-image-policy"
section: "7"
letter: "s"
url: "/docs/linux/man/7-systemd-image-policy/"
description: "systemd.image-policy – Disk Image Dissection Policy"
---

<p>systemd.image-policy – Disk Image Dissection Policy</p> <h2>DESCRIPTION</h2>
<p>In systemd, whenever a disk image (DDI) implementing the <b>UAPI.2 Discoverable Partitions Specification</b>[1] is activated, a policy may be specified controlling which partitions to mount and what kind of cryptographic protection to require, and which type of filesystem is allowed. Such a disk image dissection policy is a string that contains per-partition-type rules, separated by colons (&quot;:&quot;). The individual rules consist of a partition identifier, an equal sign (&quot;=&quot;), and one or more flags which may be set per partition. If multiple flags are specified per partition they are separated by a plus sign (&quot;+&quot;).</p>
<p>The partition identifiers currently defined are: <b>root</b>, <b>usr</b>, <b>home</b>, <b>srv</b>, <b>esp</b>, <b>xbootldr</b>, <b>swap</b>, <b>root-verity</b>, <b>root-verity-sig</b>, <b>usr-verity</b>, <b>usr-verity-sig</b>, <b>tmp</b>, <b>var</b>. These identifiers match the relevant partition types in the Discoverable Partitions Specification, but are agnostic to CPU architectures. If the partition identifier is left empty it defines the <i>default</i> policy for partitions defined in the Discoverable Partitions Specification for which no policy flags are explicitly listed in the policy string.</p>
<p>The following partition policy flags are defined that dictate the existence/absence, the use, and the protection level of partitions:</p>

<p>•<b>unprotected</b> for partitions that shall exist and be used, but shall come without cryptographic protection, lacking both Verity authentication and LUKS encryption.</p>

<p>•<b>verity</b> for partitions that shall exist and be used, with Verity authentication. (Note: if a DDI image carries a data partition, along with a Verity partition and a signature partition for it, and only the <b>verity</b> flag is set (<b>signed</b> is not), then the image will be set up with Verity, but the signature data will not be used. Or in other words: any DDI with a set of partitions that qualify for <b>signature</b> also implicitly qualifies for <b>verity</b>, and in fact also <b>unprotected</b>).</p>

<p>•<b>signed</b> for partitions that shall exist and be used, with Verity authentication, which are also accompanied by a PKCS#7 signature of the Verity root hash.</p>

<p>•<b>encrypted</b> for partitions which shall exist and be used and are encrypted with LUKS.</p>

<p>•<b>unused</b> for partitions that shall exist but shall not be used.</p>

<p>•<b>absent</b> for partitions that shall not exist on the image.</p>
<p>The following filesystem policy flags are defined that dictate which filesystem types are allowed for which partition:</p>
<p><b>Table 1.  Filesystems types supported by the policy</b></p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Filesystem flag</b></td> </tr> <tr> <td>&quot;btrfs&quot;</td> </tr> <tr> <td>&quot;erofs&quot;</td> </tr> <tr> <td>&quot;ext4&quot;</td> </tr> <tr> <td>&quot;f2fs&quot;</td> </tr> <tr> <td>&quot;squashfs&quot;</td> </tr> <tr> <td>&quot;vfat&quot;</td> </tr> <tr> <td>&quot;xfs&quot;</td> </tr>
</table>

<p>By setting a combination of the flags above, alternatives can be declared. For example the combination <br/> &quot;unused+absent&quot; means: the partition may exist (in which case it shall not be used) or may be absent. The combination of &quot;unprotected+verity+signed+encrypted+unused+absent&quot; may be specified via the special shortcut &quot;open&quot;, and indicates that the partition may exist or may be absent, but if it exists is used, regardless of the protection level.</p>
<p>As special rule: if none of the flags above are set for a listed partition identifier, the default policy of <b>open</b> is implied, i.e. setting none of these flags listed above means effectively all flags listed above will be set.</p>
<p>The following partition policy flags are defined that dictate the state of specific GPT partition flags:</p>

<p>•<b>read-only-off</b>, <b>read-only-on</b> to require that the partitions have the read-only partition flag off or on.</p>

<p>•<b>growfs-off</b>, <b>growfs-on</b> to require that the partitions have the growfs partition flag off or on.</p>
<p>If both <b>read-only-off</b> and <b>read-only-on</b> are set for a partition, then the state of the read-only flag on the partition is not dictated by the policy. Setting neither flag is equivalent to setting both, i.e. setting neither of these two flags means effectively both will be set. A similar logic applies to <b>growfs-off</b>/<b>growfs-on</b>.</p>
<p>If partitions are not listed within an image policy string, the default policy flags are applied (configurable via an empty partition identifier, see above). If no default policy flags are configured in the policy string, it is implied to be &quot;absent+unused&quot;, except for the Verity partition and their signature partitions where the policy is automatically derived from minimal protection level of the data partition they protect, as encoded in the policy.</p> <h2>SPECIAL POLICIES</h2>
<p>The special image policy string &quot;*&quot; is short for &quot;use everything&quot;, i.e. is equivalent to:</p>
 <pre>=verity+signed+encrypted+unprotected+unused+absent</pre> <p>The special image policy string &quot;-&quot; is short for &quot;use nothing&quot;, i.e. is equivalent to:</p>
 <pre>=unused+absent</pre> <p>The special image policy string &quot;~&quot; is short for &quot;everything must be absent&quot;, i.e. is equivalent to:</p>
 <pre>=absent</pre> <h2>USE</h2>
<p>Most systemd components that support operating with disk images support a <b>--image-policy=</b> command line option to specify the image policy to use, and default to relatively open policies (typically the &quot;*&quot; policy, as described above), under the assumption that trust in disk images is established before the images are passed to the program in question.</p>
<p>For the host image itself <b><a href="/docs/linux/man/8-systemd-gpt-auto-generator/">systemd-gpt-auto-generator</a></b>(8) is responsible for processing the GPT partition table and making use of the included discoverable partitions. It accepts an image policy via the kernel command line option <b>systemd.image_policy=</b>.</p>
<p>Note that image policies do not dictate how the components will mount and use disk images — they only dictate which parts to avoid and which protection level and arrangement to require while mounting/using them. For example, <b><a href="/docs/linux/man/8-systemd-sysext/">systemd-sysext</a></b>(8) only cares for the /usr/ and /opt/ trees inside a disk image, and thus ignores any /home/ partitions (and similar) in all cases, which might be included in the image, regardless whether the configured image policy would allow access to it or not. Similar, <b><a href="/docs/linux/man/1-systemd-nspawn/">systemd-nspawn</a></b>(1) is not going to make use of any discovered swap device, regardless of whether the policy would allow that or not.</p>
<p>Use the <b>image-policy</b> command of the <b><a href="/docs/linux/man/1-systemd-analyze/">systemd-analyze</a></b>(1) tool to analyze image policy strings, and determine what a specific policy string means for a specific partition.</p> <h2>EXAMPLES</h2>
<p>The following image policy string dictates one read-only Verity-enabled /usr/ partition must exist, plus encrypted root and swap partitions. All other partitions are ignored:</p>
 <pre>usr=verity+read-only-on:root=encrypted:swap=encrypted</pre> <p>The following image policy string dictates an encrypted, writable root file system, and optional /srv/ file system that must be encrypted if it exists and no swap partition may exist:</p>
 <pre>root=encrypted+read-only-off:srv=encrypted+absent:swap=absent</pre> <p>The following image policy string dictates a single root partition that may be encrypted, but does not have to be, and ignores swap partitions, and uses all other partitions if they are available, possibly with encryption.</p>
 <pre>root=unprotected+encrypted:swap=absent+unused:=unprotected+encrypted+absent</pre> <p>The following image policy string dictates a single root partition that can only be erofs or squashfs, and ignores swap partitions, and uses all other partitions if they are available, possibly with encryption.</p>
 <pre>root=erofs+squashfs:swap=absent+unused:=unprotected+encrypted+absent</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>systemd-dissect</b>(1), <b><a href="/docs/linux/man/8-systemd-gpt-auto-generator/">systemd-gpt-auto-generator</a></b>(8), <b><a href="/docs/linux/man/8-systemd-sysext/">systemd-sysext</a></b>(8), <b><a href="/docs/linux/man/1-systemd-analyze/">systemd-analyze</a></b>(1)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>UAPI.2 Discoverable Partitions Specification</dd>
</dl>
<p>https://uapi-group.org/specifications/specs/discoverable_partitions_specification</p>
