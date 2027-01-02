---
title: "mtp_LIBMTP_file_struct(3)"
name: "mtp_libmtp_file_struct"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mtp_libmtp_file_struct/"
description: "libmtp –"
---

<p>libmtp –</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libmtp.h&gt;</code></pre><h3>Data Fields</h3><p>uint32_t item_id uint32_t parent_id uint32_t storage_id char * filename uint64_t filesize time_t modificationdate LIBMTP_filetype_t filetype LIBMTP_file_t * next</p><h2>Detailed Description</h2>
<p>MTP file struct</p> <h2>Field Documentation</h2> <h3>char* LIBMTP_file_struct::filename</h3>
<p>Filename of this file</p>
<p><b>Examples</b> <br/> <b>detect.c</b>, and <b>files.c</b>.</p>
<p>Referenced by <b>LIBMTP_destroy_file_t()</b>, <b>LIBMTP_Send_Track_From_File_Descriptor()</b>, <b>LIBMTP_Send_Track_From_Handler()</b>, and <b>LIBMTP_Set_File_Name()</b>.</p> <h3>uint64_t LIBMTP_file_struct::filesize</h3>
<p>Size of file in bytes</p>
<p><b>Examples</b> <br/> <b>files.c</b>.</p>
<p>Referenced by <b>LIBMTP_Get_File_To_File_Descriptor()</b>, <b>LIBMTP_Get_File_To_Handler()</b>, <b>LIBMTP_Send_File_From_File_Descriptor()</b>, <b>LIBMTP_Send_File_From_Handler()</b>, <b>LIBMTP_Send_Track_From_File_Descriptor()</b>, and <b>LIBMTP_Send_Track_From_Handler()</b>.</p> <h3><b>LIBMTP_filetype_t</b> LIBMTP_file_struct::filetype</h3>
<p>Filetype used for the current file</p>
<p><b>Examples</b> <br/> <b>files.c</b>, and <b>tracks.c</b>.</p>
<p>Referenced by <b>LIBMTP_Get_File_To_File_Descriptor()</b>, <b>LIBMTP_Get_File_To_Handler()</b>, <b>LIBMTP_Send_Track_From_File_Descriptor()</b>, <b>LIBMTP_Send_Track_From_Handler()</b>, <b>LIBMTP_Set_File_Name()</b>, and <b>LIBMTP_Set_Object_Filename()</b>.</p> <h3>uint32_t LIBMTP_file_struct::item_id</h3>
<p>Unique item ID</p>
<p><b>Examples</b> <br/> <b>detect.c</b>, <b>files.c</b>, and <b>tracks.c</b>.</p>
<p>Referenced by <b>LIBMTP_Send_File_From_File_Descriptor()</b>, <b>LIBMTP_Send_File_From_Handler()</b>, <b>LIBMTP_Send_Track_From_File_Descriptor()</b>, <b>LIBMTP_Send_Track_From_Handler()</b>, and <b>LIBMTP_Set_File_Name()</b>.</p> <h3>time_t LIBMTP_file_struct::modificationdate</h3>
<p>Date of last alteration of the file</p> <h3><b>LIBMTP_file_t</b>* LIBMTP_file_struct::next</h3>
<p>Next file in list or NULL if last file</p>
<p><b>Examples</b> <br/> <b>detect.c</b>, <b>files.c</b>, and <b>tracks.c</b>.</p>
<p>Referenced by <b>LIBMTP_Get_Filelisting_With_Callback()</b>, <b>LIBMTP_Get_Files_And_Folders()</b>, <b>LIBMTP_Send_Track_From_File_Descriptor()</b>, and <b>LIBMTP_Send_Track_From_Handler()</b>.</p> <h3>uint32_t LIBMTP_file_struct::parent_id</h3>
<p>ID of parent folder</p>
<p><b>Examples</b> <br/> <b>files.c</b>.</p>
<p>Referenced by <b>LIBMTP_Send_File_From_File_Descriptor()</b>, <b>LIBMTP_Send_File_From_Handler()</b>, <b>LIBMTP_Send_Track_From_File_Descriptor()</b>, and <b>LIBMTP_Send_Track_From_Handler()</b>.</p> <h3>uint32_t LIBMTP_file_struct::storage_id</h3>
<p>ID of storage holding this file</p>
<p><b>Examples</b> <br/> <b>files.c</b>.</p>
<p>Referenced by <b>LIBMTP_Send_File_From_File_Descriptor()</b>, <b>LIBMTP_Send_File_From_Handler()</b>, <b>LIBMTP_Send_Track_From_File_Descriptor()</b>, and <b>LIBMTP_Send_Track_From_Handler()</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libmtp from the source code.</p>
