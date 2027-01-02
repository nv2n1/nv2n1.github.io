---
title: "DBM::Deep::Storage::File(3)"
name: "dbm-deep-storage-file"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbm-deep-storage-file/"
description: "DBM::Deep::Storage::File – mediate low-level interaction with storage mechanism"
---

<p>DBM::Deep::Storage::File – mediate low-level interaction with storage mechanism</p> <h2>PURPOSE</h2>
<p>This is an internal-use-only object for DBM::Deep. It mediates the low-level interaction with the storage mechanism.</p>
<p>Currently, the only storage mechanism supported is the file system.</p> <h2>OVERVIEW</h2>
<p>This class provides an abstraction to the storage mechanism so that the Engine (the only class that uses this class) doesn't have to worry about that.</p> <h2>METHODS</h2> <h3>new( \%args )</h3> <h3><b>open()</b></h3>
<p>This method opens the filehandle for the filename in &quot; file &quot;.</p>
<p>There is no return value.</p> <h3><b>close()</b></h3>
<p>If the filehandle is opened, this will close it.</p>
<p>There is no return value.</p> <h3><b>size()</b></h3>
<p>This will return the size of the DB. If file_offset is set, this will take that into account.</p>
<p><b>NOTE</b>: This function isn't used internally anywhere.</p> <h3><b>set_inode()</b></h3>
<p>This will set the inode value of the underlying file object.</p>
<p>This is only needed to handle some obscure Win32 bugs. It really shouldn't be needed outside this object.</p>
<p>There is no return value.</p> <h3>print_at( $offset, @data )</h3>
<p>This takes an offset and some data to print.</p>
<p> $offset  will be used to seek into the file. If file_offset is set, it will be used as the zero location. If it is undefined, no seeking will occur. Then,  @data  will be printed to the current location.</p>
<p>There is no return value.</p>
<p>If writing to the file would make the file too big for the &quot;pack_size&quot; that is a fatal error.</p> <h3>read_at( $offset, $length )</h3>
<p>This takes an optional offset and a length.</p>
<p> $offset , if defined, will be used to seek into the file. If file_offset is set, it will be used as the zero location. If it is undefined, no seeking will occur. Then,  $length  bytes will be read from the current location.</p>
<p>The data read will be returned.</p> <h3>DESTROY</h3>
<p>When the ::Storage::File object goes out of scope, it will be closed.</p> <h3>request_space( $size )</h3>
<p>This takes a size and adds that much space to the DBM.</p>
<p>This returns the offset for the new location.</p> <h3>copy_stats( $target_filename )</h3>
<p>This will take the stats for the current filehandle and apply them to  $target_filename . The stats copied are:</p>
<ul> <li>Onwer UID and GID</li> <li>Permissions</li>
</ul>
