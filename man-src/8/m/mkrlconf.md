---
title: "mkrlconf(8)"
name: "mkrlconf"
section: "8"
letter: "m"
url: "/docs/linux/man/8-mkrlconf/"
description: "mkrlconf – Create a Linux kernel configuration file for rEFInd"
---

<p>any later version</p><h2>NAME</h2>
<p>mkrlconf - Create a Linux kernel configuration file for rEFInd</p> <h2>SYNOPSIS</h2>
<pre><code>mkrlconf [ --force ]</code></pre><h2>DESCRIPTION</h2>
<p>To boot a Linux kernel directly, rEFInd must normally pass system-specific parameters to help the kernel locate its initial RAM disk (initrd) file, the installation's root filesystem, and so on. rEFInd stores this information in a file called <i>refind_linux.conf</i>, which is stored in the same directory as the kernel(s) to which it applies. The <i>mkrlconf</i> script creates this configuration file in <i>/boot</i>, using the current boot options (from <i>/proc/cmdline</i>) to populate <i>/boot/refind_linux.conf</i> with boot options that are probably (but not certainly) correct.</p>
<p>The file created in this way has three lines, which correspond to three entries on the rEFInd suboptions menu. The first entry boots using the options found in <i>/proc/cmdline</i>. The second entry boots using the same options as the first, but with <b>single</b> added. The third entry boots with minimal options of <b>ro root={CURRENT_ROOT_DEVICE}</b>, where <b>{CURRENT_ROOT_DEVICE}</b> identifies the current root (<i>/</i>) filesystem. Users may manually edit the <i>refind_linux.conf</i> file to suit their needs, of course.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--force</b></dt> 
<dd>Ordinarily, if <i>mkrlconf</i> finds an existing <i>/boot/refind_linux.conf</i> file, it refuses to replace it. The <b>--force</b> option causes <i>mkrlconf</i> to replace the existing file in favor of one it generates.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Primary author: Roderick W. Smith (rodsmith@rodsbooks.com)</p>
 <h2>SEE ALSO</h2>
<p><b>mvrefind</b>(8), <b>refind-install</b>(8), <b>refind-sb-healthcheck</b>(8).</p>
<p><i>https://www.rodsbooks.com/refind/</i></p>
 <h2>AVAILABILITY</h2>
<p>The <b>mkrlconf</b> command is part of the <i>rEFInd</i> package and is available from Roderick W. Smith.</p>
