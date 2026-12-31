---

title: "guestfs-python(3)"
name: "guestfs-python"
section: "3"
letter: "g"
url: "/docs/linux/man/3-guestfs-python/"
description: "guestfs-python – How to use libguestfs from Python"
---

<p>guestfs-python – How to use libguestfs from Python</p> <h2>SYNOPSIS</h2>
<pre><code> import guestfs
 g = guestfs.GuestFS(python_return_dict=True)
 g.add_drive_opts("disk.img", format="raw", readonly=1)
 g.launch()</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents how to call libguestfs from the Python programming language. This page just documents the differences from the C API and gives some examples. If you are not familiar with using libguestfs, you also need to read <b>guestfs</b>(3).</p> <h3>python_return_dict=True</h3>
<p>All new code should construct the handle using:</p>

<pre> g = guestfs.GuestFS(python_return_dict=True)
</pre>
<p>This indicates that your program wants to receive Python dicts for methods in the API that return hashtables.</p>
<p>In a future version of libguestfs, this will become the default.</p> <h3>EXCEPTIONS</h3>
<p>Errors from libguestfs functions are mapped into &quot;RuntimeError&quot; with a single string argument which is the error message.</p> <h3>MORE DOCUMENTATION</h3>
<p>Type:</p>

<pre> $ python
 &gt;&gt;&gt; import guestfs
 &gt;&gt;&gt; help(guestfs)
</pre> <h3>USING PYTHON BINDINGS IN A VIRTUALENV</h3>
<p>These bindings are <i>not</i> available in pypi owing to a licensing problem. See https://bugzilla.redhat.com/1075594 for current status.</p>
<p>However we do publish a Python distribution for selected stable versions of libguestfs in http://libguestfs.org/download/python. You can use it like this:</p>

<pre> pip install http://libguestfs.org/download/python/guestfs-1.XX.YY.tar.gz
</pre> <h2>EXAMPLE 1: CREATE A DISK IMAGE</h2>
<pre> # Example showing how to create a disk image.
 
 import guestfs
 
 output = &quot;disk.img&quot;
 
 # All new Python code should pass python_return_dict=True
 # to the constructor.  It indicates that your program wants
 # to receive Python dicts for methods in the API that return
 # hashtables.
 g = guestfs.GuestFS(python_return_dict=True)
 
 # Create a raw-format sparse disk image, 512 MB in size.
 g.disk_create(output, &quot;raw&quot;, 512 * 1024 * 1024)
 
 # Set the trace flag so that we can see each libguestfs call.
 g.set_trace(1)
 
 # Attach the disk image to libguestfs.
 g.add_drive_opts(output, format=&quot;raw&quot;, readonly=0)
 
 # Run the libguestfs back-end.
 g.launch()
 
 # Get the list of devices.  Because we only added one drive
 # above, we expect that this list should contain a single
 # element.
 devices = g.list_devices()
 assert (len(devices) == 1)
 
 # Partition the disk as one single MBR partition.
 g.part_disk(devices[0], &quot;mbr&quot;)
 
 # Get the list of partitions.  We expect a single element, which
 # is the partition we have just created.
 partitions = g.list_partitions()
 assert (len(partitions) == 1)
 
 # Create a filesystem on the partition.
 g.mkfs(&quot;ext4&quot;, partitions[0])
 
 # Now mount the filesystem so that we can add files.
 g.mount(partitions[0], &quot;/&quot;)
 
 # Create some files and directories.
 g.touch(&quot;/empty&quot;)
 message = &quot;Hello, world\n&quot;
 g.write(&quot;/hello&quot;, message)
 g.mkdir(&quot;/foo&quot;)
 
 # This one uploads the local file /etc/resolv.conf into
 # the disk image.
 g.upload(&quot;/etc/resolv.conf&quot;, &quot;/foo/resolv.conf&quot;)
 
 # Because we wrote to the disk and we want to detect write
 # errors, call g.shutdown.  You don't need to do this:
 # g.close will do it implicitly.
 g.shutdown()
 
 # Note also that handles are automatically closed if they are
 # reaped by reference counting.  You only need to call close
 # if you want to close the handle right away.
 g.close()
</pre> <h2>EXAMPLE 2: INSPECT A VIRTUAL MACHINE DISK IMAGE</h2>
<pre> # Example showing how to inspect a virtual machine disk.
 
 import sys
 import guestfs
 
 if len(sys.argv) &lt; 2:
     print(&quot;inspect_vm: missing disk image to inspect&quot;, file=sys.stderr)
     sys.exit(1)
 disk = sys.argv[1]
 
 # All new Python code should pass python_return_dict=True
 # to the constructor.  It indicates that your program wants
 # to receive Python dicts for methods in the API that return
 # hashtables.
 g = guestfs.GuestFS(python_return_dict=True)
 
 # Attach the disk image read-only to libguestfs.
 g.add_drive_opts(disk, readonly=1)
 
 # Run the libguestfs back-end.
 g.launch()
 
 # Ask libguestfs to inspect for operating systems.
 roots = g.inspect_os()
 if len(roots) == 0:
     print(&quot;inspect_vm: no operating systems found&quot;, file=sys.stderr)
     sys.exit(1)
 
 for root in roots:
     print(&quot;Root device: %s&quot; % root)
 
     # Print basic information about the operating system.
     print(&quot;  Product name: %s&quot; % (g.inspect_get_product_name(root)))
     print(&quot;  Version:      %d.%d&quot; %
           (g.inspect_get_major_version(root),
            g.inspect_get_minor_version(root)))
     print(&quot;  Type:         %s&quot; % (g.inspect_get_type(root)))
     print(&quot;  Distro:       %s&quot; % (g.inspect_get_distro(root)))
 
     # Mount up the disks, like guestfish -i.
     #
     # Sort keys by length, shortest first, so that we end up
     # mounting the filesystems in the correct order.
     mps = g.inspect_get_mountpoints(root)
     for device, mp in sorted(mps.items(), key=lambda k: len(k[0])):
         try:
             g.mount_ro(mp, device)
         except RuntimeError as msg:
             print(&quot;%s (ignored)&quot; % msg)
 
     # If /etc/issue.net file exists, print up to 3 lines.
     filename = &quot;/etc/issue.net&quot;
     if g.is_file(filename):
         print(&quot;--- %s ---&quot; % filename)
         lines = g.head_n(3, filename)
         for line in lines:
             print(line)
 
     # Unmount everything.
     g.umount_all()
</pre> <h2>SEE ALSO</h2>
<p><b>guestfs</b>(3), <b>guestfs-examples</b>(3), <b>guestfs-erlang</b>(3), <b>guestfs-golang</b>(3), <b>guestfs-java</b>(3), <b><a href="/docs/linux/man/3-guestfs-lua/">guestfs-lua</a></b>(3), <b><a href="/docs/linux/man/3-guestfs-ocaml/">guestfs-ocaml</a></b>(3), <b><a href="/docs/linux/man/3-guestfs-perl/">guestfs-perl</a></b>(3), <b><a href="/docs/linux/man/1-guestfs-recipes/">guestfs-recipes</a></b>(1), <b>guestfs-ruby</b>(3), http://libguestfs.org/.</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones (&quot;rjones at redhat dot com&quot;)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2025 Red Hat Inc.</p> <h2>LICENSE</h2>
<p>This manual page contains examples which we hope you will use in your programs. The examples may be freely copied, modified and distributed for any purpose without any restrictions.</p> <h2>BUGS</h2>
<p>To get a list of bugs against libguestfs, use this link: https://bugzilla.redhat.com/buglist.cgi?component=libguestfs&amp;product=Virtualization+Tools</p>
<p>To report a new bug against libguestfs, use this link: https://bugzilla.redhat.com/enter_bug.cgi?component=libguestfs&amp;product=Virtualization+Tools</p>
<p>When reporting a bug, please supply:</p>
<ul> <li>The version of libguestfs.</li> <li>Where you got libguestfs (eg. which Linux distro, compiled from source, etc)</li> <li>Describe the bug accurately and give a way to reproduce it.</li> <li>Run <b><a href="/docs/linux/man/1-libguestfs-test-tool/">libguestfs-test-tool</a></b>(1) and paste the <b>complete, unedited</b> output into the bug report.</li>
</ul>
