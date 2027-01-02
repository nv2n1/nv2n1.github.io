---
title: "VM::EC2::Staging::Volume(3)"
name: "vm-ec2-staging-volume"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-staging-volume/"
description: "VM::EC2::Staging::Volume – High level functions for provisioning and populating EC2 volumes"
---

<p>VM::EC2::Staging::Volume – High level functions for provisioning and populating EC2 volumes</p> <h2>SYNOPSIS</h2>
<pre><code> use VM::EC2::Staging::manager;
 # get a new staging manager
 my $ec2     = VM::EC2-&gt;new;
 my $staging = $ec2-&gt;staging_manager();                                         );
 my $vol1 = $staging-&gt;get_volume(-name =&gt; 'Backup',
                                 -fstype =&gt; 'ext4',
                                 -size   =&gt; 11,
                                 -zone   =&gt; 'us-east-1a');
 # make a couple of directories in new volume
 $vol1-&gt;mkdir('pictures');
 $vol1-&gt;mkdir('videos');
 # use rsync to copy local files onto a subdirectory of this volume
 $vol1-&gt;put('/usr/local/my_pictures/' =&gt;'pictures');
 $vol1-&gt;put('/usr/local/my_videos/'   =&gt;'videos');
 # use rsync to to copy a set of files on the volume to a local directory 
 mkdir('/tmp/jpegs');
 $vol1-&gt;get('pictures/*.jpg','/tmp/jpegs');
 # note that these commands are executed on the remote server as root!
 @listing = $vol1-&gt;ls('-r','pictures');
 $vol1-&gt;chown('fred','pictures');
 $vol1-&gt;chgrp('nobody','pictures');
 $vol1-&gt;chmod('0700','pictures');
 $vol1-&gt;rm('-rf','pictures/*');
 $vol1-&gt;rmdir('pictures');
 # get some information about the volume
 my $mtpt     = $vol-&gt;mtpt;
 my $mtdev    = $vol-&gt;mtdev;
 my $mounted  = $vol-&gt;mounted;
 my $server   = $vol-&gt;server;
 # detach the volume
 $vol-&gt;detach;
 # delete the volume entirely
 $vol-&gt;delete;</code></pre><h2>DESCRIPTION</h2>
<p>This is a high-level interface to EBS volumes which is used in conjunction with VM::EC2::Staging::Manager and VM::EC2::Staging::Server. It is intended to ease the process of allocating and managing EBS volumes, and provides for completely automated filesystem creation, directory management, and data transfer to and from the volume.</p>
<p>You can use staging volumes without having to manually create and manage the instances needed to manipulate the volumes. As needed, the staging manager will create the server(s) needed to execute the desired actions on the volumes.</p>
<p>Staging volumes are wrappers around VM::EC2::Volume, and have all the methods associated with those objects. In addition to the standard EC2 volume characteristics, each staging volume in an EC2 region has a symbolic name, which can be used to retrieve previously-created volumes without remembering their volume ID. This symbolic name is stored in the tag StagingName. Volumes also have a filesystem type (stored in the tag StagingFsType). When a volume is mounted on a staging server, it will also have a mount point on the file system, and a mounting device (e.g. /dev/sdf1).</p> <h2>Staging Volume Creation</h2>
<p>Staging volumes are created via a staging manager's <b>get_volume()</b> or <b>provision_volume()</b> methods. See VM::EC2::Staging::Manager. One typical invocation is:</p>

<pre> my $ec2     = VM::EC2-&gt;new;
 my $manager = $ec2-&gt;staging_manager();                                         );
 my $vol = $manager-&gt;get_volume(-name =&gt; 'Backup',
                                -fstype =&gt; 'ext4',
                                -size   =&gt; 5,
                                -zone   =&gt; 'us-east-1a');
</pre>
<p>This will either retrieve an existing volume named &quot;Backup&quot;, or, if none exists, create a new one using the provided specification. Behind the scenes, a staging server will be allocated to mount the volume. The manager tries to conserve resources, and so will reuse a suitable running staging server if one is available.</p>
<p>The other typical invocation is:</p>

<pre> my $vol = $manager-&gt;provision_volume(-name =&gt; 'Backup',
                                      -fstype =&gt; 'ext4',
                                      -size   =&gt; 5,
                                      -zone   =&gt; 'us-east-1a');
</pre>
<p>This forces creation of a new volume with the indicated characteristics. If a volume of the same name already exists, this method will die with a fatal error (to avoid this, either wrap in an eval, or leave off the -name argument and let the manager pick a unique name for you).</p> <h2>Volume Information</h2>
<p>The methods in this section return status information about the staging volume.</p> <h3>$name = $vol-&gt;name([$newname])</h3>
<p>Get/set the symbolic name associated with this volume.</p> <h3>$mounted = $vol-&gt;mounted</h3>
<p>Returns true if the volume is currently mounted on a server.</p> <h3>$type = $vol-&gt;fstype</h3>
<p>Return the filesystem type requested at volume creation time.</p> <h3>$server = $vol-&gt;server</h3>
<p>Get the server associated with this volume, if any.</p> <h3>$device = $vol-&gt;mtdev</h3>
<p>Get the device that the volume is attached to, e.g. /dev/sdf1. If the volume is not attached to a server, returns undef.</p> <h3>$device = $vol-&gt;mtpt</h3>
<p>Get the mount point for this volume on the attached server. If the volume is not mounted, returns undef.</p> <h3>$ebs_vol = $vol-&gt;ebs</h3>
<p>Get the underlying EBS volume associated with the staging volume object.</p> <h3>$manager = $vol-&gt;manager</h3>
<p>Return the VM::EC2::Staging::Manager which manages this volume.</p> <h3>$string = $vol-&gt;<b>fstab_line()</b>;</h3>
<p>This method returns the line in /etc/fstab that would be necessary to mount this volume on the server to which it is currently attached at boot time. For example:</p>

<pre> /dev/sdf1 /mnt/staging/Backups ext4 defaults,nobootwait 0 2
</pre>
<p>You can add this to the current server's fstab using the following code fragment:</p>

<pre> my $server = $vol-&gt;server;
 my $fh = $server-&gt;scmd_write('sudo -s &quot;cat &gt;&gt;/etc/fstab&quot;');
 print $fh $vol-&gt;fstab,&quot;\n&quot;;
 close $fh;
</pre> <h3>$type = $vol-&gt;get_fstype</h3>
<p>Return the volume's actual filesystem type. This can be different from the requested type if it was later altered by running mkfs on the volume, or the contents of the disk were overwritten by a block-level dd command. As a side effect, this method sets <b>fstype()</b> to the current correct value.</p> <h2>Lifecycle Methods</h2>
<p>The methods in this section control the state of the volume.</p> <h3>$snapshot = $vol-&gt;create_snapshot('description')</h3>
<p>Create a VM::EC2::Snapshot of the volume with an optional description. This differs from the VM::EC2::Volume method of the same name in that it is aware of the mount state of the volume and will first try to unmount it so that the snapshot is clean. After the snapshot is started, the volume is remounted.</p> <h3>$snapshot = $vol-&gt;snapshot('description')</h3>
<p>Identical to <b>create_snapshot()</b>, but the method name is shorter.</p> <h3>$vol-&gt;mount($server [,$mtpt])</h3> <h3>$vol-&gt;<b>mount()</b></h3>
<p>Mount the volume on the indicated VM::EC2::Staging::Server, optionally at a named mount point on the file system. If the volume is already attached to a different server, it will be detached first. If any of these step fails, the method will die with a fatal error.</p>
<p>When called with no arguments, the volume is automounted on a staging server, creating or starting the server if necessary.</p> <h3>$vol-&gt;<b>unmount()</b></h3>
<p>Unmount the volume from wherever it is, but leave it attached to the staging server. If the volume is not already mounted, nothing happens.</p>
<p>Note that it is possible for a volume to be mounted on a <i>stopped</i> server, in which case the server will be started and the volume only unmounted when it is up and running.</p> <h3>$vol-&gt;<b>detach()</b></h3>
<p>Unmount and detach the volume from its current server, if any.</p>
<p>Note that it is possible for a volume to be mounted on a <i>stopped</i> server, in which case the server will be started and the volume only unmounted when it is up and running.</p> <h3>$vol-&gt;<b>delete()</b></h3>
<p>Delete the volume entirely. If it is mounted and/or attached to a server, it will be unmounted/detached first. If any steps fail, the method will die with a fatal error.</p> <h2>Data Operations</h2>
<p>The methods in this section operate on the contents of the volume. By and large, they operate with root privileges on the server machine via judicious use of sudo. Elevated permissions on the local machine (on which the script is running) are not needed.</p> <h3>$vol-&gt;get($source_on_vol_1,$source_on_vol_2,...,$dest)</h3>
<p>Invoke <b>rsync()</b> on the server to copy files &amp; directories from the indicated source locations on the staging volume to the destination. Source paths can be relative paths, such as &quot;media/photos/vacation&quot;, in which case they are relative to the top level of the mounted volume, or absolute paths, such as &quot;/usr/local/media/photos/vacation&quot;, in which case they are treated as absolute paths on the server on which the volume is mounted.</p>
<p>The destination can be a path on the local machine, a host:/path on a remote machine, a staging server and path in the form $server:/path, or a staging volume and path in the form &quot;$volume/path&quot;. See &quot;Instance Methods for Managing Staging Volumes&quot; in VM::EC2::Staging::Manager for more formats you can use.</p>
<p>As a special case, if you invoke <b>get()</b> with a single argument:</p>

<pre> $vol-&gt;get('/tmp/foo')
</pre>
<p>Then the entire volume will be rsynced into the destination directory /tmp/foo.</p> <h3>$vol-&gt;copy($source_on_vol_1,$source_on_vol_2,...,$dest)</h3>
<p>This is an alias for <b>get()</b>. It is intended to make it easier to read the intent of this command:</p>

<pre> $source_volume-&gt;copy($destination_volume);
</pre>
<p>Which basically makes a copy of $source_volume onto $destination_volume.</p> <h3>$vol-&gt;put($source1,$source2,$source3,...,$dest_on_volume)</h3>
<p>Invoke <b>rsync()</b> on the server to copy files &amp; directories from the indicated source locations a destination located on the staging volume. The rules for paths are the same as for the <b>get()</b> method and as described in &quot;Instance Methods for Managing Staging Volumes&quot; in VM::EC2::Staging::Manager .</p>
<p>As a special case, if you invoke <b>put()</b> with a single argument:</p>

<pre> $vol-&gt;put('/tmp/foo')
</pre>
<p>Then the local directory /tmp/foo will be copied onto the top level of the staging volume. To do something similar with multiple source directories, use '/' or '.' as the destination:</p>

<pre> $vol-&gt;put('/tmp/pictures','/tmp/audio' =&gt; '/');
</pre> <h3>$vol-&gt;dd($destination_volume)</h3>
<p>The <b>dd()</b> method performs a block level copy of the volume's disk onto the destination. The destination must be another staging volume.</p> <h3>$output = $vol-&gt;cmd($cmd,@args)</h3>
<p>This method runs command $cmd on the server that is mounting the volume using ssh. Before the command is run, the working directory is changed to the top level of the volume's mount point. Any arguments, switches, etc you wish to pass to the command can be provided as @args. The output of the command is returned as a string in a scalar context, or an array of lines in a list context.</p>
<p>Example:</p>

<pre> @log = $volume-&gt;cmd('tar cvf /tmp/archive.tar .');
</pre> <h3>$result = $vol-&gt;ssh($cmd,@args)</h3>
<p>This is similar to <b>cmd()</b>, except that the output of the command is sent to STDOUT and the method returns true if the command executed succcessfully on the remote machine. The <b>cmd()</b> and <b>ssh()</b> methods are equivalent to backticks are <b>system()</b> respectively.</p>
<p>Example:</p>

<pre> $volume-&gt;ssh('gzip /tmp/archive.tar') or die &quot;couldn't compress archive&quot;;
</pre> <h3>$output = $vol-&gt;df(@args)</h3> <h3>$output = $vol-&gt;ls(@args)</h3> <h3>$success = $vol-&gt;mkdir(@args)</h3> <h3>$success = $vol-&gt;chown(@args)</h3> <h3>$success = $vol-&gt;chgrp(@args)</h3> <h3>$success = $vol-&gt;chmod(@args)</h3> <h3>$success = $vol-&gt;cp(@args)</h3> <h3>$success = $vol-&gt;mv(@args)</h3> <h3>$success = $vol-&gt;rm(@args)</h3> <h3>$success = $vol-&gt;rmdir(@args)</h3>
<p>Each of these methods performs the same function as the like-named command-line function, after first changing the working directory to the top level of the volume. They behave as shown in the pseudocode below:</p>

<pre> chdir $vol-&gt;mtpt;
 sudo  $method @args
</pre>
<p>The <b>df()</b> and <b>ls()</b> methods return the output of their corresponding commands. In a scalar context each method returns a string corresponding to the output of running the command on the server to which the volume is attached. In a list context, the methods return one element per line of output.</p>
<p>For example:</p>

<pre> my $free      = $volume-&gt;df('.');  # free on current directory
 my ($percent) = $free =~ /(\d+)%/;
 warn &quot;almost out of space&quot; if $percent &gt; 90;
</pre>
<p>The other methods return a boolean value indicating successful execution of the command on the remote machine.</p>
<p>Command line switches can be passed along with other arguments:</p>

<pre> $volume-&gt;mkdir('-p','media/photos/vacation');
 $volume-&gt;chown('-R','fred','media');
</pre>
<p>With the exception of df, each of these commands runs as the superuser, so be careful how you call them.</p>
<p>You may run your own commands using the <b>cmd()</b> and <b>ssh()</b> methods. The former returns the output of the command. The latter returns a success code:</p>

<pre> @log = $volume-&gt;cmd('tar cvf /tmp/archive.tar .');
 $volume-&gt;ssh('gzip /tmp/archive.tar') or die &quot;couldn't compress archive&quot;;
</pre>
<p>Before calling any of these methods, the volume must be mounted and its server running. A fatal error will occur otherwise.</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Staging::Manager VM::EC2::Staging::Server VM::EC2::Instance VM::EC2::Volume VM::EC2::Snapshot</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lincoln.stein@gmail.com&gt;.</p>
<p>Copyright (c) 2012 Ontario Institute for Cancer Research</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
