---
title: "mtp_tracks(3)"
name: "mtp_tracks"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mtp_tracks/"
description: "libmtp – tracks"
---

<p>libmtp – tracks</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>LIBMTP_track_t * LIBMTP_new_track_t (void)
void LIBMTP_destroy_track_t (LIBMTP_track_t *)
LIBMTP_track_t * LIBMTP_Get_Tracklisting (LIBMTP_mtpdevice_t *)
LIBMTP_track_t * LIBMTP_Get_Tracklisting_With_Callback (LIBMTP_mtpdevice_t *, LIBMTP_progressfunc_t const, void const *const)
LIBMTP_track_t * LIBMTP_Get_Tracklisting_With_Callback_For_Storage (LIBMTP_mtpdevice_t *, uint32_t const, LIBMTP_progressfunc_t const, void const *const)
LIBMTP_track_t * LIBMTP_Get_Trackmetadata (LIBMTP_mtpdevice_t *, uint32_t const)
int LIBMTP_Get_Track_To_File (LIBMTP_mtpdevice_t *, uint32_t, char const *const, LIBMTP_progressfunc_t const, void const *const)
int LIBMTP_Get_Track_To_File_Descriptor (LIBMTP_mtpdevice_t *, uint32_t const, int const, LIBMTP_progressfunc_t const, void const *const)
int LIBMTP_Get_Track_To_Handler (LIBMTP_mtpdevice_t *, uint32_t const, MTPDataPutFunc, void *, LIBMTP_progressfunc_t const, void const *const)
int LIBMTP_Send_Track_From_File (LIBMTP_mtpdevice_t *, char const *const, LIBMTP_track_t *const, LIBMTP_progressfunc_t const, void const *const)
int LIBMTP_Send_Track_From_File_Descriptor (LIBMTP_mtpdevice_t *, int const, LIBMTP_track_t *const, LIBMTP_progressfunc_t const, void const *const)
int LIBMTP_Send_Track_From_Handler (LIBMTP_mtpdevice_t *, MTPDataGetFunc, void *, LIBMTP_track_t *const, LIBMTP_progressfunc_t const, void const *const)
int LIBMTP_Update_Track_Metadata (LIBMTP_mtpdevice_t *, LIBMTP_track_t const *const)
int LIBMTP_Track_Exists (LIBMTP_mtpdevice_t *, uint32_t const)
int LIBMTP_Set_Track_Name (LIBMTP_mtpdevice_t *, LIBMTP_track_t *, const char *)</code></pre> <h2>Function Documentation</h2> <h3>void LIBMTP_destroy_track_t (<b>LIBMTP_track_t</b> * track)</h3>
<p>This destroys a track metadata structure and deallocates the memory used by it, including any strings. Never use a track metadata structure again after calling this function on it.</p>
<p><b>Parameters</b></p>
<p><i>track</i> the track metadata to destroy.</p>
<p><b>See also</b></p>
<p><b>LIBMTP_new_track_t()</b></p>
<p>References <b>LIBMTP_track_struct::album</b>, <b>LIBMTP_track_struct::artist</b>, <b>LIBMTP_track_struct::composer</b>, <b>LIBMTP_track_struct::date</b>, <b>LIBMTP_track_struct::filename</b>, <b>LIBMTP_track_struct::genre</b>, and <b>LIBMTP_track_struct::title</b>.</p>
<p>Referenced by <b>LIBMTP_Get_Tracklisting_With_Callback_For_Storage()</b>, and <b>LIBMTP_Get_Trackmetadata()</b>.</p> <h3>int LIBMTP_Get_Track_To_File (<b>LIBMTP_mtpdevice_t</b> * device, uint32_t const id, char const *const path, <b>LIBMTP_progressfunc_t</b> const callback, void const *const data)</h3>
<p>This gets a track off the device to a file identified by a filename. This is actually just a wrapper for the <b>LIBMTP_Get_Track_To_File()</b><b> function.</b></p>
<p><b>Parameters</b></p>
<p><i>device</i> a pointer to the device to get the track from.
<br/>
<i>id</i> the track ID of the track to retrieve.
<br/>
<i>path</i> a filename to use for the retrieved track.
<br/>
<i>callback</i> a progress indicator function or NULL to ignore.
<br/>
<i>data</i> a user-defined pointer that is passed along to the progress function in order to pass along some user defined data to the progress updates. If not used, set this to NULL.</p>
<p><b>Returns</b></p>
<p>0 if the transfer was successful, any other value means failure.</p>
<p><b>See also</b></p>
<p><b>LIBMTP_Get_Track_To_File_Descriptor()</b></p>
<p>References <b>LIBMTP_Get_File_To_File()</b>.</p> <h3>int LIBMTP_Get_Track_To_File_Descriptor (<b>LIBMTP_mtpdevice_t</b> * device, uint32_t const id, int const fd, <b>LIBMTP_progressfunc_t</b> const callback, void const *const data)</h3>
<p>This gets a track off the device to a file identified by a file descriptor. This is actually just a wrapper for the <b>LIBMTP_Get_File_To_File_Descriptor()</b><b> function.</b></p>
<p><b>Parameters</b></p>
<p><i>device</i> a pointer to the device to get the track from.
<br/>
<i>id</i> the track ID of the track to retrieve.
<br/>
<i>fd</i> a file descriptor to write the track to.
<br/>
<i>callback</i> a progress indicator function or NULL to ignore.
<br/>
<i>data</i> a user-defined pointer that is passed along to the progress function in order to pass along some user defined data to the progress updates. If not used, set this to NULL.</p>
<p><b>Returns</b></p>
<p>0 if the transfer was successful, any other value means failure.</p>
<p><b>See also</b></p>
<p><b>LIBMTP_Get_Track_To_File()</b></p>
<p>References <b>LIBMTP_Get_File_To_File_Descriptor()</b>.</p> <h3>int LIBMTP_Get_Track_To_Handler (<b>LIBMTP_mtpdevice_t</b> * device, uint32_t const id, <b>MTPDataPutFunc</b> put_func, void * priv, <b>LIBMTP_progressfunc_t</b> const callback, void const *const data)</h3>
<p>This gets a track off the device to a handler function. This is actually just a wrapper for the <b>LIBMTP_Get_File_To_Handler()</b><b> function.</b></p>
<p><b>Parameters</b></p>
<p><i>device</i> a pointer to the device to get the track from.
<br/>
<i>id</i> the track ID of the track to retrieve.
<br/>
<i>put_func</i> the function to call when we have data.
<br/>
<i>priv</i> the user-defined pointer that is passed to put_func.
<br/>
<i>callback</i> a progress indicator function or NULL to ignore.
<br/>
<i>data</i> a user-defined pointer that is passed along to the progress function in order to pass along some user defined data to the progress updates. If not used, set this to NULL.</p>
<p><b>Returns</b></p>
<p>0 if the transfer was successful, any other value means failure.</p>
<p>References <b>LIBMTP_Get_File_To_Handler()</b>.</p> <h3><b>LIBMTP_track_t</b> * LIBMTP_Get_Tracklisting (<b>LIBMTP_mtpdevice_t</b> * device)</h3>
<p>THIS FUNCTION IS DEPRECATED. PLEASE UPDATE YOUR CODE IN ORDER NOT TO USE IT.</p>
<p><b>See also</b></p>
<p><b>LIBMTP_Get_Tracklisting_With_Callback()</b></p>
<p>References <b>LIBMTP_Get_Tracklisting_With_Callback()</b>.</p> <h3><b>LIBMTP_track_t</b> * LIBMTP_Get_Tracklisting_With_Callback (<b>LIBMTP_mtpdevice_t</b> * device, <b>LIBMTP_progressfunc_t</b> const callback, void const *const data)</h3>
<p>This returns a long list of all tracks available on the current MTP device. Tracks include multimedia objects, both music tracks and video tracks. Typical usage:</p>

<pre><b>LIBMTP_track_t</b> *tracklist;
tracklist = LIBMTP_Get_Tracklisting_With_Callback(device, callback, data);
while (tracklist != NULL) {
  <b>LIBMTP_track_t</b> *tmp;
  // Do something on each element in the list here...
  tmp = tracklist;
  tracklist = tracklist-&gt;next;
  LIBMTP_destroy_track_t(tmp);
}</pre>
<p>If you want to group your track listing by storage (per storage unit) or arrange tracks into folders, you must dereference the storage_id and/or parent_id field of the returned <b>LIBMTP_track_t</b><b> struct. To arrange by folders or files you typically have to create the proper trees by calls to </b><b>LIBMTP_Get_Storage()</b><b> and/or </b><b>LIBMTP_Get_Folder_List()</b><b> first.</b></p>

<p><b>Parameters</b></p>
<p><i>device</i> a pointer to the device to get the track listing for.
<br/>
<i>callback</i> a function to be called during the tracklisting retrieveal for displaying progress bars etc, or NULL if you don't want any callbacks.
<br/>
<i>data</i> a user-defined pointer that is passed along to the progress function in order to pass along some user defined data to the progress updates. If not used, set this to NULL.</p>
<p><b>Returns</b></p>
<p>a list of tracks that can be followed using the next field of the <b>LIBMTP_track_t</b><b> data structure. Each of the metadata tags must be freed after use, and may contain only partial metadata information, i.e. one or several fields may be NULL or 0.</b></p>
<p><b>See also</b></p>
<p><b>LIBMTP_Get_Trackmetadata()</b></p>
<p>References <b>LIBMTP_Get_Tracklisting_With_Callback_For_Storage()</b>.</p>
<p>Referenced by <b>LIBMTP_Get_Tracklisting()</b>.</p> <h3><b>LIBMTP_track_t</b> * LIBMTP_Get_Tracklisting_With_Callback_For_Storage (<b>LIBMTP_mtpdevice_t</b> * device, uint32_t const storage_id, <b>LIBMTP_progressfunc_t</b> const callback, void const *const data)</h3>
<p>This returns a long list of all tracks available on the current MTP device. Tracks include multimedia objects, both music tracks and video tracks. Typical usage:</p>

<pre><b>LIBMTP_track_t</b> *tracklist;
tracklist = LIBMTP_Get_Tracklisting_With_Callback_For_Storage(device, storage_id, callback, data);
while (tracklist != NULL) {
  <b>LIBMTP_track_t</b> *tmp;
  // Do something on each element in the list here...
  tmp = tracklist;
  tracklist = tracklist-&gt;next;
  LIBMTP_destroy_track_t(tmp);
}</pre>
<p>If you want to group your track listing by storage (per storage unit) or arrange tracks into folders, you must dereference the storage_id and/or parent_id field of the returned <b>LIBMTP_track_t</b><b> struct. To arrange by folders or files you typically have to create the proper trees by calls to </b><b>LIBMTP_Get_Storage()</b><b> and/or </b><b>LIBMTP_Get_Folder_List()</b><b> first.</b></p>

<p><b>Parameters</b></p>
<p><i>device</i> a pointer to the device to get the track listing for.
<br/>
<i>storage_id</i> ID of device storage (if null, no filter)
<br/>
<i>callback</i> a function to be called during the tracklisting retrieveal for displaying progress bars etc, or NULL if you don't want any callbacks.
<br/>
<i>data</i> a user-defined pointer that is passed along to the progress function in order to pass along some user defined data to the progress updates. If not used, set this to NULL.</p>
<p><b>Returns</b></p>
<p>a list of tracks that can be followed using the next field of the <b>LIBMTP_track_t</b><b> data structure. Each of the metadata tags must be freed after use, and may contain only partial metadata information, i.e. one or several fields may be NULL or 0.</b></p>
<p><b>See also</b></p>
<p><b>LIBMTP_Get_Trackmetadata()</b></p>
<p>References <b>LIBMTP_track_struct::filename</b>, <b>LIBMTP_track_struct::filesize</b>, <b>LIBMTP_track_struct::filetype</b>, <b>LIBMTP_track_struct::item_id</b>, <b>LIBMTP_destroy_track_t()</b>, <b>LIBMTP_FILETYPE_IS_TRACK</b>, <b>LIBMTP_new_track_t()</b>, <b>LIBMTP_track_struct::modificationdate</b>, <b>LIBMTP_track_struct::next</b>, <b>LIBMTP_mtpdevice_struct::params</b>, <b>LIBMTP_track_struct::parent_id</b>, <b>LIBMTP_track_struct::storage_id</b>, and <b>LIBMTP_mtpdevice_struct::usbinfo</b>.</p>
<p>Referenced by <b>LIBMTP_Get_Tracklisting_With_Callback()</b>.</p> <h3><b>LIBMTP_track_t</b> * LIBMTP_Get_Trackmetadata (<b>LIBMTP_mtpdevice_t</b> * device, uint32_t const trackid)</h3>
<p>This function retrieves the metadata for a single track off the device.</p>

<p>Do not call this function repeatedly! The track handles are linearly searched O(n) and the call may involve (slow) USB traffic, so use <b>LIBMTP_Get_Tracklisting()</b><b> and cache the tracks, preferably as an efficient data structure such as a hash list.</b></p>

<p><b>Parameters</b></p>
<p><i>device</i> a pointer to the device to get the track metadata from.
<br/>
<i>trackid</i> the object ID of the track that you want the metadata for.</p>
<p><b>Returns</b></p>
<p>a track metadata entry on success or NULL on failure.</p>
<p><b>See also</b></p>
<p><b>LIBMTP_Get_Tracklisting()</b></p>
<p>References <b>LIBMTP_track_struct::filename</b>, <b>LIBMTP_track_struct::filesize</b>, <b>LIBMTP_track_struct::filetype</b>, <b>LIBMTP_track_struct::item_id</b>, <b>LIBMTP_destroy_track_t()</b>, <b>LIBMTP_FILETYPE_IS_TRACK</b>, <b>LIBMTP_new_track_t()</b>, <b>LIBMTP_track_struct::modificationdate</b>, <b>LIBMTP_mtpdevice_struct::params</b>, <b>LIBMTP_track_struct::parent_id</b>, <b>LIBMTP_track_struct::storage_id</b>, and <b>LIBMTP_mtpdevice_struct::usbinfo</b>.</p> <h3><b>LIBMTP_track_t</b> * LIBMTP_new_track_t (void )</h3>
<p>This creates a new track metadata structure and allocates memory for it. Notice that if you add strings to this structure they will be freed by the corresponding LIBMTP_destroy_track_t operation later, so be careful of using strdup() when assigning strings, e.g.:</p>

<pre><b>LIBMTP_track_t</b> *track = <b>LIBMTP_new_track_t()</b>;
track-&gt;title = strdup(titlestr);
....
LIBMTP_destroy_track_t(track);</pre>
<p><b>Returns</b></p>
<p>a pointer to the newly allocated metadata structure.</p>
<p><b>See also</b></p>
<p><b>LIBMTP_destroy_track_t()</b></p>
<p>Referenced by <b>LIBMTP_Get_Tracklisting_With_Callback_For_Storage()</b>, and <b>LIBMTP_Get_Trackmetadata()</b>.</p> <h3>int LIBMTP_Send_Track_From_File (<b>LIBMTP_mtpdevice_t</b> * device, char const *const path, <b>LIBMTP_track_t</b> *const metadata, <b>LIBMTP_progressfunc_t</b> const callback, void const *const data)</h3>
<p>This function sends a track from a local file to an MTP device. A filename and a set of metadata must be given as input.</p>
<p><b>Parameters</b></p>
<p><i>device</i> a pointer to the device to send the track to.
<br/>
<i>path</i> the filename of a local file which will be sent.
<br/>
<i>metadata</i> a track metadata set to be written along with the file. After this call the field metadata-&gt;item_id will contain the new track ID. Other fields such as the metadata-&gt;filename, metadata-&gt;parent_id or metadata-&gt;storage_id may also change during this operation due to device restrictions, so do not rely on the contents of this struct to be preserved in any way.</p><ul> <li>metadata-&gt;parent_id should be set to the parent (e.g. folder) to store this track in. Since some devices are a bit picky about where files are placed, a default folder will be chosen if libmtp has detected one for the current filetype and this parameter is set to 0. If this is 0 and no default folder can be found, the file will be stored in the root folder.</li> <li>metadata-&gt;storage_id should be set to the desired storage (e.g. memory card or whatever your device presents) to store this track in. Setting this to 0 will store the track on the primary storage.</li>
</ul>
<p><i>callback</i> a progress indicator function or NULL to ignore. <br/> <i>data</i> a user-defined pointer that is passed along to the progress function in order to pass along some user defined data to the progress updates. If not used, set this to NULL.</p> <p><b>Returns</b></p>
<p>0 if the transfer was successful, any other value means failure.</p>
<p><b>See also</b></p>
<p><b>LIBMTP_Send_Track_From_File_Descriptor()</b></p>
<p><b>LIBMTP_Send_File_From_File()</b></p>

<p><b>LIBMTP_Delete_Object()</b></p> <p>References <b>LIBMTP_Send_Track_From_File_Descriptor()</b>.</p> <h3>int LIBMTP_Send_Track_From_File_Descriptor (<b>LIBMTP_mtpdevice_t</b> * device, int const fd, <b>LIBMTP_track_t</b> *const metadata, <b>LIBMTP_progressfunc_t</b> const callback, void const *const data)</h3>
<p>This function sends a track from a file descriptor to an MTP device. A filename and a set of metadata must be given as input.</p>
<p><b>Parameters</b></p>
<p><i>device</i> a pointer to the device to send the track to.
<br/>
<i>fd</i> the filedescriptor for a local file which will be sent.
<br/>
<i>metadata</i> a track metadata set to be written along with the file. After this call the field metadata-&gt;item_id will contain the new track ID. Other fields such as the metadata-&gt;filename, metadata-&gt;parent_id or metadata-&gt;storage_id may also change during this operation due to device restrictions, so do not rely on the contents of this struct to be preserved in any way.</p><ul> <li>metadata-&gt;parent_id should be set to the parent (e.g. folder) to store this track in. Since some devices are a bit picky about where files are placed, a default folder will be chosen if libmtp has detected one for the current filetype and this parameter is set to 0. If this is 0 and no default folder can be found, the file will be stored in the root folder.</li> <li>metadata-&gt;storage_id should be set to the desired storage (e.g. memory card or whatever your device presents) to store this track in. Setting this to 0 will store the track on the primary storage.</li>
</ul>
<p><i>callback</i> a progress indicator function or NULL to ignore. <br/> <i>data</i> a user-defined pointer that is passed along to the progress function in order to pass along some user defined data to the progress updates. If not used, set this to NULL.</p> <p><b>Returns</b></p>
<p>0 if the transfer was successful, any other value means failure.</p>
<p><b>See also</b></p>
<p><b>LIBMTP_Send_Track_From_File()</b></p>
<p><b>LIBMTP_Delete_Object()</b></p> <p>References <b>LIBMTP_file_struct::filename</b>, <b>LIBMTP_track_struct::filename</b>, <b>LIBMTP_file_struct::filesize</b>, <b>LIBMTP_track_struct::filesize</b>, <b>LIBMTP_file_struct::filetype</b>, <b>LIBMTP_track_struct::filetype</b>, <b>LIBMTP_file_struct::item_id</b>, <b>LIBMTP_track_struct::item_id</b>, <b>LIBMTP_FILETYPE_IS_TRACK</b>, <b>LIBMTP_Send_File_From_File_Descriptor()</b>, <b>LIBMTP_Update_Track_Metadata()</b>, <b>LIBMTP_file_struct::next</b>, <b>LIBMTP_mtpdevice_struct::params</b>, <b>LIBMTP_file_struct::parent_id</b>, <b>LIBMTP_track_struct::parent_id</b>, <b>LIBMTP_file_struct::storage_id</b>, <b>LIBMTP_track_struct::storage_id</b>, and <b>LIBMTP_mtpdevice_struct::usbinfo</b>.</p>
<p>Referenced by <b>LIBMTP_Send_Track_From_File()</b>.</p> <h3>int LIBMTP_Send_Track_From_Handler (<b>LIBMTP_mtpdevice_t</b> * device, <b>MTPDataGetFunc</b> get_func, void * priv, <b>LIBMTP_track_t</b> *const metadata, <b>LIBMTP_progressfunc_t</b> const callback, void const *const data)</h3>
<p>This function sends a track from a handler function to an MTP device. A filename and a set of metadata must be given as input.</p>
<p><b>Parameters</b></p>
<p><i>device</i> a pointer to the device to send the track to.
<br/>
<i>get_func</i> the function to call when we have data.
<br/>
<i>priv</i> the user-defined pointer that is passed to get_func.
<br/>
<i>metadata</i> a track metadata set to be written along with the file. After this call the field metadata-&gt;item_id will contain the new track ID. Other fields such as the metadata-&gt;filename, metadata-&gt;parent_id or metadata-&gt;storage_id may also change during this operation due to device restrictions, so do not rely on the contents of this struct to be preserved in any way.</p><ul> <li>metadata-&gt;parent_id should be set to the parent (e.g. folder) to store this track in. Since some devices are a bit picky about where files are placed, a default folder will be chosen if libmtp has detected one for the current filetype and this parameter is set to 0. If this is 0 and no default folder can be found, the file will be stored in the root folder.</li> <li>metadata-&gt;storage_id should be set to the desired storage (e.g. memory card or whatever your device presents) to store this track in. Setting this to 0 will store the track on the primary storage.</li>
</ul>
<p><i>callback</i> a progress indicator function or NULL to ignore. <br/> <i>data</i> a user-defined pointer that is passed along to the progress function in order to pass along some user defined data to the progress updates. If not used, set this to NULL.</p> <p><b>Returns</b></p>
<p>0 if the transfer was successful, any other value means failure.</p>
<p><b>See also</b></p>
<p><b>LIBMTP_Send_Track_From_File()</b></p>
<p><b>LIBMTP_Delete_Object()</b></p> <p>References <b>LIBMTP_file_struct::filename</b>, <b>LIBMTP_track_struct::filename</b>, <b>LIBMTP_file_struct::filesize</b>, <b>LIBMTP_track_struct::filesize</b>, <b>LIBMTP_file_struct::filetype</b>, <b>LIBMTP_track_struct::filetype</b>, <b>LIBMTP_file_struct::item_id</b>, <b>LIBMTP_track_struct::item_id</b>, <b>LIBMTP_FILETYPE_IS_TRACK</b>, <b>LIBMTP_Send_File_From_Handler()</b>, <b>LIBMTP_Update_Track_Metadata()</b>, <b>LIBMTP_file_struct::next</b>, <b>LIBMTP_mtpdevice_struct::params</b>, <b>LIBMTP_file_struct::parent_id</b>, <b>LIBMTP_track_struct::parent_id</b>, <b>LIBMTP_file_struct::storage_id</b>, <b>LIBMTP_track_struct::storage_id</b>, and <b>LIBMTP_mtpdevice_struct::usbinfo</b>.</p> <h3>int LIBMTP_Set_Track_Name (<b>LIBMTP_mtpdevice_t</b> * device, <b>LIBMTP_track_t</b> * track, const char * newname)</h3>
<p>This function renames a single track. This simply means that the PTP_OPC_ObjectFileName property is updated, if this is supported by the device.</p>

<p><b>Parameters</b></p>
<p><i>device</i> a pointer to the device that contains the file.
<br/>
<i>track</i> the track metadata of the track to rename. On success, the filename member is updated. Be aware, that this name can be different than newname depending of device restrictions.
<br/>
<i>newname</i> the new filename for this object.</p>
<p><b>Returns</b></p>
<p>0 on success, any other value means failure.</p>
<p>References <b>LIBMTP_track_struct::filename</b>, <b>LIBMTP_track_struct::filetype</b>, and <b>LIBMTP_track_struct::item_id</b>.</p> <h3>int LIBMTP_Track_Exists (<b>LIBMTP_mtpdevice_t</b> * device, uint32_t const id)</h3>
<p>Helper function. This indicates if a track exists on the device</p>
<p><b>Parameters</b></p>
<p><i>device</i> a pointer to the device to get the track from.
<br/>
<i>id</i> the track ID of the track to retrieve.</p>
<p><b>Returns</b></p>
<p>TRUE (!=0) if the track exists, FALSE (0) if not</p>
<p>References <b>LIBMTP_mtpdevice_struct::params</b>.</p> <h3>int LIBMTP_Update_Track_Metadata (<b>LIBMTP_mtpdevice_t</b> * device, <b>LIBMTP_track_t</b> const *const metadata)</h3>
<p>This function updates the MTP track object metadata on a single file identified by an object ID.</p>
<p><b>Parameters</b></p>
<p><i>device</i> a pointer to the device to update the track metadata on.
<br/>
<i>metadata</i> a track metadata set to be written to the file. notice that the track_id field of the metadata structure must be correct so that the function can update the right file. If some properties of this metadata are set to NULL (strings) or 0 (numerical values) they will be discarded and the track will not be tagged with these blank values.</p>
<p><b>Returns</b></p>
<p>0 on success, any other value means failure. If some or all of the properties fail to update we will still return success. On some devices (notably iRiver T30) properties that exist cannot be updated.</p>
<p>References <b>LIBMTP_track_struct::album</b>, <b>LIBMTP_track_struct::artist</b>, <b>LIBMTP_track_struct::bitrate</b>, <b>LIBMTP_track_struct::bitratetype</b>, <b>LIBMTP_track_struct::composer</b>, <b>LIBMTP_track_struct::date</b>, <b>LIBMTP_track_struct::duration</b>, <b>LIBMTP_track_struct::filetype</b>, <b>LIBMTP_track_struct::genre</b>, <b>LIBMTP_track_struct::item_id</b>, <b>LIBMTP_track_struct::nochannels</b>, <b>LIBMTP_mtpdevice_struct::params</b>, <b>LIBMTP_track_struct::rating</b>, <b>LIBMTP_track_struct::samplerate</b>, <b>LIBMTP_track_struct::title</b>, <b>LIBMTP_track_struct::tracknumber</b>, <b>LIBMTP_mtpdevice_struct::usbinfo</b>, <b>LIBMTP_track_struct::usecount</b>, and <b>LIBMTP_track_struct::wavecodec</b>.</p>
<p>Referenced by <b>LIBMTP_Send_Track_From_File_Descriptor()</b>, and <b>LIBMTP_Send_Track_From_Handler()</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for libmtp from the source code.</p>
