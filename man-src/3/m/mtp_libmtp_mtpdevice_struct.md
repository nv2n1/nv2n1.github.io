---
title: "mtp_LIBMTP_mtpdevice_struct(3)"
name: "mtp_libmtp_mtpdevice_struct"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mtp_libmtp_mtpdevice_struct/"
description: "libmtp –"
---

<p>libmtp –</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libmtp.h&gt;</code></pre><h3>Data Fields</h3><p>uint8_t object_bitsize void * params void * usbinfo LIBMTP_devicestorage_t * storage LIBMTP_error_t * errorstack uint8_t maximum_battery_level uint32_t default_music_folder uint32_t default_playlist_folder uint32_t default_picture_folder uint32_t default_video_folder uint32_t default_organizer_folder uint32_t default_zencast_folder uint32_t default_album_folder uint32_t default_text_folder void * cd LIBMTP_device_extension_t * extensions int cached LIBMTP_mtpdevice_t * next</p><h2>Detailed Description</h2>
<p>Main MTP device object struct</p> <h2>Field Documentation</h2> <h3>int LIBMTP_mtpdevice_struct::cached</h3>
<p>Whether the device uses caching, only used internally</p>
<p>Referenced by <b>LIBMTP_Get_Children()</b>, <b>LIBMTP_Get_Filemetadata()</b>, <b>LIBMTP_Get_Files_And_Folders()</b>, and <b>LIBMTP_Open_Raw_Device_Uncached()</b>.</p> <h3>void* LIBMTP_mtpdevice_struct::cd</h3>
<p>Per device iconv() converters, only used internally</p> <h3>uint32_t LIBMTP_mtpdevice_struct::default_album_folder</h3>
<p>Default Album folder</p>
<p>Referenced by <b>LIBMTP_Create_New_Album()</b>, <b>LIBMTP_Dump_Device_Info()</b>, and <b>LIBMTP_Open_Raw_Device_Uncached()</b>.</p> <h3>uint32_t LIBMTP_mtpdevice_struct::default_music_folder</h3>
<p>Default music folder</p>
<p>Referenced by <b>LIBMTP_Create_New_Album()</b>, <b>LIBMTP_Create_New_Playlist()</b>, <b>LIBMTP_Dump_Device_Info()</b>, and <b>LIBMTP_Open_Raw_Device_Uncached()</b>.</p> <h3>uint32_t LIBMTP_mtpdevice_struct::default_organizer_folder</h3>
<p>Default organizer folder</p>
<p>Referenced by <b>LIBMTP_Dump_Device_Info()</b>, and <b>LIBMTP_Open_Raw_Device_Uncached()</b>.</p> <h3>uint32_t LIBMTP_mtpdevice_struct::default_picture_folder</h3>
<p>Default picture folder</p>
<p>Referenced by <b>LIBMTP_Dump_Device_Info()</b>, and <b>LIBMTP_Open_Raw_Device_Uncached()</b>.</p> <h3>uint32_t LIBMTP_mtpdevice_struct::default_playlist_folder</h3>
<p>Default playlist folder</p>
<p>Referenced by <b>LIBMTP_Create_New_Playlist()</b>, <b>LIBMTP_Dump_Device_Info()</b>, and <b>LIBMTP_Open_Raw_Device_Uncached()</b>.</p> <h3>uint32_t LIBMTP_mtpdevice_struct::default_text_folder</h3>
<p>Default Text folder</p>
<p>Referenced by <b>LIBMTP_Dump_Device_Info()</b>, and <b>LIBMTP_Open_Raw_Device_Uncached()</b>.</p> <h3>uint32_t LIBMTP_mtpdevice_struct::default_video_folder</h3>
<p>Default video folder</p>
<p>Referenced by <b>LIBMTP_Dump_Device_Info()</b>, and <b>LIBMTP_Open_Raw_Device_Uncached()</b>.</p> <h3>uint32_t LIBMTP_mtpdevice_struct::default_zencast_folder</h3>
<p>Default ZENcast folder (only Creative devices...)</p>
<p>Referenced by <b>LIBMTP_Dump_Device_Info()</b>, and <b>LIBMTP_Open_Raw_Device_Uncached()</b>.</p> <h3><b>LIBMTP_error_t</b>* LIBMTP_mtpdevice_struct::errorstack</h3>
<p>The error stack. This shall be handled using the error getting and clearing functions, not by dereferencing this list.</p>
<p>Referenced by <b>LIBMTP_Clear_Errorstack()</b>, <b>LIBMTP_Dump_Errorstack()</b>, <b>LIBMTP_Get_Errorstack()</b>, and <b>LIBMTP_Open_Raw_Device_Uncached()</b>.</p> <h3>LIBMTP_device_extension_t* LIBMTP_mtpdevice_struct::extensions</h3>
<p>Extension list</p>
<p>Referenced by <b>LIBMTP_Dump_Device_Info()</b>, <b>LIBMTP_Open_Raw_Device_Uncached()</b>, and <b>LIBMTP_Release_Device()</b>.</p> <h3>uint8_t LIBMTP_mtpdevice_struct::maximum_battery_level</h3>
<p>The maximum battery level for this device</p>
<p>Referenced by <b>LIBMTP_Get_Batterylevel()</b>, and <b>LIBMTP_Open_Raw_Device_Uncached()</b>.</p> <h3><b>LIBMTP_mtpdevice_t</b>* LIBMTP_mtpdevice_struct::next</h3>
<p>Pointer to next device in linked list; NULL if this is the last device</p>
<p>Referenced by <b>LIBMTP_Number_Devices_In_List()</b>, and <b>LIBMTP_Release_Device_List()</b>.</p> <h3>uint8_t LIBMTP_mtpdevice_struct::object_bitsize</h3>
<p>Object bitsize, typically 32 or 64.</p>
<p>Referenced by <b>LIBMTP_Dump_Device_Info()</b>, and <b>LIBMTP_Open_Raw_Device_Uncached()</b>.</p> <h3>void* LIBMTP_mtpdevice_struct::params</h3>
<p>Parameters for this device, must be cast into (PTPParams*) before internal use.</p>
<p>Referenced by <b>LIBMTP_Check_Capability()</b>, <b>LIBMTP_Copy_Object()</b>, <b>LIBMTP_Create_Folder()</b>, <b>LIBMTP_Custom_Operation()</b>, <b>LIBMTP_Delete_Object()</b>, <b>LIBMTP_Dump_Device_Info()</b>, <b>LIBMTP_Format_Storage()</b>, <b>LIBMTP_Get_Album()</b>, <b>LIBMTP_Get_Album_List_For_Storage()</b>, <b>LIBMTP_Get_Allowed_Property_Values()</b>, <b>LIBMTP_Get_Batterylevel()</b>, <b>LIBMTP_Get_Children()</b>, <b>LIBMTP_Get_Device_By_SerialNumber()</b>, <b>LIBMTP_Get_Deviceversion()</b>, <b>LIBMTP_Get_File_To_File_Descriptor()</b>, <b>LIBMTP_Get_File_To_Handler()</b>, <b>LIBMTP_Get_Filelisting_With_Callback()</b>, <b>LIBMTP_Get_Filemetadata()</b>, <b>LIBMTP_Get_Files_And_Folders()</b>, <b>LIBMTP_Get_Folder_List_For_Storage()</b>, <b>LIBMTP_Get_Friendlyname()</b>, <b>LIBMTP_Get_Manufacturername()</b>, <b>LIBMTP_Get_Modelname()</b>, <b>LIBMTP_Get_Playlist()</b>, <b>LIBMTP_Get_Playlist_List()</b>, <b>LIBMTP_Get_Representative_Sample()</b>, <b>LIBMTP_Get_Representative_Sample_Format()</b>, <b>LIBMTP_Get_Serialnumber()</b>, <b>LIBMTP_Get_Storage()</b>, <b>LIBMTP_Get_Supported_Filetypes()</b>, <b>LIBMTP_Get_Syncpartner()</b>, <b>LIBMTP_Get_Thumbnail()</b>, <b>LIBMTP_Get_Tracklisting_With_Callback_For_Storage()</b>, <b>LIBMTP_Get_Trackmetadata()</b>, <b>LIBMTP_Is_Property_Supported()</b>, <b>LIBMTP_Move_Object()</b>, <b>LIBMTP_Open_Raw_Device_Uncached()</b>, <b>LIBMTP_Read_Event()</b>, <b>LIBMTP_Read_Event_Async()</b>, <b>LIBMTP_Release_Device()</b>, <b>LIBMTP_Reset_Device()</b>, <b>LIBMTP_Send_File_From_File_Descriptor()</b>, <b>LIBMTP_Send_File_From_Handler()</b>, <b>LIBMTP_Send_Representative_Sample()</b>, <b>LIBMTP_Send_Track_From_File_Descriptor()</b>, <b>LIBMTP_Send_Track_From_Handler()</b>, <b>LIBMTP_Set_Friendlyname()</b>, <b>LIBMTP_Set_Syncpartner()</b>, <b>LIBMTP_Track_Exists()</b>, <b>LIBMTP_Update_Track_Metadata()</b>, <b>utf16_to_utf8()</b>, and <b>utf8_to_utf16()</b>.</p> <h3><b>LIBMTP_devicestorage_t</b>* LIBMTP_mtpdevice_struct::storage</h3>
<p>The storage for this device, do not use strings in here without copying them first, and beware that this list may be rebuilt at any time.</p>
<p><b>See also</b></p>
<p><b>LIBMTP_Get_Storage()</b></p>
<p><b>Examples</b> <br/> <b>detect.c</b>, <b>files.c</b>, <b>folders.c</b>, <b>sendtr.c</b>, and <b>tracks.c</b>.</p>
<p>Referenced by <b>LIBMTP_Dump_Device_Info()</b>, <b>LIBMTP_Get_Storage()</b>, and <b>LIBMTP_Open_Raw_Device_Uncached()</b>.</p> <h3>void* LIBMTP_mtpdevice_struct::usbinfo</h3>
<p>USB device for this device, must be cast into (PTP_USB*) before internal use.</p>
<p>Referenced by <b>LIBMTP_Create_Folder()</b>, <b>LIBMTP_Create_New_Playlist()</b>, <b>LIBMTP_Dump_Device_Info()</b>, <b>LIBMTP_Get_Batterylevel()</b>, <b>LIBMTP_Get_File_To_File_Descriptor()</b>, <b>LIBMTP_Get_File_To_Handler()</b>, <b>LIBMTP_Get_Playlist()</b>, <b>LIBMTP_Get_Playlist_List()</b>, <b>LIBMTP_Get_Supported_Filetypes()</b>, <b>LIBMTP_Get_Tracklisting_With_Callback_For_Storage()</b>, <b>LIBMTP_Get_Trackmetadata()</b>, <b>LIBMTP_Open_Raw_Device_Uncached()</b>, <b>LIBMTP_Release_Device()</b>, <b>LIBMTP_Send_File_From_File_Descriptor()</b>, <b>LIBMTP_Send_File_From_Handler()</b>, <b>LIBMTP_Send_Representative_Sample()</b>, <b>LIBMTP_Send_Track_From_File_Descriptor()</b>, <b>LIBMTP_Send_Track_From_Handler()</b>, <b>LIBMTP_Update_Playlist()</b>, and <b>LIBMTP_Update_Track_Metadata()</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libmtp from the source code.</p>
