---
title: "efidev(4)"
name: "efidev"
section: "4"
letter: "e"
url: "/docs/linux/man/4-efidev/"
description: "efidev, efirtc – user-mode access to UEFI runtime services"
---

<p><code>efidev</code>, <code>efirtc</code> – user-mode access to UEFI runtime services</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>options EFIRT</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>efirt_load="YES"</code></pre><p>The driver may be disabled by setting the loader(8) tunable efi.rt.disabled to “1”.</p><h2>DESCRIPTION</h2>
<p>The <code>efidev</code> device provides user-mode access to UEFI runtime services. <code>efidev</code> also includes a driver to provide a time-of-day clock using the UEFI real time clock (RTC). However, the RTC may not always be available, based on the UEFI firmware. If the RTC is not available, it will not be registered as a time-of-day clock and the time related ioctls below will not be functional.</p>
<p><code>efidev</code> provides the following ioctls defined in <code>&lt;sys/efiio.h&gt;</code> with supplemental structures and constants defined in <code>&lt;sys/efi.h&gt;</code>:</p>
<dl> 
<dt><code>EFIIOC_GET_TABLE</code> (<var>struct efi_get_table_ioc</var>)</dt> 
<dd>Get a table by uuid from the UEFI system table. <pre>struct efi_get_table_ioc {
	struct uuid uuid;
	void *ptr;
};</pre> </dd> 
<dt><code>EFIIOC_GET_TIME</code> (<var>struct efi_tm</var>)</dt> 
<dd>Get the time from the RTC, if the RTC is available. The <var>struct efi_tm</var> passed is populated with the current time, unless an error occurs. <pre>struct efi_tm {
	uint16_t	tm_year;
	uint8_t		tm_mon
	uint8_t		tm_mday
	uint8_t		tm_hour;
	uint8_t		tm_min;
	uint8_t		tm_sec;
	uint8_t		 __pad1;
	uint32_t	tm_nsec;
	int16_t		tm_tz;
	uint8_t		tm_dst;
	uint8_t		__pad2;
};</pre> </dd> 
<dt><code>EFIIOC_SET_TIME</code> (<var>struct efi_tm</var>)</dt> 
<dd>Sets the time stored by the RTC, if the RTC is available.</dd> 
<dt><code>EFIIOC_VAR_GET</code> (<var>struct efi_var_ioc</var>)</dt> 
<dd>Gets data from the variable described by the vendor and name fields of the <var>struct efi_var_ioc</var> into the <var>data</var> field. <code>EFIIOC_VAR_GET</code> (<var>struct efi_var_ioc</var>) will also populate the <var>attrib</var> field. <pre>struct efi_var_ioc {
	efi_char	*name;
	size_t		 namesize;
	struct uuid	 vendor;
	uint32_t	 attrib;
	void		*data;
	size_t		 datasize;
};</pre> </dd> 
<dt><code>EFIIOC_VAR_NEXT</code> (<var>struct efi_var_ioc</var>)</dt> 
<dd>Used for enumerating all UEFI variables. The initial call should use an empty string for the name attribute. Subsequent calls should supply the vendor uuid and name of the last variable returned.</dd> 
<dt><code>EFIIOC_VAR_SET</code> (<var>struct efi_var_ioc</var>)</dt> 
<dd>Sets data and attributes for the variable described by the name and vendor in the <var>struct efi_var_ioc</var>.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/dev/efi</dt> <dd style="width: auto;"> </dd>
</dl> <h2>SEE ALSO</h2>
<p>efivar(3), efirt(9)</p> <h2>HISTORY</h2>
<p>A <code>efidev</code> device first appeared in FreeBSD 11.1.</p> <h2>BUGS</h2>
<p><code>efidev</code> is currently only available on amd64 and arm64.</p>
