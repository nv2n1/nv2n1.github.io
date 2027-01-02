---
title: "mtp_LIBMTP_devicestorage_struct(3)"
name: "mtp_libmtp_devicestorage_struct"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mtp_libmtp_devicestorage_struct/"
description: "libmtp –"
---

<p>libmtp –</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libmtp.h&gt;</code></pre><h3>Data Fields</h3><p>uint32_t id uint16_t StorageType uint16_t FilesystemType uint16_t AccessCapability uint64_t MaxCapacity uint64_t FreeSpaceInBytes uint64_t FreeSpaceInObjects char * StorageDescription char * VolumeIdentifier LIBMTP_devicestorage_t * next LIBMTP_devicestorage_t * prev</p><h2>Detailed Description</h2>
<p>LIBMTP Device Storage structure</p> <h2>Field Documentation</h2> <h3>uint16_t LIBMTP_devicestorage_struct::AccessCapability</h3>
<p>Access capability</p>
<p>Referenced by <b>LIBMTP_Dump_Device_Info()</b>, and <b>LIBMTP_Get_Storage()</b>.</p> <h3>uint16_t LIBMTP_devicestorage_struct::FilesystemType</h3>
<p>Filesystem type</p>
<p>Referenced by <b>LIBMTP_Dump_Device_Info()</b>, and <b>LIBMTP_Get_Storage()</b>.</p> <h3>uint64_t LIBMTP_devicestorage_struct::FreeSpaceInBytes</h3>
<p>Free space in bytes</p>
<p>Referenced by <b>LIBMTP_Dump_Device_Info()</b>, and <b>LIBMTP_Get_Storage()</b>.</p> <h3>uint64_t LIBMTP_devicestorage_struct::FreeSpaceInObjects</h3>
<p>Free space in objects</p>
<p>Referenced by <b>LIBMTP_Dump_Device_Info()</b>, and <b>LIBMTP_Get_Storage()</b>.</p> <h3>uint32_t LIBMTP_devicestorage_struct::id</h3>
<p>Unique ID for this storage</p>
<p><b>Examples</b> <br/> <b>detect.c</b>, <b>files.c</b>, <b>folders.c</b>, <b>sendtr.c</b>, and <b>tracks.c</b>.</p>
<p>Referenced by <b>LIBMTP_Dump_Device_Info()</b>, <b>LIBMTP_Format_Storage()</b>, and <b>LIBMTP_Get_Storage()</b>.</p> <h3>uint64_t LIBMTP_devicestorage_struct::MaxCapacity</h3>
<p>Maximum capability</p>
<p>Referenced by <b>LIBMTP_Dump_Device_Info()</b>, and <b>LIBMTP_Get_Storage()</b>.</p> <h3><b>LIBMTP_devicestorage_t</b>* LIBMTP_devicestorage_struct::next</h3>
<p>Next storage, follow this link until NULL</p>
<p><b>Examples</b> <br/> <b>detect.c</b>, <b>files.c</b>, <b>folders.c</b>, <b>sendtr.c</b>, and <b>tracks.c</b>.</p>
<p>Referenced by <b>LIBMTP_Dump_Device_Info()</b>, and <b>LIBMTP_Get_Storage()</b>.</p> <h3><b>LIBMTP_devicestorage_t</b>* LIBMTP_devicestorage_struct::prev</h3>
<p>Previous storage</p>
<p>Referenced by <b>LIBMTP_Get_Storage()</b>.</p> <h3>char* LIBMTP_devicestorage_struct::StorageDescription</h3>
<p>A brief description of this storage</p>
<p><b>Examples</b> <br/> <b>folders.c</b>, and <b>sendtr.c</b>.</p>
<p>Referenced by <b>LIBMTP_Dump_Device_Info()</b>, and <b>LIBMTP_Get_Storage()</b>.</p> <h3>uint16_t LIBMTP_devicestorage_struct::StorageType</h3>
<p>Storage type</p>
<p>Referenced by <b>LIBMTP_Dump_Device_Info()</b>, and <b>LIBMTP_Get_Storage()</b>.</p> <h3>char* LIBMTP_devicestorage_struct::VolumeIdentifier</h3>
<p>A volume identifier</p>
<p>Referenced by <b>LIBMTP_Dump_Device_Info()</b>, and <b>LIBMTP_Get_Storage()</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libmtp from the source code.</p>
