---
title: "mtp_libusb-glue.h(3)"
name: "mtp_libusb-glue-h"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mtp_libusb-glue-h/"
description: "libmtp –"
---

<p>libmtp –</p> <h2>SYNOPSIS</h2>
<pre><code>#include 'ptp.h'
#include 'libmtp.h'
#include 'device-flags.h'</code></pre><h3>Data Structures</h3><p>struct _PTP_USB</p><h3>Macros</h3><pre><code>#define LIBMTP_USB_DEBUG(format, args...)
#define LIBMTP_USB_DATA(buffer, length, base)
#define FLAG_BROKEN_MTPGETOBJPROPLIST_ALL(a)
#define FLAG_UNLOAD_DRIVER(a)
#define FLAG_BROKEN_MTPGETOBJPROPLIST(a)
#define FLAG_NO_ZERO_READS(a)
#define FLAG_IRIVER_OGG_ALZHEIMER(a)
#define FLAG_ONLY_7BIT_FILENAMES(a)
#define FLAG_NO_RELEASE_INTERFACE(a)
#define FLAG_IGNORE_HEADER_ERRORS(a)
#define FLAG_BROKEN_SET_OBJECT_PROPLIST(a)
#define FLAG_OGG_IS_UNKNOWN(a)
#define FLAG_BROKEN_SET_SAMPLE_DIMENSIONS(a)
#define FLAG_ALWAYS_PROBE_DESCRIPTOR(a)
#define FLAG_PLAYLIST_SPL_V1(a)
#define FLAG_PLAYLIST_SPL_V2(a)
#define FLAG_PLAYLIST_SPL(a)
#define FLAG_CANNOT_HANDLE_DATEMODIFIED(a)
#define FLAG_BROKEN_SEND_OBJECT_PROPLIST(a)
#define FLAG_BROKEN_BATTERY_LEVEL(a)
#define FLAG_FLAC_IS_UNKNOWN(a)
#define FLAG_UNIQUE_FILENAMES(a)
#define FLAG_SWITCH_MODE_BLACKBERRY(a)
#define FLAG_LONG_TIMEOUT(a)
#define FLAG_FORCE_RESET_ON_CLOSE(a)
#define PTP_CD_RC_CONNECTED 0
#define PTP_CD_RC_NO_DEVICES 1
#define PTP_CD_RC_ERROR_CONNECTING 2</code></pre><h3>Typedefs</h3><pre><code>typedef struct _PTP_USB PTP_USB</code></pre><h3>Functions</h3><pre><code>void dump_usbinfo (PTP_USB *ptp_usb)
const char * get_playlist_extension (PTP_USB *ptp_usb)
void close_device (PTP_USB *ptp_usb, PTPParams *params)
LIBMTP_error_number_t configure_usb_device (LIBMTP_raw_device_t *device, PTPParams *params, void **usbinfo)
void set_usb_device_timeout (PTP_USB *ptp_usb, int timeout)
void get_usb_device_timeout (PTP_USB *ptp_usb, int *timeout)
int guess_usb_speed (PTP_USB *ptp_usb)</code></pre><h2>Detailed Description</h2>
<p>Low-level USB interface glue towards libusb.</p>

<p>Copyright (C) 2005-2007 Richard A. Low richard@wentnet.com Copyright (C) 2005-2012 Linus Walleij triad@df.lth.se Copyright (C) 2006-2011 Marcus Meissner Copyright (C) 2007 Ted Bullock Copyright (C) 2008 Chris Bagwell chris@cnpbagwell.com</p>

<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>

<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>

<p>You should have received a copy of the GNU Lesser General Public License along with this library; if not, write to the Free Software Foundation, Inc., 59 Temple Place - Suite 330, Boston, MA 02111-1307, USA.</p>

<p>Created by Richard Low on 24/12/2005. Modified by Linus Walleij</p> <h2>Macro Definition Documentation</h2> <h3>#define FLAG_ALWAYS_PROBE_DESCRIPTOR( a)</h3>
<p><b>Value:</b></p>
<pre>  ((a)-&gt;rawdevice.device_entry.device_flags &amp; DEVICE_FLAG_ALWAYS_PROBE_DESCRIPTOR)</pre>

 <h3>#define FLAG_BROKEN_BATTERY_LEVEL( a)</h3>
<p><b>Value:</b></p>
<pre>  ((a)-&gt;rawdevice.device_entry.device_flags &amp; DEVICE_FLAG_BROKEN_BATTERY_LEVEL)</pre>

 <h3>#define FLAG_BROKEN_MTPGETOBJPROPLIST( a)</h3>
<p><b>Value:</b></p>
<pre>  ((a)-&gt;rawdevice.device_entry.device_flags &amp; DEVICE_FLAG_BROKEN_MTPGETOBJPROPLIST)</pre>

 <h3>#define FLAG_BROKEN_MTPGETOBJPROPLIST_ALL( a)</h3>
<p><b>Value:</b></p>
<pre>  ((a)-&gt;rawdevice.device_entry.device_flags &amp; DEVICE_FLAG_BROKEN_MTPGETOBJPROPLIST_ALL)</pre>

 <h3>#define FLAG_BROKEN_SEND_OBJECT_PROPLIST( a)</h3>
<p><b>Value:</b></p>
<pre>  ((a)-&gt;rawdevice.device_entry.device_flags &amp; DEVICE_FLAG_BROKEN_SEND_OBJECT_PROPLIST)</pre>

 <h3>#define FLAG_BROKEN_SET_OBJECT_PROPLIST( a)</h3>
<p><b>Value:</b></p>
<pre>  ((a)-&gt;rawdevice.device_entry.device_flags &amp; DEVICE_FLAG_BROKEN_SET_OBJECT_PROPLIST)</pre>

 <h3>#define FLAG_BROKEN_SET_SAMPLE_DIMENSIONS( a)</h3>
<p><b>Value:</b></p>
<pre>  ((a)-&gt;rawdevice.device_entry.device_flags &amp; DEVICE_FLAG_BROKEN_SET_SAMPLE_DIMENSIONS)</pre>

 <h3>#define FLAG_CANNOT_HANDLE_DATEMODIFIED( a)</h3>
<p><b>Value:</b></p>
<pre>  ((a)-&gt;rawdevice.device_entry.device_flags &amp; DEVICE_FLAG_CANNOT_HANDLE_DATEMODIFIED)</pre>

 <h3>#define FLAG_FLAC_IS_UNKNOWN( a)</h3>
<p><b>Value:</b></p>
<pre>  ((a)-&gt;rawdevice.device_entry.device_flags &amp; DEVICE_FLAG_FLAC_IS_UNKNOWN)</pre>

 <h3>#define FLAG_FORCE_RESET_ON_CLOSE( a)</h3>
<p><b>Value:</b></p>
<pre>  ((a)-&gt;rawdevice.device_entry.device_flags &amp; DEVICE_FLAG_FORCE_RESET_ON_CLOSE)</pre>

 <h3>#define FLAG_IGNORE_HEADER_ERRORS( a)</h3>
<p><b>Value:</b></p>
<pre>  ((a)-&gt;rawdevice.device_entry.device_flags &amp; DEVICE_FLAG_IGNORE_HEADER_ERRORS)</pre>

 <h3>#define FLAG_IRIVER_OGG_ALZHEIMER( a)</h3>
<p><b>Value:</b></p>
<pre>  ((a)-&gt;rawdevice.device_entry.device_flags &amp; DEVICE_FLAG_IRIVER_OGG_ALZHEIMER)</pre>

 <h3>#define FLAG_LONG_TIMEOUT( a)</h3>
<p><b>Value:</b></p>
<pre>  ((a)-&gt;rawdevice.device_entry.device_flags &amp; DEVICE_FLAG_LONG_TIMEOUT)</pre>

 <h3>#define FLAG_NO_RELEASE_INTERFACE( a)</h3>
<p><b>Value:</b></p>
<pre>  ((a)-&gt;rawdevice.device_entry.device_flags &amp; DEVICE_FLAG_NO_RELEASE_INTERFACE)</pre>

 <h3>#define FLAG_NO_ZERO_READS( a)</h3>
<p><b>Value:</b></p>
<pre>  ((a)-&gt;rawdevice.device_entry.device_flags &amp; DEVICE_FLAG_NO_ZERO_READS)</pre>

 <h3>#define FLAG_OGG_IS_UNKNOWN( a)</h3>
<p><b>Value:</b></p>
<pre>  ((a)-&gt;rawdevice.device_entry.device_flags &amp; DEVICE_FLAG_OGG_IS_UNKNOWN)</pre>

 <h3>#define FLAG_ONLY_7BIT_FILENAMES( a)</h3>
<p><b>Value:</b></p>
<pre>  ((a)-&gt;rawdevice.device_entry.device_flags &amp; DEVICE_FLAG_ONLY_7BIT_FILENAMES)</pre>

 <h3>#define FLAG_PLAYLIST_SPL( a)</h3>
<p><b>Value:</b></p>
<pre>  ((a)-&gt;rawdevice.device_entry.device_flags &amp; (DEVICE_FLAG_PLAYLIST_SPL_V1 | DEVICE_FLAG_PLAYLIST_SPL_V2))</pre>

 <h3>#define FLAG_PLAYLIST_SPL_V1( a)</h3>
<p><b>Value:</b></p>
<pre>  ((a)-&gt;rawdevice.device_entry.device_flags &amp; DEVICE_FLAG_PLAYLIST_SPL_V1)</pre>

 <h3>#define FLAG_PLAYLIST_SPL_V2( a)</h3>
<p><b>Value:</b></p>
<pre>  ((a)-&gt;rawdevice.device_entry.device_flags &amp; DEVICE_FLAG_PLAYLIST_SPL_V2)</pre>

 <h3>#define FLAG_SWITCH_MODE_BLACKBERRY( a)</h3>
<p><b>Value:</b></p>
<pre>  ((a)-&gt;rawdevice.device_entry.device_flags &amp; DEVICE_FLAG_SWITCH_MODE_BLACKBERRY)</pre>

 <h3>#define FLAG_UNIQUE_FILENAMES( a)</h3>
<p><b>Value:</b></p>
<pre>  ((a)-&gt;rawdevice.device_entry.device_flags &amp; DEVICE_FLAG_UNIQUE_FILENAMES)</pre>

 <h3>#define FLAG_UNLOAD_DRIVER( a)</h3>
<p><b>Value:</b></p>
<pre>  ((a)-&gt;rawdevice.device_entry.device_flags &amp; DEVICE_FLAG_UNLOAD_DRIVER)</pre>

 <h3>#define LIBMTP_USB_DATA( buffer, length, base)</h3>
<p><b>Value:</b></p>
<pre>  do { \
    if ((LIBMTP_debug &amp; LIBMTP_DEBUG_DATA) != 0) \
      data_dump_ascii (stdout, buffer, length, base); \
  } while (0)</pre>

 <h3>#define LIBMTP_USB_DEBUG( format, args...)</h3>
<p><b>Value:</b></p>
<pre>  do { \
    if ((LIBMTP_debug &amp; LIBMTP_DEBUG_USB) != 0) \
      fprintf(stdout, &quot;LIBMTP %s[%d]: &quot; format, __FUNCTION__, __LINE__, ##args); \
  } while (0)</pre>

<p>Debug macro</p> <h2>Typedef Documentation</h2> <h3>typedef struct <b>_PTP_USB</b> <b>PTP_USB</b></h3>
<p>Internal USB struct.</p> <h2>Function Documentation</h2> <h3><b>LIBMTP_error_number_t</b> configure_usb_device (<b>LIBMTP_raw_device_t</b> * device, PTPParams * params, void ** usbinfo)</h3>
<p>This function assigns params and usbinfo given a raw device as input.</p>
<p><b>Parameters</b></p>
<p><i>device</i> the device to be assigned.
<br/>
<i>params</i> current session parameters for this device.
<br/>
<i>usbinfo</i> a pointer to the new usbinfo.</p>
<p><b>Returns</b></p>
<p>an error code.</p>
<p>References <b>LIBMTP_raw_device_struct::device_entry</b>, <b>LIBMTP_device_entry_struct::product_id</b>, <b>_PTP_USB::rawdevice</b>, and <b>LIBMTP_device_entry_struct::vendor_id</b>.</p> <h3>void dump_usbinfo (<b>PTP_USB</b> * ptp_usb)</h3>
<p>This routine just dumps out low-level USB information about the current device.</p>
<p><b>Parameters</b></p>
<p><i>ptp_usb</i> the USB device to get information from.</p>
<p>References <b>LIBMTP_raw_device_struct::bus_location</b>, <b>LIBMTP_raw_device_struct::device_entry</b>, <b>LIBMTP_device_entry_struct::device_flags</b>, <b>LIBMTP_raw_device_struct::devnum</b>, <b>LIBMTP_device_entry_struct::product</b>, <b>LIBMTP_device_entry_struct::product_id</b>, <b>_PTP_USB::rawdevice</b>, <b>LIBMTP_device_entry_struct::vendor</b>, and <b>LIBMTP_device_entry_struct::vendor_id</b>.</p> <h3>const char * get_playlist_extension (<b>PTP_USB</b> * ptp_usb)</h3>
<p>Retrieve the appropriate playlist extension for this device. Rather hacky at the moment. This is probably desired by the managing software, but when creating lists on the device itself you notice certain preferences.</p>
<p><b>Parameters</b></p>
<p><i>ptp_usb</i> the USB device to get suggestion for.</p>
<p><b>Returns</b></p>
<p>the suggested playlist extension.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for libmtp from the source code.</p>
