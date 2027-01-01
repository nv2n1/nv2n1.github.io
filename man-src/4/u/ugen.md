---
title: "ugen(4)"
name: "ugen"
section: "4"
letter: "u"
url: "/docs/linux/man/4-ugen/"
description: "ugen – USB generic device support"
---

<p><code>ugen</code> – USB generic device support</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>ugen</code></td> <td>is integrated into the usb(4) kernel module.</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>ugen</code> driver provides support for all USB devices that do not have a special driver. It supports access to all parts of the device, but not in a way that is as convenient as a special purpose driver.</p>
<p>There can be up to 127 USB devices connected to a USB bus. Each USB device can have up to 16 endpoints. Each of these endpoints will communicate in one of four different modes: control, isochronous, bulk, or interrupt. Each of the endpoints will have a different device node. The four least significant bits in the minor device number determine which endpoint the device accesses, and the rest of the bits determine which USB device.</p>
<p>If an endpoint address is used both for input and output, the device can be opened for both read or write.</p>
<p>To find out which endpoints exist, there are a series of <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) operations on the control endpoint that return the USB descriptors of the device, configurations, interfaces, and endpoints.</p>
<p>The control transfer mode can only happen on the control endpoint which is always endpoint 0. The control endpoint accepts a request and may respond with an answer to such a request. Control requests are issued by <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) calls.</p>
<p>The bulk transfer mode can be in or out depending on the endpoint. To perform I/O on a bulk endpoint <a href="/docs/linux/man/2-read/">read</a>(2) and <a href="/docs/linux/man/2-write/">write</a>(2) should be used. All I/O operations on a bulk endpoint are unbuffered.</p>
<p>The interrupt transfer mode can be in or out depending on the endpoint. To perform I/O on an interrupt endpoint <a href="/docs/linux/man/2-read/">read</a>(2) and <a href="/docs/linux/man/2-write/">write</a>(2) should be used. A moderate amount of buffering is done by the driver.</p>
<p>All endpoints handle the following <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) calls:</p>
<dl> 
<dt><code>USB_SET_SHORT_XFER</code> (<var>int</var>)</dt> 
<dd>Allow short read transfer. Normally a transfer from the device which is shorter than the request specified is reported as an error.</dd> 
<dt><code>USB_SET_TIMEOUT</code> (<var>int</var>)</dt> 
<dd>Set the timeout on the device operations The time is specified in milliseconds. The value 0 is used to indicate that there is no timeout.</dd>
</dl>
<p>The control endpoint (endpoint 0) handles the following <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) calls:</p>
<dl> 
<dt><code>USB_GET_CONFIG</code> (<var>int</var>)</dt> 
<dd>Get the device configuration number.</dd> 
<dt><code>USB_SET_CONFIG</code> (<var>int</var>)</dt> 
<dd>Set the device into the given configuration number. <p>This operation can only be performed when the control endpoint is the sole open endpoint.</p> </dd> 
<dt><code>USB_GET_ALTINTERFACE</code> (<var>struct usb_alt_interface</var>)</dt> 
<dd>Get the alternative setting number for the interface with the given index. The <var>uai_config_index</var> is ignored in this call. <pre>struct usb_alt_interface {
	int	uai_config_index;
	int	uai_interface_index;
	int	uai_alt_no;
};</pre> </dd> 
<dt><code>USB_SET_ALTINTERFACE</code> (<var>struct usb_alt_interface</var>)</dt> 
<dd>Set the alternative setting to the given number in the interface with the given index. The <var>uai_config_index</var> is ignored in this call. <p>This operation can only be performed when no endpoints for the interface are open.</p> </dd> 
<dt><code>USB_GET_NO_ALT</code> (<var>struct usb_alt_interface</var>)</dt> 
<dd>Return the number of different alternate settings in the <var>uai_alt_no</var> field.</dd> 
<dt><code>USB_GET_DEVICE_DESC</code> (<var>usb_device_descriptor_t</var>)</dt> 
<dd>Return the device descriptor.</dd> 
<dt><code>USB_GET_CONFIG_DESC</code> (<var>struct usb_config_desc</var>)</dt> 
<dd>Return the descriptor for the configuration with the given index. For convenience, the current configuration can be specified by <code>USB_CURRENT_CONFIG_INDEX</code>. <pre>struct usb_config_desc {
	int	ucd_config_index;
	usb_config_descriptor_t ucd_desc;
};</pre> </dd> 
<dt><code>USB_GET_INTERFACE_DESC</code> (<var>struct usb_interface_desc</var>)</dt> 
<dd>Return the interface descriptor for an interface specified by its configuration index, interface index, and alternative index. For convenience, the current alternative can be specified by <code>USB_CURRENT_ALT_INDEX</code>. <pre>struct usb_interface_desc {
	int	uid_config_index;
	int	uid_interface_index;
	int	uid_alt_index;
	usb_interface_descriptor_t uid_desc;
};</pre> </dd> 
<dt><code>USB_GET_ENDPOINT_DESC</code> (<var>struct usb_endpoint_desc</var>)</dt> 
<dd>Return the endpoint descriptor for the endpoint specified by its configuration index, interface index, alternative index, and endpoint index. <pre>struct usb_endpoint_desc {
	int	ued_config_index;
	int	ued_interface_index;
	int	ued_alt_index;
	int	ued_endpoint_index;
	usb_endpoint_descriptor_t ued_desc;
};</pre> </dd> 
<dt><code>USB_GET_FULL_DESC</code> (<var>struct usb_full_desc</var>)</dt> 
<dd>Return all the descriptors for the given configuration. <pre>struct usb_full_desc {
	int	ufd_config_index;
	u_int	ufd_size;
	u_char	*ufd_data;
};</pre> The <var>ufd_data</var> field should point to a memory area of the size given in the <var>ufd_size</var> field. The proper size can be determined by first issuing a <code>USB_GET_CONFIG_DESC</code> and inspecting the <var>wTotalLength</var> field.</dd> 
<dt><code>USB_GET_STRING_DESC</code> (<var>struct usb_string_desc</var>)</dt> 
<dd>Get a string descriptor for the given language ID and string index. <pre>struct usb_string_desc {
	int	usd_string_index;
	int	usd_language_id;
	usb_string_descriptor_t usd_desc;
};</pre> </dd> 
<dt><code>USB_DO_REQUEST</code> (<var>struct usb_ctl_request</var>)</dt> 
<dd>Send a USB request to the device on the control endpoint. Any data sent to/from the device is located at <var>ucr_data</var>. The size of the transferred data is determined from the <var>ucr_request</var>. The <var>ucr_addr</var> field is ignored in this call. The <var>ucr_flags</var> field can be used to flag that the request is allowed to be shorter than the requested size, and <var>ucr_actlen</var> will contain the actual size on completion. <pre>struct usb_ctl_request {
	int	ucr_addr;
	usb_device_request_t ucr_request;
	void	*ucr_data;
	int	ucr_flags;
#define USBD_SHORT_XFER_OK	0x04	/* allow short reads */
	int	ucr_actlen;		/* actual length transferred */
};</pre> This is a dangerous operation in that it can perform arbitrary operations on the device. Some of the most dangerous (e.g., changing the device address) are not allowed.</dd> 
<dt><code>USB_GET_DEVICEINFO</code> (<var>struct usb_device_info</var>)</dt> 
<dd>Get an information summary for the device. This call will not issue any USB transactions.</dd>
</dl>
<p>Note that there are two different ways of addressing configurations, interfaces, alternatives, and endpoints: by index or by number. The index is the ordinal number (starting from 0) of the descriptor as presented by the device. The number is the respective number of the entity as found in its descriptor. Enumeration of descriptors uses the index, getting and setting typically uses numbers.</p>
<p>Example: all endpoints (except the control endpoint) for the current configuration can be found by iterating the <var>interface_index</var> from 0 to <var>config_desc-&gt;bNumInterface</var>-1 and for each of these, iterating the <var>endpoint_index</var> from 0 to <var>interface_desc-&gt;bNumEndpoints</var>. The <var>config_index</var> should be set to <code>USB_CURRENT_CONFIG_INDEX</code> and <var>alt_index</var> should be set to <code>USB_CURRENT_ALT_INDEX</code>.</p> <h2>SYSCTL VARIABLES</h2>
<p>The following variables are available as both <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variables and loader(8) tunables:</p>
<dl> 
<dt><var>hw.usb.ugen.debug</var></dt> 
<dd>Debug output level, where 0 is debugging disabled and larger values increase debug message verbosity. Default is 0.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/dev/ugen<var>N</var>.<var>E</var></dt> 
<dd>Endpoint <var>E</var> of device <var>N</var>.</dd>
</dl> <h2>SEE ALSO</h2>
<p>usb(4)</p> <h2>HISTORY</h2>
<p>The <code>ugen</code> driver appeared in NetBSD 1.4.</p>
