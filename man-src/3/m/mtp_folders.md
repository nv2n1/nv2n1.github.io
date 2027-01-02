---
title: "mtp_folders(3)"
name: "mtp_folders"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mtp_folders/"
description: "libmtp – folders"
---

<p>libmtp – folders</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>LIBMTP_folder_t * LIBMTP_new_folder_t (void)
void LIBMTP_destroy_folder_t (LIBMTP_folder_t *)
LIBMTP_folder_t * LIBMTP_Get_Folder_List (LIBMTP_mtpdevice_t *)
LIBMTP_folder_t * LIBMTP_Get_Folder_List_For_Storage (LIBMTP_mtpdevice_t *, uint32_t const)
LIBMTP_folder_t * LIBMTP_Find_Folder (LIBMTP_folder_t *, uint32_t const)
uint32_t LIBMTP_Create_Folder (LIBMTP_mtpdevice_t *, char *, uint32_t, uint32_t)
int LIBMTP_Set_Folder_Name (LIBMTP_mtpdevice_t *, LIBMTP_folder_t *, const char *)</code></pre> <h2>Function Documentation</h2> <h3>uint32_t LIBMTP_Create_Folder (<b>LIBMTP_mtpdevice_t</b> * device, char * name, uint32_t parent_id, uint32_t storage_id)</h3>
<p>This create a folder on the current MTP device. The PTP name for a folder is &quot;association&quot;. The PTP/MTP devices does not have an internal &quot;folder&quot; concept really, it contains a flat list of all files and some file are &quot;associations&quot; that other files and folders may refer to as its &quot;parent&quot;.</p>

<p><b>Parameters</b></p>
<p><i>device</i> a pointer to the device to create the folder on.
<br/>
<i>name</i> the name of the new folder. Note this can be modified if the device does not support all the characters in the name.
<br/>
<i>parent_id</i> id of parent folder to add the new folder to, or 0xFFFFFFFF to put it in the root directory.
<br/>
<i>storage_id</i> id of the storage to add this new folder to. notice that you cannot mismatch storage id and parent id: they must both be on the same storage! Pass in 0 if you want to create this folder on the default storage.</p>
<p><b>Returns</b></p>
<p>id to new folder or 0 if an error occurred</p>
<p>References <b>DEVICE_FLAG_BROKEN_SEND_OBJECT_PROPLIST</b>, <b>LIBMTP_mtpdevice_struct::params</b>, <b>strip_7bit_from_utf8()</b>, and <b>LIBMTP_mtpdevice_struct::usbinfo</b>.</p> <h3>void LIBMTP_destroy_folder_t (<b>LIBMTP_folder_t</b> * folder)</h3>
<p>This recursively deletes the memory for a folder structure. This shall typically be called on a top-level folder list to destroy the entire folder tree.</p>

<p><b>Parameters</b></p>
<p><i>folder</i> folder structure to destroy</p>
<p><b>See also</b></p>
<p><b>LIBMTP_new_folder_t()</b></p>
<p>References <b>LIBMTP_folder_struct::child</b>, <b>LIBMTP_destroy_folder_t()</b>, <b>LIBMTP_folder_struct::name</b>, and <b>LIBMTP_folder_struct::sibling</b>.</p>
<p>Referenced by <b>LIBMTP_destroy_folder_t()</b>, and <b>LIBMTP_Get_Folder_List_For_Storage()</b>.</p> <h3><b>LIBMTP_folder_t</b> * LIBMTP_Find_Folder (<b>LIBMTP_folder_t</b> * folderlist, uint32_t id)</h3>
<p>Helper function. Returns a folder structure for a specified id.</p>

<p><b>Parameters</b></p>
<p><i>folderlist</i> list of folders to search
<br/>
<i>id</i> of folder to look for</p>
<p><b>Returns</b></p>
<p>a folder or NULL if not found</p>
<p>References <b>LIBMTP_folder_struct::child</b>, <b>LIBMTP_folder_struct::folder_id</b>, <b>LIBMTP_Find_Folder()</b>, and <b>LIBMTP_folder_struct::sibling</b>.</p>
<p>Referenced by <b>LIBMTP_Find_Folder()</b>.</p> <h3><b>LIBMTP_folder_t</b> * LIBMTP_Get_Folder_List (<b>LIBMTP_mtpdevice_t</b> * device)</h3>
<p>This returns a list of all folders available on the current MTP device.</p>

<p><b>Parameters</b></p>
<p><i>device</i> a pointer to the device to get the folder listing for.</p>
<p><b>Returns</b></p>
<p>a list of folders</p>
<p>References <b>LIBMTP_Get_Folder_List_For_Storage()</b>.</p> <h3><b>LIBMTP_folder_t</b> * LIBMTP_Get_Folder_List_For_Storage (<b>LIBMTP_mtpdevice_t</b> * device, uint32_t const storage)</h3>
<p>This returns a list of all folders available on the current MTP device.</p>

<p><b>Parameters</b></p>
<p><i>device</i> a pointer to the device to get the folder listing for.
<br/>
<i>storage</i> a storage ID to get the folder list from</p>
<p><b>Returns</b></p>
<p>a list of folders</p>
<p>References <b>LIBMTP_folder_struct::child</b>, <b>LIBMTP_folder_struct::folder_id</b>, <b>LIBMTP_destroy_folder_t()</b>, <b>LIBMTP_new_folder_t()</b>, <b>LIBMTP_folder_struct::name</b>, <b>LIBMTP_mtpdevice_struct::params</b>, <b>LIBMTP_folder_struct::parent_id</b>, <b>LIBMTP_folder_struct::sibling</b>, and <b>LIBMTP_folder_struct::storage_id</b>.</p>
<p>Referenced by <b>LIBMTP_Get_Folder_List()</b>.</p> <h3><b>LIBMTP_folder_t</b> * LIBMTP_new_folder_t (void )</h3>
<p>This creates a new folder structure and allocates memory for it. Notice that if you add strings to this structure they will be freed by the corresponding LIBMTP_folder_track_t operation later, so be careful of using strdup() when assigning strings, e.g.:</p>

<p><b>Returns</b></p>
<p>a pointer to the newly allocated folder structure.</p>
<p><b>See also</b></p>
<p><b>LIBMTP_destroy_folder_t()</b></p>
<p>Referenced by <b>LIBMTP_Get_Folder_List_For_Storage()</b>.</p> <h3>int LIBMTP_Set_Folder_Name (<b>LIBMTP_mtpdevice_t</b> * device, <b>LIBMTP_folder_t</b> * folder, const char * newname)</h3>
<p>This function renames a single folder. This simply means that the PTP_OPC_ObjectFileName property is updated, if this is supported by the device.</p>

<p><b>Parameters</b></p>
<p><i>device</i> a pointer to the device that contains the file.
<br/>
<i>folder</i> the folder metadata of the folder to rename. On success, the name member is updated. Be aware, that this name can be different than newname depending of device restrictions.
<br/>
<i>newname</i> the new name for this object.</p>
<p><b>Returns</b></p>
<p>0 on success, any other value means failure.</p>
<p>References <b>LIBMTP_folder_struct::folder_id</b>, and <b>LIBMTP_folder_struct::name</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for libmtp from the source code.</p>
