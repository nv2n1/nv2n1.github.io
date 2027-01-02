---
title: "VM::EC2::Staging::Manager(3)"
name: "vm-ec2-staging-manager"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-staging-manager/"
description: "VM::EC2::Staging::Manager – Automate VMs and volumes for moving data in and out of cloud."
---

<p>VM::EC2::Staging::Manager – Automate VMs and volumes for moving data in and out of cloud.</p> <h2>SYNOPSIS</h2>
<pre><code> use VM::EC2::Staging::Manager;
 my $ec2     = VM::EC2-&gt;new(-region=&gt;'us-east-1');
 my $staging = $ec2-&gt;staging_manager(-on_exit     =&gt; 'stop', # default, stop servers when process exists
                                     -verbose     =&gt; 1,      # default, verbose progress messages
                                     -scan        =&gt; 1,      # default, scan region for existing staging servers and volumes
                                     -image_name  =&gt; 'ubuntu-precise-12.04',  # default server image
                                     -user_name   =&gt; 'ubuntu',                # default server login name
                                     );
 # Assuming an EBS image named ami-12345 is located in the US, copy it into 
 # the South American region, returning the AMI ID in South America
 my $new_image = $staging-&gt;copy_image('ami-12345','sa-east-1');
 # provision a new server, using defaults. Name will be assigned automatically
 my $server = $staging-&gt;provision_server(-availability_zone =&gt; 'us-east-1a');
 # retrieve a new server named "my_server", if one exists. If not, it creates one
 # using the specified options
 my $server = $staging-&gt;get_server(-name              =&gt; 'my_server',
                                   -availability_zone =&gt; 'us-east-1a',
                                   -instance_type     =&gt; 't1.micro');
 # open up an ssh session in an xterm
 $server-&gt;shell;
 # run a command over ssh on the server. See VM::EC2::Staging::Server
 $server-&gt;ssh('whoami');
 # run a command over ssh on the server, returning the result as an array of lines or a
 # scalar string, similar to backticks (``)
 my @password_lines = $server-&gt;scmd('cat /etc/passwd');
 # run a command on the server and read from it using a filehandle
 my $fh  = $server-&gt;scmd_read('ls -R /usr/lib');
 while (&lt;$fh&gt;) { # do something }
 # run a command on the server and write to it using a filehandle
 my $fh  = $server-&gt;scmd_write('sudo -s "cat &gt;&gt;/etc/fstab"');
 print $fh "/dev/sdf3 /mnt/demo ext3 0 2\n";
 close $fh;
 # Provision a new volume named "Pictures". Will automatically be mounted to a staging server in
 # the specified zone. Server will be created if needed.
 my $volume = $staging-&gt;provision_volume(-name              =&gt; 'Pictures',
                                         -fstype            =&gt; 'ext4',
                                         -availability_zone =&gt; 'us-east-1a',
                                         -size              =&gt; 2) or die $staging-&gt;error_str;
 # gets an existing volume named "Pictures" if it exists. Otherwise provisions a new volume;
 my $volume = $staging-&gt;get_volume(-name              =&gt; 'Pictures',
                                   -fstype            =&gt; 'ext4',
                                   -availability_zone =&gt; 'us-east-1a',
                                   -size              =&gt; 2) or die $staging-&gt;error_str;
 # copy contents of local directory /opt/test to remote volume $volume using rsync
 # See VM::EC2::Staging::Volume
 $volume-&gt;put('/opt/test/');
 # same thing, but first creating a subdirectory on the remote volume
 $volume-&gt;put('/opt/test/' =&gt; './mirrors/');
 # copy contents of remote volume $volume to local directory /tmp/test using rsync
 $volume-&gt;get('/tmp/test');
 # same thing, but from a subdirectory of the remote volume
 $volume-&gt;get('./mirrors/' =&gt; '/tmp/test');
 # server to server transfer (works both within and between availability regions)
 my $south_america = VM::EC2-&gt;new(-region=&gt;'sa-east-1')-&gt;staging_manager;    # create a staging manager in Sao Paolo
 my $volume2 = $south_america-&gt;provision_volume(-name              =&gt; 'Videos',
                                                -availability_zone =&gt; 'sa-east-1a',
                                                -size              =&gt; 2);
 $staging-&gt;rsync("$volume/mirrors" =&gt; "$volume2/us-east");
 $staging-&gt;stop_all_servers();
 $staging-&gt;start_all_servers();
 $staging-&gt;terminate_all_servers();
 $staging-&gt;force_terminate_all_servers();</code></pre><h2>DESCRIPTION</h2>
<p>VM::EC2::Staging::Manager manages a set of EC2 volumes and servers in a single AWS region. It was primarily designed to simplify the process of provisioning and populating volumes, but it also provides a handy set of ssh commands that allow you to run remote commands programmatically.</p>
<p>The manager also allows you to copy EBS-backed AMIs and their attached volumes from one region to another, something that is otherwise difficult to do.</p>
<p>The main classes are:</p>

<pre> VM::EC2::Staging::Manager -- A set of volume and server resources in
                              a single AWS region.
 VM::EC2::Staging::Server -- A staging server running somewhere in the
                             region. It is a VM::EC2::Instance
                             extended to provide remote command and
                             copy facilities.
 VM::EC2::Staging::Volume -- A staging disk volume running somewhere in the
                             region. It is a VM::EC2::Volume
                             extended to provide remote copy
                             facilities.
</pre>
<p>Staging servers can provision volumes, format them, mount them, copy data between local and remote (virtual) machines, and execute secure shell commands. Staging volumes can mount themselves on servers, run a variety of filesystem-oriented commands, and invoke commands on the servers to copy data around locally and remotely.</p>
<p>See VM::EC2::Staging::Server and VM::EC2::Staging::Volume for the full details.</p> <h2>Constructors</h2>
<p>The following methods allow you to create new VM::EC2::Staging::Manager instances. Be aware that only one manager is allowed per EC2 region; attempting to create additional managers in the same region will return the same one each time.</p> <h3>$manager = $ec2-&gt;staging_manager(@args)</h3>
<p>This is a simplified way to create a staging manager. First create the EC2 object in the desired region, and then call its <b>staging_manager()</b> method:</p>

<pre> $manager = VM::EC2-&gt;new(-region=&gt;'us-west-2')-&gt;staging_manager()
</pre>
<p>The <b>staging_manager()</b> method is only known to VM::EC2 objects if you first &quot;use&quot; VM::EC2::Staging::Manager.</p>
<dl> 
<dt>Required Arguments</dt> 
<dd>None.</dd> 
<dt>Optional Arguments</dt> 
<dd>The optional arguments change the way that the manager creates new servers and volumes.  <pre> -on_exit       What to do with running servers when the manager goes 
                out of scope or the script exits. One of 'run', 
                'stop' (default), or 'terminate'. &quot;run&quot; keeps all
                created instances running, so beware!
 -architecture  Architecture for newly-created server
                instances (default &quot;i386&quot;). Can be overridden in calls to get_server()
                and provision_server().
 -instance_type Type of newly-created servers (default &quot;m1.small&quot;). Can be overridden
                in calls to get_server() and provision_server().
 -root_type     Root type for newly-created servers (default depends
                on the -on_exit behavior; &quot;ebs&quot; for exit behavior of 
                &quot;stop&quot; and &quot;instance-store&quot; for exit behavior of &quot;run&quot;
                or &quot;terminate&quot;.
 -image_name    Name or ami ID of the AMI to use for creating the
                instances of new servers. Defaults to 'ubuntu-precise-12.04'.
                If the image name begins with &quot;ami-&quot;, then it is 
                treated as an AMI ID. Otherwise it is treated as
                a name pattern and will be used to search the AMI
                name field using the wildcard search &quot;*$name*&quot;.
                Names work better than AMI ids here, because the
                latter change from one region to another. If multiple
                matching image candidates are found, then an alpha
                sort on the name is used to find the image with the
                highest alpha sort value, which happens to work with
                Ubuntu images to find the latest release.
 -availability_zone Availability zone for newly-created
                servers. Default is undef, in which case a random
                zone is selected.
 -username      Username to use for ssh connections. Defaults to 
                &quot;ubuntu&quot;. Note that this user must be able to use
                sudo on the instance without providing a password,
                or functionality of this module will be limited.
  
 -verbose       Integer level of verbosity. Level 1 prints warning
                messages. Level 2 (the default) adds informational
                messages as well. Level 3 adds verbose debugging
                messages. Level 0 suppresses all messages.
 -quiet         (deprecated) If true, turns off all verbose messages.
 -scan          Boolean, default true. If true, scans region for
                volumes and servers created by earlier manager
                instances.
 -reuse_key     Boolean, default true. If true, creates a single
                ssh keypair for each region and reuses it. Note that
                the private key is kept on the local computer in the
                directory ~/.vm-ec2-staging, and so additional
                keypairs may be created if you use this module on
                multiple local machines. If this option is false,
                then a new keypair will be created for every server
                you partition.
 -reuse_volumes Boolean, default true. If this flag is true, then
                calls to provision_volume() will return existing
                volumes if they share the same name as the requested
                volume. If no suitable existing volume exists, then
                the most recent snapshot of this volume is used to 
                create it in the specified availability zone. Only
                if no volume or snapshot exist will a new volume be
                created from scratch.
 -dotdir        Path to the directory that contains keyfiles and other
                stable configuration information for this module.
                Defaults to ~/.vm_ec2_staging. You may wish to change
                this to, say, a private dropbox directory or an NFS-mount
                in order to share keyfiles among machines. Be aware of
                the security implications of sharing private key files.
 -server_class  By default, staging server objects created by the manager
                are of class type VM::EC2::Staging::Server. If you create
                a custom server subclass, you need to let the manager know
                about it by passing the class name to this argument.
 -volume_class  By default, staging volume objects created by the manager
                are of class type VM::EC2::Staging::Volume. If you create
                a custom volume subclass, you need to let the manager know
                about it by passing the class name to this argument.
    </pre> </dd>
</dl> <h3>$manager = VM::EC2::Staging::Manager(-ec2 =&gt; $ec2,@args)</h3>
<p>This is a more traditional constructur for the staging manager.</p>
<dl> 
<dt>Required Arguments</dt> 
<dd> <pre>  -ec2     A VM::EC2 object.
    </pre> </dd> 
<dt>Optional Arguments</dt> 
<dd>All of the arguments listed in the description of VM::EC2-&gt;<b>staging_manager()</b>.</dd>
</dl> <h2>Interzone Copying of AMIs and Snapshots</h2>
<p>This library provides convenience methods for copying whole AMIs as well as individual snapshots from one zone to another. It does this by gathering information about the AMI/snapshot in the source zone, creating staging servers in the source and target zones, and then copying the volume data from the source to the target. If an AMI/snapshot does not use a recognized filesystem (e.g. it is part of an LVM or RAID disk set), then block level copying of the entire device is used. Otherwise, <b>rsync()</b> is used to minimize data transfer fees.</p>
<p>Note that interzone copying of instance-backed AMIs is <b>not</b> supported. Only EBS-backed images can be copied in this way.</p>
<p>See also the command-line script migrate-ebs-image.pl that comes with this package.</p> <h3>$new_image_id = $manager-&gt;copy_image($source_image,$destination_zone,@register_options)</h3>
<p>This method copies the AMI indicated by $source_image from the zone that $manager belongs to, into the indicated $destination_zone, and returns the AMI ID of the new image in the destination zone.</p>
<p>$source_image may be an AMI ID, or a VM::EC2::Image object.</p>
<p>$destination_zone may be a simple region name, such as &quot;us-west-2&quot;, or a VM::EC2::Region object (as returned by VM::EC2-&gt;describe_regions), or a VM::EC2::Staging::Manager object that is associated with the desired region. The latter form gives you control over the nature of the staging instances created in the destination zone. For example, if you wish to use 'm1.large' high-I/O instances in both the source and destination reasons, you would proceed like this:</p>

<pre> my $source      = VM::EC2-&gt;new(-region=&gt;'us-east-1'
                               )-&gt;staging_manager(-instance_type=&gt;'m1.large',
                                                  -on_exit      =&gt;'terminate');
 my $destination = VM::EC2-&gt;new(-region=&gt;'us-west-2'
                               )-&gt;staging_manager(-instance_type=&gt;'m1.large',
                                                  -on_exit      =&gt;'terminate');
 my $new_image   = $source-&gt;copy_image('ami-123456' =&gt; $destination);
</pre>
<p>If present, the named argument list @register_options will be passed to <b>register_image()</b> and used to override options in the destination image. This can be used to set ephemeral device mappings, which cannot currently be detected and transferred automatically by <b>copy_image()</b>:</p>

<pre> $new_image =$source-&gt;copy_image('ami-123456'   =&gt; 'us-west-2',
                                 -description   =&gt; 'My AMI western style',
                                 -block_devices =&gt; '/dev/sde=ephemeral0');
</pre> <h3>$dest_kernel = $manager-&gt;match_kernel($src_kernel,$dest_zone)</h3>
<p>Find a kernel in $dest_zone that matches the $src_kernel in the current zone. $dest_zone can be a VM::EC2::Staging manager object, a region name, or a VM::EC2::Region object.</p> <h3>$new_snapshot_id = $manager-&gt;copy_snapshot($source_snapshot,$destination_zone)</h3>
<p>This method copies the EBS snapshot indicated by $source_snapshot from the zone that $manager belongs to, into the indicated $destination_zone, and returns the ID of the new snapshot in the destination zone.</p>
<p>$source_snapshot may be an string ID, or a VM::EC2::Snapshot object.</p>
<p>$destination_zone may be a simple region name, such as &quot;us-west-2&quot;, or a VM::EC2::Region object (as returned by VM::EC2-&gt;describe_regions), or a VM::EC2::Staging::Manager object that is associated with the desired region.</p>
<p>Note that this call uses the Amazon CopySnapshot API call that was introduced in 2012-12-01 and no longer involves the creation of staging servers in the source and destination regions.</p> <h2>Instance Methods for Managing Staging Servers</h2>
<p>These methods allow you to create and interrogate staging servers. They each return one or more VM::EC2::Staging::Server objects. See VM::EC2::Staging::Server for more information about what you can do with these servers once they are running.</p> <h3>$server = $manager-&gt;provision_server(%options)</h3>
<p>Create a new VM::EC2::Staging::Server object according to the passed options, which override the default options provided by the Manager object.</p>

<pre> -name          Name for this server, which can be used to retrieve
                it later with a call to get_server().
 -architecture  Architecture for the newly-created server
                instances (e.g. &quot;i386&quot;). If not specified, then defaults
                to the default_architecture() value. If explicitly
                specified as undef, then the architecture of the matching
                image will be used.
 -instance_type Type of the newly-created server (e.g. &quot;m1.small&quot;).
 -root_type     Root type for the server (&quot;ebs&quot; or &quot;instance-store&quot;).
 -image_name    Name or ami ID of the AMI to use for creating the
                instance for the server. If the image name begins with
                &quot;ami-&quot;, then it is treated as an AMI ID. Otherwise it
                is treated as a name pattern and will be used to
                search the AMI name field using the wildcard search
                &quot;*$name*&quot;. Names work better than AMI ids here,
                because the latter change from one region to
                another. If multiple matching image candidates are
                found, then an alpha sort on the name is used to find
                the image with the highest alpha sort value, which
                happens to work with Ubuntu images to find the latest
                release.
 -availability_zone Availability zone for the server, or undef to
                choose an availability zone randomly.
 -username      Username to use for ssh connections. Defaults to 
                &quot;ubuntu&quot;. Note that this user must be able to use
                sudo on the instance without providing a password,
                or functionality of this server will be limited.
</pre>
<p>In addition, you may use any of the options recognized by VM::EC2-&gt;<b>run_instances()</b> (e.g. -block_devices).</p> <h3>$server = $manager-&gt;get_server(-name=&gt;$name,%other_options)</h3> <h3>$server = $manager-&gt;get_server($name)</h3>
<p>Return an existing VM::EC2::Staging::Server object having the indicated symbolic name, or create a new server if one with this name does not already exist. The server's instance characteristics will be configured according to the options passed to the manager at create time (e.g. -availability_zone, -instance_type). These options can be overridden by %other_args. See <b>provision_volume()</b> for details.</p> <h3>$server = $manager-&gt;get_server_in_zone(-zone=&gt;$availability_zone,%other_options)</h3> <h3>$server = $manager-&gt;get_server_in_zone($availability_zone)</h3>
<p>Return an existing VM::EC2::Staging::Server running in the indicated symbolic name, or create a new server if one with this name does not already exist. The server's instance characteristics will be configured according to the options passed to the manager at create time (e.g. -availability_zone, -instance_type). These options can be overridden by %other_args. See <b>provision_server()</b> for details.</p> <h3>$server = $manager-&gt;find_server_by_instance($instance_id)</h3>
<p>Given an EC2 instanceId, return the corresponding VM::EC2::Staging::Server, if any.</p> <h3>@servers $manager-&gt;servers</h3>
<p>Return all registered VM::EC2::Staging::Servers in the zone managed by the manager.</p> <h3>$manager-&gt;start_all_servers</h3>
<p>Start all VM::EC2::Staging::Servers that are currently in the &quot;stop&quot; state.</p> <h3>$manager-&gt;stop_all_servers</h3>
<p>Stop all VM::EC2::Staging::Servers that are currently in the &quot;running&quot; state.</p> <h3>$manager-&gt;terminate_all_servers</h3>
<p>Terminate all VM::EC2::Staging::Servers and unregister them.</p> <h3>$manager-&gt;force_terminate_all_servers</h3>
<p>Force termination of all VM::EC2::Staging::Servers, even if the internal registration system indicates that some may be in use by other Manager instances.</p> <h3>$manager-&gt;wait_for_servers(@servers)</h3>
<p>Wait until all the servers on the list @servers are up and able to accept ssh commands. You may wish to wrap this in an eval{} and timeout in order to avoid waiting indefinitely.</p> <h2>Instance Methods for Managing Staging Volumes</h2>
<p>These methods allow you to create and interrogate staging volumes. They each return one or more VM::EC2::Staging::Volume objects. See VM::EC2::Staging::Volume for more information about what you can do with these staging volume objects.</p> <h3>$volume = $manager-&gt;provision_volume(%options)</h3>
<p>Create and register a new VM::EC2::Staging::Volume and mount it on a staging server in the appropriate availability zone. A new staging server will be created for this purpose if one does not already exist.</p>
<p>If you provide a symbolic name for the volume and the manager has previously snapshotted a volume by the same name, then the snapshot will be used to create the volume (this behavior can be suppressed by passing -reuse=&gt;0). This allows for the following pattern for efficiently updating a snapshotted volume:</p>

<pre> my $vol = $manager-&gt;provision_volume(-name=&gt;'MyPictures',
                                      -size=&gt;10);
 $vol-&gt;put('/usr/local/my_pictures/');   # will do an rsync from local directory
 $vol-&gt;create_snapshot;  # write out to a snapshot
 $vol-&gt;delete;
</pre>
<p>You may also explicitly specify a volumeId or snapshotId. The former allows you to place an existing volume under management of VM::EC2::Staging::Manager and returns a corresponding staging volume object. The latter creates the staging volume from the indicated snapshot, irregardless of whether the snapshot was created by the staging manager at an earlier time.</p>
<p>Newly-created staging volumes are automatically formatted as ext4 filesystems and mounted on the staging server under /mnt/Staging/$name, where $name is the staging volume's symbolic name. The filesystem type and the mountpoint can be modified with the -fstype and -mount arguments, respectively. In addition, you may specify an -fstype of &quot;raw&quot;, in which case the volume will be attached to a staging server (creating the server first if necessary) but not formatted or mounted. This is useful when creating multi-volume RAID or LVM setups.</p>
<p>Options:</p>

<pre> -name       Name of the staging volume. A fatal error issues if a staging
             volume by this name already exists (use get_volume() to
             avoid this).  If no name is provided, then a random
             unique one is chosen for you.
 -availability_zone 
             Availability zone in which to create this
             volume. If none is specified, then a zone is chosen that
             reuses an existing staging server, if any.
 -size       Size of the desired volume, in GB.
 -fstype     Filesystem type for the volume, ext4 by default. Supported
             types are ext2, ext3, ext4, xfs, reiserfs, jfs, hfs,
             ntfs, vfat, msdos, and raw.
 -mount      Mount point for this volume on the staging server (e.g. /opt/bin). 
             Use with care, as there are no checks to prevent you from mounting
             two staging volumes on top of each other or mounting over essential
             operating system paths.
 -label      Volume label. Only applies to filesystems that support labels
             (all except hfs, vfat, msdos and raw).
 -volume_id  Create the staging volume from an existing EBS volume with
             the specified ID. Most other options are ignored in this
             case.
 -snapshot_id 
             Create the staging volume from an existing EBS
             snapshot. If a size is specified that is larger than the
             snapshot, then the volume and its filesystem will be
             automatically extended (this only works for ext volumes
             at the moment). Shrinking of volumes is not currently
             supported.
 -reuse      If true, then the most recent snapshot created from a staging
             volume of the same name is used to create the
             volume. This is the default. Pass 0 to disable this
             behavior.
</pre>
<p>The <b>-reuse</b> argument is intended to support the following use case in which you wish to rsync a directory on a host system somewhere to an EBS snapshot, without maintaining a live server and volume on EC2:</p>

<pre> my $volume = $manager-&gt;provision_volume(-name=&gt;'backup_1',
                                         -reuse  =&gt; 1,
                                         -fstype =&gt; 'ext3',
                                         -size   =&gt; 10);
 $volume-&gt;put('fred@gw.harvard.edu:my_music');
 $volume-&gt;create_snapshot('Music Backup '.localtime);
 $volume-&gt;delete;
</pre>
<p>The next time this script is run, the &quot;backup_1&quot; volume will be recreated from the most recent snapshot, minimizing copying. A new snapshot is created, and the staging volume is deleted.</p> <h3>$volume = $manager-&gt;get_volume(-name=&gt;$name,%other_options)</h3> <h3>$volume = $manager-&gt;get_volume($name)</h3>
<p>Return an existing VM::EC2::Staging::Volume object with the indicated symbolic name, or else create a new volume if one with this name does not already exist. The volume's characteristics will be configured according to the options in %other_args. See <b>provision_volume()</b> for details. If called with no arguments, this method returns Volume object with default characteristics and a randomly-assigned name.</p> <h3>$result = $manager-&gt;rsync($src1,$src2,$src3...,$dest)</h3>
<p>This method provides remote synchronization (rsync) file-level copying between one or more source locations and a destination location via an ssh tunnel. Copying among arbitrary combinations of local and remote filesystems is supported, with the caveat that the remote filesystems must be contained on volumes and servers managed by this module (see below for a workaround).</p>
<p>You may provide two or more directory paths. The last path will be treated as the copy destination, and the source paths will be treated as copy sources. All copying is performed using the -avz options, which activates recursive directory copying in which ownership, modification times and permissions are preserved, and compresses the data to reduce network usage. Verbosity is set so that the names of copied files are printed to STDERR. If you do not wish this, then use call the manager's <b>quiet()</b> method with a true value.</p>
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
 $staging_volume
      Pass a VM::EC2::Staging::Volume to copy the contents of the
      volume to the destination disk starting at the root of the
      volume. Note that you do *not* need to have any knowledge of the
      mount point for this volume in order to copy its contents.
 $staging_volume:/absolute/path
 $staging_volume:absolute/path
 $staging_volume/absolute/path
      All these syntaxes accomplish the same thing, which is to
      copy a subdirectory of a staging volume to the destination disk.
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
 $staging_server:/absolute/path
     Pass a staging server object and absolute path to copy the contents
     of this path to the destination disk. Because of string interpolation
     you can include server objects in quotes: &quot;$my_server:/opt&quot;
 $staging_server:relative/path
     This form will copy data from paths relative to the remote user's home
     directory on the staging server. Typically not very useful, but supported.
</pre>
<p>The same syntax is supported for destination paths, except that it makes no difference whether a path has a trailing slash or not.</p>
<p>As with the rsync command, if you proceed a path with a single colon (:/my/path), it is a short hand to use the previous server/volume/host in the source list.</p>
<p>When specifying multiple source directories, all source directories must reside on the same local or remote machine. This is legal:</p>

<pre> $manager-&gt;rsync(&quot;$picture_volume:/family/vacations&quot;,
                 &quot;$picture_volume:/family/picnics&quot;
                 =&gt; &quot;$backup_volume:/recent_backups&quot;);
</pre>
<p>This is not:</p>

<pre> $manager-&gt;rsync(&quot;$picture_volume:/family/vacations&quot;,
                 &quot;$audio_volume:/beethoven&quot;
                 =&gt; &quot;$backup_volume:/recent_backups&quot;);
</pre>
<p>When specifying multiple sources, you may give the volume or server once for the first source and then start additional source paths with a &quot;:&quot; to indicate the same volume or server is to be used:</p>

<pre> $manager-&gt;rsync(&quot;$picture_volume:/family/vacations&quot;,
                 &quot;:/family/picnics&quot;
                 =&gt; &quot;$backup_volume:/recent_backups&quot;);
</pre>
<p>When copying to/from the local machine, the rsync process will run as the user that the script was launched by. However, on remote servers managed by the staging manager, the rsync process will run as superuser.</p>
<p>The <b>rsync()</b> method will also accept regular remote DNS names and IP addresses, optionally preceded by a username:</p>

<pre> $manager-&gt;rsync(&quot;$picture_volume:/family/vacations&quot; =&gt; 'fred@gw.harvard.edu:/tmp')
</pre>
<p>When called in this way, the method does what it can to avoid prompting for a password or passphrase on the non-managed host (gw.harvard.edu in the above example). This includes turning off strict host checking and forwarding the user agent information from the local machine.</p> <h3>$result = $manager-&gt;rsync(\@options,$src1,$src2,$src3...,$dest)</h3>
<p>This is a variant of the rsync command in which extra options can be passed to rsync by providing an array reference as the first argument. For example:</p>

<pre>    $manager-&gt;rsync(['--exclude' =&gt; '*~'],
                    '/usr/local/backups',
                    &quot;$my_server:/usr/local&quot;);
</pre> <h3>$manager-&gt;dd($source_vol=&gt;$dest_vol)</h3>
<p>This method performs block-level copying of the contents of $source_vol to $dest_vol by using dd over an SSH tunnel, where both source and destination volumes are VM::EC2::Staging::Volume objects. The volumes must be attached to a server but not mounted. Everything in the volume, including its partition table, is copied, allowing you to make an exact image of a disk.</p>
<p>The volumes do <b>not</b> actually need to reside on this server, but can be attached to any staging server in the zone.</p> <h3>$volume = $manager-&gt;find_volume_by_volid($volume_id)</h3>
<p>Given an EC2 volumeId, return the corresponding VM::EC2::Staging::Volume, if any.</p> <h3>$volume = $manager-&gt;find_volume_by_name($name)</h3>
<p>Given a staging name (assigned at volume creation time), return the corresponding VM::EC2::Staging::Volume, if any.</p> <h3>@volumes = $manager-&gt;volumes</h3>
<p>Return all VM::EC2::Staging::Volumes managed in this zone.</p> <h2>Instance Methods for Accessing Configuration Options</h2>
<p>This section documents accessor methods that allow you to examine or change configuration options that were set at create time. Called with an argument, the accessor changes the option and returns the option's previous value. Called without an argument, the accessor returns the option's current value.</p> <h3>$on_exit = $manager-&gt;on_exit([$new_behavior])</h3>
<p>Get or set the &quot;on_exit&quot; option, which specifies what to do with existing staging servers when the staging manager is destroyed. Valid values are &quot;terminate&quot;, &quot;stop&quot; and &quot;run&quot;.</p> <h3>$reuse_key = $manager-&gt;reuse_key([$boolean])</h3>
<p>Get or set the &quot;reuse_key&quot; option, which if true uses the same internally-generated ssh keypair for all running instances. If false, then a new keypair will be created for each staging server. The keypair will be destroyed automatically when the staging server terminates (but only if the staging manager initiates the termination itself).</p> <h3>$username = $manager-&gt;username([$new_username])</h3>
<p>Get or set the username used to log into staging servers.</p> <h3>$architecture = $manager-&gt;architecture([$new_architecture])</h3>
<p>Get or set the architecture (i386, x86_64) to use for launching new staging servers.</p> <h3>$root_type = $manager-&gt;root_type([$new_type])</h3>
<p>Get or set the instance root type for new staging servers (&quot;instance-store&quot;, &quot;ebs&quot;).</p> <h3>$instance_type = $manager-&gt;instance_type([$new_type])</h3>
<p>Get or set the instance type to use for new staging servers (e.g. &quot;t1.micro&quot;). I recommend that you use &quot;m1.small&quot; (the default) or larger instance types because of the extremely slow I/O of the micro instance. In addition, micro instances running Ubuntu have a known bug that prevents them from unmounting and remounting EBS volumes repeatedly on the same block device. This can lead to hangs when the staging manager tries to create volumes.</p> <h3>$reuse_volumes = $manager-&gt;reuse_volumes([$new_boolean])</h3>
<p>This gets or sets the &quot;reuse_volumes&quot; option, which if true causes the <b>provision_volumes()</b> call to create staging volumes from existing EBS volumes and snapshots that share the same staging manager symbolic name. See the discussion under VM::EC2-&gt;<b>staging_manager()</b>, and VM::EC2::Staging::Manager-&gt;<b>provision_volume()</b>.</p> <h3>$name = $manager-&gt;image_name([$new_name])</h3>
<p>This gets or sets the &quot;image_name&quot; option, which is the AMI ID or AMI name to use when creating new staging servers. Names beginning with &quot;ami-&quot; are treated as AMI IDs, and everything else is treated as a pattern match on the AMI name.</p> <h3>$zone = $manager-&gt;availability_zone([$new_zone])</h3>
<p>Get or set the default availability zone to use when creating new servers and volumes. An undef value allows the staging manager to choose the zone in a way that minimizes resources.</p> <h3>$class_name = $manager-&gt;volume_class([$new_class])</h3>
<p>Get or set the name of the perl package that implements staging volumes, VM::EC2::Staging::Volume by default. Staging volumes created by the manager will have this class type.</p> <h3>$class_name = $manager-&gt;server_class([$new_class])</h3>
<p>Get or set the name of the perl package that implements staging servers, VM::EC2::Staging::Server by default. Staging servers created by the manager will have this class type.</p> <h3>$boolean = $manager-&gt;scan([$boolean])</h3>
<p>Get or set the &quot;scan&quot; flag, which if true will cause the zone to be scanned quickly for existing managed servers and volumes when the manager is first created.</p> <h3>$path = $manager-&gt;dot_directory([$new_directory])</h3>
<p>Get or set the dot directory which holds private key files.</p> <h2>Internal Methods</h2>
<p>This section documents internal methods that are not normally called by end-user scripts but may be useful in subclasses. In addition, there are a number of undocumented internal methods that begin with the &quot;_&quot; character. Explore the source code to learn about these.</p> <h3>$ok = $manager-&gt;environment_ok</h3>
<p>This performs a check on the environment in which the module is running. For this module to work properly, the ssh, rsync and dd programs must be found in the PATH. If all three programs are found, then this method returns true.</p>
<p>This method can be called as an instance method or class method.</p> <h3>$name = $manager-&gt;default_verbosity</h3>
<p>Returns the default verbosity level (2: warning+informational messages). This is overridden using -verbose at create time.</p> <h3>$name = $manager-&gt;default_exit_behavior</h3>
<p>Return the default exit behavior (&quot;stop&quot;) when the manager terminates. Intended to be overridden in subclasses.</p> <h3>$name = $manager-&gt;default_image_name</h3>
<p>Return the default image name ('ubuntu-precise-12.04') for use in creating new instances. Intended to be overridden in subclasses.</p> <h3>$name = $manager-&gt;default_user_name</h3>
<p>Return the default user name ('ubuntu') for use in creating new instances. Intended to be overridden in subclasses.</p> <h3>$name = $manager-&gt;default_architecture</h3>
<p>Return the default instance architecture ('i386') for use in creating new instances. Intended to be overridden in subclasses.</p> <h3>$name = $manager-&gt;default_root_type</h3>
<p>Return the default instance root type ('instance-store') for use in creating new instances. Intended to be overridden in subclasses. Note that this value is ignored if the exit behavior is &quot;stop&quot;, in which case an ebs-backed instance will be used. Also, the m1.micro instance type does not come in an instance-store form, so ebs will be used in this case as well.</p> <h3>$name = $manager-&gt;default_instance_type</h3>
<p>Return the default instance type ('m1.small') for use in creating new instances. Intended to be overridden in subclasses. We default to m1.small rather than a micro instance because the I/O in m1.small is far faster than in t1.micro.</p> <h3>$name = $manager-&gt;default_reuse_keys</h3>
<p>Return the default value of the -reuse_keys argument ('true'). This value allows the manager to create an ssh keypair once, and use the same one for all servers it creates over time. If false, then a new keypair is created for each server and then discarded when the server terminates.</p> <h3>$name = $manager-&gt;default_reuse_volumes</h3>
<p>Return the default value of the -reuse_volumes argument ('true'). This value instructs the manager to use the symbolic name of the volume to return an existing volume whenever a request is made to provision a new one of the same name.</p> <h3>$path = $manager-&gt;default_dot_directory_path</h3>
<p>Return the default value of the -dotdir argument (&quot;$ENV{HOME}/.vm-ec2-staging&quot;). This value instructs the manager to use the symbolic name of the volume to return an existing volume whenever a request is made to provision a new one of the same name.</p> <h3>$class_name = $manager-&gt;default_volume_class</h3>
<p>Return the class name for staging volumes created by the manager, VM::EC2::Staging::Volume by default. If you wish a subclass of VM::EC2::Staging::Manager to create a different type of volume, override this method.</p> <h3>$class_name = $manager-&gt;default_server_class</h3>
<p>Return the class name for staging servers created by the manager, VM::EC2::Staging::Server by default. If you wish a subclass of VM::EC2::Staging::Manager to create a different type of volume, override this method.</p> <h3>$server = $manager-&gt;register_server($server)</h3>
<p>Register a VM::EC2::Staging::Server object. Usually called internally.</p> <h3>$manager-&gt;unregister_server($server)</h3>
<p>Forget about the existence of VM::EC2::Staging::Server. Usually called internally.</p> <h3>$manager-&gt;register_volume($volume)</h3>
<p>Register a VM::EC2::Staging::Volume object. Usually called internally.</p> <h3>$manager-&gt;unregister_volume($volume)</h3>
<p>Forget about a VM::EC2::Staging::Volume object. Usually called internally.</p> <h3>$pid = $manager-&gt;pid([$new_pid])</h3>
<p>Get or set the process ID of the script that is running the manager. This is used internally to detect the case in which the script has forked, in which case we do not want to invoke the manager class's destructor in the child process (because it may stop or terminate servers still in use by the parent process).</p> <h3>$path = $manager-&gt;dotdir([$new_dotdir])</h3>
<p>Low-level version of <b>dot_directory()</b>, differing only in the fact that dot_directory will automatically create the path, including subdirectories.</p> <h3>$manager-&gt;scan_region</h3>
<p>Synchronize internal list of managed servers and volumes with the EC2 region. Called automatically during <b>new()</b> and needed only if servers &amp; volumes are changed from outside the module while it is running.</p> <h3>$group = $manager-&gt;security_group</h3>
<p>Returns or creates a security group with the permissions needed used to manage staging servers. Usually called internally.</p> <h3>$keypair = $manager-&gt;keypair</h3>
<p>Returns or creates the ssh keypair used internally by the manager to to access staging servers. Usually called internally.</p> <h3>$name = $manager-&gt;new_volume_name</h3>
<p>Returns a new random name for volumes provisioned without a -name argument. Currently names are in of the format &quot;volume-12345678&quot;, where the numeric part are 8 random hex digits. Although no attempt is made to prevent naming collisions, the large number of possible names makes this unlikely.</p> <h3>$name = $manager-&gt;new_server_name</h3>
<p>Returns a new random name for server provisioned without a -name argument. Currently names are in of the format &quot;server-12345678&quot;, where the numeric part are 8 random hex digits. Although no attempt is made to prevent naming collisions, the large number of possible names makes this unlikely.</p> <h3>$description = $manager-&gt;volume_description($volume)</h3>
<p>This method is called to assign a description to newly-created volumes. The current format is &quot;Staging volume for Foo created by VM::EC2::Staging::Manager&quot;, where Foo is the volume's symbolic name.</p> <h3>$manager-&gt;debug(&quot;Debugging message\n&quot;)</h3> <h3>$manager-&gt;info(&quot;Informational message\n&quot;)</h3> <h3>$manager-&gt;warn(&quot;Warning message\n&quot;)</h3>
<p>Prints an informational message to standard error if current <b>verbosity()</b> level allows.</p> <h3>$verbosity = $manager-&gt;verbosity([$new_value])</h3>
<p>The <b>verbosity()</b> method get/sets a flag that sets the level of informational messages.</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Staging::Server VM::EC2::Staging::Volume migrate-ebs-image.pl</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lincoln.stein@gmail.com&gt;.</p>
<p>Copyright (c) 2012 Ontario Institute for Cancer Research</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
