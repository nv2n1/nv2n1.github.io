---
title: "VM::EC2::Instance::Metadata(3)"
name: "vm-ec2-instance-metadata"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-instance-metadata/"
description: "VM::EC2::Instance::Metadata – Object describing the metadata of a running instance"
---

<p>VM::EC2::Instance::Metadata – Object describing the metadata of a running instance</p> <h2>SYNOPSIS</h2>
<pre><code> # For use within a running EC2 instance only!
 use VM::EC2::Instance::Metadata;
 my $meta = VM::EC2::Instance::Metadata-&gt;new;
 # alternatively...
 my $meta = VM::EC2-&gt;instance_metadata;
 my $meta = $instance-&gt;metadata;
 # image information
 $image_id  = $meta-&gt;imageId;
 $index     = $meta-&gt;imageLaunchIndex;
 $path      = $meta-&gt;amiManifestPath;
 $location  = $meta-&gt;imageLocation;    # same as previous
 @ancestors = $meta-&gt;ancestorAmiIds;
 @ancestors = $meta-&gt;imageAncestorIds; # same as previous
 @codes     = $meta-&gt;productCodes;
 # launch and runtime information
 $inst_id   = $meta-&gt;instanceId;
 $kern_id   = $meta-&gt;kernelId;
 $rd_id     = $meta-&gt;ramdiskId;
 $res_id    = $meta-&gt;reservationId;
 $type      = $meta-&gt;instanceType;
 $zone      = $meta-&gt;availabilityZone;
 $userdata  = $meta-&gt;userData;
 @groups    = $meta-&gt;securityGroups;
 @keys      = $meta-&gt;publicKeys;
 $block_dev = $meta-&gt;blockDeviceMapping; # a hashref
 # Network information
 $priv_name = $meta-&gt;localHostname;
 $priv_name = $meta-&gt;privateDnsName;   # same as previous
 $priv_ip   = $meta-&gt;localIpv4;
 $priv_ip   = $meta-&gt;privateIpAddress;
 $mac       = $meta-&gt;mac;
 $pub_name  = $meta-&gt;publicHostname;
 $pub_name  = $meta-&gt;dnsName;          # same as previous
 $pub_ip    = $meta-&gt;publicIpv4;
 $pub_ip    = $meta-&gt;ipAddress;
 $interfaces= $meta-&gt;interfaces;       # a hashref
 # IAM information
 $iam_info   = $metadata-&gt;iam_info;         # a hashref
 $iam_role   = $metadata-&gt;iam_role;         # name of the role
 $credentials= $metadata-&gt;iam_credentials;  # VM::EC2::Security::Credentials object
 # Undocumented fields
 $action    = $meta-&gt;instanceAction;
 $profile   = $meta-&gt;profile;</code></pre><h2>DESCRIPTION</h2>
<p>This is an interface to the metadata that is provided to a running instance via the http://169.254.169.254/latest URL, as described in http://docs.amazonwebservices.com/AWSEC2/latest/UserGuide/index.html?instancedata-data-categories.html.</p>
<p>Each metadata object caches its values, so there is no overhead in calling a method repeatedly. Methods return scalar values, lists and hashrefs as appropriate.</p>
<p>The methods from this class should only be called within the context of a running EC2 instance. Attempts to call outside of this context will result in long delays as the module attempts to connect to an invalid hostname.</p> <h2>METHODS</h2> <h3>$meta = VM::EC2::Instance::Metadata-&gt;<b>new()</b></h3> <h3>$meta = $ec2-&gt;<b>instance_metadata()</b></h3> <h3>$meta = $instance-&gt;<b>metadata()</b></h3>
<p>You can create a new metadata object either using this class's <b>new()</b> constructor, or by calling an VM::EC2 object's <b>instance_metadata()</b> method, or by calling a VM::EC2::Instance object's metadata () method.</p> <h3>Methods that return scalar values</h3>
<p>The following methods all return single-valued results:</p>
<dl> 
<dt>Image information:</dt> 
<dd> <pre> imageId                -- ID of AMI used to launch this instance
 imageLaunchIndex       -- This index's launch index. If four instances
                           were launched by one $image-&gt;run_instances()
                           call, they will be numbered from 0 to 3.
 amiManifestPath        -- S3 path to the image
 imageLocation          -- Same as amiManifestPath(), for consistency with
                           VM::EC2::Image
    </pre> </dd> 
<dt>Launch and runtime information:</dt> 
<dd> <pre> instanceId             -- ID of this instance
 kernelId               -- ID of this instance's kernel.
 ramdiskId              -- This instance's ramdisk ID
 reservationId          -- This instance's reservation ID
 instanceType           -- Machine type, e.g. &quot;m1.small&quot;
 availabilityZone       -- This instance's availability zone.
 region                 -- This instance's region.
 endpoint               -- This instance's endpoint.
 userData               -- User data passed at launch time.
    </pre> </dd> 
<dt>Network information:</dt> 
<dd> <pre> localHostname          -- The instance hostname corresponding to its
                           internal EC2 IP address.
 privateDnsName         -- Same as localHostname(), for consistency with
                           VM::EC2::Instance
 localIpv4              -- The instance IP address on the internal EC2 network.
 privateIpAddress       -- Same as localIpv4(), for consistency with 
                           VM::EC2::Instance.
 mac                    -- This instance's MAC (ethernet) address.
 publicHostname         -- This instance's public hostname.
 dnsName                -- Same as publicHostname() for consistency with
                           VM::EC2::Instance.
 publicIpv4             -- This instance's public IP address.
 ipAddress              -- Same as publicIpv4() for consistency with
                           VM::EC2::Instance.
    </pre> </dd> 
<dt>IAM information</dt> 
<dd>These routines return information about the instance's IAM role, if any. These calls also provide a temporary security credentials for making EC2 calls, as described here: http://docs.amazonwebservices.com/AWSEC2/latest/UserGuide/UsingIAM.html. <p>Note that these routines require installation of the perl JSON module, and will cause a fatal error if this module cannot be loaded.</p>  <pre> iam_info               -- Returns a hash containing the fields 'LastUpdated',
                           'InstanceProfileArn', and 'InstanceProfileId'. These
                           provide information about the instance's IAM role.
 iam_role               -- Returns the IAM role name for the currently running
                           instance.
 iam_credentials        -- Returns a VM::EC2::Security::Credentials object that can
                           be passed to VM::EC2-&gt;new(-security_token=&gt;$credentials).
    </pre> </dd> 
<dt>Unknown information:</dt> 
<dd> <pre> profile                -- An undocumented field that contains the virtualization
                           type in the form &quot;default-paravirtual&quot;.
 instanceAction         -- Undocumented metadata field named &quot;instance-action&quot;
    </pre> </dd>
</dl> <h3>Methods that return lists</h3>
<p>The following methods all return lists.</p>
<dl> 
<dt>Image information</dt> 
<dd> <pre> ancestorAmiIds        -- List of  AMIs from which the current one was derived
 imageAncestorIds      -- Same as ancestorAmiIds() but easier to read.
 productCodes          -- List of product codes applying to the image from which
                          this instance was launched.
    </pre> </dd> 
<dt>Launch and runtime information</dt> 
<dd> <pre> securityGroups        -- List of security groups to which this instance is assigned.
                          For non-VPC instances, this will be the security group
                          name. For VPC instances, this will be the security group ID.
 publicKeys            -- List of public key pair names attached to this instance.
    </pre> </dd>
</dl> <h3>Methods that return a hashref</h3>
<p>The following methods return a hashref for representing complex data structures:</p>
<dl> 
<dt>$devices = $meta-&gt;blockDeviceMapping</dt> 
<dd>This returns a hashref in which the keys are the names of instance block devices, such as &quot;/dev/sda1&quot;, and the values are the EC2 virtual machine names. For example:  <pre> x $meta-&gt;blockDeviceMapping
 0  HASH(0x9b4f2f8)
   '/dev/sda1' =&gt; 'root'
   '/dev/sda2' =&gt; 'ephemeral0'
   '/dev/sdg' =&gt; 'ebs1'
   '/dev/sdh' =&gt; 'ebs9'
   '/dev/sdi' =&gt; 'ebs10'
   'sda3' =&gt; 'swap'
    </pre> <p>For reasons that are not entirely clear, the swap device is reported as &quot;sda3&quot; rather than as &quot;/dev/sda3&quot;.</p> </dd> 
<dt>$interfaces = $meta-&gt;interfaces</dt> 
<dd>Returns a mapping of all virtual ethernet devices owned by this instance. This is primarily useful for VPC instances, which can have more than one device. The hash keys are the MAC addresses of each ethernet device, and the values are hashes that have the following keys:  <pre> mac
 localHostname
 localIpv4s        (an array ref)
 publicIpv4s       (an array ref)
 securityGroupIds  (an array ref)
 subnetId
 subnetIpv4CidrBlock
 vpcId
 vpcIpv4CidrBlock
    </pre> <p>For example:</p>  <pre>                                                                                                                                     D
 x $meta-&gt;interfaces        
 0 HASH(0x9b4f518)
   '12:31:38:01:b8:97' =&gt; HASH(0x9eaa090)
      'localHostname' =&gt; 'domU-12-31-38-01-B8-97.compute-1.internal'
      'localIpv4s' =&gt; ARRAY(0x9b4f8a8)
         0  '10.253.191.101'
      'mac' =&gt; '12:31:38:01:b8:97'
      'publicIpv4s' =&gt; ARRAY(0x9ea9e40)
         0  '184.73.241.210'
      'securityGroupIds' =&gt; ARRAY(0x9eaa490)
           empty array
      'subnetId' =&gt; undef
      'subnetIpv4CidrBlock' =&gt; undef
      'vpcId' =&gt; undef
      'vpcIpv4CidrBlock' =&gt; undef
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic VM::EC2::BlockDevice VM::EC2::State::Reason VM::EC2::State VM::EC2::Instance VM::EC2::Tag</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lincoln.stein@gmail.com&gt;.</p>
<p>Copyright (c) 2011 Ontario Institute for Cancer Research</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
