---
title: "mtp_LIBMTP_folder_struct(3)"
name: "mtp_libmtp_folder_struct"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mtp_libmtp_folder_struct/"
description: "libmtp –"
---

<p>libmtp –</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libmtp.h&gt;</code></pre><h3>Data Fields</h3><p>uint32_t folder_id uint32_t parent_id uint32_t storage_id char * name LIBMTP_folder_t * sibling LIBMTP_folder_t * child</p><h2>Detailed Description</h2>
<p>MTP Folder structure</p> <h2>Field Documentation</h2> <h3><b>LIBMTP_folder_t</b>* LIBMTP_folder_struct::child</h3>
<p>Child folder or NULL if no children</p>
<p><b>Examples</b> <br/> <b>folders.c</b>.</p>
<p>Referenced by <b>LIBMTP_destroy_folder_t()</b>, <b>LIBMTP_Find_Folder()</b>, and <b>LIBMTP_Get_Folder_List_For_Storage()</b>.</p> <h3>uint32_t LIBMTP_folder_struct::folder_id</h3>
<p>Unique folder ID</p>
<p><b>Examples</b> <br/> <b>folders.c</b>.</p>
<p>Referenced by <b>LIBMTP_Find_Folder()</b>, <b>LIBMTP_Get_Folder_List_For_Storage()</b>, and <b>LIBMTP_Set_Folder_Name()</b>.</p> <h3>char* LIBMTP_folder_struct::name</h3>
<p>Name of folder</p>
<p><b>Examples</b> <br/> <b>folders.c</b>.</p>
<p>Referenced by <b>LIBMTP_destroy_folder_t()</b>, <b>LIBMTP_Get_Folder_List_For_Storage()</b>, and <b>LIBMTP_Set_Folder_Name()</b>.</p> <h3>uint32_t LIBMTP_folder_struct::parent_id</h3>
<p>ID of parent folder</p>
<p>Referenced by <b>LIBMTP_Get_Folder_List_For_Storage()</b>.</p> <h3><b>LIBMTP_folder_t</b>* LIBMTP_folder_struct::sibling</h3>
<p>Next folder at same level or NULL if no more</p>
<p><b>Examples</b> <br/> <b>folders.c</b>.</p>
<p>Referenced by <b>LIBMTP_destroy_folder_t()</b>, <b>LIBMTP_Find_Folder()</b>, and <b>LIBMTP_Get_Folder_List_For_Storage()</b>.</p> <h3>uint32_t LIBMTP_folder_struct::storage_id</h3>
<p>ID of storage holding this folder</p>
<p>Referenced by <b>LIBMTP_Get_Folder_List_For_Storage()</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libmtp from the source code.</p>
