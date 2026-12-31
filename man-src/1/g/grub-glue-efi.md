---

title: "grub-glue-efi(1)"
name: "grub-glue-efi"
section: "1"
letter: "g"
url: "/docs/linux/man/1-grub-glue-efi/"
description: "grub-glue-efi – generate a fat binary for EFI"
---

<p>grub-glue-efi – generate a fat binary for EFI</p> <h2>SYNOPSIS</h2>
<pre><code>grub-glue-efi [OPTION...] [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>grub-glue-efi processes ia32 and amd64 EFI images and glues them according to Apple format.</p>
<p>Glue 32-bit and 64-bit binary into Apple universal one.</p>
<dl> 
<dt><b>-3</b>, <b>--input32</b>=<i>FILE</i></dt> 
<dd>set input filename for 32-bit part.</dd> 
<dt><b>-6</b>, <b>--input64</b>=<i>FILE</i></dt> 
<dd>set input filename for 64-bit part.</dd> 
<dt><b>-o</b>, <b>--output</b>=<i>FILE</i></dt> 
<dd>set output filename. Default is STDOUT</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>print verbose messages.</dd> 
<dt>-?, <b>--help</b></dt> 
<dd>give this help list</dd> 
<dt><b>--usage</b></dt> 
<dd>give a short usage message</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>print program version</dd>
</dl>
<p>Mandatory or optional arguments to long options are also mandatory or optional for any corresponding short options.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-grub@gnu.org&gt;.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>grub-glue-efi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>grub-glue-efi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info grub-glue-efi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
