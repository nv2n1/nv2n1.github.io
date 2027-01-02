---
title: "ec2-metadata(8)"
name: "ec2-metadata"
section: "8"
letter: "e"
url: "/docs/linux/man/8-ec2-metadata/"
description: "ec2-metadata – Retrieve instance metadata from within a running EC2 instance"
---

<p>ec2-metadata – Retrieve instance metadata from within a running EC2 instance</p> <h2>SYNOPSIS</h2>
<pre><code>ec2-metadata [options]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ec2-metadata</b> program is a utility to retrieve EC2 instance metadata from within a running EC2 instance.</p>
<p>Instance metadata is data about your instance that you can use to configure or manage the running instance. Instance metadata is divided into categories, for example, host name, events, and security groups.</p>
<p>You can also use instance metadata to access user data that you specified when launching your instance. For example, you can specify parameters for configuring your instance, or include a simple script. You can build generic AMIs and use user data to modify the configuration files supplied at launch time. For example, if you run web servers for various small businesses, they can all use the same generic AMI and retrieve their content from the Amazon S3 bucket that you specify in the user data at launch. To add a new customer at any time, create a bucket for the customer, add their content, and launch your AMI with the unique bucket name provided to your code in the user data. If you launch more than one instance at the same time, the user data is available to all instances in that reservation. Each instance that is part of the same reservation has a unique ami-launch-index number, allowing you to write code that controls what to do. For example, the first host might elect itself as an initial master node in a cluster.</p>
 <h2>OPTIONS</h2>
<p><b>ec2-metadata</b> will print all known metadata fields by default. The following options can be used to restrict the output to the selected fields.</p>

<dl> 
<dt><b>--all</b></dt> 
<dd>Show all metadata information for this host (also default).</dd> 
<dt><b>-a/--ami-id</b></dt> 
<dd>The AMI ID used to launch this instance</dd> 
<dt><b>-l/--ami-launch-index</b></dt> 
<dd>The index of this instance in the reservation (per AMI).</dd> 
<dt><b>-m/--ami-manifest-path</b></dt> 
<dd>The manifest path of the AMI with which the instance was launched.</dd> 
<dt><b>-n/--ancestor-ami-ids</b></dt> 
<dd>The AMI IDs of any instances that were rebundled to create this AMI.</dd> 
<dt><b>-b/--block-device-mapping</b></dt> 
<dd>Defines native device names to use when exposing virtual devices.</dd> 
<dt><b>-i/--instance-id</b></dt> 
<dd>The ID of this instance</dd> 
<dt><b>-t/--instance-type</b></dt> 
<dd>The type of instance to launch. For more information, see Instance Types.</dd> 
<dt><b>-h/--local-hostname</b></dt> 
<dd>The local hostname of the instance.</dd> 
<dt><b>-o/--local-ipv4</b></dt> 
<dd>Public IP address if launched with direct addressing; private IP address if launched with public addressing.</dd> 
<dt><b>-k/--kernel-id</b></dt> 
<dd>The ID of the kernel launched with this instance, if applicable.</dd> 
<dt><b>-z/--availability-zone</b></dt> 
<dd>The availability zone in which the instance launched. Same as placement</dd> 
<dt><b>-c/--product-codes</b></dt> 
<dd>Product codes associated with this instance.</dd> 
<dt><b>-p/--public-hostname</b></dt> 
<dd>The public hostname of the instance.</dd> 
<dt><b>-v/--public-ipv4</b></dt> 
<dd>NATted public IP Address</dd> 
<dt><b>-u/--public-keys</b></dt> 
<dd>Public keys. Only available if supplied at instance launch time</dd> 
<dt><b>-r/--ramdisk-id</b></dt> 
<dd>The ID of the RAM disk launched with this instance, if applicable.</dd> 
<dt><b>-e/--reservation-id</b></dt> 
<dd>ID of the reservation.</dd> 
<dt><b>-s/--security-groups</b></dt> 
<dd>Names of the security groups the instance is launched in. Only available if supplied at instance launch time</dd> 
<dt><b>-d/--user-data</b></dt> 
<dd>User-supplied data.Only available if supplied at instance launch time.</dd> 
<dt><b>-t/--tags</b></dt> 
<dd>Print EC2 resource tags if permitted in EC2 Instance Metadata Options.</dd> 
<dt><b>--quiet</b></dt> 
<dd>Don't print metadata keys</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Show summary of options.</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt> 1.</dt> 
<dd>Instance metadata and user data</dd>
</dl>
<p>https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-instance-metadata.html</p>
<dl> 
<dt> 2.</dt> 
<dd>EC2 Instance Metadata Query Tool</dd>
</dl>
<p>https://aws.amazon.com/code/ec2-instance-metadata-query-tool/</p>
<dl> 
<dt> 3.</dt> 
<dd>Work with instance tags in instance metadata</dd>
</dl>
<p>https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/Using_Tags.html#work-with-tags-in-IMDS</p>
