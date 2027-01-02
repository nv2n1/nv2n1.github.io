---
title: "kitten-remote-file(1)"
name: "kitten-remote-file"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kitten-remote-file/"
description: "kitten-remote-file – kitten Documentation"
---

<p>kitten-remote-file - kitten Documentation</p> <h2>Overview</h2>
<p><i>kitty</i> has the ability to easily <i>Edit</i>, <i>Open</i> or <i>Download</i> files from a computer into which you are SSHed. In your SSH session run:</p> 
<pre>ls --hyperlink=auto
</pre>
<p>Then hold down <b>Ctrl</b>+<b>Shift</b> and click the name of the file.</p> <p>Remote file actions (images not supported)</p><p><i>kitty</i> will ask you what you want to do with the remote file. You can choose to <i>Edit</i> it in which case kitty will download it and open it locally in your <b>EDITOR</b>. As you make changes to the file, they are automatically transferred to the remote computer. Note that this happens without needing to install <i>any</i> special software on the server, beyond <b>ls</b> that supports hyperlinks.</p>
<p><b>See also:</b></p> <p>See the edit-in-kitty command</p><p><b>See also:</b></p> <p>See the Transfer files kitten</p><p>Added in version 0.19.0.</p>

<p><b>Note:</b></p> <p>For best results, use this kitten with the ssh kitten. Otherwise, nested SSH sessions are not supported. The kitten will always try to copy remote files from the first SSH host. This is because, without the ssh kitten, there is no way for <i>kitty</i> to detect and follow a nested SSH session robustly. Use the Transfer files kitten for such situations.</p><p><b>Note:</b></p> <p>If you have not setup automatic password-less SSH access, and are not using the ssh kitten, then, when editing starts you will be asked to enter your password just once, thereafter the SSH connection will be re-used.</p><p>Similarly, you can choose to save the file to the local computer or download and open it in its default file handler.</p> <h2>Author</h2>
<p>Kovid Goyal</p> <h2>Copyright</h2>
<p>2026, Kovid Goyal</p>
