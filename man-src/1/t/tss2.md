---
title: "tss2(1)"
name: "tss2"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tss2/"
description: "tss2 – A single small executable that combines the various tpm2-tools much like a BusyBox that provides a fairly complete environment for any small or embedded system."
---

<p>tss2 – A single small executable that combines the various tpm2-tools much like a BusyBox that provides a fairly complete environment for any small or embedded system.</p> <h2>SYNOPSIS</h2>
<pre><code>tss2 [OPTIONS] [ARGUMENTS]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>tss2</b> command.</p>
<p>This manual page was written for the Debian distribution because the original program does not have a manual page.</p>
<p><b>tss2</b> - To ease installation of tpm2-tools in initrd or embedded systems where size-optimization and limited resources are important, it is convenient to have a single executable that can dispatch the various TSS2 functionalities specified by the argument which is one of the available tool names.</p>
<p>The options and arguments that follow are either the common options or those specific to the tool name.</p>
<p>It is important to note that individual tools with prefix tss2_ can still be invoked, however, they are now soft-linked to this tpm2 executable. And so unlike BusyBox, full functionality of the individual tools is available in the executable. For example: <b>tss2_getrandom</b>(1) can alternatively be specified as tss2 getrandom.</p> <h2>BUGS</h2>
<p>The upstreams BTS can be found at <b>https://github.com/tpm2-software/tpm2.0-tools/issues</b>.</p> <h2>SEE ALSO</h2>
<p><b>tss2_authorizepolicy</b>(1), <b>tss2_changeauth</b>(1), <b>tss2_createkey</b>(1), <b>tss2_createnv</b>(1), <b>tss2_createseal</b>(1), <b>tss2_decrypt</b>(1), <b>tss2_delete</b>(1), <b>tss2_encrypt</b>(1), <b>tss2_exportkey</b>(1), <b>tss2_exportpolicy</b>(1), <b>tss2_getappdata</b>(1), <b>tss2_getcertificate</b>(1), <b>tss2_getdescription</b>(1), <b>tss2_getinfo</b>(1), <b>tss2_getplatformcertificates</b>(1), <b>tss2_getrandom</b>(1), <b>tss2_gettpm2object</b>(1), <b>tss2_gettpmblobs</b>(1), <b>tss2_import</b>(1), <b>tss2_list</b>(1), <b>tss2_nvextend</b>(1), <b>tss2_nvincrement</b>(1), <b>tss2_nvread</b>(1), <b>tss2_nvsetbits</b>(1), <b>tss2_nvwrite</b>(1), <b>tss2_pcrextend</b>(1), <b>tss2_pcrread</b>(1), <b>tss2_provision</b>(1), <b>tss2_quote</b>(1), <b>tss2_setappdata</b>(1), <b>tss2_setcertificate</b>(1), <b>tss2_setdescription</b>(1), <b>tss2_sign</b>(1), <b>tss2_unseal</b>(1), <b>tss2_verifyquote</b>(1), <b>tss2_verifysignature</b>(1), <b>tss2_writeauthorizenv</b>(1)</p> <h2>AUTHOR</h2>
<p><b>Ying-Chun Liu</b> &lt;paulliu@debian.org&gt;</p>
<p>Wrote this manpage for the Debian system.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2022 Ying-Chun Liu (PaulLiu) <br/>
</p>
<p>This manual page was written for the Debian system (and may be used by others).</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 3 or (at your option) any later version published by the Free Software Foundation.</p>
<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL-3.</p>
