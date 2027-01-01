---

title: "guestfs-perl(3)"
name: "guestfs-perl"
section: "3"
letter: "g"
url: "/docs/linux/man/3-guestfs-perl/"
description: "guestfs-perl – How to use libguestfs from Perl"
---

<p>guestfs-perl – How to use libguestfs from Perl</p> <h2>SYNOPSIS</h2>
<pre><code> use Sys::Guestfs;
 
 my $g = Sys::Guestfs-&gt;new ();
 $g-&gt;add_drive_opts ('guest.img', format =&gt; 'raw');
 $g-&gt;launch ();
 $g-&gt;mount ('/dev/sda1', '/');
 $g-&gt;touch ('/hello');
 $g-&gt;shutdown ();
 $g-&gt;close ();</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents how to call libguestfs from the Perl programming language. This page just documents the differences from the C API and gives some examples. If you are not familiar with using libguestfs, you also need to read <b>guestfs</b>(3). To read the full Perl API, see <b>Sys::Guestfs</b>(3).</p> <h3>ERRORS</h3>
<p>Errors from libguestfs functions turn into calls to &quot;croak&quot; (see <b><a href="/docs/linux/man/3-carp/">Carp</a></b>(3)).</p> <h2>EXAMPLE 1: CREATE A DISK IMAGE</h2>
<pre> #!/usr/bin/perl
 
 # Example showing how to create a disk image.
 
 use strict;
 use warnings;
 use Sys::Guestfs;
 
 my $output = &quot;disk.img&quot;;
 
 my $g = new Sys::Guestfs ();
 
 # Create a raw-format sparse disk image, 512 MB in size.
 $g-&gt;disk_create ($output, &quot;raw&quot;, 512 * 1024 * 1024);
 
 # Set the trace flag so that we can see each libguestfs call.
 $g-&gt;set_trace (1);
 
 # Attach the disk image to libguestfs.
 $g-&gt;add_drive_opts ($output, format =&gt; &quot;raw&quot;, readonly =&gt; 0);
 
 # Run the libguestfs back-end.
 $g-&gt;launch ();
 
 # Get the list of devices.  Because we only added one drive
 # above, we expect that this list should contain a single
 # element.
 my @devices = $g-&gt;list_devices ();
 if (@devices != 1) {
     die &quot;error: expected a single device from list-devices&quot;;
 }
 
 # Partition the disk as one single MBR partition.
 $g-&gt;part_disk ($devices[0], &quot;mbr&quot;);
 
 # Get the list of partitions.  We expect a single element, which
 # is the partition we have just created.
 my @partitions = $g-&gt;list_partitions ();
 if (@partitions != 1) {
     die &quot;error: expected a single partition from list-partitions&quot;;
 }
 
 # Create a filesystem on the partition.
 $g-&gt;mkfs (&quot;ext4&quot;, $partitions[0]);
 
 # Now mount the filesystem so that we can add files.
 $g-&gt;mount ($partitions[0], &quot;/&quot;);
 
 # Create some files and directories.
 $g-&gt;touch (&quot;/empty&quot;);
 my $message = &quot;Hello, world\n&quot;;
 $g-&gt;write (&quot;/hello&quot;, $message);
 $g-&gt;mkdir (&quot;/foo&quot;);
 
 # This one uploads the local file /etc/resolv.conf into
 # the disk image.
 $g-&gt;upload (&quot;/etc/resolv.conf&quot;, &quot;/foo/resolv.conf&quot;);
 
 # Because we wrote to the disk and we want to detect write
 # errors, call $g-&gt;shutdown.  You don't need to do this:
 # $g-&gt;close will do it implicitly.
 $g-&gt;shutdown ();
 
 # Note also that handles are automatically closed if they are
 # reaped by reference counting.  You only need to call close
 # if you want to close the handle right away.
 $g-&gt;close ();
</pre> <h2>EXAMPLE 2: INSPECT A VIRTUAL MACHINE DISK IMAGE</h2>
<pre> #!/usr/bin/perl
 
 # Example showing how to inspect a virtual machine disk.
 
 use strict;
 use warnings;
 use Sys::Guestfs;
 
 if (@ARGV &lt; 1) {
     die &quot;usage: inspect_vm disk.img&quot;
 }
 
 my $disk = $ARGV[0];
 
 my $g = new Sys::Guestfs ();
 
 # Attach the disk image read-only to libguestfs.
 # You could also add an optional format =&gt; ... argument here.  This is
 # advisable since automatic format detection is insecure.
 $g-&gt;add_drive_opts ($disk, readonly =&gt; 1);
 
 # Run the libguestfs back-end.
 $g-&gt;launch ();
 
 # Ask libguestfs to inspect for operating systems.
 my @roots = $g-&gt;inspect_os ();
 if (@roots == 0) {
     die &quot;inspect_vm: no operating systems found&quot;;
 }
 
 for my $root (@roots) {
     printf &quot;Root device: %s\n&quot;, $root;
 
     # Print basic information about the operating system.
     printf &quot;  Product name: %s\n&quot;, $g-&gt;inspect_get_product_name ($root);
     printf &quot;  Version:      %d.%d\n&quot;,
         $g-&gt;inspect_get_major_version ($root),
         $g-&gt;inspect_get_minor_version ($root);
     printf &quot;  Type:         %s\n&quot;, $g-&gt;inspect_get_type ($root);
     printf &quot;  Distro:       %s\n&quot;, $g-&gt;inspect_get_distro ($root);
 
     # Mount up the disks, like guestfish -i.
     #
     # Sort keys by length, shortest first, so that we end up
     # mounting the filesystems in the correct order.
     my %mps = $g-&gt;inspect_get_mountpoints ($root);
     my @mps = sort { length $a &lt;=&gt; length $b } (keys %mps);
     for my $mp (@mps) {
         eval { $g-&gt;mount_ro ($mps{$mp}, $mp) };
         if ($@) {
             print &quot;$@ (ignored)\n&quot;
         }
     }
 
     # If /etc/issue.net file exists, print up to 3 lines.
     my $filename = &quot;/etc/issue.net&quot;;
     if ($g-&gt;is_file ($filename)) {
         printf &quot;--- %s ---\n&quot;, $filename;
         my @lines = $g-&gt;head_n (3, $filename);
         print &quot;$_\n&quot; foreach @lines;
     }
 
     # Unmount everything.
     $g-&gt;umount_all ()
 }
</pre> <h2>SEE ALSO</h2>
<p><b>Sys::Guestfs</b>(3), <b>guestfs</b>(3), <b>guestfs-examples</b>(3), <b>guestfs-erlang</b>(3), <b>guestfs-golang</b>(3), <b>guestfs-java</b>(3), <b><a href="/docs/linux/man/3-guestfs-lua/">guestfs-lua</a></b>(3), <b><a href="/docs/linux/man/3-guestfs-ocaml/">guestfs-ocaml</a></b>(3), <b><a href="/docs/linux/man/3-guestfs-python/">guestfs-python</a></b>(3), <b><a href="/docs/linux/man/1-guestfs-recipes/">guestfs-recipes</a></b>(1), <b>guestfs-ruby</b>(3), http://libguestfs.org/.</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones (&quot;rjones at redhat dot com&quot;)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2011-2025 Red Hat Inc.</p> <h2>LICENSE</h2>
<p>This manual page contains examples which we hope you will use in your programs. The examples may be freely copied, modified and distributed for any purpose without any restrictions.</p> <h2>BUGS</h2>
<p>To get a list of bugs against libguestfs, use this link: https://bugzilla.redhat.com/buglist.cgi?component=libguestfs&amp;product=Virtualization+Tools</p>
<p>To report a new bug against libguestfs, use this link: https://bugzilla.redhat.com/enter_bug.cgi?component=libguestfs&amp;product=Virtualization+Tools</p>
<p>When reporting a bug, please supply:</p>
<ul> <li>The version of libguestfs.</li> <li>Where you got libguestfs (eg. which Linux distro, compiled from source, etc)</li> <li>Describe the bug accurately and give a way to reproduce it.</li> <li>Run <b><a href="/docs/linux/man/1-libguestfs-test-tool/">libguestfs-test-tool</a></b>(1) and paste the <b>complete, unedited</b> output into the bug report.</li>
</ul>
