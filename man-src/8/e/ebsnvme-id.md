---
title: "ebsnvme-id(8)"
name: "ebsnvme-id"
section: "8"
letter: "e"
url: "/docs/linux/man/8-ebsnvme-id/"
description: "ebsnvme-id – Reads and prints EBS information from NVMe devices"
---

<p>ebsnvme-id – Reads and prints EBS information from NVMe devices</p> <h2>SYNOPSIS</h2>
<pre><code>ebsnvme-id [options] DEVICE</code></pre><h2>DESCRIPTION</h2>
<p><b>ebsnvme-id</b> uses the NVME Management Interface to read various metadata about NVME-attached EBS storage volumes. It can be used to retrive the EBS Volume ID or EC2 API device mapping value given the local block device name.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-v, --volume</b></dt> 
<dd>Return volume-id</dd> 
<dt><b>-b, --block-dev</b></dt> 
<dd>Return block device mapping</dd> 
<dt><b>-u, --udev</b></dt> 
<dd>Output data in format suitable for udev rules</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Show summary of options.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-nvme/">nvme</a></b>(1), <b>ec2-metadata</b>(1).</p>
<p>The storage chapter of the Amazon EC2 User Guide <br/> https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/Storage.html</p>
