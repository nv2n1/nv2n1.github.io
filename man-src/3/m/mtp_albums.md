---
title: "mtp_albums(3)"
name: "mtp_albums"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mtp_albums/"
description: "libmtp – albums"
---

<p>libmtp – albums</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>LIBMTP_album_t * LIBMTP_new_album_t (void)
void LIBMTP_destroy_album_t (LIBMTP_album_t *)
LIBMTP_album_t * LIBMTP_Get_Album_List (LIBMTP_mtpdevice_t *)
LIBMTP_album_t * LIBMTP_Get_Album_List_For_Storage (LIBMTP_mtpdevice_t *, uint32_t const)
LIBMTP_album_t * LIBMTP_Get_Album (LIBMTP_mtpdevice_t *, uint32_t const)
int LIBMTP_Create_New_Album (LIBMTP_mtpdevice_t *, LIBMTP_album_t *const)
int LIBMTP_Update_Album (LIBMTP_mtpdevice_t *, LIBMTP_album_t const *const)
int LIBMTP_Set_Album_Name (LIBMTP_mtpdevice_t *, LIBMTP_album_t *, const char *)</code></pre> <h2>Function Documentation</h2> <h3>int LIBMTP_Create_New_Album (<b>LIBMTP_mtpdevice_t</b> * device, <b>LIBMTP_album_t</b> *const metadata)</h3>
<p>This routine creates a new album based on the metadata supplied. If the tracks field of the metadata contains a track listing, these tracks will be added to the album.</p>
<p><b>Parameters</b></p>
<p><i>device</i> a pointer to the device to create the new album on.
<br/>
<i>metadata</i> the metadata for the new album. If the function exits with success, the album_id field of this struct will contain the new ID of the album.</p><ul> <li>metadata-&gt;parent_id should be set to the parent (e.g. folder) to store this track in. Since some devices are a bit picky about where files are placed, a default folder will be chosen if libmtp has detected one for the current filetype and this parameter is set to 0. If this is 0 and no default folder can be found, the file will be stored in the root folder.</li> <li>metadata-&gt;storage_id should be set to the desired storage (e.g. memory card or whatever your device presents) to store this track in. Setting this to 0 will store the track on the primary storage.</li>
</ul> <p><b>Returns</b></p>
<p>0 on success, any other value means failure.</p>
<p><b>See also</b></p>
<p><b>LIBMTP_Update_Album()</b></p>
<p><b>LIBMTP_Delete_Object()</b></p> <p>References <b>LIBMTP_album_struct::album_id</b>, <b>LIBMTP_album_struct::artist</b>, <b>LIBMTP_album_struct::composer</b>, <b>LIBMTP_mtpdevice_struct::default_album_folder</b>, <b>LIBMTP_mtpdevice_struct::default_music_folder</b>, <b>LIBMTP_album_struct::genre</b>, <b>LIBMTP_album_struct::name</b>, <b>LIBMTP_album_struct::no_tracks</b>, <b>LIBMTP_album_struct::parent_id</b>, <b>LIBMTP_album_struct::storage_id</b>, and <b>LIBMTP_album_struct::tracks</b>.</p> <h3>void LIBMTP_destroy_album_t (<b>LIBMTP_album_t</b> * album)</h3>
<p>This recursively deletes the memory for an album structure</p>

<p><b>Parameters</b></p>
<p><i>album</i> structure to destroy</p>
<p><b>See also</b></p>
<p><b>LIBMTP_new_album_t()</b></p>
<p>References <b>LIBMTP_album_struct::artist</b>, <b>LIBMTP_album_struct::composer</b>, <b>LIBMTP_album_struct::genre</b>, <b>LIBMTP_album_struct::name</b>, and <b>LIBMTP_album_struct::tracks</b>.</p> <h3><b>LIBMTP_album_t</b> * LIBMTP_Get_Album (<b>LIBMTP_mtpdevice_t</b> * device, uint32_t const albid)</h3>
<p>This function retrieves an individual album from the device.</p>
<p><b>Parameters</b></p>
<p><i>device</i> a pointer to the device to get the album from.
<br/>
<i>albid</i> the unique ID of the album to retrieve.</p>
<p><b>Returns</b></p>
<p>a valid album metadata or NULL on failure.</p>
<p><b>See also</b></p>
<p><b>LIBMTP_Get_Album_List()</b></p>
<p>References <b>LIBMTP_album_struct::album_id</b>, <b>LIBMTP_new_album_t()</b>, <b>LIBMTP_album_struct::no_tracks</b>, <b>LIBMTP_mtpdevice_struct::params</b>, <b>LIBMTP_album_struct::parent_id</b>, <b>LIBMTP_album_struct::storage_id</b>, and <b>LIBMTP_album_struct::tracks</b>.</p> <h3><b>LIBMTP_album_t</b> * LIBMTP_Get_Album_List (<b>LIBMTP_mtpdevice_t</b> * device)</h3>
<p>This function returns a list of the albums available on the device.</p>

<p><b>Parameters</b></p>
<p><i>device</i> a pointer to the device to get the album listing from.</p>
<p><b>Returns</b></p>
<p>an album list on success, else NULL. If there are no albums on the device, NULL will be returned as well.</p>
<p><b>See also</b></p>
<p><b>LIBMTP_Get_Album()</b></p>
<p>References <b>LIBMTP_Get_Album_List_For_Storage()</b>.</p> <h3><b>LIBMTP_album_t</b> * LIBMTP_Get_Album_List_For_Storage (<b>LIBMTP_mtpdevice_t</b> * device, uint32_t const storage_id)</h3>
<p>This function returns a list of the albums available on the device. You can filter on the storage ID.</p>

<p><b>Parameters</b></p>
<p><i>device</i> a pointer to the device to get the album listing from.
<br/>
<i>storage_id</i> ID of device storage (if null, all storages)</p>
<p><b>Returns</b></p>
<p>an album list on success, else NULL. If there are no albums on the device, NULL will be returned as well.</p>
<p><b>See also</b></p>
<p><b>LIBMTP_Get_Album()</b></p>
<p>References <b>LIBMTP_album_struct::album_id</b>, <b>LIBMTP_new_album_t()</b>, <b>LIBMTP_album_struct::next</b>, <b>LIBMTP_album_struct::no_tracks</b>, <b>LIBMTP_mtpdevice_struct::params</b>, <b>LIBMTP_album_struct::parent_id</b>, <b>LIBMTP_album_struct::storage_id</b>, and <b>LIBMTP_album_struct::tracks</b>.</p>
<p>Referenced by <b>LIBMTP_Get_Album_List()</b>.</p> <h3><b>LIBMTP_album_t</b> * LIBMTP_new_album_t (void )</h3>
<p>This creates a new album metadata structure and allocates memory for it. Notice that if you add strings to this structure they will be freed by the corresponding LIBMTP_destroy_album_t operation later, so be careful of using strdup() when assigning strings.</p>

<p><b>Returns</b></p>
<p>a pointer to the newly allocated metadata structure.</p>
<p><b>See also</b></p>
<p><b>LIBMTP_destroy_album_t()</b></p>
<p>Referenced by <b>LIBMTP_Get_Album()</b>, and <b>LIBMTP_Get_Album_List_For_Storage()</b>.</p> <h3>int LIBMTP_Set_Album_Name (<b>LIBMTP_mtpdevice_t</b> * device, <b>LIBMTP_album_t</b> * album, const char * newname)</h3>
<p>This function renames a single album. This simply means that the PTP_OPC_ObjectFileName property is updated, if this is supported by the device. The album filename should nominally end with an extension like &quot;.alb&quot;.</p>

<p>NOTE: if you want to change the metadata the device display about a playlist you must <i>not</i> use this function, use <b>LIBMTP_Update_Album()</b><b> instead!</b></p>

<p><b>Parameters</b></p>
<p><i>device</i> a pointer to the device that contains the file.
<br/>
<i>album</i> the album metadata of the album to rename. On success, the name member is updated. Be aware, that this name can be different than newname depending of device restrictions.
<br/>
<i>newname</i> the new name for this object.</p>
<p><b>Returns</b></p>
<p>0 on success, any other value means failure.</p>
<p><b>See also</b></p>
<p><b>LIBMTP_Update_Album()</b></p>
<p>References <b>LIBMTP_album_struct::album_id</b>, and <b>LIBMTP_album_struct::name</b>.</p> <h3>int LIBMTP_Update_Album (<b>LIBMTP_mtpdevice_t</b> * device, <b>LIBMTP_album_t</b> const *const metadata)</h3>
<p>This routine updates an album based on the metadata supplied. If the tracks field of the metadata contains a track listing, these tracks will be added to the album in place of those already present, i.e. the previous track listing will be deleted.</p>
<p><b>Parameters</b></p>
<p><i>device</i> a pointer to the device to create the new album on.
<br/>
<i>metadata</i> the metadata for the album to be updated. notice that the field album_id must contain the appropriate album ID.</p>
<p><b>Returns</b></p>
<p>0 on success, any other value means failure.</p>
<p><b>See also</b></p>
<p><b>LIBMTP_Create_New_Album()</b></p>
<p><b>LIBMTP_Delete_Object()</b></p> <p>References <b>LIBMTP_album_struct::album_id</b>, <b>LIBMTP_album_struct::artist</b>, <b>LIBMTP_album_struct::composer</b>, <b>LIBMTP_album_struct::genre</b>, <b>LIBMTP_album_struct::name</b>, <b>LIBMTP_album_struct::no_tracks</b>, and <b>LIBMTP_album_struct::tracks</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for libmtp from the source code.</p>
