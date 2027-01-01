---
title: "X11::Protocol::Ext::MIT_SHM(3)"
name: "x11-protocol-ext-mit_shm"
section: "3"
letter: "x"
url: "/docs/linux/man/3-x11-protocol-ext-mit_shm/"
description: "X11::Protocol::Ext::MIT_SHM – images in SysV style shared memory"
---

<p>X11::Protocol::Ext::MIT_SHM – images in SysV style shared memory</p> <h2>SYNOPSIS</h2>
<pre><code> use X11::Protocol;
 my $X = X11::Protocol-&gt;new;
 $X-&gt;init_extension('MIT-SHM')
   or print "MIT-SHM extension not available";
 use IPC::SysV;
 my $shmid = shmget (IPC::SysV::IPC_PRIVATE(),
                     100000,  # bytes
                     IPC::SysV::IPC_CREAT() | 0666);
 my $shmseg = $X-&gt;new_rsrc;
 $X-&gt;MitShmAttach ($shmseg, $shmid, 0);
 my ($depth, $visual, $size) =  $X-&gt;MitShmGetImage
       ($window, 0,0, 16,16, ~0, 'ZPixmap', $shmseg, 0);
 my $image_bytes;
 shmread ($shmid, $image_bytes, 0, 16*16*$bpp) || die "$!";
 # $image_bytes is the top-left 16x16 pixels of the screen</code></pre><h2>DESCRIPTION</h2>
<p>The MIT-SHM extension allows a client and server running on the same machine to transfer image data through System-V shared memory segments.</p>
<p>The client creates a memory segment with shmget() (see &quot;shmget&quot; in perlfunc and &quot;SysV IPC&quot; in perlipc) and asks the server to attach to it and then read or write with equivalents to the core GetImage and PutImage.</p>
<p>The aim is to avoid sending large images through the I/O connection when on the same machine. Memory is faster, and may help avoid request size limits for very big images.</p>
<p>Byte order, padding, etc, required or generated in images is specified by the server &quot;$X-&gt;{'image_byte_order'}&quot;, &quot;$X-&gt;{'pixmap_formats'}&quot;, etc, the same as for the core GetImage() and PutImage(). It's up to the client to adapt to the server's layout, which can be a bit of a chore.</p> <h3>Shm from Perl</h3>
<p>A shared memory segment can be created from Perl with shmget(), then read or write its contents with shmread() and shmwrite(). Those functions attach and detach it each time with shmat() and shmdt() system calls, which is fine for grabbing the lot but will be a bit slow for lots of little accesses.</p>
<p>&quot;IPC::SysV&quot; (version 2 up) offers a shmat() to keep the block attached and memread() and memwrite() to access it (see IPC::SysV). See IPC::SharedMem for an object-oriented wrapper around this too.</p>
<p>Incidentally, if shmget() is not available on the system then Perl's shmget() croaks. It's always possible for it to return &quot;undef&quot; too for not enough memory etc. With that, not being on the same machine, not having identifiable permissions, etc, there's several cases where a fallback to plain I/O will be necessary.</p> <h3>Shm Permissions</h3>
<p>A SysV shared memory segment has owner/group/other permission bits similar to a file. The server will only attach to segments which the requesting client UID/GID has permission to read or write.</p>
<p>The server can usually determine a client's UID/GID on a local connection such as Unix socket (X11::Protocol::Connection::UNIXSocket, and &quot;SO_PEERCRED&quot; in <b><a href="/docs/linux/man/7-socket/">socket</a></b>(7)), and perhaps on a TCP localhost loopback. Failing that the server treats the client as &quot;other&quot; and will only attach to world-readable (or world read-writable) segments.</p>
<p>You can make a shm segment world-readable to ensure the server can read it. If the data for a PutImage etc is already from a world-readable file or is public then it shouldn't matter much who else reads the segment. Remember to ask for read-only in the MitShmAttach() so the server doesn't want writable too.</p>
<p>There's probably no need to risk relaxing permissions for segment writing. Chances are that if client UID/GID can't be identified then it's because the connection is not local and the server is on a different machine so shared memory can't be used anyway.</p>
<p>It's usual for the server to run as root, hence it's own permission checks, but it's also possible for the server to be an ordinary user. In that case the shm segments it can access will be limited in the usual way for the user it's running as.</p> <h2>REQUESTS</h2>
<p>The following requests are available after an init_extension() per &quot;EXTENSIONS&quot; in X11::Protocol.</p>

<pre>    my $bool = $X-&gt;init_extension('MIT-SHM');
</pre>
<p>In the following $shmid is the shared memory ID (an integer) as obtained from the kernel with shmget(). $shmseg is an XID (allocated as usual by client &quot;$X-&gt;new_rsrc()&quot;) on the server representing the server attachment to the block.</p>
<dl> 
<dt>&quot;($server_major, $server_minor, $uid, $gid, $shared_pixmaps, $pixmap_format) = $X-&gt;MitShmQueryVersion ()&quot;</dt> 
<dd>Return information about the MIT-SHM extension. Unlike other extensions there's no client version / server version negotiation. <p>$server_major and $server_minor are the extension version number implemented by the server.</p> <p>$uid and $gid (integers) are the server's effective user ID and group ID (geteuid() and getegid()). Zero means root.</p> <p>$shared_pixmaps is non-zero if pixmaps in shared memory are supported (see MitShmCreatePixmap() below). $pixmap_format (an ImageFormat) is &quot;XYPixmap&quot; or &quot;ZPixmap&quot; for the layout required in such a pixmap.</p> </dd> 
<dt>&quot;$X-&gt;MitShmAttach ($shmseg, $shmid, $readonly)&quot;</dt> 
<dd>Attach the server to a given shared memory segment. $shmseg is a new XID to represent the attached memory.  <pre>    my $shmseg = $X-&gt;new_rsrc;
    $X-&gt;MitShmAttach ($shmseg, $shmid, 0); # read/write
    </pre> <p>$shmid is the shared memory ID to attach, as obtained from shmget() (see &quot;shmget&quot; in perlfunc).</p> <p>$readonly is 1 to have the server attach read-only, or 0 for read-write. Read-only suffices for MitShmPutImage(), but read-write is needed for MitShmGetImage() and MitShmCreatePixmap().</p> </dd> 
<dt>&quot;$X-&gt;MitShmDetach ($shmseg)&quot;</dt> 
<dd>Detach the server from shared memory $shmseg (an XID) and release that XID.  <pre>    $X-&gt;MitShmDetach ($shmseg);
    </pre> </dd> 
<dt>&quot;$X-&gt;MitShmPutImage ($drawable, $gc, $depth, $total_width, $total_height, $src_x, $src_y, $src_width, $src_height, $dst_x, $dst_y, $format, $send_event, $shmseg, $offset)&quot;</dt> 
<dd>Put image data from $shmseg (an XID) to $drawable. The parameters are similar to the core PutImage(). <p>$depth is the depth of the image. For $format &quot;Bitmap&quot; this must be 1 and the foreground and background colours of $gc are then drawn. For $format &quot;XYPixmap&quot; and &quot;ZPixmap&quot; $depth must be the depth of $drawable.</p> <p>$total_width,$total_height is the full size of the image in the shared memory. $src_x,$src_y and $src_width,$src_height are the portion of it to draw. $dst_x,$dst_y is where in $drawable to put it.</p> <p>$format is &quot;Bitmap&quot;, &quot;XYPixmap&quot; or &quot;ZPixmap&quot; (an ImageFormat).</p> <p>$send_event is 1 to have an &quot;MitShmCompletionEvent&quot; sent to the client when drawing is finished (see &quot;EVENTS&quot; below), or 0 if that's not wanted.</p> <p>$offset is a byte offset into the shared memory where the image starts.</p> </dd> 
<dt>&quot;($depth, $visual, $size) = $X-&gt;MitShmGetImage ($drawable, $x, $y, $width, $height, $planemask, $format, $shmseg, $offset)&quot;</dt> 
<dd>Copy an image from $drawable to shared memory $shmseg (an XID). The parameters are similar to the core GetImage(). <p>$x,$y, $width,$height are the part of $drawable to get. $planemask is a bit mask for which bit planes of the pixels are wanted.</p> <p>$format is &quot;XYPixmap&quot; or &quot;ZPixmap&quot; for the layout to be written to the shared memory, and $offset is a byte offset into the memory where the image should start.</p> <p>The returned $depth (an integer) is the depth of $drawable. $visual (integer ID) is its visual for a window, or &quot;None&quot; for a pixmap. $size is how many bytes were written.</p> <p>$shmseg must be attached read-write in the MitShmAttach() or an &quot;Access&quot; error results.</p> </dd> 
<dt>&quot;$X-&gt;MitShmCreatePixmap ($pixmap, $drawable, $depth, $width, $height, $shmseg, $offset)&quot;</dt> 
<dd>Create $pixmap (a new XID) as a pixmap with contents in shared memory $shmseg (an XID). When the client reads or writes that memory it changes the pixmap contents. The parameters are similar to the core CreatePixmap().  <pre>    my $pixmap = $X-&gt;new_rsrc;
    $X-&gt;MitShmCreatePixmap ($pixmap,         # new XID
                            $X-&gt;root,        # for the screen
                            $X-&gt;root_depth,  # depth
                            10,10,           # width,height
                            $shmseg,
                            0);      # byte offset into shm
    </pre> <p>The MitShmQueryVersion() request above reports whether shared memory pixmaps are supported, and if so whether they're &quot;XYPixmap&quot; or &quot;ZPixmap&quot; layout.</p> <p>$drawable is used to determine the screen for the new $pixmap. $offset is a byte offset into the shared memory where the pixmap data will begin.</p> <p>If damage objects from the DAMAGE extension (see X11::Protocol::Ext::DAMAGE) are monitoring a shared $pixmap then client writes to the shared memory generally don't produce &quot;DamageNotify&quot; events. The client can use DamageAdd() requests (in Damage version 1.1) to tell the server about changes made, which it will broadcast to interested damage objects. It's probably unusual to have damage objects listening to a shared pixmap though.</p> </dd>
</dl> <h2>EVENTS</h2>
<p>&quot;MitShmCompletionEvent&quot; is sent to the client when requested in an MitShmPutImage(). It says the server has finished reading the memory. The event has the usual fields</p>

<pre>    name             &quot;MitShmCompletionEvent&quot;
    synthetic        true if from a SendEvent
    code             integer opcode
    sequence_number  integer
</pre>
<p>and event-specific fields</p>

<pre>    drawable       XID, target as from request
    shmseg         XID, source as from request
    offset         integer, byte offset as from request
    major_opcode   integer, MIT-SHM extension code
    minor_opcode   integer, 3 for MitShmPutImage
</pre>
<p>&quot;major_opcode&quot; and &quot;minor_opcode&quot; are the codes of the originating MitShmPutImage(). These fields are similar to the core &quot;GraphicsExposure&quot; and &quot;NoExposure&quot; events, but here there's only one request (MitShmPutImage()) which gives a completion event.</p> <h2>ERRORS</h2>
<p>Error type &quot;ShmSeg&quot; is a bad $shmseg resource XID in a request.</p> <h2>SEE ALSO</h2>
<p>X11::Protocol, &quot;shmget&quot; in perlfunc, &quot;SysV IPC&quot; in perlipc, IPC::SysV, IPC::SharedMem</p>
<p>X11::Protocol::Ext::Damage</p>
<p><i>/usr/share/doc/x11proto-xext-dev/shm.txt.gz</i>, <i>/usr/share/X11/doc/hardcopy/Xext/mit-shm.PS.gz</i>, <i>ftp://ftp.xfree86.org/pub/mirror/X.Org/pub/R6.6/xc/doc/hardcopy/Xext/mit-shm.PS.gz</i></p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/x11-protocol-other/index.html&gt;</p> <h2>LICENSE</h2>
<p>Copyright 2011 Kevin Ryde</p>
<p>X11-Protocol-Other is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>X11-Protocol-Other is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with X11-Protocol-Other. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
