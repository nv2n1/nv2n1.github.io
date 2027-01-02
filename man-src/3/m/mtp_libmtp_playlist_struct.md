---
title: "mtp_LIBMTP_playlist_struct(3)"
name: "mtp_libmtp_playlist_struct"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mtp_libmtp_playlist_struct/"
description: "libmtp –"
---

<p>libmtp –</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libmtp.h&gt;</code></pre><h3>Data Fields</h3><p>uint32_t playlist_id uint32_t parent_id uint32_t storage_id char * name uint32_t * tracks uint32_t no_tracks LIBMTP_playlist_t * next</p><h2>Detailed Description</h2>
<p>MTP Playlist structure</p> <h2>Field Documentation</h2> <h3>char* LIBMTP_playlist_struct::name</h3>
<p>Name of playlist</p>
<p><b>Examples</b> <br/> <b>playlists.c</b>.</p>
<p>Referenced by <b>LIBMTP_Create_New_Playlist()</b>, <b>LIBMTP_destroy_playlist_t()</b>, <b>LIBMTP_Get_Playlist()</b>, <b>LIBMTP_Get_Playlist_List()</b>, <b>LIBMTP_Set_Playlist_Name()</b>, and <b>LIBMTP_Update_Playlist()</b>.</p> <h3><b>LIBMTP_playlist_t</b>* LIBMTP_playlist_struct::next</h3>
<p>Next playlist or NULL if last playlist</p>
<p><b>Examples</b> <br/> <b>playlists.c</b>.</p>
<p>Referenced by <b>LIBMTP_Get_Playlist_List()</b>.</p> <h3>uint32_t LIBMTP_playlist_struct::no_tracks</h3>
<p>The number of tracks in this playlist</p>
<p><b>Examples</b> <br/> <b>getplaylist.c</b>, and <b>playlists.c</b>.</p>
<p>Referenced by <b>LIBMTP_Create_New_Playlist()</b>, <b>LIBMTP_Get_Playlist()</b>, <b>LIBMTP_Get_Playlist_List()</b>, and <b>LIBMTP_Update_Playlist()</b>.</p> <h3>uint32_t LIBMTP_playlist_struct::parent_id</h3>
<p>ID of parent folder</p>
<p><b>Examples</b> <br/> <b>playlists.c</b>.</p>
<p>Referenced by <b>LIBMTP_Create_New_Playlist()</b>, <b>LIBMTP_Get_Playlist()</b>, and <b>LIBMTP_Get_Playlist_List()</b>.</p> <h3>uint32_t LIBMTP_playlist_struct::playlist_id</h3>
<p>Unique playlist ID</p>
<p><b>Examples</b> <br/> <b>playlists.c</b>.</p>
<p>Referenced by <b>LIBMTP_Create_New_Playlist()</b>, <b>LIBMTP_Get_Playlist()</b>, <b>LIBMTP_Get_Playlist_List()</b>, <b>LIBMTP_Set_Playlist_Name()</b>, and <b>LIBMTP_Update_Playlist()</b>.</p> <h3>uint32_t LIBMTP_playlist_struct::storage_id</h3>
<p>ID of storage holding this playlist</p>
<p>Referenced by <b>LIBMTP_Create_New_Playlist()</b>, <b>LIBMTP_Get_Playlist()</b>, and <b>LIBMTP_Get_Playlist_List()</b>.</p> <h3>uint32_t* LIBMTP_playlist_struct::tracks</h3>
<p>The tracks in this playlist</p>
<p><b>Examples</b> <br/> <b>getplaylist.c</b>, and <b>playlists.c</b>.</p>
<p>Referenced by <b>LIBMTP_Create_New_Playlist()</b>, <b>LIBMTP_destroy_playlist_t()</b>, <b>LIBMTP_Get_Playlist()</b>, <b>LIBMTP_Get_Playlist_List()</b>, and <b>LIBMTP_Update_Playlist()</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libmtp from the source code.</p>
