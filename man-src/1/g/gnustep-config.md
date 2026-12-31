---

title: "gnustep-config(1)"
name: "gnustep-config"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gnustep-config/"
description: "gnustep-config – prints information about the current gnustep installation."
---

<p>gnustep-config – prints information about the current gnustep installation.</p> <h2>SYNOPSIS</h2>
<pre><code>gnustep-config [ --variable=variable |--objc-flags|--objc-libs|--base-libs|--gui-libs ]</code></pre><h2>DESCRIPTION</h2>
<p><b>gnustep-config</b> can print information about the currently installed GNUstep system. Output is generated dynamically based on environment variables such as GNUSTEP_CONFIG_FILE and GNUSTEP_MAKEFILES, though default values for these are generated when the tool is configured/installed. Output is primarily the locations in which various GNUstep resources are installed, but also provide flags used to build different types of GNUstep project.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--variable=</b><i>variable</i></dt> 
<dd>prints the value of the specified variable. Possible variables are:</dd>
</dl> <p>GNUSTEP_MAKEFILES</p>
<p>GNUSTEP_USER_DIR</p>
<p>GNUSTEP_USER_DEFAULTS_DIR</p>
<p>GNUSTEP_HOST</p>
<p>GNUSTEP_HOST_CPU</p>
<p>GNUSTEP_HOST_VENDOR</p>
<p>GNUSTEP_HOST_OS</p>
<p>GNUSTEP_IS_FLATTENED</p>
<p>GNUSTEP_xxx_APPS</p>
<p>GNUSTEP_xxx_TOOLS</p>
<p>GNUSTEP_xxx_LIBRARY</p>
<p>GNUSTEP_xxx_HEADERS</p>
<p>GNUSTEP_xxx_LIBRARIES</p>
<p>GNUSTEP_xxx_DOC</p>
<p>GNUSTEP_xxx_DOC_MAN</p>
<p>GNUSTEP_xxx_DOC_INFO</p>
<p>where 'xxx' could be any of 'SYSTEM', 'NETWORK', 'LOCAL' and 'USER'.</p>

<dl> 
<dt><b>--objc-flags</b></dt> 
<dd>prints all the flags required to compile an ObjC file  </dd> 
<dt><b>--objc-libs</b></dt> 
<dd>prints all the flags required to link a pure ObjC program (no foundation/gui)  </dd> 
<dt><b>--base-libs</b></dt> 
<dd>prints all the flags required to link a command-line ObjC program (no gui)  </dd> 
<dt><b>--gui-libs</b></dt> 
<dd>prints all the flags required to link a GUI ObjC program</dd>
</dl> <h2>BUGS</h2>
<p>None known</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/7-gnustep/">GNUstep</a>(7)</p> <h2>HISTORY</h2>
<p>Work on <b>gnustep-config</b> started in 2007 by Nicola Pero &lt;nicola.pero@meta-innovation.com&gt;</p> <h2>AUTHORS</h2>
<p>This man page was written by Dennis Leeuw &lt;dleeuw@made-it.com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2007 Free Software Foundation, Inc.</p>
<p>Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p>
