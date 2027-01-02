---
title: "ukibootimg(1)"
name: "ukibootimg"
section: "1"
letter: "u"
url: "/docs/linux/man/1-ukibootimg/"
description: "ukibootimg – build, inspect and verify UKIBoot slot images"
---

<p>ukibootimg – build, inspect and verify UKIBoot slot images</p> <h2>SYNOPSIS</h2>
<pre><code>ukibootimg [OPTIONS] COMMAND [...]</code></pre><h2>DESCRIPTION</h2>
<p><b>ukibootimg</b> extracts and inspects the Unified Kernel Image (UKI) sections stored in UKIBoot partitions. It can read directly from a GPT disk image or from individual slot partition files, list and extract the PE sections of a UKI, print status information about the active slot, and verify the Authenticode signature of a UKI against a trusted certificate.</p> <h2>INPUT MODES</h2>
<p>At least one input source must be given. The <b>--image</b> mode and the individual <b>--bootctl</b>/<b>--boot-a</b>/<b>--boot-b</b> modes are mutually exclusive.</p>
<dl> 
<dt><b>--image</b><i> PATH</i></dt> 
<dd>Read from a GPT disk image, locating the slot and control partitions automatically.</dd> 
<dt><b>--bootctl</b><i> PATH</i></dt> 
<dd>Path to the ukibootctl partition or file, used to determine the active slot.</dd> 
<dt><b>--boot-a</b><i> PATH</i></dt> 
<dd>Path to the <b>ukiboot_a</b> partition or file.</dd> 
<dt><b>--boot-b</b><i> PATH</i></dt> 
<dd>Path to the <b>ukiboot_b</b> partition or file.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--output-dir</b><i> DIR</i></dt> 
<dd>Directory to write extracted sections to. Default: the current directory.</dd> 
<dt><b>--slot</b><i> a|b</i></dt> 
<dd>Force selection of slot A or B instead of using the active slot.</dd> 
<dt><b>--cert</b><i> PATH</i></dt> 
<dd>Trusted certificate, in PEM format, used for signature verification.</dd> 
<dt><b>--verify</b></dt> 
<dd>Verify the UKI signature before extracting.</dd> 
<dt><b>--verbose</b></dt> 
<dd>Show verbose output.</dd> 
<dt><b>--help</b></dt> 
<dd>Show a brief help message and exit.</dd> 
<dt><b>--version</b></dt> 
<dd>Show the program version and exit.</dd>
</dl> <h2>COMMANDS</h2>
<dl> 
<dt><b>extract </b><i>[</i><b>SECTION</b><i>...]</i></dt> 
<dd>Extract the named PE sections to the output directory. If no section is specified, all sections are extracted.</dd> 
<dt><b>list</b></dt> 
<dd>List the PE sections of the UKI together with their offsets and sizes.</dd> 
<dt><b>status</b></dt> 
<dd>Print the active slot, the OS name and version, the kernel version, the kernel command line, and the offset and size of the kernel and initrd.</dd> 
<dt><b>verify</b></dt> 
<dd>Verify the Authenticode signature of the UKI against the trusted certificate given with <b>--cert</b>.</dd>
</dl> <h2>EXIT STATUS</h2>
<p><b>ukibootimg</b> exits 0 on success and non-zero on failure.</p> <h2>SEE ALSO</h2>
<p><b>ukibootctl</b>(1)</p> <h2>AUTHOR</h2>
<p>UKIBoot was written by Alexander Larsson &lt;alexl@redhat.com&gt;.</p>
<p>This manual page was written by Christopher Obbard &lt;obbardc@debian.org&gt; for the Debian GNU/Linux project.</p>
