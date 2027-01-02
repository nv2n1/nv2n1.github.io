---
title: "Device::Cdio::ISO9660::FS(3)"
name: "device-cdio-iso9660-fs"
section: "3"
letter: "d"
url: "/docs/linux/man/3-device-cdio-iso9660-fs/"
description: "Device::Cdio::ISO9660::FS – Class for ISO 9660 CD reading"
---

<p>Device::Cdio::ISO9660::FS – Class for ISO 9660 CD reading</p> <h2>SYNOPSIS</h2>
<p>This encapsulates ISO 9660 Filesystem aspects of CD Tracks. As such this is a This library however needs to be used in conjunction with Device::Cdio::ISO9660.</p><pre><code>    use Device::Cdio::ISO9660:FS;
    $cd = Device::Cdio::ISO9660::FS-&gt;new(-source=&gt;'/dev/cdrom');
    $statbuf = $cd-&gt;stat ($iso9660_path.$local_filename);
    $blocks = POSIX::ceil($statbuf-&gt;{size} / $perlcdio::ISO_BLOCKSIZE);
    for (my $i = 0; $i &lt; $blocks; $i++) {
        my $buf = $cd-&gt;read_data_blocks ($statbuf-&gt;{LSN} + $i);
        die if !defined($buf);
    }
    print $buf;</code></pre><h2>DESCRIPTION</h2>
<p>This is an Object-Oriented interface to the GNU CD Input and Control library (&quot;libcdio&quot;) which is written in C. This class handles ISO 9660 tracks on a CD or in a CD-ROM.</p>
<p>Note that working with a CD in a CD-ROM which has tracks in the ISO-9660 format is distinct working with a <i>file</i> in a filesystem which contains an ISO-9660 image. See also Device::Cdio::ISO9660::IFS for working with an ISO 9660 image stored as a file in a filesystem.</p> <h3>CALLING ROUTINES</h3>
<p>Routines accept named parameters as well as positional parameters. For named parameters, each argument name is preceded by a dash. For example:</p>

<pre>    Device::Cdio::ISO9660::FS-&gt;new(-source=&gt;'MYISO.CUE')
</pre>
<p>Each argument name is preceded by a dash. Neither case nor order matters in the argument list. -driver_id, -Driver_ID, and -DRIVER_ID are all acceptable. In fact, only the first argument needs to begin with a dash. If a dash is present in the first argument, we assume dashes for the subsequent parameters.</p>
<p>In the documentation below and elsewhere in this package the parameter name that can be used in this style of call is given in the parameter list. For example, for &quot;close_tray&quot; the documentation below reads:</p>

<pre>   close_tray(drive=undef, driver_id=$perlcdio::DRIVER_UNKNOWN)
    -&gt; ($drc, $driver_id)
</pre>
<p>So the parameter names are &quot;drive&quot;, and &quot;driver_id&quot;. Neither parameter is required. If &quot;drive&quot; is not specified, a value of &quot;undef&quot; will be used. And if &quot;driver_id&quot; is not specified, a value of $perlcdio::DRIVER_UNKNOWN is used.</p>
<p>The older, more traditional style of positional parameters is also supported. So the &quot;new&quot; example from above can also be written:</p>

<pre>    Device::Cdio::ISO9660::FS-&gt;new('MYISO.CUE')
</pre>
<p>Finally, since no parameter name can be confused with a an integer, negative values will not get confused as a named parameter.</p> <h3>find_lsn</h3>
<pre>  find_lsn(lsn)-&gt;$stat_href
</pre>
<p>Find the filesystem entry that contains LSN and return information about it. Undef is returned on error.</p> <h3>readdir</h3>
<pre>  readdir(dirname)-&gt;@iso_stat
</pre>
<p>Read path (a directory) and return a list of iso9660 stat references</p>
<p>Each item of @iso_stat is a hash reference which contains</p>
<dl> 
<dt>LSN</dt> 
<dd>the Logical sector number (an integer)</dd> 
<dt>size</dt> 
<dd>the total size of the file in bytes</dd> 
<dt>sec_size</dt> 
<dd>the number of sectors allocated</dd> 
<dt>filename</dt> 
<dd>the file name of the statbuf entry</dd> 
<dt>XA</dt> 
<dd>if the file has XA attributes; 0 if not</dd> 
<dt>is_dir</dt> 
<dd>1 if a directory; 0 if a not;</dd>
</dl>
<p>FIXME: If you look at iso9660.h you'll see more fields, such as for Rock-Ridge specific fields or XA specific fields. Eventually these will be added. Volunteers?</p> <h3>read_pvd</h3>
<pre>  read_pvd()-&gt;pvd
</pre>
<p>Read the Super block of an ISO 9660 image. This is the Primary Volume Descriptor (PVD) and perhaps a Supplemental Volume Descriptor if (Joliet) extensions are acceptable.</p> <h3>read_superblock</h3>
<pre>  read_superblock(iso_mask=$libiso9660::EXTENSION_NONE)-&gt;bool
</pre>
<p>Read the Super block of an ISO 9660 image. This is the rimary Volume Descriptor (PVD) and perhaps a Supplemental Volume Descriptor if (Joliet) extensions are acceptable.</p> <h3>stat</h3>
<pre>  stat(path, translate=0)-&gt;\%stat
</pre>
<p>Return file status for path name psz_path. NULL is returned on error.</p>
<p>If translate is 1, version numbers in the ISO 9660 name are dropped, i.e. ;1 is removed and if level 1 ISO-9660 names are lowercased.</p>
<p>Each item of @iso_stat is a hash reference which contains</p>
<dl> 
<dt>LSN</dt> 
<dd>the Logical sector number (an integer)</dd> 
<dt>size</dt> 
<dd>the total size of the file in bytes</dd> 
<dt>sec_size</dt> 
<dd>the number of sectors allocated</dd> 
<dt>filename</dt> 
<dd>the file name of the statbuf entry</dd> 
<dt>XA</dt> 
<dd>if the file has XA attributes; 0 if not</dd> 
<dt>is_dir</dt> 
<dd>1 if a directory; 0 if a not;</dd>
</dl> <h2>SEE ALSO</h2>
<p>This is a subclass of Device::Cdio::Device. See also Device::Cdio::Device. See Device::Cdio::ISO9660::IFS for working with ISO 9660 images.</p>
<p>perliso9660 is the lower-level interface to &quot;libiso9660&quot;, the ISO 9660 library of &quot;libcdio&quot;.</p>
<p>&lt;http://www.gnu.org/software/libcdio/doxygen/iso9660_8h.html&gt; is documentation via doxygen of &quot;libiso9660&quot;. doxygen.</p> <h2>AUTHORS</h2>
<p>Rocky Bernstein</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2006, 2007, 2008, 2017 Rocky Bernstein &lt;rocky@cpan.org&gt;</p>
<p>This program is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program. If not, see The GNU General Public License &lt;http://www.gnu.org/licenses/#GPL&gt;.</p>
