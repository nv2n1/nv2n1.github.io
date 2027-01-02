---
title: "VM::EC2::Staging::Server(3)"
name: "vm-ec2-staging-server"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-staging-server/"
description: "VM::EC2::Staging::Server – High level interface to EC2-based servers"
---

<p>VM::EC2::Staging::Server – High level interface to EC2-based servers</p> <h2>SYNOPSIS</h2>
<pre><code> use VM::EC2::Staging::Manager;
 # get a new staging manager
 my $ec2     = VM::EC2-&gt;new;
 my $staging = $ec2-&gt;staging_manager();                                         );
 # Fetch a server named 'my_server'. Create it if it does not already exist.
 my $server1 = $staging-&gt;get_server(-name              =&gt; 'my_server',
                                   -availability_zone  =&gt; 'us-east-1a',
                                   -architecture       =&gt; 'i386',
                                   -instance_type      =&gt; 't1.micro');
 # As above, but force a new server to be provisioned.
 my $server2 = $staging-&gt;provision_server(-name              =&gt; 'my_server',
                                          -availability_zone =&gt; 'us-east-1a',
                                          -architecture      =&gt; 'i386',
                                          -instance_type     =&gt; 't1.micro');
 # open up a terminal emulator in a separate window
 $server1-&gt;shell;
 
 # Run a command over ssh on the server. Standard in and out will be connected to
 # STDIN/OUT
 $server1-&gt;ssh('whoami');
 # run a command over ssh on the server, returning standard output as an array of lines or a
 # scalar string, similar to backticks (``)
 my @password_lines = $server1-&gt;scmd('cat /etc/passwd');
 # run a command on the server and read from it using a filehandle
 my $fh  = $server1-&gt;scmd_read('ls -R /usr/lib');
 while (&lt;$fh&gt;) { # do something }
 # run a command on the server and write to it using a filehandle
 my $fh  = $server1-&gt;scmd_write('sudo -s "cat &gt;&gt;/etc/fstab"');
 print $fh "/dev/sdf3 /mnt/demo ext3 0 2\n";
 close $fh;
 # provision and mount a 5 gig ext3 volume mounted on /opt, returning
 # VM::EC2::Staging::Volume object
 my $opt = $server1-&gt;provision_volume(-mtpt   =&gt; '/opt',
                                      -fstype =&gt; 'ext3',
                                      -size   =&gt; 5);
 # copy some data from the local filesystem onto the opt volume
 $server1-&gt;rsync("$ENV{HOME}/local_staging_volume/" =&gt; $opt);
 # same thing, but using server path name
 $server1-&gt;put("$ENV{HOME}/local_staging_volume/" =&gt; '/opt');
 # provision a volume attached to another server, and let the
 # system choose the filesystem and mount point for us
 my $backups = $server2-&gt;provision_volume(-name =&gt; 'Backup',
                                          -size =&gt; 10);
 # copy some data from opt to the new volume using rsync
 $server1-&gt;rsync($opt =&gt; "$backups/opt");
 
 # Do a block-level copy between disks - warning, the filesystem must be unmounted
 # before you attempt this.
 $backups-&gt;unmount;
 $server1-&gt;dd($opt =&gt; $backups);</code></pre><h2>DESCRIPTION</h2>
<p>VM::EC2::Staging::Server objects are an extension of VM::EC2::Instance to allow for higher-level access, including easy management of ssh keys, remote copying of data from one server to another, and executing of remote commands on the server from within Perl. See VM::EC2::Staging::Manager for an overview of staging servers and volumes.</p>
<p>Note that proper functioning of this module is heavily dependent on running on a host system that has access to ssh, rsync and terminal emulator command-line tools. It will most likely fail when run on a Windows host.</p> <h2>Staging Server Creation</h2>
<p>Staging servers are usually created via a staging manager's <b>get_server()</b> or <b>provision_server()</b> methods. See VM::EC2::Staging::Manager.</p>
<p>There is also a <b>new()</b> class method that is intended to be used internally in most cases. It is called like this:</p> <h3>$server = VM::EC2::Staging::Server-&gt;new(%args)</h3>
<p>With the arguments:</p>

<pre> -keyfile    path to the ssh public/private keyfile for this instance
 -username   username for remote login on this instance
 -instance   VM::EC2::Instance to attach this server to
 -manager    VM::EC2::Staging::Manager in same zone as the instance
</pre>
<p>Note that you will have to launch a staging manager, start an instance, and appropriate provision the SSH credentials for that instance before invoking <b>new()</b> directly.</p> <h2>Information about the Server</h2>
<p>VM::EC2::Staging::Server objects have all the methods of VM::EC2::Instance, such as <b>dnsName()</b>, but add several new methods. The new methods involving getting basic information about the server are listed in this section.</p> <h3>$name = $server-&gt;name</h3>
<p>This method returns the server's symbolic name, if any.</p>
<p>Servers can optionally be assigned a symbolic name at the time they are created by the manager's <b>get_server()</b> or <b>provision_server()</b> methods. The name persists as long as the underlying instance exists (including in stopped state for EBS-backed instances). Calling $manager-&gt;<b>get_server()</b> with this name returns the server object.</p> <h3>$ec2 = $server-&gt;ec2</h3>
<p>Return the VM::EC2 object associated with the server.</p> <h3>$ec2 = $server-&gt;endpoint</h3>
<p>Return the endpoint URL associated with this server.</p> <h3>$instance = $server-&gt;instance</h3>
<p>Return the VM::EC2::Instance associated with this server.</p> <h3>$file = $server-&gt;keyfile</h3>
<p>Return the full path to the SSH PEM keyfile used to log into this server.</p> <h3>$user = $server-&gt;username</h3>
<p>Return the name of the user (e.g. 'ubuntu') used to ssh into this server.</p> <h3>$manager = $server-&gt;manager</h3>
<p>Returns the VM::EC2::Staging::Manager that manages this server.</p> <h2>Lifecycle Methods</h2>
<p>The methods in this section manage the lifecycle of a server.</p> <h3>$flag = $server-&gt;ping</h3>
<p>The <b>ping()</b> method returns true if the server is running and is reachable via ssh. It is different from checking that the underlying instance is &quot;running&quot; via a call to current_status, because it also checks the usability of the ssh daemon, the provided ssh key and username, firewall rules, and the network connectivity.</p>
<p>The result of ping is cached so that subsequent invocations return quickly.</p> <h3>$result = $server-&gt;start</h3>
<p>Attempt to start a stopped server. The method will wait until a <b>ping()</b> is successful, or until a timeout of 120 seconds. The result code will be true if the server was successfully started and is reachable.</p>
<p>If you wish to start a set of servers without waiting for each one individually, then you may call the underling instance's <b>start()</b> method:</p>

<pre> $server-&gt;instance-&gt;start;
</pre>
<p>You may then wish to call the staging manager's <b>wait_for_instances()</b> method to wait on all of the servers to start:</p>

<pre> $manager-&gt;wait_for_servers(@servers);
</pre>
<p>Also check out $manager-&gt;<b>start_all_servers()</b>.</p> <h3>$result = $server-&gt;stop</h3>
<p>Attempt to stop a running server. The method will wait until the server has entered the &quot;stopped&quot; state before returning. It will return a true result if the underlying instance stopped successfully.</p>
<p>If you wish to stop a set of servers without waiting for each one individually, then you may call the underling instance's <b>start()</b> method:</p>

<pre> $server-&gt;instance-&gt;stop;
</pre>
<p>You may then wish to call the staging manager's <b>wait_for_instances()</b> method to wait on all of the servers to start:</p>

<pre> $status = $manager-&gt;wait_for_servers(@servers);
</pre>
<p>Also check out $manager-&gt;<b>stop_all_servers()</b>.</p> <h3>$result = $server-&gt;terminate</h3>
<p>Terminate a server and unregister it from the manager. This method will stop and wait until the server is terminated.</p>
<p>If you wish to stop a set of servers without waiting for each one individually, then you may call the underling instance's <b>start()</b> method:</p>

<pre> $server-&gt;instance-&gt;terminate;
</pre> <h2>Remote Shell Methods</h2>
<p>The methods in this section allow you to run remote commands on the staging server and interrogate the results. Since the staging manager handles the creation of SSH keys internally, you do not need to worry about finding the right public/private keypair.</p> <h3>$result = $server-&gt;ssh(@command)</h3>
<p>The <b>ssh()</b> method invokes a command on the remote server. You may provide the command line as a single string, or broken up by argument:</p>

<pre>  $server-&gt;ssh('ls -lR /var/log');
  $server-&gt;ssh('ls','-lR','/var/log');
</pre>
<p>The output of the command will appear on STDOUT and STDERR of the perl process. Input, if needed, will be read from STDIN. If no command is provided, then an interactive ssh session will be started on the remote server and the script will wait until you have logged out.</p>
<p>If the remote command was successful, the method result will be true.</p> <h3>$output = $server-&gt;scmd(@command)</h3>
<p>This is similar to <b>ssh()</b>, except that the standard output of the remote command will be captured and returned as the function result, similar to the way backticks work in perl:</p>

<pre> my $output = $server-&gt;scmd('date');
 print &quot;The localtime for the server is $output&quot;;
</pre> <h3>$fh = $server-&gt;scmd_write(@command)</h3>
<p>This method executes @command on the remote server, and returns a filehandle that is attached to the standard input of the command. Here is a slightly dangerous example that appends a line to /etc/passwd:</p>

<pre> my $fh = $server-&gt;scmd_write('sudo -s &quot;cat &gt;&gt;/etc/passwd&quot;');
 print $fh &quot;whoopsie:x:119:130::/nonexistent:/bin/false\n&quot;;
 close $fh;
</pre> <h3>$fh = $server-&gt;scmd_read(@command)</h3>
<p>This method executes @command on the remote server, and returns a filehandle that is attached to the standard output of the command. Here is an example of reading syslog:</p>

<pre> my $fh = $server-&gt;scmd_read('sudo cat /var/log/syslog');
 while (&lt;$fh&gt;) {
    next unless /kernel/;
    print $_;
 }
 close $fh;
</pre> <h3>$server-&gt;<b>shell()</b></h3>
<p>This method works in an X Windowing environment by launching a new terminal window and running an interactive ssh session on the server host. The terminal window is executed in a <b>fork()</b>ed session, so that the rest of the script continues running. If X Windows is not running, then the method behaves the same as calling <b>ssh()</b> with no arguments.</p>
<p>The terminal emulator to run is determined by calling the method <b>get_xterm()</b>.</p> <h2>Volume Management Methods</h2>
<p>The methods in this section allow you to create and manage volumes attached to the server. These supplement the EC2 facilities for creating and attaching EBS volumes with the ability to format the volumes with a variety of filesystems, and mount them at a desired location.</p> <h3>$volume = $server-&gt;provision_volume(%args)</h3>
<p>Provision and mount a new volume. If successful, the volume is returned as a VM::EC2::Staging::Volume object.</p>
<p>Arguments (default):</p>

<pre> -name         Symbolic name for the desired volume (autogenerated)
 -fstype       Filesystem type for desired volume (ext4)
 -size         Size for the desired volume in GB (1)
 -mtpt         Mountpoint for this volume (/mnt/Staging/$name)
 -mount        Alias for -mtpt
 -volume_id    ID of existing volume to attach &amp; mount (none)
 -snapshot_id  ID of existing snapshot to use to create this volume (none)
 -reuse        Reuse an existing managed volume of same name (false)
 -label        Disk label to assign during formatting ($name)
 -uuid         UUID to assign during formatting (none)
</pre>
<p>None of the arguments are required, and reasonable defaults will be chosen if they are missing.</p>
<p>The <b>-name</b> argument specifies the symbolic name to be assigned to the newly-created staging volume. The name allows the staging manager to retrieve this volume at a later date if it is detached from the server and returned to the available pool. If no name is provided, then an arbitrary one will be autogenerated.</p>
<p>The <b>-fstype</b> argument specifies the filesystem to be generated on the volume, ext4 by default. The following filesystems are currently supported: ext2, ext3, ext4, xfs, reiserfs, jfs, ntfs, nfs, vfat, msdos. In addition, you can specify a filesystem of &quot;raw&quot;, which means to provision and attach the volume to the server, but not to format it. This can be used to set up LVM and RAID devices. Note that if the server does not currently have the package needed to manage the desired filesystem, it will use &quot;apt-get&quot; to install it.</p>
<p>The <b>-mtpt</b> and <b>-mount</b> arguments (they are equivalent) specify the mount point for the volume on the server filesystem. The default is &quot;/mnt/Staging/$name&quot;, where $name is the symbolic name provided by -name or autogenerated. No checking is done on the sensibility of the mount point, so try to avoid mounting disks over essential parts of the system.</p>
<p><b>-volume_id</b> and <b>-snapshot_id</b> instruct the method to construct the staging volume from an existing EBS volume or snapshot. -volume_id is an EBS volume ID. If provided, the volume must be located in the server's availability zone and be in the &quot;available&quot; state. -snapshot_id is an EBS snapshot ID in the server's region. In no case will <b>provision_volume()</b> attempt to reformat the resulting volume, even if the -fstype argument is provided. However, in the case of a volume created from a snapshot, you may specify a -size argument larger than the snapshot and the filesystem will be dynamically resized to fill the requested space. This currently only works with ext2, ext3 and ext4 volumes, and cannot be used to make filesystems smaller.</p>
<p>If the <b>-reuse</b> argument is true, and a symbolic name is provided in <b>-name</b>, then the method will look for an available staging volume of the same name and mount this at the specified location. If no suitable staging volume is found, then the method will look for a snapshot created earlier from a staging volume of the same name. If neither a suitable volume nor a snapshot is available, then a new volume is provisioned. This is intended to support the following use case of synchronizing a filesystem somewhere to an EBS snapshot:</p>

<pre> my $server = $staging_manager-&gt;get_server('my_server');
 my $volume = $server-&gt;provision_volume(-name=&gt;'backup_1',
                                        -reuse  =&gt; 1,
                                        -fstype =&gt; 'ext3',
                                        -size   =&gt; 10);
 $volume-&gt;put('fred@gw.harvard.edu:my_music');
 $volume-&gt;create_snapshot('music_backups');
 $volume-&gt;delete;
</pre>
<p>The <b>-label</b> and <b>-uuid</b> arguments are used to set the volume label and UUID during formatting of new filesystems. The default behavior is to create no label and to allow the server to choose an arbitrary UUID.</p> <h3>$volume = $server-&gt;add_volume(%args)</h3>
<p>This is the same as <b>provision_volume()</b>.</p> <h3>@volumes = $server-&gt;<b>volumes()</b></h3>
<p>Return a list of all the staging volumes attached to this server. Unmanaged volumes, such as the root volume, are not included in the list.</p> <h3>$server-&gt;unmount_volume($volume)</h3>
<p>Unmount the volume $volume. The volume will remain attached to the server. This method will die with a fatal error if the operation fails.</p>
<p>See VM::EC2::Staging::Volume-&gt;<b>detach()</b> for the recommended way to unmount and detach the volume.</p> <h3>$server-&gt;detach_volume($volume)</h3>
<p>Unmount and detach the volume from the server, waiting until EC2 reports that the detachment completed. A fatal error will occur if the operation fails.</p> <h3>$server-&gt;mount_volume($volume [,$mountpt])</h3>
<p>Mount the volume $volume using the mount information recorded inside the VM::EC2::Staging::Volume object (returned by its <b>mtpt()</b> and <b>mtdev()</b> methods). If the volume has not previously been mounted on this server, then it will be attached to the server and a new mountpoint will be allocated automatically. You can change the mount point by specifying it explicitly in the second argument.</p>
<p>Here is the recommended way to detach a staging volume from one server and attach it to another:</p>

<pre> $server1-&gt;detach_volume($volume);
 $server2-&gt;mount_volume($volume);
</pre>
<p>This method will die in case of error.</p> <h3>$server-&gt;remount_volume($volume)</h3>
<p>This is similar to <b>mount_volume()</b>, except that it will fail with a fatal error if the volume was not previously mounted on this server. This is to be used when temporarily unmounting and remounting a volume on the same server:</p>

<pre> $server-&gt;unmount_volume($volume);
 # do some work on the volume
 $server-&gt;remount_volume($volume)
</pre> <h3>$server-&gt;delete_volume($volume)</h3>
<p>Unmount, detach, and then delete the indicated volume entirely.</p> <h3>$snap = $server-&gt;create_snapshot($volume,$description)</h3>
<p>Unmount the volume, snapshot it using the provided description, and then remount the volume. If successful, returns the snapshot.</p>
<p>The snapshot is tagged with the identifying information needed to associate the snapshot with the staging volume. This information then used when creating new volumes from the snapshot with $server-&gt;provision_volume(-reuse=&gt;1).</p> <h2>Data Copying Methods</h2>
<p>The methods in this section are used to copy data from one staging server to another, and to copy data from a local file system to a staging server.</p> <h3>$result = $server-&gt;rsync($src1,$src2,$src3...,$dest)</h3>
<p>This method is a passthrough to VM::EC2::Staging::Manager-&gt;<b>rsync()</b>, and provides efficient file-level synchronization (rsync) file-level copying between one or more source locations and a destination location via an ssh tunnel. Copying among arbitrary combinations of local and remote filesystems is supported, with the caveat that the remote filesystems must be contained on volumes and servers managed by this module (see below for a workaround).</p>
<p>You may provide two or more directory paths. The last path will be treated as the copy destination, and the source paths will be treated as copy sources. All copying is performed using the -avz options, which activates recursive directory copying in which ownership, modification times and permissions are preserved, and compresses the data to reduce network usage.</p>
<p>Source paths can be formatted in one of several ways:</p>

<pre> /absolute/path 
      Copy the contents of the directory /absolute/path located on the
      local machine to the destination. This will create a
      subdirectory named &quot;path&quot; on the destination disk. Add a slash
      to the end of the path (i.e. &quot;/absolute/path/&quot;) in order to
      avoid creating this subdirectory on the destination disk.
 ./relative/path
      Relative paths work the way you expect, and depend on the current
      working directory. The terminating slash rule applies.
 $staging_server:/absolute/path
     Pass a staging server object and absolute path to copy the contents
     of this path to the destination disk. Because of string interpolation
     you can include server objects in quotes: &quot;$my_server:/opt&quot;
 $staging_server:relative/path
     This form will copy data from paths relative to the remote user's home
     directory on the staging server. Typically not very useful, but supported.
 $staging_volume
      Pass a VM::EC2::Staging::Volume to copy the contents of the
      volume to the destination disk starting at the root of the
      volume. Note that you do *not* need to have any knowledge of the
      mount point for this volume in order to copy its contents.
 $staging_volume:/absolute/path
      Copy a subdirectory of a staging volume to the destination disk.
      The root of the volume is its top level, regardless of where it
      is mounted on the staging server.  Because of string
      interpolation magic, you can enclose staging volume object names
      in quotes in order to construct the path, as in
      &quot;$picture_volume:/family/vacations/&quot;. As in local paths, a
      terminating slash indicates that the contents of the last
      directory in the path are to be copied without creating the
      enclosing directory on the desetination. Note that you do *not*
      need to have any knowledge of the mount point for this volume in
      order to copy its contents.
 $staging_volume:absolute/path
 $staging_volume/absolute/path
     These are alternatives to the previous syntax, and all have the
     same effect as $staging_volume:relative/path. There is no
</pre>
<p>The same syntax is supported for destination paths, except that it makes no difference whether a path has a trailing slash or not.</p>
<p>Note that neither the source nor destination paths need to reside on this server.</p>
<p>See VM::EC2::Staging::Manager-&gt;<b>rsync()</b> for examples and more details.</p> <h3>$server-&gt;dd($source_vol=&gt;$dest_vol)</h3>
<p>This method is a passthrough to VM::EC2::Staging::Manager-&gt;<b>dd()</b>, and performs block-level copying of the contents of $source_vol to $dest_vol by using dd over an SSH tunnel, where both source and destination volumes are VM::EC2::Staging::Volume objects. The volumes must be attached to a server but not mounted. Everything in the volume, including its partition table, is copied, allowing you to make an exact image of a disk.</p>
<p>The volumes do <b>not</b> actually need to reside on this server, but can be attached to any staging server in the zone.</p> <h3>$server-&gt;put($source1,$source2,$source3,...,$dest)</h3>
<p>Use rsync to copy the indicated source directories into the destination path indicated by $dest. The destination is either a path on the server machine, or a staging volume object mounted on the server (string interpolation is accepted). The sources can be local paths on the machine the perl script is running on, or any of the formats described for <b>rsync()</b>.</p>
<p>Examples:</p>

<pre> $server1-&gt;put(&quot;$ENV{HOME}/my_pictures&quot;     =&gt; '/var/media');
 $server1-&gt;put(&quot;$ENV{HOME}/my_pictures&quot;,&quot;$ENV{HOME}/my_audio&quot; =&gt; '/var/media');
 $server1-&gt;put(&quot;$ENV{HOME}/my_pictures&quot;     =&gt; &quot;$backup_volume/home_media&quot;);
 $server1-&gt;put(&quot;fred@gw.harvard.edu:media/&quot; =&gt; &quot;$backup_volume/home_media&quot;);
</pre> <h3>$server-&gt;get($source1,$source2,$source3,...,$dest)</h3>
<p>Use rsync to copy the indicated source directories into the destination path indicated by $dest. The source directories are either paths on the server, or staging volume(s) mounted on the server (string interpolation to indicate subdirectories on the staging volume also works). The destination can be any of the path formats described for <b>rsync()</b>, including unmanaged hosts that accept ssh login.</p>
<p>Examples:</p>

<pre> $server1-&gt;get('/var/media' =&gt;&quot;$ENV{HOME}/my_pictures&quot;);
 $server1-&gt;get('/var/media','/usr/bin' =&gt; &quot;$ENV{HOME}/test&quot;);
 $server1-&gt;get(&quot;$backup_volume/home_media&quot; =&gt; &quot;$ENV{HOME}/my_pictures&quot;);
 $server1-&gt;get(&quot;$backup_volume/home_media&quot; =&gt; &quot;fred@gw.harvard.edu:media/&quot;);
</pre> <h2>Internal Methods</h2>
<p>This section documents internal methods. They are not intended for use by end-user scripts but may be useful to know about during subclassing. There are also additional undocumented methods that begin with a &quot;_&quot; character which you can explore in the source code.</p> <h3>$description = $server-&gt;volume_description($vol)</h3>
<p>This method is called to get the value of the Name tag assigned to new staging volume objects. The current value is &quot;Staging volume for $name created by VM::EC2::Staging::Server.&quot;</p>
<p>You will see these names associated with EBS volumes in the AWS console.</p> <h3>($ebs_device,$local_device) = $server-&gt;unused_block_device([$major_start])</h3>
<p>This method returns an unused block device path. It is invoked when provisioning and mounting new volumes. The behavior is to take the following search path:</p>

<pre> /dev/sdf1
 /dev/sdf2
 ...
 /dev/sdf15
 /dev/sdfg1
 ...
 /dev/sdp15
</pre>
<p>You can modify the search path slightly by providing a single character major start. For example, to leave all the sdf's free and to start the search at /dev/sdg:</p>

<pre> ($ebs_device,$local_device) = $server-&gt;unused_block_device('g');
</pre>
<p>The result is a two element list consisting of the unused device name from the perspective of EC2 and the server respectively. The issue here is that on some recent Linux kernels, the EC2 device /dev/sdf1 is known to the server as /dev/xvdf1. This module understands that complication and uses the EC2 block device name when managing EBS volumes, and the kernel block device name when communicating with the server.</p> <h3>$flag = $server-&gt;has_key($keyname)</h3>
<p>Returns true if the server has a copy of the private key corresponding to $keyname. This is used by the <b>rsync()</b> method to enable server to server data transfers.</p> <h3>$flag = $server-&gt;accepts_key($keyname)</h3>
<p>Returns true if the server has a copy of the public key part of $keyname in its .ssh/authorized_keys file. This is used by the <b>rsync()</b> method to enable server to server data transfers.</p> <h3>$up = $server-&gt;is_up([$new_value])</h3>
<p>Get/set the internal <b>is_up()</b> flag, which indicates whether the server is up and running. This is used to cache the results of the <b>ping()</b> method.</p> <h3>$path = $server-&gt;default_mtpt($volume)</h3>
<p>Given a staging volume, return its default mount point on the server ('/mnt/Staging/'.$volume-&gt;name). Can also pass a string corresponding to the volume's name.</p> <h3>$server-&gt;info(@message)</h3>
<p>Log a message to standard output, respecting the staging manager's <b>verbosity()</b> setting.</p> <h2>Subclassing</h2>
<p>For reasons having to do with the order in which objects are created, VM::EC2::Staging::Server is a wrapper around VM::EC2::Instance rather than a subclass of it. To access the VM::EC2::Instance object, you call the server object's <b>instance()</b> method. In practice this means that to invoke the underlying instance's method for, say, <b>start()</b> you will need to do this:</p>

<pre>  $server-&gt;instance-&gt;start();
</pre>
<p>rather than this:</p>

<pre>  $server-&gt;SUPER::start();
</pre>
<p>You may subclass VM::EC2::Staging::Server in the usual way.</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Instance VM::EC2::Volume VM::EC2::Snapshot</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lincoln.stein@gmail.com&gt;.</p>
<p>Copyright (c) 2011 Ontario Institute for Cancer Research</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
