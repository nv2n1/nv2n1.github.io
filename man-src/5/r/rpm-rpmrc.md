---
title: "rpm-rpmrc(5)"
name: "rpm-rpmrc"
section: "5"
letter: "r"
url: "/docs/linux/man/5-rpm-rpmrc/"
description: "rpm-rpmrc – rpm platform compatibility configuration"
---

<p><b>rpm-rpmrc</b> - rpm platform compatibility configuration</p> <h2>SYNOPSIS</h2>
<p>VARIABLE: {ARCH|OS}: VALUE ...</p><p>VARIABLE: ARCH VALUE</p><h2>FILES</h2>
<p><i>/usr/lib/rpm/rpmrc</i> <br/> <i>/usr/lib/rpm/&lt;vendor&gt;/rpmrc</i> <br/> <i>/etc/rpmrc</i> <br/> <i>~/.config/rpm/rpmrc</i></p> <h2>DESCRIPTION</h2>
<p>The low-level machine architecture and OS configuration in <b>rpm</b> is managed via a set of rpmrc files as defined by the <i>rpmrc path</i>. Most users never need to look at, much less touch these files.</p>
<p>Each file in the colon separated <i>rpmrc path</i> is read sequentially by <b>rpm</b> for configuration information. Tildes will be expanded to the value of the environment variable <b>HOME</b>. The first file in the path must exist, others are considered optional.</p>
<p>If a value is defined multiple times, the last entry wins. The default <i>rpmrc path</i> uses this to achieve the following hierarchy of platform configuration:</p>
<dl> 
<dt>1.</dt> 
<dd>Generic <b>rpm</b> factory defaults</dd> 
<dt>2.</dt> 
<dd>Vendor (distribution) specific configuration</dd> 
<dt>3.</dt> 
<dd>Host specific configuration</dd> 
<dt>4.</dt> 
<dd>User specific configuration</dd>
</dl>
<p>In older rpm versions the path of per-user rpmrc was <i>~/.rpmrc</i>. This is still processed if it exists and the new configuration directory does not exist.</p> <h2>CONFIGURATION</h2>
<p><i>ARCH</i> and <i>OS</i> relate to <b><a href="/docs/linux/man/2-uname/">uname</a></b>(2) machine and operating system information, but are not 1:1 equivalent. The following directives are supported in the rpmrc files:</p>
<p><b>arch_canon</b> <i>ARCH</i>: <i>CANON_ARCH</i> <i>ARCH_NUM</i></p>
<p>Names and numbers of known architectures to alias different spellings to a canonical one. <i>CANON_ARCH</i> is what the <i>ARCH</i> entries in other rpmrc directives refer to.</p><p>The number is not used for any calculations by <b>rpm</b> but must be present for historical reasons.</p> <p><b>arch_compat</b>: <i>ARCH</i>: <i>COMPAT_ARCH</i> ...</p>
<p>Declare compatibility between machine architectures, ie. <i>ARCH</i> machines can install packages for <i>COMPAT_ARCH</i> architecture.</p>
<p><b>archcolor</b>: <i>ARCH</i> <i>COLOR</i></p>
<p>Declare the &quot;color&quot; of <i>ARCH</i>. The color relates to the word length aka bitness of the architecture:</p><ul> <li><b>0</b> means none (noarch packages and similar)</li> <li><b>1</b> means 32-bit</li> <li><b>2</b> means 64-bit</li>
</ul> <p><b>buildarch_compat</b>: <i>ARCH</i>: <i>COMPAT_ARCH</i> ...</p>
<p>Declare compatibility between build architectures targets, ie. <i>ARCH</i> machines can produce <i>COMPAT_ARCH</i> binaries.</p>
<p><b>buildarchtranslate</b>: <i>ARCH</i>: <i>TRANSLATE_ARCH</i></p>
<p>Automatically translate detected host architecture <i>ARCH</i> to <i>TRANSLATE_ARCH</i> when building packages. This is used to map sub-architectures to a main one, for example when building on a <b>x86_64_v2</b> host we typically want the generated package to be of the main <b>x86_64</b> architecture.</p>
<p><b>optflags</b>: <i>ARCH</i> <i>OPTFLAGS</i></p>
<p>Compiler flags to use when building packages for <i>ARCH</i> architecture. The <i>OPTFLAGS</i> value is available as <b>%{optflags}</b> macro in spec files.</p>
<p><b>os_canon</b>: <i>OS</i>: <i>CANON_OS</i> <i>OS_NUM</i></p>
<p>Names and numbers of known operating systems to alias different spellings to a canonical one. <i>CANON_OS</i> is what the <i>OS</i> entries in other rpmrc directives refer to.</p><p>The number is not used for any calculations by <b>rpm</b> but must be present for historical reasons.</p> <p><b>os_compat</b>: <i>OS</i>: <i>COMPAT_OS</i> ...</p>
<p>Declare compatibility between operating systems, ie. <i>OS</i> machine can install packages for <i>COMPAT_OS</i> operating system.</p> <h2>ENVIRONMENT</h2>
<p>If <b>XDG_CONFIG_HOME</b> environment variable is set, it replaces <i>~/.config</i> in the <i>rpmrc path</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-rpm/">rpm</a></b>(8), <b>rpm-common</b>(8), <b>rpm-config</b>(5), <b>rpm-macros</b>(7)</p>
