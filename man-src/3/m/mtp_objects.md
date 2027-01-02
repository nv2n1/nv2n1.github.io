---
title: "mtp_objects(3)"
name: "mtp_objects"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mtp_objects/"
description: "libmtp – objects"
---

<p>libmtp – objects</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>int LIBMTP_Delete_Object (LIBMTP_mtpdevice_t *, uint32_t)
int LIBMTP_Move_Object (LIBMTP_mtpdevice_t *, uint32_t, uint32_t, uint32_t)
int LIBMTP_Copy_Object (LIBMTP_mtpdevice_t *, uint32_t, uint32_t, uint32_t)
int LIBMTP_Set_Object_Filename (LIBMTP_mtpdevice_t *, uint32_t, char *)
int LIBMTP_GetPartialObject (LIBMTP_mtpdevice_t *, uint32_t const, uint64_t, uint32_t, unsigned char **, unsigned int *)
int LIBMTP_SendPartialObject (LIBMTP_mtpdevice_t *, uint32_t const, uint64_t, unsigned char *, unsigned int)
int LIBMTP_BeginEditObject (LIBMTP_mtpdevice_t *, uint32_t const)
int LIBMTP_EndEditObject (LIBMTP_mtpdevice_t *, uint32_t const)
int LIBMTP_TruncateObject (LIBMTP_mtpdevice_t *, uint32_t const, uint64_t)</code></pre> <h2>Function Documentation</h2> <h3>int LIBMTP_Copy_Object (<b>LIBMTP_mtpdevice_t</b> * device, uint32_t object_id, uint32_t storage_id, uint32_t parent_id)</h3>
<p>The function copies an object from one location on a device to another location.</p>

<p>The semantics of copying a folder are not defined in the spec, but it appears to do the right thing when tested (but devices that implement this operation are rare).</p>

<p>Note that copying an object may take a significant amount of time. MTP does not provide any kind of progress mechanism, so the operation will simply block for the duration.</p>

<p><b>Parameters</b></p>
<p><i>device</i> a pointer to the device where the object exists.
<br/>
<i>object_id</i> the object to copy.
<br/>
<i>storage_id</i> the id of the destination storage.
<br/>
<i>parent_id</i> the id of the destination parent object (folder). If the destination is the root of the storage, pass '0'.</p>
<p><b>Returns</b></p>
<p>0 on success, any other value means failure.</p>
<p>References <b>LIBMTP_mtpdevice_struct::params</b>.</p> <h3>int LIBMTP_Delete_Object (<b>LIBMTP_mtpdevice_t</b> * device, uint32_t object_id)</h3>
<p>This function deletes a single file, track, playlist, folder or any other object off the MTP device, identified by the object ID.</p>

<p>If you delete a folder, there is no guarantee that the device will really delete all the files that were in that folder, rather it is expected that they will not be deleted, and will turn up in object listings with parent set to a non-existant object ID. The safe way to do this is to recursively delete all files (and folders) contained in the folder, then the folder itself.</p>

<p><b>Parameters</b></p>
<p><i>device</i> a pointer to the device to delete the object from.
<br/>
<i>object_id</i> the object to delete.</p>
<p><b>Returns</b></p>
<p>0 on success, any other value means failure.</p>
<p>References <b>LIBMTP_mtpdevice_struct::params</b>.</p> <h3>int LIBMTP_Move_Object (<b>LIBMTP_mtpdevice_t</b> * device, uint32_t object_id, uint32_t storage_id, uint32_t parent_id)</h3>
<p>The function moves an object from one location on a device to another location.</p>

<p>The semantics of moving a folder are not defined in the spec, but it appears to do the right thing when tested (but devices that implement this operation are rare).</p>

<p>Note that moving an object may take a significant amount of time, particularly if being moved between storages. MTP does not provide any kind of progress mechanism, so the operation will simply block for the duration.</p>

<p><b>Parameters</b></p>
<p><i>device</i> a pointer to the device where the object exists.
<br/>
<i>object_id</i> the object to move.
<br/>
<i>storage_id</i> the id of the destination storage.
<br/>
<i>parent_id</i> the id of the destination parent object (folder). If the destination is the root of the storage, pass '0'.</p>
<p><b>Returns</b></p>
<p>0 on success, any other value means failure.</p>
<p>References <b>LIBMTP_mtpdevice_struct::params</b>.</p> <h3>int LIBMTP_Set_Object_Filename (<b>LIBMTP_mtpdevice_t</b> * device, uint32_t object_id, char * newname)</h3>
<p>THIS FUNCTION IS DEPRECATED. PLEASE UPDATE YOUR CODE IN ORDER NOT TO USE IT.</p>

<p><b>See also</b></p>
<p><b>LIBMTP_Set_File_Name()</b></p>
<p><b>LIBMTP_Set_Track_Name()</b></p>

<p><b>LIBMTP_Set_Folder_Name()</b></p>

<p><b>LIBMTP_Set_Playlist_Name()</b></p>

<p><b>LIBMTP_Set_Album_Name()</b></p> <p>References <b>LIBMTP_file_struct::filetype</b>, and <b>LIBMTP_Get_Filemetadata()</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for libmtp from the source code.</p>
