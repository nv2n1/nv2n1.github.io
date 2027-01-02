---
title: "Device::Cdio::ISO9660::IFS(3)"
name: "device-cdio-iso9660-ifs"
section: "3"
letter: "d"
url: "/docs/linux/man/3-device-cdio-iso9660-ifs/"
description: "Device::Cdio::ISO9660::IFS – Class for ISO 9660 Filesystem image reading"
---

<p>Device::Cdio::ISO9660::IFS – Class for ISO 9660 Filesystem image reading</p> <h2>SYNOPSIS</h2>
<p>This encapsulates ISO 9660 Filesystem Image handling. The class is often used in conjunction with Device::Cdio::ISO9660.</p><pre><code>    use Device::Cdio::ISO9660;
    use Device::Cdio::ISO9660::IFS;
    $iso = Device::Cdio::ISO9660::IFS-&gt;new(-source=&gt;'copying.iso');
    my $id = $iso-&gt;get_application_id();
    $id = $iso-&gt;get_preparer_id();
    $id = $iso-&gt;get_publisher_id();
    $id = $iso-&gt;get_system_id();
    $id = $iso-&gt;get_volume_id();
    $id = $iso-&gt;get_volumeset_id();
    my $path = '/';
    @file_stats = $iso-&gt;readdir($path);
    foreach my $href (@file_stats) {
       printf "%s [LSN %6d] %8d %s %s%s\n",
       $href-&gt;{is_dir} ? "d" : "-",
       $href-&gt;{LSN}, $href-&gt;{size},
       $href-&gt;{tm}-&gt;{year},
       $path,
       Device::Cdio::ISO9660::name_translate($href-&gt;{filename});
    }</code></pre><h2>DESCRIPTION</h2>
<p>This is an Object-Oriented interface to the GNU CD Input and Control library (&quot;libcdio&quot;) which is written in C. This class handles ISO 9660 aspects of an ISO 9600 image.</p>
<p>An ISO-9660 image is distinct from a CD in a CD-ROM which has ISO-9660 tracks; the latter contains other CD-like information (e.g. tracks, information or associated with the CD). An ISO-9660 filesystem image on the other hand doesn't and is generally file in some file system, sometimes with the file extension &quot;.iso&quot;; perhaps it can be burned into a CD with a suitable tool, perhaps is can be &quot;mounted&quot; as a filesystem on some OS's.</p> <h3>CALLING ROUTINES</h3>
<p>Routines accept named parameters as well as positional parameters. For named parameters, each argument name is preceded by a dash. For example:</p>

<pre>    Device::Cdio::ISO9660::IFS-&gt;new(-source=&gt;'MYISO.ISO')
</pre>
<p>Each argument name is preceded by a dash. Neither case nor order matters in the argument list. -driver_id, -Driver_ID, and -DRIVER_ID are all acceptable. In fact, only the first argument needs to begin with a dash. If a dash is present in the first argument, we assume dashes for the subsequent parameters.</p>
<p>In the documentation below and elsewhere in this package the parameter name that can be used in this style of call is given in the parameter list. For example, for &quot;open&quot; the documentation below reads:</p>

<pre>   open(source, iso_mask=$pyiso9660::EXTENSION_NONE)-&gt;bool
</pre>
<p>So the parameters are &quot;source&quot;, and &quot;is_mask&quot;. The iso_mask parameter is not required and if not specified a value of $perliso9660:EXTENSION_NON will be used.</p>
<p>The older, more traditional style of positional parameters is also supported. So the &quot;have_driver example from above can also be written:</p>

<pre>    Cdio::open($s, $i)
</pre>
<p>Finally, since no parameter name can be confused with an integer, negative values will not get confused as a named parameter.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>  new(source, iso_mask)-&gt;$iso9660_object
</pre>
<p>Create a new ISO 9660 object. Source or iso_mask is optional.</p>
<p>If source is given, <b>open()</b> is called using that and the optional iso_mask parameter; iso_mask is used only if source is specified. If source is given but opening fails, undef is returned. If source is not given, an object is always returned.</p> <h3>close</h3>
<pre>  close()-&gt;bool
</pre>
<p>Close previously opened ISO 9660 image and free resources associated with ISO9660. Call this when done using using an ISO 9660 image.</p> <h3>find_lsn</h3>
<pre>  find_lsn(lsn)-&gt;$stat_href
</pre>
<p>Find the filesystem entry that contains LSN and return file stat information about it. &quot;undef&quot; is returned on error.</p> <h3>get_application_id</h3>
<pre>  get_application_id()-&gt;$id
</pre>
<p>Get the application ID stored in the Primary Volume Descriptor. undef is returned if there is some problem.</p> <h3>get_preparer_id</h3>
<pre>  get_preparer_id()-&gt;$id
</pre>
<p>Get the preparer ID stored in the Primary Volume Descriptor. undef is returned if there is some problem.</p> <h3>get_publisher_id</h3>
<pre>  get_publisher_id()-&gt;$id
</pre>
<p>Get the publisher ID stored in the Primary Volume Descriptor. undef is returned if there is some problem.</p> <h3>get_root_lsn</h3>
<pre>  get_root_lsn()-&gt;$lsn
</pre>
<p>Get the Root LSN stored in the Primary Volume Descriptor. undef is returned if there is some problem.</p> <h3>get_system_id</h3>
<pre>  get_system_id()-&gt;$id
</pre>
<p>Get the Volume ID stored in the Primary Volume Descriptor. undef is returned if there is some problem.</p> <h3>get_volume_id</h3>
<pre>  get_volume_id()-&gt;$id
</pre>
<p>Get the Volume ID stored in the Primary Volume Descriptor. undef is returned if there is some problem.</p> <h3>get_volumeset_id</h3>
<pre>  get_volume_id()-&gt;$id
</pre>
<p>Get the Volume ID stored in the Primary Volume Descriptor. undef is returned if there is some problem.</p> <h3>open</h3>
<pre>  open(source, iso_mask=$perliso9660::EXTENSION_NONE)-&gt;bool
</pre>
<p>Open an ISO 9660 image for reading. Subsequent operations will read from this ISO 9660 image.</p>
<p>This should be called before using any other routine except possibly new. It is implicitly called when a new is done specifying a source.</p>
<p>If device object was previously opened it is closed first.</p>
<p>See also open_fuzzy.</p> <h3>open_fuzzy</h3>
<p>open_fuzzy(source, iso_mask=$perliso9660::EXTENSION_NONE, fuzz=20)-&gt;bool</p>
<p>Open an ISO 9660 image for reading. Subsequent operations will read from this ISO 9660 image. Some tolerence allowed for positioning the ISO9660 image. We scan for $perliso9660::STANDARD_ID and use that to set the eventual offset to adjust by (as long as that is &lt;= $fuzz).</p>
<p>This should be called before using any other routine except possibly new (which must be called first. It is implicitly called when a new is done specifying a source.</p>
<p>See also open.</p> <h3>read_fuzzy_superblock</h3>
<p>read_fuzzy_superblock(iso_mask=$perliso9660::EXTENSION_NONE, fuzz=20)-&gt;bool</p>
<p>Read the Super block of an ISO 9660 image but determine framesize and datastart and a possible additional offset. Generally here we are not reading an ISO 9660 image but a CD-Image which contains an ISO 9660 filesystem.</p> <h3>readdir</h3>
<p>readdir(dirname)-&gt;@iso_stat</p>
<p>Read path (a directory) and return a list of iso9660 stat references</p>
<p>See &quot;stat_array_to_href&quot; in Device::Cdio::ISO9660 for description of each hash refererence in @stat that is returned.</p>
<p>If you look at iso9660.h you'll see more fields, such as for Rock-Ridge specific fields or XA specific fields. Volunteers?</p> <h3>read_pvd</h3>
<pre>  read_pvd()-&gt;pvd
</pre>
<p>Read the Super block of an ISO 9660 image. This is the Primary Volume Descriptor (PVD) and perhaps a Supplemental Volume Descriptor if (Joliet) extensions are acceptable.</p> <h3>read_superblock</h3>
<pre>  read_superblock(iso_mask=$perliso9660::EXTENSION_NONE)-&gt;bool
</pre>
<p>Read the Super block of an ISO 9660 image. This is the Primary Volume Descriptor (PVD) and perhaps a Supplemental Volume Descriptor if (Joliet) extensions are acceptable.</p> <h3>seek_read</h3>
<p>seek_read(start, size=1)-&gt;(size, str)</p>
<p>Seek to a position and then read n bytes. Size read is returned.</p> <h3>stat</h3>
<p>stat(path, translate=0)-&gt;\%stat</p>
<p>Return file status for path name psz_path. &quot;undef&quot; is returned on error.</p>
<p>If translate is 1, version numbers in the ISO 9660 name are dropped, i.e. ;1 is removed and if level 1 ISO-9660 names are lowercased.</p>
<p>See &quot;stat_array_to_href&quot; in Device::Cdio::ISO9660 for description of &quot;\%stat&quot; hash reference that is returned.</p> <h2>SEE ALSO</h2>
<p>See also Device::Cdio for module information, Device::Cdio::ISO9660::FS and Device::Cdio::Device for device objects and Device::Cdio::Track for track objects.</p>
<p>perliso9660 is the lower-level interface to &quot;libiso9660&quot;, the ISO 9660 library of &lt;http://www.gnu.org/software/libcdio&gt;.</p>
<p>&lt;http://www.gnu.org/software/libcdio/doxygen/iso9660_8h.html&gt; is documentation via doxygen of &quot;libiso9660&quot;. doxygen.</p> <h2>AUTHORS</h2>
<p>Rocky Bernstein &quot;&lt;rocky at cpan.org&gt;&quot;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2006, 2007, 2008, 2017 Rocky Bernstein &lt;rocky@cpan.org&gt;</p>
<p>This program is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program. If not, see The GNU General Public License &lt;http://www.gnu.org/licenses/#GPL&gt;.</p>
