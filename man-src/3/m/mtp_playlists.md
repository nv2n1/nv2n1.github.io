---
title: "mtp_playlists(3)"
name: "mtp_playlists"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mtp_playlists/"
description: "libmtp – playlists"
---

<p>libmtp – playlists</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>LIBMTP_playlist_t * LIBMTP_new_playlist_t (void)
void LIBMTP_destroy_playlist_t (LIBMTP_playlist_t *)
LIBMTP_playlist_t * LIBMTP_Get_Playlist_List (LIBMTP_mtpdevice_t *)
LIBMTP_playlist_t * LIBMTP_Get_Playlist (LIBMTP_mtpdevice_t *, uint32_t const)
int LIBMTP_Create_New_Playlist (LIBMTP_mtpdevice_t *, LIBMTP_playlist_t *const)
int LIBMTP_Update_Playlist (LIBMTP_mtpdevice_t *, LIBMTP_playlist_t *const)
int LIBMTP_Set_Playlist_Name (LIBMTP_mtpdevice_t *, LIBMTP_playlist_t *, const char *)</code></pre> <h2>Function Documentation</h2> <h3>int LIBMTP_Create_New_Playlist (<b>LIBMTP_mtpdevice_t</b> * device, <b>LIBMTP_playlist_t</b> *const metadata)</h3>
<p>This routine creates a new playlist based on the metadata supplied. If the tracks field of the metadata contains a track listing, these tracks will be added to the playlist.</p>
<p><b>Parameters</b></p>
<p><i>device</i> a pointer to the device to create the new playlist on.
<br/>
<i>metadata</i> the metadata for the new playlist. If the function exits with success, the playlist_id field of this struct will contain the new playlist ID of the playlist.</p><ul> <li>metadata-&gt;parent_id should be set to the parent (e.g. folder) to store this track in. Since some devices are a bit picky about where files are placed, a default folder will be chosen if libmtp has detected one for the current filetype and this parameter is set to 0. If this is 0 and no default folder can be found, the file will be stored in the root folder.</li> <li>metadata-&gt;storage_id should be set to the desired storage (e.g. memory card or whatever your device presents) to store this track in. Setting this to 0 will store the track on the primary storage.</li>
</ul> <p><b>Returns</b></p>
<p>0 on success, any other value means failure.</p>
<p><b>See also</b></p>
<p><b>LIBMTP_Update_Playlist()</b></p>
<p><b>LIBMTP_Delete_Object()</b></p> <p>References <b>LIBMTP_mtpdevice_struct::default_music_folder</b>, <b>LIBMTP_mtpdevice_struct::default_playlist_folder</b>, <b>LIBMTP_playlist_struct::name</b>, <b>LIBMTP_playlist_struct::no_tracks</b>, <b>LIBMTP_playlist_struct::parent_id</b>, <b>LIBMTP_playlist_struct::playlist_id</b>, <b>LIBMTP_playlist_struct::storage_id</b>, <b>LIBMTP_playlist_struct::tracks</b>, and <b>LIBMTP_mtpdevice_struct::usbinfo</b>.</p> <h3>void LIBMTP_destroy_playlist_t (<b>LIBMTP_playlist_t</b> * playlist)</h3>
<p>This destroys a playlist metadata structure and deallocates the memory used by it, including any strings. Never use a track metadata structure again after calling this function on it.</p>
<p><b>Parameters</b></p>
<p><i>playlist</i> the playlist metadata to destroy.</p>
<p><b>See also</b></p>
<p><b>LIBMTP_new_playlist_t()</b></p>
<p>References <b>LIBMTP_playlist_struct::name</b>, and <b>LIBMTP_playlist_struct::tracks</b>.</p> <h3><b>LIBMTP_playlist_t</b> * LIBMTP_Get_Playlist (<b>LIBMTP_mtpdevice_t</b> * device, uint32_t const plid)</h3>
<p>This function retrieves an individual playlist from the device.</p>
<p><b>Parameters</b></p>
<p><i>device</i> a pointer to the device to get the playlist from.
<br/>
<i>plid</i> the unique ID of the playlist to retrieve.</p>
<p><b>Returns</b></p>
<p>a valid playlist metadata post or NULL on failure.</p>
<p><b>See also</b></p>
<p><b>LIBMTP_Get_Playlist_List()</b></p>
<p>References <b>LIBMTP_new_playlist_t()</b>, <b>LIBMTP_playlist_struct::name</b>, <b>LIBMTP_playlist_struct::no_tracks</b>, <b>LIBMTP_mtpdevice_struct::params</b>, <b>LIBMTP_playlist_struct::parent_id</b>, <b>LIBMTP_playlist_struct::playlist_id</b>, <b>LIBMTP_playlist_struct::storage_id</b>, <b>LIBMTP_playlist_struct::tracks</b>, and <b>LIBMTP_mtpdevice_struct::usbinfo</b>.</p> <h3><b>LIBMTP_playlist_t</b> * LIBMTP_Get_Playlist_List (<b>LIBMTP_mtpdevice_t</b> * device)</h3>
<p>This function returns a list of the playlists available on the device. Typical usage:</p>

<p><b>Parameters</b></p>
<p><i>device</i> a pointer to the device to get the playlist listing from.</p>
<p><b>Returns</b></p>
<p>a playlist list on success, else NULL. If there are no playlists on the device, NULL will be returned as well.</p>
<p><b>See also</b></p>
<p><b>LIBMTP_Get_Playlist()</b></p>
<p>References <b>LIBMTP_new_playlist_t()</b>, <b>LIBMTP_playlist_struct::name</b>, <b>LIBMTP_playlist_struct::next</b>, <b>LIBMTP_playlist_struct::no_tracks</b>, <b>LIBMTP_mtpdevice_struct::params</b>, <b>LIBMTP_playlist_struct::parent_id</b>, <b>LIBMTP_playlist_struct::playlist_id</b>, <b>LIBMTP_playlist_struct::storage_id</b>, <b>LIBMTP_playlist_struct::tracks</b>, and <b>LIBMTP_mtpdevice_struct::usbinfo</b>.</p> <h3><b>LIBMTP_playlist_t</b> * LIBMTP_new_playlist_t (void )</h3>
<p>This creates a new playlist metadata structure and allocates memory for it. Notice that if you add strings to this structure they will be freed by the corresponding LIBMTP_destroy_playlist_t operation later, so be careful of using strdup() when assigning strings, e.g.:</p>

<pre><b>LIBMTP_playlist_t</b> *pl = <b>LIBMTP_new_playlist_t()</b>;
pl-&gt;name = strdup(str);
....
LIBMTP_destroy_playlist_t(pl);</pre>
<p><b>Returns</b></p>
<p>a pointer to the newly allocated metadata structure.</p>
<p><b>See also</b></p>
<p><b>LIBMTP_destroy_playlist_t()</b></p>
<p>Referenced by <b>LIBMTP_Get_Playlist()</b>, and <b>LIBMTP_Get_Playlist_List()</b>.</p> <h3>int LIBMTP_Set_Playlist_Name (<b>LIBMTP_mtpdevice_t</b> * device, <b>LIBMTP_playlist_t</b> * playlist, const char * newname)</h3>
<p>This function renames a single playlist object file holder. This simply means that the PTP_OPC_ObjectFileName property is updated, if this is supported by the device. The playlist filename should nominally end with an extension like &quot;.pla&quot;.</p>

<p>NOTE: if you want to change the metadata the device display about a playlist you must <i>not</i> use this function, use <b>LIBMTP_Update_Playlist()</b><b> instead!</b></p>

<p><b>Parameters</b></p>
<p><i>device</i> a pointer to the device that contains the file.
<br/>
<i>playlist</i> the playlist metadata of the playlist to rename. On success, the name member is updated. Be aware, that this name can be different than newname depending of device restrictions.
<br/>
<i>newname</i> the new name for this object.</p>
<p><b>Returns</b></p>
<p>0 on success, any other value means failure.</p>
<p><b>See also</b></p>
<p><b>LIBMTP_Update_Playlist()</b></p>
<p>References <b>LIBMTP_playlist_struct::name</b>, and <b>LIBMTP_playlist_struct::playlist_id</b>.</p> <h3>int LIBMTP_Update_Playlist (<b>LIBMTP_mtpdevice_t</b> * device, <b>LIBMTP_playlist_t</b> *const metadata)</h3>
<p>This routine updates a playlist based on the metadata supplied. If the tracks field of the metadata contains a track listing, these tracks will be added to the playlist in place of those already present, i.e. the previous track listing will be deleted. For Samsung devices the playlist id (metadata-&gt;playlist_id) is likely to change.</p>
<p><b>Parameters</b></p>
<p><i>device</i> a pointer to the device to create the new playlist on.
<br/>
<i>metadata</i> the metadata for the playlist to be updated. notice that the field playlist_id must contain the appropriate playlist ID. Playlist ID be modified to a new playlist ID by the time the function returns since edit-in-place is not always possible.</p>
<p><b>Returns</b></p>
<p>0 on success, any other value means failure.</p>
<p><b>See also</b></p>
<p><b>LIBMTP_Create_New_Playlist()</b></p>
<p><b>LIBMTP_Delete_Object()</b></p> <p>References <b>LIBMTP_playlist_struct::name</b>, <b>LIBMTP_playlist_struct::no_tracks</b>, <b>LIBMTP_playlist_struct::playlist_id</b>, <b>LIBMTP_playlist_struct::tracks</b>, and <b>LIBMTP_mtpdevice_struct::usbinfo</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for libmtp from the source code.</p>
