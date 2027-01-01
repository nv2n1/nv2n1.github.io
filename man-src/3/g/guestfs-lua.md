---

title: "guestfs-lua(3)"
name: "guestfs-lua"
section: "3"
letter: "g"
url: "/docs/linux/man/3-guestfs-lua/"
description: "guestfs-lua – How to use libguestfs from Lua"
---

<p>guestfs-lua – How to use libguestfs from Lua</p> <h2>SYNOPSIS</h2>
<pre><code> local G = require "guestfs"
 g = G.create ()
 g:add_drive ("test.img", { format = "raw", readonly = true })
 g:launch ()
 devices = g:list_devices ()
 g:close ()</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents how to call libguestfs from the Lua programming language. This page just documents the differences from the C API and gives some examples. If you are not familiar with using libguestfs, you also need to read <b>guestfs</b>(3).</p> <h3>REQUIRING THE MODULE</h3>
<p>&quot;require &quot;guestfs&quot;&quot; returns the module, so you have to assign it to a local variable. Typical usage is:</p>

<pre> local G = require &quot;guestfs&quot;
</pre>
<p>(you can use any name you want instead of &quot;G&quot;, but in the examples in this man page we always use &quot;G&quot;).</p> <h3>OPENING AND CLOSING THE HANDLE</h3>
<p>To create a new handle, call:</p>

<pre> g = G.create ()
</pre>
<p>You can also use the optional arguments:</p>

<pre> g = G.create { environment = 0, close_on_exit = 0 }
</pre>
<p>to set the flags &quot;GUESTFS_CREATE_NO_ENVIRONMENT&quot; and/or &quot;GUESTFS_CREATE_NO_CLOSE_ON_EXIT&quot;.</p>
<p>The handle will be closed by the garbage collector, but you can also close it explicitly by doing:</p>

<pre> g:close ()
</pre> <h3>CALLING METHODS</h3>
<p>Use the ordinary Lua convention for calling methods on the handle. For example:</p>

<pre> g:set_verbose (true)
</pre> <h3>FUNCTIONS WITH OPTIONAL ARGUMENTS</h3>
<p>For functions that take optional arguments, the first arguments are the non-optional ones. The optional final argument is a table supplying the optional arguments.</p>

<pre> g:add_drive (&quot;test.img&quot;)
</pre>
<p>or:</p>

<pre> g:add_drive (&quot;test.img&quot;, { format = &quot;raw&quot;, readonly = true })
</pre> <h3>64 BIT VALUES</h3>
<p>Currently 64 bit values must be passed as strings, and are returned as strings. This is because 32 bit Lua cannot handle 64 bit integers properly. We hope to come up with a better solution later.</p> <h3>ERRORS</h3>
<p>Most (but not all) errors are converted into objects (ie. tables) containing the following fields:</p>
<dl> 
<dt>msg</dt> 
<dd>The error message (corresponding to &quot;guestfs_last_error&quot; in <b>guestfs</b>(3)).</dd> 
<dt>code</dt> 
<dd>The &quot;errno&quot; (corresponding to &quot;guestfs_last_errno&quot; in <b>guestfs</b>(3)).</dd>
</dl>
<p>These objects also have &quot;__tostring&quot; functions attached to them so you can use &quot;tostring&quot; (or implicit conversion) to convert them into printable strings.</p>
<p>Note that the library also throws some errors as plain strings. You may need to check the type.</p> <h3>EVENTS</h3>
<p>Events can be registered by calling &quot;set_event_callback&quot;:</p>

<pre> eh = g:set_event_callback (cb, &quot;close&quot;)
</pre>
<p>or to register a single callback for multiple events make the second argument a list:</p>

<pre> eh = g:set_event_callback (cb, { &quot;appliance&quot;, &quot;library&quot;, &quot;trace&quot; })
</pre>
<p>A list of all valid event types (strings) is in the global variable &quot;G.event_all&quot;.</p>
<p>The callback (&quot;cb&quot;) is called with the following parameters:</p>

<pre> function cb (g, event, eh, flags, buf, array)
   -- g is the guestfs handle
   -- event is a string which is the name of the event that fired
   -- flags is always zero
   -- buf is the data buffer (eg. log message etc)
   -- array is the array of 64 bit ints (eg. progress bar status etc)
   ...
 end
</pre>
<p>You can also remove a callback using the event handle (&quot;eh&quot;) that was returned when you registered the callback:</p>

<pre> g:delete_event_callback (eh)
</pre> <h2>EXAMPLE 1: CREATE A DISK IMAGE</h2>
<pre> -- Example showing how to create a disk image.
 
 local G = require &quot;guestfs&quot;
 
 local output = &quot;disk.img&quot;
 
 local g = G.create ()
 
 -- Create a raw-format sparse disk image, 512 MB in size.
 file = io.open (output, &quot;w&quot;)
 file:seek (&quot;set&quot;, 512 * 1024 * 1024)
 file:write (' ')
 file:close ()
 
 -- Set the trace flag so that we can see each libguestfs call.
 g:set_trace (true)
 
 -- Attach the disk image to libguestfs.
 g:add_drive (output, { format = &quot;raw&quot;, readonly = false })
 
 -- Run the libguestfs back-end.
 g:launch ()
 
 -- Get the list of devices.  Because we only added one drive
 -- above, we expect that this list should contain a single
 -- element.
 devices = g:list_devices ()
 if table.getn (devices) ~= 1 then
    error &quot;expected a single device from list-devices&quot;
 end
 
 -- Partition the disk as one single MBR partition.
 g:part_disk (devices[1], &quot;mbr&quot;)
 
 -- Get the list of partitions.  We expect a single element, which
 -- is the partition we have just created.
 partitions = g:list_partitions ()
 if table.getn (partitions) ~= 1 then
    error &quot;expected a single partition from list-partitions&quot;
 end
 
 -- Create a filesystem on the partition.
 g:mkfs (&quot;ext4&quot;, partitions[1])
 
 -- Now mount the filesystem so that we can add files.
 g:mount (partitions[1], &quot;/&quot;)
 
 -- Create some files and directories.
 g:touch (&quot;/empty&quot;)
 message = &quot;Hello, world\n&quot;
 g:write (&quot;/hello&quot;, message)
 g:mkdir (&quot;/foo&quot;)
 
 -- This one uploads the local file /etc/resolv.conf into
 -- the disk image.
 g:upload (&quot;/etc/resolv.conf&quot;, &quot;/foo/resolv.conf&quot;)
 
 -- Because we wrote to the disk and we want to detect write
 -- errors, call g:shutdown.  You don't need to do this:
 -- g:close will do it implicitly.
 g:shutdown ()
 
 -- Note also that handles are automatically closed if they are
 -- reaped by the garbage collector.  You only need to call close
 -- if you want to close the handle right away.
 g:close ()
</pre> <h2>EXAMPLE 2: INSPECT A VIRTUAL MACHINE DISK IMAGE</h2>
<pre> -- Example showing how to inspect a virtual machine disk.
 
 local G = require &quot;guestfs&quot;
 
 if table.getn (arg) == 1 then
    disk = arg[1]
 else
    error (&quot;usage: inspect_vm disk.img&quot;)
 end
 
 local g = G.create ()
 
 -- Attach the disk image read-only to libguestfs.
 g:add_drive (disk, { -- format:&quot;raw&quot;
                      readonly = true })
 
 -- Run the libguestfs back-end.
 g:launch ()
 
 -- Ask libguestfs to inspect for operating systems.
 local roots = g:inspect_os ()
 if table.getn (roots) == 0 then
    error (&quot;inspect_vm: no operating systems found&quot;)
 end
 
 for _, root in ipairs (roots) do
    print (&quot;Root device: &quot;, root)
 
    -- Print basic information about the operating system.
    print (&quot;  Product name: &quot;, g:inspect_get_product_name (root))
    print (&quot;  Version:      &quot;,
           g:inspect_get_major_version (root),
           g:inspect_get_minor_version (root))
    print (&quot;  Type:         &quot;, g:inspect_get_type (root))
    print (&quot;  Distro:       &quot;, g:inspect_get_distro (root))
 
    -- Mount up the disks, like guestfish -i.
    --
    -- Sort keys by length, shortest first, so that we end up
    -- mounting the filesystems in the correct order.
    mps = g:inspect_get_mountpoints (root)
    table.sort (mps,
                function (a, b)
                   return string.len (a) &lt; string.len (b)
                end)
    for mp,dev in pairs (mps) do
       pcall (function () g:mount_ro (dev, mp) end)
    end
 
    -- If /etc/issue.net file exists, print up to 3 lines.
    filename = &quot;/etc/issue.net&quot;
    if g:is_file (filename) then
       print (&quot;--- &quot;, filename, &quot; ---&quot;)
       lines = g:head_n (3, filename)
       for _, line in ipairs (lines) do
          print (line)
       end
    end
 
    -- Unmount everything.
    g:umount_all ()
 end
</pre> <h2>SEE ALSO</h2>
<p><b>guestfs</b>(3), <b>guestfs-examples</b>(3), <b>guestfs-erlang</b>(3), <b>guestfs-golang</b>(3), <b>guestfs-java</b>(3), <b><a href="/docs/linux/man/3-guestfs-ocaml/">guestfs-ocaml</a></b>(3), <b><a href="/docs/linux/man/3-guestfs-perl/">guestfs-perl</a></b>(3), <b><a href="/docs/linux/man/3-guestfs-python/">guestfs-python</a></b>(3), <b><a href="/docs/linux/man/1-guestfs-recipes/">guestfs-recipes</a></b>(1), <b>guestfs-ruby</b>(3), http://www.lua.org/, http://libguestfs.org/.</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones (&quot;rjones at redhat dot com&quot;)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2012 Red Hat Inc.</p> <h2>LICENSE</h2>
<p>This manual page contains examples which we hope you will use in your programs. The examples may be freely copied, modified and distributed for any purpose without any restrictions.</p> <h2>BUGS</h2>
<p>To get a list of bugs against libguestfs, use this link: https://bugzilla.redhat.com/buglist.cgi?component=libguestfs&amp;product=Virtualization+Tools</p>
<p>To report a new bug against libguestfs, use this link: https://bugzilla.redhat.com/enter_bug.cgi?component=libguestfs&amp;product=Virtualization+Tools</p>
<p>When reporting a bug, please supply:</p>
<ul> <li>The version of libguestfs.</li> <li>Where you got libguestfs (eg. which Linux distro, compiled from source, etc)</li> <li>Describe the bug accurately and give a way to reproduce it.</li> <li>Run <b><a href="/docs/linux/man/1-libguestfs-test-tool/">libguestfs-test-tool</a></b>(1) and paste the <b>complete, unedited</b> output into the bug report.</li>
</ul>
