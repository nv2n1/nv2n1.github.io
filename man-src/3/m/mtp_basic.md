---
title: "mtp_basic(3)"
name: "mtp_basic"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mtp_basic/"
description: "libmtp – basic"
---

<p>libmtp – basic</p> <h2>SYNOPSIS</h2>
<h3>Macros</h3><pre><code>#define LIBMTP_STORAGE_SORTBY_NOTSORTED 0
#define LIBMTP_STORAGE_SORTBY_FREESPACE 1
#define LIBMTP_STORAGE_SORTBY_MAXSPACE 2</code></pre><h3>Functions</h3><pre><code>LIBMTP_error_number_t LIBMTP_Detect_Raw_Devices (LIBMTP_raw_device_t **, int *)
int LIBMTP_Check_Specific_Device (int busno, int devno)
LIBMTP_mtpdevice_t * LIBMTP_Open_Raw_Device (LIBMTP_raw_device_t *)
LIBMTP_mtpdevice_t * LIBMTP_Open_Raw_Device_Uncached (LIBMTP_raw_device_t *)
LIBMTP_mtpdevice_t * LIBMTP_Get_Device (int)
LIBMTP_mtpdevice_t * LIBMTP_Get_First_Device (void)
LIBMTP_mtpdevice_t * LIBMTP_Get_Device_By_SerialNumber (char *)
LIBMTP_mtpdevice_t * LIBMTP_Get_Device_By_ID (char *)
LIBMTP_error_number_t LIBMTP_Get_Connected_Devices (LIBMTP_mtpdevice_t **)
uint32_t LIBMTP_Number_Devices_In_List (LIBMTP_mtpdevice_t *)
void LIBMTP_Release_Device_List (LIBMTP_mtpdevice_t *)
void LIBMTP_Release_Device (LIBMTP_mtpdevice_t *)
void LIBMTP_Dump_Device_Info (LIBMTP_mtpdevice_t *)
int LIBMTP_Reset_Device (LIBMTP_mtpdevice_t *)
char * LIBMTP_Get_Manufacturername (LIBMTP_mtpdevice_t *)
char * LIBMTP_Get_Modelname (LIBMTP_mtpdevice_t *)
char * LIBMTP_Get_Serialnumber (LIBMTP_mtpdevice_t *)
char * LIBMTP_Get_Deviceversion (LIBMTP_mtpdevice_t *)
char * LIBMTP_Get_Friendlyname (LIBMTP_mtpdevice_t *)
int LIBMTP_Set_Friendlyname (LIBMTP_mtpdevice_t *, char const *const)
char * LIBMTP_Get_Syncpartner (LIBMTP_mtpdevice_t *)
int LIBMTP_Set_Syncpartner (LIBMTP_mtpdevice_t *, char const *const)
int LIBMTP_Get_Batterylevel (LIBMTP_mtpdevice_t *, uint8_t *const, uint8_t *const)
int LIBMTP_Get_Secure_Time (LIBMTP_mtpdevice_t *, char **const)
int LIBMTP_Get_Device_Certificate (LIBMTP_mtpdevice_t *, char **const)
int LIBMTP_Get_Supported_Filetypes (LIBMTP_mtpdevice_t *, uint16_t **const, uint16_t *const)
int LIBMTP_Check_Capability (LIBMTP_mtpdevice_t *, LIBMTP_devicecap_t)
LIBMTP_error_t * LIBMTP_Get_Errorstack (LIBMTP_mtpdevice_t *)
void LIBMTP_Clear_Errorstack (LIBMTP_mtpdevice_t *)
void LIBMTP_Dump_Errorstack (LIBMTP_mtpdevice_t *)
void LIBMTP_FreeMemory (void *)
int LIBMTP_Get_Storage (LIBMTP_mtpdevice_t *, int const)
int LIBMTP_Format_Storage (LIBMTP_mtpdevice_t *, LIBMTP_devicestorage_t *)
char * LIBMTP_Get_String_From_Object (LIBMTP_mtpdevice_t *, uint32_t const, LIBMTP_property_t const)
uint64_t LIBMTP_Get_u64_From_Object (LIBMTP_mtpdevice_t *, uint32_t const, LIBMTP_property_t const, uint64_t const)
uint32_t LIBMTP_Get_u32_From_Object (LIBMTP_mtpdevice_t *, uint32_t const, LIBMTP_property_t const, uint32_t const)
uint16_t LIBMTP_Get_u16_From_Object (LIBMTP_mtpdevice_t *, uint32_t const, LIBMTP_property_t const, uint16_t const)
uint8_t LIBMTP_Get_u8_From_Object (LIBMTP_mtpdevice_t *, uint32_t const, LIBMTP_property_t const, uint8_t const)
int LIBMTP_Set_Object_String (LIBMTP_mtpdevice_t *, uint32_t const, LIBMTP_property_t const, char const *const)
int LIBMTP_Set_Object_u32 (LIBMTP_mtpdevice_t *, uint32_t const, LIBMTP_property_t const, uint32_t const)
int LIBMTP_Set_Object_u16 (LIBMTP_mtpdevice_t *, uint32_t const, LIBMTP_property_t const, uint16_t const)
int LIBMTP_Set_Object_u8 (LIBMTP_mtpdevice_t *, uint32_t const, LIBMTP_property_t const, uint8_t const)
char const * LIBMTP_Get_Property_Description (LIBMTP_property_t inproperty)
int LIBMTP_Is_Property_Supported (LIBMTP_mtpdevice_t *, LIBMTP_property_t const, LIBMTP_filetype_t const)
int LIBMTP_Get_Allowed_Property_Values (LIBMTP_mtpdevice_t *, LIBMTP_property_t const, LIBMTP_filetype_t const, LIBMTP_allowed_values_t *)
void LIBMTP_destroy_allowed_values_t (LIBMTP_allowed_values_t *)</code></pre> <h2>Function Documentation</h2> <h3>int LIBMTP_Check_Capability (<b>LIBMTP_mtpdevice_t</b> * device, <b>LIBMTP_devicecap_t</b> cap)</h3>
<p>This function checks if the device has some specific capabilities, in order to avoid calling APIs that may disturb the device.</p>

<p><b>Parameters</b></p>
<p><i>device</i> a pointer to the device to check the capability on.
<br/>
<i>cap</i> the capability to check.</p>
<p><b>Returns</b></p>
<p>0 if not supported, any other value means the device has the requested capability.</p>
<p>References <b>LIBMTP_DEVICECAP_CopyObject</b>, <b>LIBMTP_DEVICECAP_EditObjects</b>, <b>LIBMTP_DEVICECAP_GetPartialObject</b>, <b>LIBMTP_DEVICECAP_MoveObject</b>, <b>LIBMTP_DEVICECAP_SendPartialObject</b>, and <b>LIBMTP_mtpdevice_struct::params</b>.</p> <h3>int LIBMTP_Check_Specific_Device (int busno, int devno)</h3>
<p>Checks if a specific device with a certain bus and device number has an MTP type device descriptor.</p>

<p><b>Parameters</b></p>
<p><i>busno</i> the bus number of the device to check
<br/>
<i>devno</i> the device number of the device to check</p>
<p><b>Returns</b></p>
<p>1 if the device is MTP else 0</p> <h3>void LIBMTP_Clear_Errorstack (<b>LIBMTP_mtpdevice_t</b> * device)</h3>
<p>This function clears the error stack of a device and frees any memory used by it. Call this when you're finished with using the errors.</p>
<p><b>Parameters</b></p>
<p><i>device</i> a pointer to the MTP device to clear the error stack for.</p>
<p>References <b>LIBMTP_mtpdevice_struct::errorstack</b>.</p>
<p>Referenced by <b>LIBMTP_Release_Device()</b>.</p> <h3>void LIBMTP_destroy_allowed_values_t (<b>LIBMTP_allowed_values_t</b> * allowed_vals)</h3>
<p>Destroys a <b>LIBMTP_allowed_values_t</b> struct</p>
<p><b>Parameters</b></p>
<p><i>allowed_vals</i> the struct to destroy</p>
<p>References <b>LIBMTP_allowed_values_struct::datatype</b>, and <b>LIBMTP_allowed_values_struct::is_range</b>.</p> <h3><b>LIBMTP_error_number_t</b> LIBMTP_Detect_Raw_Devices (<b>LIBMTP_raw_device_t</b> ** devices, int * numdevs)</h3>
<p>Detect the raw MTP device descriptors and return a list of of the devices found.</p>

<p><b>Parameters</b></p>
<p><i>devices</i> a pointer to a variable that will hold the list of raw devices found. This may be NULL on return if the number of detected devices is zero. The user shall simply free() this variable when finished with the raw devices, in order to release memory.
<br/>
<i>numdevs</i> a pointer to an integer that will hold the number of devices in the list. This may be 0.</p>
<p><b>Returns</b></p>
<p>0 if successful, any other value means failure.</p>
<p><b>Examples</b> <br/> <b>detect.c</b>, <b>files.c</b>, <b>folders.c</b>, and <b>tracks.c</b>.</p>
<p>References <b>LIBMTP_raw_device_struct::bus_location</b>, <b>LIBMTP_raw_device_struct::device_entry</b>, <b>LIBMTP_device_entry_struct::device_flags</b>, <b>device_unknown()</b>, <b>LIBMTP_raw_device_struct::devnum</b>, <b>LIBMTP_device_entry_struct::product</b>, <b>LIBMTP_device_entry_struct::product_id</b>, <b>LIBMTP_device_entry_struct::vendor</b>, and <b>LIBMTP_device_entry_struct::vendor_id</b>.</p>
<p>Referenced by <b>LIBMTP_Get_Connected_Devices()</b>, <b>LIBMTP_Get_Device()</b>, and <b>LIBMTP_Get_Device_By_SerialNumber()</b>.</p> <h3>void LIBMTP_Dump_Device_Info (<b>LIBMTP_mtpdevice_t</b> * device)</h3>
<p>This function dumps out a large chunk of textual information provided from the PTP protocol and additionally some extra MTP-specific information where applicable.</p>
<p><b>Parameters</b></p>
<p><i>device</i> a pointer to the MTP device to report info from.</p>
<p>References <b>LIBMTP_devicestorage_struct::AccessCapability</b>, <b>LIBMTP_mtpdevice_struct::default_album_folder</b>, <b>LIBMTP_mtpdevice_struct::default_music_folder</b>, <b>LIBMTP_mtpdevice_struct::default_organizer_folder</b>, <b>LIBMTP_mtpdevice_struct::default_picture_folder</b>, <b>LIBMTP_mtpdevice_struct::default_playlist_folder</b>, <b>LIBMTP_mtpdevice_struct::default_text_folder</b>, <b>LIBMTP_mtpdevice_struct::default_video_folder</b>, <b>LIBMTP_mtpdevice_struct::default_zencast_folder</b>, <b>LIBMTP_mtpdevice_struct::extensions</b>, <b>LIBMTP_devicestorage_struct::FilesystemType</b>, <b>LIBMTP_devicestorage_struct::FreeSpaceInBytes</b>, <b>LIBMTP_devicestorage_struct::FreeSpaceInObjects</b>, <b>LIBMTP_devicestorage_struct::id</b>, <b>LIBMTP_Get_Property_Description()</b>, <b>LIBMTP_device_extension_struct::major</b>, <b>LIBMTP_devicestorage_struct::MaxCapacity</b>, <b>LIBMTP_device_extension_struct::minor</b>, <b>LIBMTP_device_extension_struct::name</b>, <b>LIBMTP_device_extension_struct::next</b>, <b>LIBMTP_devicestorage_struct::next</b>, <b>LIBMTP_mtpdevice_struct::object_bitsize</b>, <b>LIBMTP_mtpdevice_struct::params</b>, <b>LIBMTP_mtpdevice_struct::storage</b>, <b>LIBMTP_devicestorage_struct::StorageDescription</b>, <b>LIBMTP_devicestorage_struct::StorageType</b>, <b>LIBMTP_mtpdevice_struct::usbinfo</b>, and <b>LIBMTP_devicestorage_struct::VolumeIdentifier</b>.</p> <h3>void LIBMTP_Dump_Errorstack (<b>LIBMTP_mtpdevice_t</b> * device)</h3>
<p>This function dumps the error stack to stderr. (You still have to clear the stack though.)</p>
<p><b>Parameters</b></p>
<p><i>device</i> a pointer to the MTP device to dump the error stack for.</p>
<p>References <b>LIBMTP_mtpdevice_struct::errorstack</b>.</p> <h3>int LIBMTP_Format_Storage (<b>LIBMTP_mtpdevice_t</b> * device, <b>LIBMTP_devicestorage_t</b> * storage)</h3>
<p>Formats device storage (if the device supports the operation). WARNING: This WILL delete all data from the device. Make sure you've got confirmation from the user BEFORE you call this function.</p>

<p><b>Parameters</b></p>
<p><i>device</i> a pointer to the device containing the storage to format.
<br/>
<i>storage</i> the actual storage to format.</p>
<p><b>Returns</b></p>
<p>0 on success, any other value means failure.</p>
<p>References <b>LIBMTP_devicestorage_struct::id</b>, and <b>LIBMTP_mtpdevice_struct::params</b>.</p> <h3>void LIBMTP_FreeMemory (void * mem)</h3>
<p>Free memory allocated by libmtp. Is doing the same as libc free(mem) in most cases. @mem pointer to allocated memory.</p> <h3>int LIBMTP_Get_Allowed_Property_Values (<b>LIBMTP_mtpdevice_t</b> * device, <b>LIBMTP_property_t</b> const property, <b>LIBMTP_filetype_t</b> const filetype, <b>LIBMTP_allowed_values_t</b> * allowed_vals)</h3>
<p>Gets the allowed values (range or enum) for a property</p>
<p><b>Parameters</b></p>
<p><i>device</i> a pointer to an MTP device
<br/>
<i>property</i> the property to query
<br/>
<i>filetype</i> the filetype of the object you want to set values for
<br/>
<i>allowed_vals</i> pointer to a <b>LIBMTP_allowed_values_t</b> struct to receive the allowed values. Call LIBMTP_destroy_allowed_values_t on this on successful completion.</p>
<p><b>Returns</b></p>
<p>0 on success, any other value means failure</p>
<p>References <b>LIBMTP_allowed_values_struct::datatype</b>, <b>LIBMTP_allowed_values_struct::is_range</b>, <b>LIBMTP_allowed_values_struct::num_entries</b>, and <b>LIBMTP_mtpdevice_struct::params</b>.</p> <h3>int LIBMTP_Get_Batterylevel (<b>LIBMTP_mtpdevice_t</b> * device, uint8_t *const maximum_level, uint8_t *const current_level)</h3>
<p>This function retrieves the current battery level on the device.</p>
<p><b>Parameters</b></p>
<p><i>device</i> a pointer to the device to get the battery level for.
<br/>
<i>maximum_level</i> a pointer to a variable that will hold the maximum level of the battery if the call was successful.
<br/>
<i>current_level</i> a pointer to a variable that will hold the current level of the battery if the call was successful. A value of 0 means that the device is on external power.</p>
<p><b>Returns</b></p>
<p>0 if the storage info was successfully retrieved, any other means failure. A typical cause of failure is that the device does not support the battery level property.</p>
<p>References <b>LIBMTP_mtpdevice_struct::maximum_battery_level</b>, <b>LIBMTP_mtpdevice_struct::params</b>, and <b>LIBMTP_mtpdevice_struct::usbinfo</b>.</p> <h3><b>LIBMTP_error_number_t</b> LIBMTP_Get_Connected_Devices (<b>LIBMTP_mtpdevice_t</b> ** device_list)</h3>
<p>Get the first connected MTP device node in the linked list of devices. Currently this only provides access to USB devices</p>
<p><b>Parameters</b></p>
<p><i>device_list</i> A list of devices ready to be used by the caller. You need to know how many there are.</p>
<p><b>Returns</b></p>
<p>Any error information gathered from device connections</p>
<p><b>See also</b></p>
<p><b>LIBMTP_Number_Devices_In_List()</b></p>
<p>References <b>LIBMTP_Detect_Raw_Devices()</b>.</p> <h3><b>LIBMTP_mtpdevice_t</b> * LIBMTP_Get_Device (int device_nr)</h3>
<p>Get connected MTP device by list position.</p>
<p><b>Returns</b></p>
<p>a device pointer.</p>
<p><b>See also</b></p>
<p><b>LIBMTP_Get_Connected_Devices()</b></p>
<p>References <b>LIBMTP_Detect_Raw_Devices()</b>.</p>
<p>Referenced by <b>LIBMTP_Get_Device_By_ID()</b>, and <b>LIBMTP_Get_First_Device()</b>.</p> <h3><b>LIBMTP_mtpdevice_t</b> * LIBMTP_Get_Device_By_ID (char * device_id)</h3>
<p>Get connected MTP device by list position or serial number.</p>
<p><b>Returns</b></p>
<p>a device pointer.</p>
<p><b>See also</b></p>
<p><b>LIBMTP_Get_Connected_Devices()</b></p>
<p>References <b>LIBMTP_Get_Device()</b>, and <b>LIBMTP_Get_Device_By_SerialNumber()</b>.</p> <h3><b>LIBMTP_mtpdevice_t</b> * LIBMTP_Get_Device_By_SerialNumber (char * serial_number)</h3>
<p>Get connected MTP device by serial number.</p>
<p><b>Returns</b></p>
<p>a device pointer.</p>
<p><b>See also</b></p>
<p><b>LIBMTP_Get_Connected_Devices()</b></p>
<p>References <b>LIBMTP_Detect_Raw_Devices()</b>, <b>LIBMTP_Release_Device()</b>, and <b>LIBMTP_mtpdevice_struct::params</b>.</p>
<p>Referenced by <b>LIBMTP_Get_Device_By_ID()</b>.</p> <h3>int LIBMTP_Get_Device_Certificate (<b>LIBMTP_mtpdevice_t</b> * device, char **const devcert)</h3>
<p>This function returns the device (public key) certificate as an XML document string from the device.</p>
<p><b>Parameters</b></p>
<p><i>device</i> a pointer to the device to get the device certificate for.
<br/>
<i>devcert</i> the device certificate as an XML string or NULL if the call failed or the device certificate property is not supported. This string must be free():ed by the caller after use.</p>
<p><b>Returns</b></p>
<p>0 on success, any other value means failure.</p> <h3>char * LIBMTP_Get_Deviceversion (<b>LIBMTP_mtpdevice_t</b> * device)</h3>
<p>This retrieves the device version (hardware and firmware version) of an MTP device.</p>
<p><b>Parameters</b></p>
<p><i>device</i> a pointer to the device to get the device version for.</p>
<p><b>Returns</b></p>
<p>a newly allocated UTF-8 string representing the device version. The string must be freed by the caller after use. If the call was unsuccessful this will contain NULL.</p>
<p>References <b>LIBMTP_mtpdevice_struct::params</b>.</p> <h3><b>LIBMTP_error_t</b> * LIBMTP_Get_Errorstack (<b>LIBMTP_mtpdevice_t</b> * device)</h3>
<p>This returns the error stack for a device in case you need to either reference the error numbers (e.g. when creating multilingual apps with multiple-language text representations for each error number) or when you need to build a multi-line error text widget or something like that. You need to call the LIBMTP_Clear_Errorstack to clear it when you're finished with it.</p>
<p><b>Parameters</b></p>
<p><i>device</i> a pointer to the MTP device to get the error stack for.</p>
<p><b>Returns</b></p>
<p>the error stack or NULL if there are no errors on the stack.</p>
<p><b>See also</b></p>
<p><b>LIBMTP_Clear_Errorstack()</b></p>
<p><b>LIBMTP_Dump_Errorstack()</b></p> <p>References <b>LIBMTP_mtpdevice_struct::errorstack</b>.</p> <h3><b>LIBMTP_mtpdevice_t</b> * LIBMTP_Get_First_Device (void )</h3>
<p>Get the first (as in &quot;first in the list of&quot;) connected MTP device.</p>
<p><b>Returns</b></p>
<p>a device pointer.</p>
<p><b>See also</b></p>
<p><b>LIBMTP_Get_Connected_Devices()</b></p>
<p>References <b>LIBMTP_Get_Device()</b>.</p> <h3>char * LIBMTP_Get_Friendlyname (<b>LIBMTP_mtpdevice_t</b> * device)</h3>
<p>This retrieves the &quot;friendly name&quot; of an MTP device. Usually this is simply the name of the owner or something like &quot;John Doe's Digital Audio Player&quot;. This property should be supported by all MTP devices.</p>
<p><b>Parameters</b></p>
<p><i>device</i> a pointer to the device to get the friendly name for.</p>
<p><b>Returns</b></p>
<p>a newly allocated UTF-8 string representing the friendly name. The string must be freed by the caller after use.</p>
<p><b>See also</b></p>
<p><b>LIBMTP_Set_Friendlyname()</b></p>
<p>References <b>LIBMTP_mtpdevice_struct::params</b>.</p> <h3>char * LIBMTP_Get_Manufacturername (<b>LIBMTP_mtpdevice_t</b> * device)</h3>
<p>This retrieves the manufacturer name of an MTP device.</p>
<p><b>Parameters</b></p>
<p><i>device</i> a pointer to the device to get the manufacturer name for.</p>
<p><b>Returns</b></p>
<p>a newly allocated UTF-8 string representing the manufacturer name. The string must be freed by the caller after use. If the call was unsuccessful this will contain NULL.</p>
<p>References <b>LIBMTP_mtpdevice_struct::params</b>.</p> <h3>char * LIBMTP_Get_Modelname (<b>LIBMTP_mtpdevice_t</b> * device)</h3>
<p>This retrieves the model name (often equal to product name) of an MTP device.</p>
<p><b>Parameters</b></p>
<p><i>device</i> a pointer to the device to get the model name for.</p>
<p><b>Returns</b></p>
<p>a newly allocated UTF-8 string representing the model name. The string must be freed by the caller after use. If the call was unsuccessful this will contain NULL.</p>
<p>References <b>LIBMTP_mtpdevice_struct::params</b>.</p> <h3>char const * LIBMTP_Get_Property_Description (<b>LIBMTP_property_t</b> inproperty)</h3>
<p>This helper function returns a textual description for a libmtp property to be used in dialog boxes etc.</p>
<p><b>Parameters</b></p>
<p><i>inproperty</i> the libmtp internal property to get a description for.</p>
<p><b>Returns</b></p>
<p>a string representing the filetype, this must <b>NOT</b> be free():ed by the caller!</p>
<p>References <b>propertymap_struct::description</b>, and <b>propertymap_struct::id</b>.</p>
<p>Referenced by <b>LIBMTP_Dump_Device_Info()</b>.</p> <h3>int LIBMTP_Get_Secure_Time (<b>LIBMTP_mtpdevice_t</b> * device, char **const sectime)</h3>
<p>This function returns the secure time as an XML document string from the device.</p>
<p><b>Parameters</b></p>
<p><i>device</i> a pointer to the device to get the secure time for.
<br/>
<i>sectime</i> the secure time string as an XML document or NULL if the call failed or the secure time property is not supported. This string must be free():ed by the caller after use.</p>
<p><b>Returns</b></p>
<p>0 on success, any other value means failure.</p> <h3>char * LIBMTP_Get_Serialnumber (<b>LIBMTP_mtpdevice_t</b> * device)</h3>
<p>This retrieves the serial number of an MTP device.</p>
<p><b>Parameters</b></p>
<p><i>device</i> a pointer to the device to get the serial number for.</p>
<p><b>Returns</b></p>
<p>a newly allocated UTF-8 string representing the serial number. The string must be freed by the caller after use. If the call was unsuccessful this will contain NULL.</p>
<p>References <b>LIBMTP_mtpdevice_struct::params</b>.</p> <h3>int LIBMTP_Get_Storage (<b>LIBMTP_mtpdevice_t</b> * device, int const sortby)</h3>
<p>This function updates all the storage id's of a device and their properties, then creates a linked list and puts the list head into the device struct. It also optionally sorts this list. If you want to display storage information in your application you should call this function, then dereference the device struct (device-&gt;storage) to get out information on the storage.</p>

<p>You need to call this every time you want to update the device-&gt;storage list, for example anytime you need to check available storage somewhere.</p>

<p><b>WARNING:</b> since this list is dynamically updated, do not reference its fields in external applications by pointer! E.g do not put a reference to any char * field. instead strncpy() it!</p>

<p><b>Parameters</b></p>
<p><i>device</i> a pointer to the device to get the storage for.
<br/>
<i>sortby</i> an integer that determines the sorting of the storage list. Valid sort methods are defined in <b>libmtp.h</b> with beginning with LIBMTP_STORAGE_SORTBY_. 0 or LIBMTP_STORAGE_SORTBY_NOTSORTED to not sort.</p>
<p><b>Returns</b></p>
<p>0 on success, 1 success but only with storage id's, storage properities could not be retrieved and -1 means failure.</p>
<p>References <b>LIBMTP_devicestorage_struct::AccessCapability</b>, <b>LIBMTP_devicestorage_struct::FilesystemType</b>, <b>LIBMTP_devicestorage_struct::FreeSpaceInBytes</b>, <b>LIBMTP_devicestorage_struct::FreeSpaceInObjects</b>, <b>LIBMTP_devicestorage_struct::id</b>, <b>LIBMTP_devicestorage_struct::MaxCapacity</b>, <b>LIBMTP_devicestorage_struct::next</b>, <b>LIBMTP_mtpdevice_struct::params</b>, <b>LIBMTP_devicestorage_struct::prev</b>, <b>LIBMTP_mtpdevice_struct::storage</b>, <b>LIBMTP_devicestorage_struct::StorageDescription</b>, <b>LIBMTP_devicestorage_struct::StorageType</b>, and <b>LIBMTP_devicestorage_struct::VolumeIdentifier</b>.</p>
<p>Referenced by <b>LIBMTP_Open_Raw_Device_Uncached()</b>.</p> <h3>char * LIBMTP_Get_String_From_Object (<b>LIBMTP_mtpdevice_t</b> * device, uint32_t const object_id, <b>LIBMTP_property_t</b> const attribute_id)</h3>
<p>Get/set arbitrary properties. These do not update the cache; should only be used on properties not stored in structs</p>

<p>Retrieves a string from an object</p>

<p><b>Parameters</b></p>
<p><i>device</i> a pointer to an MTP device.
<br/>
<i>object_id</i> Object reference
<br/>
<i>attribute_id</i> MTP attribute ID</p>
<p><b>Returns</b></p>
<p>valid string or NULL on failure. The returned string must bee free():ed by the caller after use.</p> <h3>int LIBMTP_Get_Supported_Filetypes (<b>LIBMTP_mtpdevice_t</b> * device, uint16_t **const filetypes, uint16_t *const length)</h3>
<p>This function retrieves a list of supported file types, i.e. the file types that this device claims it supports, e.g. audio file types that the device can play etc. This list is mitigated to include the file types that libmtp can handle, i.e. it will not list filetypes that libmtp will handle internally like playlists and folders.</p>
<p><b>Parameters</b></p>
<p><i>device</i> a pointer to the device to get the filetype capabilities for.
<br/>
<i>filetypes</i> a pointer to a pointer that will hold the list of supported filetypes if the call was successful. This list must be free():ed by the caller after use.
<br/>
<i>length</i> a pointer to a variable that will hold the length of the list of supported filetypes if the call was successful.</p>
<p><b>Returns</b></p>
<p>0 on success, any other value means failure.</p>
<p><b>See also</b></p>
<p><b>LIBMTP_Get_Filetype_Description()</b></p>
<p>References <b>LIBMTP_mtpdevice_struct::params</b>, and <b>LIBMTP_mtpdevice_struct::usbinfo</b>.</p> <h3>char * LIBMTP_Get_Syncpartner (<b>LIBMTP_mtpdevice_t</b> * device)</h3>
<p>This retrieves the synchronization partner of an MTP device. This property should be supported by all MTP devices.</p>
<p><b>Parameters</b></p>
<p><i>device</i> a pointer to the device to get the sync partner for.</p>
<p><b>Returns</b></p>
<p>a newly allocated UTF-8 string representing the synchronization partner. The string must be freed by the caller after use.</p>
<p><b>See also</b></p>
<p><b>LIBMTP_Set_Syncpartner()</b></p>
<p>References <b>LIBMTP_mtpdevice_struct::params</b>.</p> <h3>uint16_t LIBMTP_Get_u16_From_Object (<b>LIBMTP_mtpdevice_t</b> * device, uint32_t const object_id, <b>LIBMTP_property_t</b> const attribute_id, uint16_t const value_default)</h3>
<p>Retrieves an unsigned 16-bit integer from an object attribute</p>

<p><b>Parameters</b></p>
<p><i>device</i> a pointer to an MTP device.
<br/>
<i>object_id</i> Object reference
<br/>
<i>attribute_id</i> MTP attribute ID
<br/>
<i>value_default</i> Default value to return on failure</p>
<p><b>Returns</b></p>
<p>a value</p> <h3>uint32_t LIBMTP_Get_u32_From_Object (<b>LIBMTP_mtpdevice_t</b> * device, uint32_t const object_id, <b>LIBMTP_property_t</b> const attribute_id, uint32_t const value_default)</h3>
<p>Retrieves an unsigned 32-bit integer from an object attribute</p>

<p><b>Parameters</b></p>
<p><i>device</i> a pointer to an MTP device.
<br/>
<i>object_id</i> Object reference
<br/>
<i>attribute_id</i> MTP attribute ID
<br/>
<i>value_default</i> Default value to return on failure</p>
<p><b>Returns</b></p>
<p>the value</p> <h3>uint64_t LIBMTP_Get_u64_From_Object (<b>LIBMTP_mtpdevice_t</b> * device, uint32_t const object_id, <b>LIBMTP_property_t</b> const attribute_id, uint64_t const value_default)</h3>
<p>Retrieves an unsigned 64-bit integer from an object attribute</p>

<p><b>Parameters</b></p>
<p><i>device</i> a pointer to an MTP device.
<br/>
<i>object_id</i> Object reference
<br/>
<i>attribute_id</i> MTP attribute ID
<br/>
<i>value_default</i> Default value to return on failure</p>
<p><b>Returns</b></p>
<p>the value</p> <h3>uint8_t LIBMTP_Get_u8_From_Object (<b>LIBMTP_mtpdevice_t</b> * device, uint32_t const object_id, <b>LIBMTP_property_t</b> const attribute_id, uint8_t const value_default)</h3>
<p>Retrieves an unsigned 8-bit integer from an object attribute</p>

<p><b>Parameters</b></p>
<p><i>device</i> a pointer to an MTP device.
<br/>
<i>object_id</i> Object reference
<br/>
<i>attribute_id</i> MTP attribute ID
<br/>
<i>value_default</i> Default value to return on failure</p>
<p><b>Returns</b></p>
<p>a value</p> <h3>int LIBMTP_Is_Property_Supported (<b>LIBMTP_mtpdevice_t</b> * device, <b>LIBMTP_property_t</b> const property, <b>LIBMTP_filetype_t</b> const filetype)</h3>
<p>Determine if a property is supported for a given file type</p>
<p><b>Parameters</b></p>
<p><i>device</i> a pointer to an MTP device
<br/>
<i>property</i> the property to query
<br/>
<i>filetype</i> the filetype of the object you want to set values for</p>
<p><b>Returns</b></p>
<p>0 if not supported, positive if supported, negative on error</p>
<p>References <b>LIBMTP_mtpdevice_struct::params</b>.</p> <h3>uint32_t LIBMTP_Number_Devices_In_List (<b>LIBMTP_mtpdevice_t</b> * device_list)</h3>
<p>Get the number of devices that are available in the listed device list</p>
<p><b>Parameters</b></p>
<p><i>device_list</i> Pointer to a linked list of devices</p>
<p><b>Returns</b></p>
<p>Number of devices in the device list device_list</p>
<p><b>See also</b></p>
<p><b>LIBMTP_Get_Connected_Devices()</b></p>
<p>References <b>LIBMTP_mtpdevice_struct::next</b>.</p> <h3><b>LIBMTP_mtpdevice_t</b> * LIBMTP_Open_Raw_Device_Uncached (<b>LIBMTP_raw_device_t</b> * rawdevice)</h3>
<p>This function opens a device from a raw device. It is the preferred way to access devices in the new interface where several devices can come and go as the library is working on a certain device.</p>
<p><b>Parameters</b></p>
<p><i>rawdevice</i> the raw device to open a &quot;real&quot; device for.</p>
<p><b>Returns</b></p>
<p>an open device.</p>
<p>References <b>LIBMTP_raw_device_struct::bus_location</b>, <b>LIBMTP_mtpdevice_struct::cached</b>, <b>LIBMTP_mtpdevice_struct::default_album_folder</b>, <b>LIBMTP_mtpdevice_struct::default_music_folder</b>, <b>LIBMTP_mtpdevice_struct::default_organizer_folder</b>, <b>LIBMTP_mtpdevice_struct::default_picture_folder</b>, <b>LIBMTP_mtpdevice_struct::default_playlist_folder</b>, <b>LIBMTP_mtpdevice_struct::default_text_folder</b>, <b>LIBMTP_mtpdevice_struct::default_video_folder</b>, <b>LIBMTP_mtpdevice_struct::default_zencast_folder</b>, <b>LIBMTP_raw_device_struct::device_entry</b>, <b>DEVICE_FLAG_FLAC_IS_UNKNOWN</b>, <b>DEVICE_FLAG_OGG_IS_UNKNOWN</b>, <b>LIBMTP_device_entry_struct::device_flags</b>, <b>DEVICE_FLAGS_ANDROID_BUGS</b>, <b>DEVICE_FLAGS_ARICENT_BUGS</b>, <b>DEVICE_FLAGS_SONY_NWZ_BUGS</b>, <b>LIBMTP_raw_device_struct::devnum</b>, <b>LIBMTP_mtpdevice_struct::errorstack</b>, <b>LIBMTP_mtpdevice_struct::extensions</b>, <b>LIBMTP_Get_Storage()</b>, <b>LIBMTP_mtpdevice_struct::maximum_battery_level</b>, <b>LIBMTP_device_extension_struct::name</b>, <b>LIBMTP_device_extension_struct::next</b>, <b>LIBMTP_mtpdevice_struct::object_bitsize</b>, <b>LIBMTP_mtpdevice_struct::params</b>, <b>_PTP_USB::rawdevice</b>, <b>LIBMTP_mtpdevice_struct::storage</b>, and <b>LIBMTP_mtpdevice_struct::usbinfo</b>.</p> <h3>void LIBMTP_Release_Device (<b>LIBMTP_mtpdevice_t</b> * device)</h3>
<p>This closes and releases an allocated MTP device.</p>
<p><b>Parameters</b></p>
<p><i>device</i> a pointer to the MTP device to release.</p>
<p>References <b>LIBMTP_mtpdevice_struct::extensions</b>, <b>LIBMTP_Clear_Errorstack()</b>, <b>LIBMTP_device_extension_struct::name</b>, <b>LIBMTP_device_extension_struct::next</b>, <b>LIBMTP_mtpdevice_struct::params</b>, and <b>LIBMTP_mtpdevice_struct::usbinfo</b>.</p>
<p>Referenced by <b>LIBMTP_Get_Device_By_SerialNumber()</b>, and <b>LIBMTP_Release_Device_List()</b>.</p> <h3>void LIBMTP_Release_Device_List (<b>LIBMTP_mtpdevice_t</b> * device)</h3>
<p>This closes and releases an allocated MTP device.</p>
<p><b>Parameters</b></p>
<p><i>device</i> a pointer to the MTP device to release.</p>
<p>References <b>LIBMTP_Release_Device()</b>, <b>LIBMTP_Release_Device_List()</b>, and <b>LIBMTP_mtpdevice_struct::next</b>.</p>
<p>Referenced by <b>LIBMTP_Release_Device_List()</b>.</p> <h3>int LIBMTP_Reset_Device (<b>LIBMTP_mtpdevice_t</b> * device)</h3>
<p>This resets a device in case it supports the PTP_OC_ResetDevice operation code (0x1010).</p>
<p><b>Parameters</b></p>
<p><i>device</i> a pointer to the device to reset.</p>
<p><b>Returns</b></p>
<p>0 on success, any other value means failure.</p>
<p>References <b>LIBMTP_mtpdevice_struct::params</b>.</p> <h3>int LIBMTP_Set_Friendlyname (<b>LIBMTP_mtpdevice_t</b> * device, char const *const friendlyname)</h3>
<p>Sets the &quot;friendly name&quot; of an MTP device.</p>
<p><b>Parameters</b></p>
<p><i>device</i> a pointer to the device to set the friendly name for.
<br/>
<i>friendlyname</i> the new friendly name for the device.</p>
<p><b>Returns</b></p>
<p>0 on success, any other value means failure.</p>
<p><b>See also</b></p>
<p><b>LIBMTP_Get_Friendlyname()</b></p>
<p>References <b>LIBMTP_mtpdevice_struct::params</b>.</p> <h3>int LIBMTP_Set_Object_String (<b>LIBMTP_mtpdevice_t</b> * device, uint32_t const object_id, <b>LIBMTP_property_t</b> const attribute_id, char const *const string)</h3>
<p>Sets an object attribute from a string</p>

<p><b>Parameters</b></p>
<p><i>device</i> a pointer to an MTP device.
<br/>
<i>object_id</i> Object reference
<br/>
<i>attribute_id</i> MTP attribute ID
<br/>
<i>string</i> string value to set</p>
<p><b>Returns</b></p>
<p>0 on success, any other value means failure</p> <h3>int LIBMTP_Set_Object_u16 (<b>LIBMTP_mtpdevice_t</b> * device, uint32_t const object_id, <b>LIBMTP_property_t</b> const attribute_id, uint16_t const value)</h3>
<p>Sets an object attribute from an unsigned 16-bit integer</p>

<p><b>Parameters</b></p>
<p><i>device</i> a pointer to an MTP device.
<br/>
<i>object_id</i> Object reference
<br/>
<i>attribute_id</i> MTP attribute ID
<br/>
<i>value</i> 16-bit unsigned integer to set</p>
<p><b>Returns</b></p>
<p>0 on success, any other value means failure</p> <h3>int LIBMTP_Set_Object_u32 (<b>LIBMTP_mtpdevice_t</b> * device, uint32_t const object_id, <b>LIBMTP_property_t</b> const attribute_id, uint32_t const value)</h3>
<p>Sets an object attribute from an unsigned 32-bit integer</p>

<p><b>Parameters</b></p>
<p><i>device</i> a pointer to an MTP device.
<br/>
<i>object_id</i> Object reference
<br/>
<i>attribute_id</i> MTP attribute ID
<br/>
<i>value</i> 32-bit unsigned integer to set</p>
<p><b>Returns</b></p>
<p>0 on success, any other value means failure</p> <h3>int LIBMTP_Set_Object_u8 (<b>LIBMTP_mtpdevice_t</b> * device, uint32_t const object_id, <b>LIBMTP_property_t</b> const attribute_id, uint8_t const value)</h3>
<p>Sets an object attribute from an unsigned 8-bit integer</p>

<p><b>Parameters</b></p>
<p><i>device</i> a pointer to an MTP device.
<br/>
<i>object_id</i> Object reference
<br/>
<i>attribute_id</i> MTP attribute ID
<br/>
<i>value</i> 8-bit unsigned integer to set</p>
<p><b>Returns</b></p>
<p>0 on success, any other value means failure</p> <h3>int LIBMTP_Set_Syncpartner (<b>LIBMTP_mtpdevice_t</b> * device, char const *const syncpartner)</h3>
<p>Sets the synchronization partner of an MTP device. Note that we have no idea what the effect of setting this to &quot;foobar&quot; may be. But the general idea seems to be to tell which program shall synchronize with this device and tell others to leave it alone.</p>
<p><b>Parameters</b></p>
<p><i>device</i> a pointer to the device to set the sync partner for.
<br/>
<i>syncpartner</i> the new synchronization partner for the device.</p>
<p><b>Returns</b></p>
<p>0 on success, any other value means failure.</p>
<p><b>See also</b></p>
<p><b>LIBMTP_Get_Syncpartner()</b></p>
<p>References <b>LIBMTP_mtpdevice_struct::params</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for libmtp from the source code.</p>
