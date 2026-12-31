---

title: "fwupdtool(1)"
name: "fwupdtool"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fwupdtool/"
description: "fwupdtool – standalone firmware update utility"
---

<p><b>fwupdtool</b> - standalone firmware update utility</p> <h2>SYNOPSIS</h2>
<pre><code>fwupdtool [CMD]</code></pre><h2>DESCRIPTION</h2>
<p>This tool allows an administrator to use fwupd plugins directly without using the daemon process, which may be faster or easier to use when creating or debugging specific plugins. For most end-users, <b>fwupdmgr</b> is a more suitable program to use in almost all cases.</p>
<p>Additionally <b>fwupdtool</b> can be used to convert firmware from various different formats, or to modify the images contained inside the container firmware file. For example, you can convert DFU or Intel HEX firmware into the vendor-specific format.</p> <h2>OPTIONS</h2>
<p>The fwupdtool command takes various options depending on the action. Run <b>fwupdtool --help</b> for the full list. Note that some runtimes failures can be ignored using <b>--force</b>.</p> <h2>EXIT STATUS</h2>
<p>Commands that successfully execute will return “0”, with generic failure as “1”.</p>
<p>There are also several other exit codes used: A return code of “2” is used for commands that have no actions but were successfully executed, and “3” is used when a resource was not found.</p> <h2>BUGS</h2>
<p>See GitHub Issues: &lt;https://github.com/fwupd/fwupd/issues&gt;</p> <h2>SEE ALSO</h2>
<p>&lt;<a href="/docs/linux/man/1-fwupdmgr/">fwupdmgr</a>(1)&gt; &lt;fwupd.conf(5)&gt;</p>
