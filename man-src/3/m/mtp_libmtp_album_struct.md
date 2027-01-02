---
title: "mtp_LIBMTP_album_struct(3)"
name: "mtp_libmtp_album_struct"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mtp_libmtp_album_struct/"
description: "libmtp –"
---

<p>libmtp –</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libmtp.h&gt;</code></pre><h3>Data Fields</h3><p>uint32_t album_id uint32_t parent_id uint32_t storage_id char * name char * artist char * composer char * genre uint32_t * tracks uint32_t no_tracks LIBMTP_album_t * next</p><h2>Detailed Description</h2>
<p>MTP Album structure</p> <h2>Field Documentation</h2> <h3>uint32_t LIBMTP_album_struct::album_id</h3>
<p>Unique playlist ID</p>
<p>Referenced by <b>LIBMTP_Create_New_Album()</b>, <b>LIBMTP_Get_Album()</b>, <b>LIBMTP_Get_Album_List_For_Storage()</b>, <b>LIBMTP_Set_Album_Name()</b>, and <b>LIBMTP_Update_Album()</b>.</p> <h3>char* LIBMTP_album_struct::artist</h3>
<p>Name of album artist</p>
<p><b>Examples</b> <br/> <b>sendtr.c</b>.</p>
<p>Referenced by <b>LIBMTP_Create_New_Album()</b>, <b>LIBMTP_destroy_album_t()</b>, and <b>LIBMTP_Update_Album()</b>.</p> <h3>char* LIBMTP_album_struct::composer</h3>
<p>Name of recording composer</p>
<p><b>Examples</b> <br/> <b>sendtr.c</b>.</p>
<p>Referenced by <b>LIBMTP_Create_New_Album()</b>, <b>LIBMTP_destroy_album_t()</b>, and <b>LIBMTP_Update_Album()</b>.</p> <h3>char* LIBMTP_album_struct::genre</h3>
<p>Genre of album</p>
<p><b>Examples</b> <br/> <b>sendtr.c</b>.</p>
<p>Referenced by <b>LIBMTP_Create_New_Album()</b>, <b>LIBMTP_destroy_album_t()</b>, and <b>LIBMTP_Update_Album()</b>.</p> <h3>char* LIBMTP_album_struct::name</h3>
<p>Name of album</p>
<p><b>Examples</b> <br/> <b>sendtr.c</b>.</p>
<p>Referenced by <b>LIBMTP_Create_New_Album()</b>, <b>LIBMTP_destroy_album_t()</b>, <b>LIBMTP_Set_Album_Name()</b>, and <b>LIBMTP_Update_Album()</b>.</p> <h3><b>LIBMTP_album_t</b>* LIBMTP_album_struct::next</h3>
<p>Next album or NULL if last album</p>
<p><b>Examples</b> <br/> <b>sendtr.c</b>.</p>
<p>Referenced by <b>LIBMTP_Get_Album_List_For_Storage()</b>.</p> <h3>uint32_t LIBMTP_album_struct::no_tracks</h3>
<p>The number of tracks in this album</p>
<p><b>Examples</b> <br/> <b>sendtr.c</b>.</p>
<p>Referenced by <b>LIBMTP_Create_New_Album()</b>, <b>LIBMTP_Get_Album()</b>, <b>LIBMTP_Get_Album_List_For_Storage()</b>, and <b>LIBMTP_Update_Album()</b>.</p> <h3>uint32_t LIBMTP_album_struct::parent_id</h3>
<p>ID of parent folder</p>
<p>Referenced by <b>LIBMTP_Create_New_Album()</b>, <b>LIBMTP_Get_Album()</b>, and <b>LIBMTP_Get_Album_List_For_Storage()</b>.</p> <h3>uint32_t LIBMTP_album_struct::storage_id</h3>
<p>ID of storage holding this album</p>
<p><b>Examples</b> <br/> <b>sendtr.c</b>.</p>
<p>Referenced by <b>LIBMTP_Create_New_Album()</b>, <b>LIBMTP_Get_Album()</b>, and <b>LIBMTP_Get_Album_List_For_Storage()</b>.</p> <h3>uint32_t* LIBMTP_album_struct::tracks</h3>
<p>The tracks in this album</p>
<p><b>Examples</b> <br/> <b>sendtr.c</b>.</p>
<p>Referenced by <b>LIBMTP_Create_New_Album()</b>, <b>LIBMTP_destroy_album_t()</b>, <b>LIBMTP_Get_Album()</b>, <b>LIBMTP_Get_Album_List_For_Storage()</b>, and <b>LIBMTP_Update_Album()</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libmtp from the source code.</p>
