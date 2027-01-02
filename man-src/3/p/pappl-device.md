---
title: "pappl-device(3)"
name: "pappl-device"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pappl-device/"
description: "pappl-device – pappl device functions"
---

<p>pappl-device – pappl device functions</p> <h2>LIBRARY</h2>
<p>Printer Application Framework (libpappl, &quot;pkg-config --cflags --libs pappl&quot;)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pappl/pappl.h&gt;
typedef struct _pappl_device_s pappl_device_t;
void
papplDeviceAddScheme(const char *scheme, pappl_dtype_t dtype, pappl_devlist_cb_t list_cb, pappl_devopen_cb_t open_cb, pappl_devclose_cb_t close_cb, pappl_devread_cb_t read_cb, pappl_devwrite_cb_t write_cb, pappl_devstatus_cb_t status_cb);
void
papplDeviceClose(pappl_device_t *device);
void
papplDeviceError(pappl_device_t *device, const char *message, ...);
void
papplDeviceFlush(pappl_device_t *device);
void *
papplDeviceGetData(pappl_device_t *device);
pappl_dmetrics_t *
papplDeviceGetMetrics(pappl_device_t *device, pappl_dmetrics_t *metrics);
pappl_preason_t
papplDeviceGetStatus(pappl_device_t *device);
bool
papplDeviceList(pappl_dtype_t types, pappl_device_cb_t cb, void *data, pappl_deverror_cb_t err_cb, void *err_data);
pappl_device_t *
papplDeviceOpen(const char *device_uri, const char *name, pappl_deverror_cb_t err_cb, void *err_data);
int
papplDeviceParse1284ID(const char *device_id, cups_option_t **pairs);
ssize_t
papplDevicePrintf(pappl_device_t *device, const char *format, ...);
ssize_t
papplDevicePuts(pappl_device_t *device, const char *s);
ssize_t
papplDeviceRead(pappl_device_t *device, void *buffer, size_t bytes);
void
papplDeviceSetData(pappl_device_t *device, void *data);
ssize_t
papplDeviceWrite(pappl_device_t *device, const void *buffer, size_t bytes);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>PAPPL</b> device functions provide access to output device connections and to list available output devices. Output devices are accessed using Uniform Resource Identifier (URI) strings such as &quot;file:///path/to/file-or-directory&quot;, &quot;socket://11.22.33.44&quot;, and &quot;usb://make/model?serial=number&quot;.</p>
<p>The <b>papplDeviceList</b> function lists available output devices, providing each available output device to the supplied callback function. The list only contains devices whose URI scheme supports discovery, at present USB printers and network printers that advertise themselves using DNS-SD/mDNS and/or SNMPv1.</p>
<p>The <b>papplDeviceOpen</b> function opens a connection to an output device using its URI. The <b>papplDeviceClose</b> function closes the connection.</p>
<p>The <b>papplDevicePrintf, papplDevicePuts,</b> and <b>papplDeviceWrite</b> functions send data to the device, while the <b>papplDeviceRead</b> function reads data from the device.</p>
<p>The <b>papplDeviceGetMetrics</b> function gets statistical information about all communications with the device while it has been open, while the <b>papplDeviceGetStatus</b> function gets the hardware status of a device and maps it to the <b>pappl_preason_t</b> bitfield.</p> <h2>ENUMERATIONS</h2> <h3>pappl_devtype_e</h3>
<p>Device type bit values</p>
<dl> 
<dt>PAPPL_DEVTYPE_ALL</dt> 
<dd>All printers</dd> 
<dt>PAPPL_DEVTYPE_CUSTOM_LOCAL</dt> 
<dd>Local printer using a custom interface or protocol</dd> 
<dt>PAPPL_DEVTYPE_CUSTOM_NETWORK</dt> 
<dd>Network printer using a custom interface or protocol</dd> 
<dt>PAPPL_DEVTYPE_DNS_SD</dt> 
<dd>Network printers discovered via DNS-SD/mDNS</dd> 
<dt>PAPPL_DEVTYPE_FILE</dt> 
<dd>Local file/directory</dd> 
<dt>PAPPL_DEVTYPE_LOCAL</dt> 
<dd>All local printers</dd> 
<dt>PAPPL_DEVTYPE_NETWORK</dt> 
<dd>All network printers</dd> 
<dt>PAPPL_DEVTYPE_SNMP</dt> 
<dd>Network printers discovered via SNMP</dd> 
<dt>PAPPL_DEVTYPE_SOCKET</dt> 
<dd>Network printers using raw socket</dd> 
<dt>PAPPL_DEVTYPE_USB</dt> 
<dd>USB printers</dd>
</dl> <h2>FUNCTIONS</h2> <h3>papplDeviceAddScheme</h3>
<p>Add a device URI scheme.</p>

<pre>void papplDeviceAddScheme (
    const char *scheme,
    pappl_devtype_t dtype,
    pappl_devlist_cb_t list_cb,
    pappl_devopen_cb_t open_cb,
    pappl_devclose_cb_t close_cb,
    pappl_devread_cb_t read_cb,
    pappl_devwrite_cb_t write_cb,
    pappl_devstatus_cb_t status_cb,
    pappl_devid_cb_t id_cb
);</pre>
<p>This function registers a device URI scheme with PAPPL, so that devices using the named scheme can receive print data, report status information, and so forth. PAPPL includes support for the following URI schemes:</p>
<ul> <li><b>dnssd</b>: Network printers discovered using DNS-SD.</li> <li><b>file</b>: Character device files, plain files, and directories.</li> <li><b>snmp</b>: Network printers discovered using SNMPv1.</li> <li><b>socket</b>: Network printers using a hostname or numeric IP address.</li> <li><b>usb</b>: Class 1 (unidirectional) or 2 (bidirectional) USB printers.</li>
</ul>
<p>The &quot;scheme&quot; parameter specifies the URI scheme and must consist of lowercase letters, digits, &quot;-&quot;, &quot;_&quot;, and/or &quot;.&quot;, for example &quot;x-foo&quot; or &quot;com.example.bar&quot;.</p>
<p>The &quot;dtype&quot; parameter specifies the device type and should be <b>PAPPL_DTYPE_CUSTOM_LOCAL</b> for locally connected printers and <b>PAPPL_DTYPE_CUSTOM_NETWORK</b> for network printers.</p>
<p>Each of the callbacks corresponds to one of the <b>papplDevice</b> functions:</p>
<ul> <li>&quot;list_cb&quot;: Implements discovery of devices (optional)</li> <li>&quot;open_cb&quot;: Opens communication with a device and allocates any device- <br/> specific data as needed</li> <li>&quot;close_cb&quot;: Closes communication with a device and frees any device- <br/> specific data as needed</li> <li>&quot;read_cb&quot;: Reads data from a device</li> <li>&quot;write_cb&quot;: Write data to a device</li> <li>&quot;status_cb&quot;: Gets basic printer state information from a device (optional)</li> <li>&quot;id_cb&quot;: Gets the current IEEE-1284 device ID from a device (optional)</li>
</ul>
<p>The &quot;open_cb&quot; callback typically calls <i>papplDeviceSetData</i> to store a pointer to contextual information for the connection while the &quot;close_cb&quot;, &quot;id_cb&quot;, &quot;read_cb&quot;, &quot;write_cb&quot;, and &quot;status_cb&quot; callbacks typically call <i>papplDeviceGetData</i> to retrieve it.</p> <h3>papplDeviceAddScheme2</h3>
<p>Add a device URI scheme with supply-level queries.</p>

<pre>void papplDeviceAddScheme2 (
    const char *scheme,
    pappl_devtype_t dtype,
    pappl_devlist_cb_t list_cb,
    pappl_devopen_cb_t open_cb,
    pappl_devclose_cb_t close_cb,
    pappl_devread_cb_t read_cb,
    pappl_devwrite_cb_t write_cb,
    pappl_devstatus_cb_t status_cb,
    pappl_devsupplies_cb_t supplies_cb,
    pappl_devid_cb_t id_cb
);</pre>
<p>This function registers a device URI scheme with PAPPL, so that devices using the named scheme can receive print data, report status information, and so forth. PAPPL includes support for the following URI schemes:</p>
<ul> <li><b>dnssd</b>: Network printers discovered using DNS-SD.</li> <li><b>file</b>: Character device files, plain files, and directories.</li> <li><b>snmp</b>: Network printers discovered using SNMPv1.</li> <li><b>socket</b>: Network printers using a hostname or numeric IP address.</li> <li><b>usb</b>: Class 1 (unidirectional) or 2 (bidirectional) USB printers.</li>
</ul>
<p>The &quot;scheme&quot; parameter specifies the URI scheme and must consist of lowercase letters, digits, &quot;-&quot;, &quot;_&quot;, and/or &quot;.&quot;, for example &quot;x-foo&quot; or &quot;com.example.bar&quot;.</p>
<p>The &quot;dtype&quot; parameter specifies the device type and should be <b>PAPPL_DTYPE_CUSTOM_LOCAL</b> for locally connected printers and <b>PAPPL_DTYPE_CUSTOM_NETWORK</b> for network printers.</p>
<p>Each of the callbacks corresponds to one of the <b>papplDevice</b> functions:</p>
<ul> <li>&quot;list_cb&quot;: Implements discovery of devices (optional)</li> <li>&quot;open_cb&quot;: Opens communication with a device and allocates any device- <br/> specific data as needed</li> <li>&quot;close_cb&quot;: Closes communication with a device and frees any device- <br/> specific data as needed</li> <li>&quot;read_cb&quot;: Reads data from a device</li> <li>&quot;write_cb&quot;: Write data to a device</li> <li>&quot;status_cb&quot;: Gets basic printer state information from a device (optional)</li> <li>&quot;supplies_cb&quot;: Gets supply level information from a device (optional)</li> <li>&quot;id_cb&quot;: Gets the current IEEE-1284 device ID from a device (optional)</li>
</ul>
<p>The &quot;open_cb&quot; callback typically calls <i>papplDeviceSetData</i> to store a pointer to contextual information for the connection while the &quot;close_cb&quot;, &quot;id_cb&quot;, &quot;read_cb&quot;, &quot;write_cb&quot;, &quot;status_cb&quot;, and &quot;supplies_cb&quot; callbacks typically call <i>papplDeviceGetData</i> to retrieve it.</p> <h3>papplDeviceClose</h3>
<p>Close a device connection.</p>

<pre>void papplDeviceClose (
    pappl_device_t *device
);</pre>
<p>This function flushes any pending write data and closes the connection to a device.</p> <h3>papplDeviceError</h3>
<p>Report an error on a device.</p>

<pre>void papplDeviceError (
    pappl_device_t *device,
    const char *message,
    ...
);</pre>
<p>This function reports an error on a device using the client-supplied callback function. It is normally called from any custom device URI scheme callbacks you implement.</p> <h3>papplDeviceFlush</h3>
<p>Flush any buffered data to the device.</p>

<pre>void papplDeviceFlush (
    pappl_device_t *device
);</pre>
<p>This function flushes any pending write data sent using the <i>papplDevicePrintf</i>, <i>papplDevicePuts</i>, or <i>papplDeviceWrite</i> functions to the device.</p> <h3>papplDeviceGetData</h3>
<p>Get device-specific data.</p>

<pre>void * papplDeviceGetData (
    pappl_device_t *device
);</pre>
<p>This function returns any device-specific data that has been set by the device open callback. It is normally only called from any custom device URI scheme callbacks you implement.</p> <h3>papplDeviceGetID</h3>
<p>Get the IEEE-1284 device ID.</p>

<pre>char * papplDeviceGetID (
    pappl_device_t *device,
    char *buffer,
    size_t bufsize
);</pre>
<p>This function queries the IEEE-1284 device ID from the device and copies it to the provided buffer. The buffer must be at least 64 bytes and should be at least 1024 bytes in length.</p>
<dl> 
<dt>5</dt> 
<dd><i>Note:</i> This function can block for up to several seconds depending on</dd> 
<dt>5</dt> 
<dd>the type of connection.</dd>
</dl> <h3>papplDeviceGetMetrics</h3>
<p>Get the device metrics.</p>

<pre>pappl_devmetrics_t * papplDeviceGetMetrics (
    pappl_device_t *device,
    pappl_devmetrics_t *metrics
);</pre>
<p>This function returns a copy of the device metrics data, which includes the number, length (in bytes), and duration (in milliseconds) of read, status, and write requests for the current session. This information is normally used for performance measurement and optimization during development of a printer application. It can also be useful diagnostic information.</p> <h3>papplDeviceGetStatus</h3>
<p>Get the printer status bits.</p>

<pre>pappl_preason_t  papplDeviceGetStatus (
    pappl_device_t *device
);</pre>
<p>This function returns the current printer status bits, as applicable to the current device.</p>
<p>The status bits for USB devices come from the original Centronics parallel printer &quot;standard&quot; which was later formally standardized in IEEE 1284-1984 and the USB Device Class Definition for Printing Devices. Some vendor extensions are also supported.</p>
<p>The status bits for network devices come from the hrPrinterDetectedErrorState property that is defined in the SNMP Printer MIB v2 (RFC 3805).</p>
<p>This function returns a <i>pappl_preason_t</i> bitfield which can be passed to the <i>papplPrinterSetReasons</i> function. Use the <i>PAPPL_PREASON_DEVICE_STATUS</i> value as the value of the &quot;remove&quot; argument.</p>
<dl> 
<dt>5</dt> 
<dd>Note: This function can block for several seconds while getting the status</dd> 
<dt>5</dt> 
<dd>information.</dd>
</dl> <h3>papplDeviceGetSupplies</h3>
<p>Get the current printer supplies.</p>

<pre>int  papplDeviceGetSupplies (
    pappl_device_t *device,
    int max_supplies,
    pappl_supply_t *supplies
);</pre>
<p>This function returns the number, type, and level of current printer supply levels, as applicable to the current device.</p>
<p>The supply levels for network devices come from the prtSupplyTable and prtMarkerColorantTable properties that are defined in the SNMP Printer MIB v2 (RFC 3805).</p>
<p>The supply levels for other devices are not standardized and must be queried using other methods.</p>
<dl> 
<dt>5</dt> 
<dd>Note: This function can block for several seconds while getting the supply</dd> 
<dt>5</dt> 
<dd>information.</dd>
</dl> <h3>papplDeviceIsSupported</h3>
<p>Determine whether a given URI is supported.</p>

<pre>bool  papplDeviceIsSupported (
    const char *uri
);</pre>
<p>This function determines whether a given URI or URI scheme is supported as a device.</p> <h3>papplDeviceList</h3>
<p>List available devices.</p>

<pre>bool  papplDeviceList (
    pappl_devtype_t types,
    pappl_device_cb_t cb,
    void *data,
    pappl_deverror_cb_t err_cb,
    void *err_data
);</pre>
<p>This function lists the available devices, calling the &quot;cb&quot; function once per device that is discovered/listed. The callback function receives the device URI, IEEE-1284 device ID (if any), and &quot;data&quot; pointer, and returns <b>true</b> to stop listing devices and <b>false</b> to continue.</p>
<p>The &quot;types&quot; argument determines which devices are listed, for example <b>PAPPL_DEVTYPE_ALL</b> will list all types of devices while <b>PAPPL_DEVTYPE_USB</b> only lists USB printers.</p>
<p>Any errors are reported using the supplied &quot;err_cb&quot; function. If you specify <b>NULL</b> for this argument, errors are sent to <b>stderr</b>.</p>
<dl> 
<dt>5</dt> 
<dd>Note: This function will block (not return) until each of the device URI</dd> 
<dt>5</dt> 
<dd>schemes has reported all of the devices <i>or</i> the supplied callback function</dd> 
<dt>5</dt> 
<dd>returns <b>true</b>.</dd>
</dl> <h3>papplDeviceOpen</h3>
<p>Open a connection to a device.</p>

<pre>pappl_device_t * papplDeviceOpen (
    const char *device_uri,
    const char *name,
    pappl_deverror_cb_t err_cb,
    void *err_data
);</pre>
<p>This function opens a connection to the specified device URI. The &quot;name&quot; argument provides textual context for the connection and is usually the name (title) of the print job.</p>
<p>Any errors are reported using the supplied &quot;err_cb&quot; function. If you specify <b>NULL</b> for this argument, errors are sent to <b>stderr</b>.</p> <h3>papplDeviceParseID</h3>
<p>Parse an IEEE-1284 device ID string.</p>

<pre>int  papplDeviceParseID (
    const char *device_id,
    cups_option_t **pairs
);</pre>
<p>This function parses an IEEE-1284 device ID string and returns an array of key/value pairs as a <b>cups_option_t</b> array. The returned array must be freed using the <b>cupsFreeOptions</b> function.</p> <h3>papplDevicePrintf</h3>
<p>Write a formatted string.</p>

<pre>ssize_t  papplDevicePrintf (
    pappl_device_t *device,
    const char *format,
    ...
);</pre>
<p>This function buffers a formatted string that will be sent to the device. The &quot;format&quot; argument accepts all <b>printf</b> format specifiers and behaves identically to that function.</p>
<p>Call the <i>papplDeviceFlush</i> function to ensure that the formatted string is immediately sent to the device.</p> <h3>papplDevicePuts</h3>
<p>Write a literal string.</p>

<pre>ssize_t  papplDevicePuts (
    pappl_device_t *device,
    const char *s
);</pre>
<p>This function buffers a literal string that will be sent to the device. Call the <i>papplDeviceFlush</i> function to ensure that the literal string is immediately sent to the device.</p> <h3>papplDeviceRead</h3>
<p>Read from a device.</p>

<pre>ssize_t  papplDeviceRead (
    pappl_device_t *device,
    void *buffer,
    size_t bytes
);</pre>
<p>This function reads data from the device. Depending on the device, this function may block indefinitely.</p> <h3>papplDeviceRemoveScheme</h3>
<p>Remove the named device URI scheme.</p>

<pre>void papplDeviceRemoveScheme (
    const char *scheme
);</pre>
<p>This function removes support for the named device URI scheme. Use only when you want to disable a URI scheme for security or functional reasons, for example to disable the &quot;file&quot; URI scheme.</p> <h3>papplDeviceRemoveTypes</h3>
<p>Remove device URI schemes of the specified types.</p>

<pre>void papplDeviceRemoveTypes (
    pappl_devtype_t types
);</pre>
<p>This function removes device URI schemes of the specified types. Use only when you want to disable URI schemes for security or functional reasons, for example to disable all network URI schemes.</p> <h3>papplDeviceSetData</h3>
<p>Set device-specific data.</p>

<pre>void papplDeviceSetData (
    pappl_device_t *device,
    void *data
);</pre>
<p>This function sets any device-specific data needed to communicate with the device. It is normally only called from the open callback that was registered for the device URI scheme.</p> <h3>papplDeviceWrite</h3>
<p>Write to a device.</p>

<pre>ssize_t  papplDeviceWrite (
    pappl_device_t *device,
    const void *buffer,
    size_t bytes
);</pre>
<p>This function buffers data that will be sent to the device. Call the <i>papplDeviceFlush</i> function to ensure that the data is immediately sent to the device.</p> <h2>STRUCTURES</h2> <h3>pappl_devmetrics_s</h3>
<p>Device metrics</p>

<pre>struct pappl_devmetrics_s
{
  size_t read_bytes;
  size_t read_msecs;
  size_t read_requests;
  size_t status_msecs;
  size_t status_requests;
  size_t write_bytes;
  size_t write_msecs;
  size_t write_requests;
};</pre> <h2>TYPES</h2> <h3>pappl_devclose_cb_t</h3>
<p>Device close callback</p>

<pre>typedef void (*pappl_devclose_cb_t)(pappl_device_t *device);</pre> <h3>pappl_deverror_cb_t</h3>
<p>Device error callback</p>

<pre>typedef void (*pappl_deverror_cb_t)(const char *message, void *err_data);</pre> <h3>pappl_device_cb_t</h3>
<p>Device callback - return <b>true</b> to stop, <b>false</b> to continue</p>

<pre>typedef bool (*pappl_device_cb_t)(const char *device_info, const char *device_uri, const char *device_id, void *data);</pre> <h3>pappl_devid_cb_t</h3>
<p>Device ID callback</p>

<pre>typedef char * (*pappl_devid_cb_t)(pappl_device_t *device, char *buffer, size_t bufsize);</pre> <h3>pappl_devlist_cb_t</h3>
<p>Device list callback</p>

<pre>typedef bool (*pappl_devlist_cb_t)(pappl_device_cb_t cb, void *data, pappl_deverror_cb_t err_cb, void *err_data);</pre> <h3>pappl_devmetrics_t</h3>
<p>Device metrics</p>

<pre>typedef struct pappl_devmetrics_s pappl_devmetrics_t;</pre> <h3>pappl_devopen_cb_t</h3>
<p>Device open callback</p>

<pre>typedef bool (*pappl_devopen_cb_t)(pappl_device_t *device, const char *device_uri, const char *name);</pre> <h3>pappl_devread_cb_t</h3>
<p>Device read callback</p>

<pre>typedef ssize_t (*pappl_devread_cb_t)(pappl_device_t *device, void *buffer, size_t bytes);</pre> <h3>pappl_devstatus_cb_t</h3>
<p>Device status callback</p>

<pre>typedef pappl_preason_t (*pappl_devstatus_cb_t)(pappl_device_t *device);</pre> <h3>pappl_devsupplies_cb_t</h3>
<p>Device supplies callback</p>

<pre>typedef int (*pappl_devsupplies_cb_t)(pappl_device_t *device, int max_supplies, pappl_supply_t *supplies);</pre> <h3>pappl_devtype_t</h3>
<p>Device type bitfield</p>

<pre>typedef unsigned pappl_devtype_t;</pre> <h3>pappl_devwrite_cb_t</h3>
<p>Device write callback</p>

<pre>typedef ssize_t (*pappl_devwrite_cb_t)(pappl_device_t *device, const void *buffer, size_t bytes);</pre> <h2>SEE ALSO</h2>
<p><b>pappl</b>(1), <b>pappl-client</b>(3), <b>pappl-device</b>(3), <b>pappl-job</b>(3), <b>pappl-log</b>(3), <b>pappl-mainline</b>(3), <b>pappl-makeresheader</b>(1), <b>pappl-printer</b>(3), <b>pappl-resource</b>(3), <b>pappl-system</b>(3), https://www.msweet.org/pappl</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2019-2022 by Michael R Sweet.</p>
<p><b>PAPPL</b> is licensed under the Apache License Version 2.0 with an (optional) exception to allow linking against GPL2/LGPL2 software (like older versions of CUPS), so it can be used <i>freely</i> in any project you'd like. See the files &quot;LICENSE&quot; and &quot;NOTICE&quot; in the source distribution for more information.</p>
