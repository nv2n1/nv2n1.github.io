---
title: "llvm-install-name-tool(1)"
name: "llvm-install-name-tool"
section: "1"
letter: "l"
url: "/docs/linux/man/1-llvm-install-name-tool/"
description: "llvm-install-name-tool – LLVM tool for manipulating install-names and rpaths"
---

<p>llvm-install-name-tool – LLVM tool for manipulating install-names and rpaths</p> <h2>SYNOPSIS</h2>
<pre><code>llvm-install-name-tool [options] input</code></pre><h2>DESCRIPTION</h2>
<p><b>llvm-install-name-tool</b> is a tool to manipulate dynamic shared library install names and rpaths listed in a Mach-O binary.</p>
<p>For most scenarios, it works as a drop-in replacement for Apple’s <b>install_name_tool</b>.</p> <h2>OPTIONS</h2>
<p>At least one of the following options are required, and some options can be combined with other options. Options <b>-add_rpath</b>, <b>-delete_rpath</b>, and <b>-rpath</b> can be combined in an invocation only if they do not share the same <i>&lt;rpath&gt;</i> value.</p> <dl> 
<dt><b>-add_rpath &lt;rpath&gt;</b></dt> 
<dd>Add an rpath named <b>&lt;rpath&gt;</b> to the specified binary. Can be specified multiple times to add multiple rpaths. Throws an error if <b>&lt;rpath&gt;</b> is already listed in the binary.</dd>
</dl><dl> 
<dt><b>-change &lt;old_install_name&gt; &lt;new_install_name&gt;</b></dt> 
<dd>Change an install name <b>&lt;old_install_name&gt;</b> to <b>&lt;new_install_name&gt;</b> in the specified binary. Can be specified multiple times to change multiple dependent shared library install names. Option is ignored if <b>&lt;old_install_name&gt;</b> is not listed in the specified binary.</dd>
</dl><dl> 
<dt><b>-delete_rpath &lt;rpath&gt;</b></dt> 
<dd>Delete an rpath named <b>&lt;rpath&gt;</b> from the specified binary. Can be specified multiple times to delete multiple rpaths. Throws an error if <b>&lt;rpath&gt;</b> is not listed in the binary.</dd>
</dl><dl> 
<dt><b>-delete_all_rpaths</b></dt> 
<dd>Deletes all rpaths from the binary.</dd>
</dl><dl> 
<dt><b>--help, -h</b></dt> 
<dd>Print a summary of command line options.</dd>
</dl><dl> 
<dt><b>-id &lt;name&gt;</b></dt> 
<dd>Change shared library’s identification name under LC_ID_DYLIB to <b>&lt;name&gt;</b> in the specified binary. If specified multiple times, only the last <b>-id</b> option is selected. Option is ignored if the specified Mach-O binary is not a dynamic shared library.</dd>
</dl><dl> 
<dt><b>-rpath &lt;old_rpath&gt; &lt;new_rpath&gt;</b></dt> 
<dd>Change an rpath named <b>&lt;old_rpath&gt;</b> to <b>&lt;new_rpath&gt;</b> in the specified binary. Can be specified multiple times to change multiple rpaths. Throws an error if <b>&lt;old_rpath&gt;</b> is not listed in the binary or <b>&lt;new_rpath&gt;</b> is already listed in the binary.</dd>
</dl><dl> 
<dt><b>--version, -V</b></dt> 
<dd>Display the version of the <b>llvm-install-name-tool</b> executable.</dd>
</dl><h2>EXIT STATUS</h2>
<p><b>llvm-install-name-tool</b> exits with a non-zero exit code if there is an error. Otherwise, it exits with code 0.</p> <h2>BUGS</h2>
<p>To report bugs, please visit &lt;&lt;https://github.com/llvm/llvm-project/labels/tools:llvm-objcopy/strip/&gt;&gt;.</p> <h2>SEE ALSO</h2>
<p><b>llvm-objcopy(1) &lt;llvm-objcopy.html&gt;</b></p> <h2>Author</h2>
<p>Maintained by the LLVM Team (https://llvm.org/).</p> <h2>Copyright</h2>
<p>2003-2026, LLVM Project</p>
