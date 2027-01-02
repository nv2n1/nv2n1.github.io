---
title: "fapolicyd.trust(5)"
name: "fapolicyd-trust"
section: "5"
letter: "f"
url: "/docs/linux/man/5-fapolicyd-trust/"
description: "fapolicyd.trust – fapolicyd's file of trust"
---

<p>fapolicyd.trust – fapolicyd's file of trust</p> <h2>DESCRIPTION</h2>
<p>The file <i>/etc/fapolicyd/fapolicyd.trust</i> contains list of trusted files/binaries for the application whitelisting daemon. You may add comments to the file by starting the line with a '#' character. Each non-comment line contains a full path, size in bytes, and a valid SHA256 hash. Version 3 trust files write paths without escaping and find the size and hash by splitting at the final two spaces. A path may therefore contain spaces. The <b>fapolicyd-cli --file</b> commands receive ordinary shell arguments; quote a path containing a space in the shell, for example <b>fapolicyd-cli --file add &quot;/tmp/first last/&quot;</b>. In a version 3 trust file, <b>%20</b> is a literal percent sign followed by <b>20</b>, not a space.</p>
<p>The size field is an unsigned 64-bit byte count written in decimal. This fixed representation is intentionally independent of the native C <b>off_t</b> and <b>size_t</b> types, so trust records retain the same syntax on 32-bit and 64-bit builds. A record whose size cannot be represented by the native file-size type used for a filesystem comparison is rejected.</p>
<p>Version 2 trust files are accepted for compatibility and use their legacy percent escaping, including <b>%20</b> for a space. Newly rewritten trust files use version 3, so do not use version-2 percent escapes in new entries.</p>
<p>The directory <i>/etc/fapolicyd/trust.d</i> can be used to store multiple trust files. This way a privileged user can split the trust database into multiple files and manage them separately through <b>fapolicyd-cli</b>. Functionally, the fapolicy daemon will behave the same way as if the whole trust database has been defined inside <b>fapolicyd.trust</b> file. Syntax and semantics of trust files inside <b>trust.d</b> directory are the same as for <b>fapolicyd.trust</b> file (described above). Trust files can either be created manually inside <b>trust.d</b> directory or via <b>fapolicyd-cli</b> (the latter option is recommended).</p>
 <h2>EXAMPLE</h2>
<pre>[root@Desktop ~]# cat /etc/fapolicyd/fapolicyd.trust
/home/user/my-ls 157984 61a9960bf7d255a85811f4afcac51067b8f2e4c75e21cf4f2af95319d4ed1b87
/home/user/my-ls2 5555 61a9960bf7d255a85811f4afcac51067b8f2e4c75e21cf4f2af95319d4ed1b87
</pre>
 <h2>FILES</h2>
<p><b>/etc/fapolicyd/fapolicyd.trust</b> - list of trusted files/binaries</p>
 <h2>SEE ALSO</h2>
<p><b>fapolicyd</b>(8), <b>fapolicyd-cli</b>(8) <b>fapolicy.rules</b>(5) and <b>fapolicy.conf</b>(5).</p>
 <h2>AUTHOR</h2>
<p>Radovan Sroka</p>
