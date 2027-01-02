---
title: "TPMLIB_SetDebugPrefix(3)"
name: "tpmlib_setdebugprefix"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tpmlib_setdebugprefix/"
description: "TPMLIB_SetDebugFD – Set the file descriptor to send the debug output to"
---

<p>TPMLIB_SetDebugFD – Set the file descriptor to send the debug output to</p>
<p>TPMLIB_SetDebugLevel - Set the debugging level</p>
<p>TPMLIB_SetDebugPrefix - Set the prefix for each debugging line</p> <h2>LIBRARY</h2>
<p>TPM library (libtpms, -ltpms)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libtpms/tpm_library.h&gt;
uint32_t TPMLIB_SetDebugFD(int fd);
uint32_t TPMLIB_SetDebugLevel(unsigned int level);
uint32_t TPMLIB_SetDebugPrefix(const char *prefix);</code></pre><h2>DESCRIPTION</h2>
<p><b>TPMLIB_SetDebugFD()</b> allows to set the file descriptor to send the debug output to.</p>
<p><b>TPMLIB_SetDebugLevel()</b> allows to set the debug level. Only debug levels greater than 1 will produce output. The indentation level of a line will determine whether it is printed. Lines with 0 indentation will be printed at debug level 1, 1 space of indentation at debug level 2 and so on.</p>
<p><b>TPMLIB_SetDebugPrefix()</b> allows to set a prefix that is to be printed in front of every line of debugging output. The prefix can be used for further indentation.</p>
