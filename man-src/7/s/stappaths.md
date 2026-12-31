---
title: "stappaths(7)"
name: "stappaths"
section: "7"
letter: "s"
url: "/docs/linux/man/7-stappaths/"
description: "stappaths – systemtap configurable file paths"
---

<p>stappaths – systemtap configurable file paths</p>

 <h2>DESCRIPTION</h2>
<p>This manual page was generated for systemtap 5.5. The following section will list the main paths in systemtap that are important to know and may be required to reference.</p>
<dl> 
<dt>/usr/share/systemtap/tapset/</dt> 
<dd>The directory for the standard probe-alias / function tapset library, unless overridden by the <i>SYSTEMTAP_TAPSET</i> environment variable or the <i>XDG_DATA_DIRS</i> environment variable. These are described in the <i>stapprobes</i>(3stap), <i>probe::*</i>(3stap), and <i>function::*</i>(3stap) manual pages.</dd> 
<dt>/usr/share/systemtap/runtime/</dt> 
<dd>The runtime sources, unless overridden by the <i>SYSTEMTAP_RUNTIME</i> environment variable.</dd> 
<dt>/usr/bin/staprun</dt> 
<dd>The auxiliary program supervising module loading, interaction, and unloading.</dd> 
<dt>/etc/stap-exporter</dt> 
<dd>The default directory to search for <b>*.stp</b> files, for exporting to HTTP.</dd> 
<dt>/usr/lib/systemtap/stapio</dt> 
<dd>The auxiliary program for module input and output handling.</dd> 
<dt>/usr/include/sys/sdt.h</dt> 
<dd>Location of the &lt;sys/sdt.h&gt; headers.</dd> 
<dt>Kernel debuginfo Path: /usr/lib/debug/lib/modules/$(uname -r)/</dt> 
<dd>The location of kernel debugging information when packaged into the <i>kernel-debuginfo</i> RPM, unless overridden by the <i>SYSTEMTAP_DEBUGINFO_PATH</i> environment variable. The default value for this variable is <i>+:.debug:/usr/lib/debug:build</i>. elfutils searches vmlinux in this path and it interprets the path as a base directory of which various subdirectories will be searched for finding debuginfo for the kernel, kernel modules, and user-space binaries. By default, systemtap will also look for vmlinux in these locations:  </dd>
</dl> <pre>/boot/vmlinux-`uname -r` 
/lib/modules/`uname -r`/vmlinux
/lib/modules/`uname -r`/vmlinux.debug
/lib/modules/`uname -r`/build/vmlinux
/lib/modules/`uname -r`/.debug/vmlinux.debug
/usr/lib/debug/lib/modules/`uname -r`/vmlinux.debug
/var/cache/abrt-di/usr/debug/lib/modules/`uname -r`/
/var/cache/abrt-di/usr/lib/debug/lib/modules/`uname -r`/vmlinux.debug</pre>
 <dl> 
 
<dd> <p>Corresponding source files are usually located under /usr/src/debug/. Further file information on user-space applications can be determined per-basis using rpm -ql &lt;package&gt;-debuginfo. For supported user-space applications information please visit the systemtap wiki.</p> <p>With elfutils version &gt;0.178, systemtap can automatically download debugging information from debuginfod servers. You can try it by setting an environment variable or two:</p> </dd>
</dl> <pre>export DEBUGINFOD_URLS=https://debuginfod.elfutils.org/
export DEBUGINFOD_PROGRESS=1</pre> 
<dl> 
<dt>$HOME/.systemtap</dt> 
<dd>Systemtap data directory for cached systemtap files, unless overridden by the <i>SYSTEMTAP_DIR</i> environment variable.</dd> 
<dt>/tmp/stapXXXXXX</dt> 
<dd>Temporary directory for systemtap files, including translated C code and kernel object.</dd> 
<dt>/lib/modules/VERSION/build</dt> 
<dd>The location of kernel module building infrastructure.</dd> 
<dt>/usr/share/doc/systemtap*/examples</dt> 
<dd>Examples with greater detail can be found here. Each example comes with a .txt or .meta file explaining what the example, sample or demo does and how it is ordinarily run. See also online at: <i>https://sourceware.org/systemtap/examples/</i></dd> 
<dt>$SYSTEMTAP_DIR/ssl/server</dt> 
<dd>User's server-side SSL certificate database. If SYSTEMTAP_DIR is not set, the default is $HOME/.systemtap.</dd> 
<dt>$SYSTEMTAP_DIR/ssl/client</dt> 
<dd>User's private client-side SSL certificate database. If SYSTEMTAP_DIR is not set, the default is $HOME/.systemtap.</dd> 
<dt>/etc/systemtap/ssl/client</dt> 
<dd>Global client-side SSL certificate database.</dd> 
<dt>/etc/systemtap/staprun/</dt> 
<dd><i>staprun</i>'s trusted signer certificate database.</dd> 
<dt>/etc/sysconfig/stap-server</dt> 
<dd>stap-server service global configuration file.</dd> 
<dt>/etc/sysconfig/stap-exporter</dt> 
<dd>stap-exporter service global configuration file.</dd> 
<dt>/var/run/stap-server/</dt> 
<dd>stap-server service default location of status files for running servers.</dd> 
<dt>/var/log/stap-server/log</dt> 
<dd>stap-server service default log file.  </dd>
</dl> <h2>SEE ALSO</h2>
<pre><i>stapprobes</i>(3stap),
<i>staprun</i>(8),
<i>stapvars</i>(3stap),
<i>stapex</i>(3stap),
<i>stap-server</i>(8),
<i>awk</i>(1),
<i>gdb</i>(1)
<i>http://sourceware.org/elfutils/Debuginfod.html</i>
</pre> <h2>BUGS</h2>
<p>Use the Bugzilla link of the project web page or our mailing list. <b>http://sourceware.org/systemtap/</b>,<b>&lt;systemtap@sourceware.org&gt;</b>.</p>
