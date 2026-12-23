---
title: "systemd.image-filter(7)"
name: "systemd-image-filter"
section: "7"
letter: "s"
url: "/docs/linux/man/7-systemd-image-filter/"
description: "systemd.image-filter – Disk Image Dissection Filter"
---

<p>systemd.image-filter – Disk Image Dissection Filter</p> <h2>DESCRIPTION</h2>
<p>In systemd, whenever a disk image (DDI) implementing the <b>UAPI.2 Discoverable Partitions Specification</b>[1] is activated, a filter may be specified controlling which partitions to consider for mounting. Such a disk image dissection filter is a string that contains per-partition-type patterns, separated by colons (&quot;:&quot;). The individual rules consist of a partition identifier, an equal sign (&quot;=&quot;), and a shell globbing pattern applied to the GPT label string of the partition. See <b><a href="/docs/linux/man/7-glob/">glob</a></b>(7) for details on shell globbing.</p>
<p>The partition identifiers currently defined are: <b>root</b>, <b>usr</b>, <b>home</b>, <b>srv</b>, <b>esp</b>, <b>xbootldr</b>, <b>swap</b>, <b>root-verity</b>, <b>root-verity-sig</b>, <b>usr-verity</b>, <b>usr-verity-sig</b>, <b>tmp</b>, <b>var</b>. These identifiers match the relevant partition types in the Discoverable Partitions Specification, but are agnostic to CPU architectures.</p> <h2>USE</h2>
<p>Various systemd components that support operating with disk images support a <b>--image-filter=</b> command line option to specify the image filter to use. If no filter is specified all partitions in partition table are considered and no per-label filtering is applied (except that partitions with the &quot;_empty&quot; label are always ignored).</p>
<p>For the host root file system image itself <b><a href="/docs/linux/man/8-systemd-gpt-auto-generator/">systemd-gpt-auto-generator</a></b>(8) is responsible for processing the GPT partition table and making use of the included discoverable partitions. It accepts an image filter via the kernel command line option <b>systemd.image_filter=</b>.</p> <h2>EXAMPLES</h2>
<p>The following image filter string dictates that for the root file system partition only partitions shall be considered whose label begins with &quot;ParticleOS-&quot;. For the /usr/ partition the precise label &quot;ParticleOS_47110815&quot; is required.</p>
 <pre>root=ParticleOS-*:usr=ParticleOS_47110815</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>systemd-dissect</b>(1), <b><a href="/docs/linux/man/8-systemd-gpt-auto-generator/">systemd-gpt-auto-generator</a></b>(8), <b>systemd.image-policy</b>(7)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>UAPI.2 Discoverable Partitions Specification</dd>
</dl>
<p>https://uapi-group.org/specifications/specs/discoverable_partitions_specification</p>
