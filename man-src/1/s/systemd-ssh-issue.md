---
title: "systemd-ssh-issue(1)"
name: "systemd-ssh-issue"
section: "1"
letter: "s"
url: "/docs/linux/man/1-systemd-ssh-issue/"
description: "systemd-ssh-issue – Generator for SSH login prompt drop-ins"
---

<p>systemd-ssh-issue – Generator for SSH login prompt drop-ins</p> <h2>SYNOPSIS</h2>
<p>/usr/lib/systemd/systemd-ssh-issue [OPTIONS...] make-vsock</p><p>/usr/lib/systemd/systemd-ssh-issue [OPTIONS...] rm-vsock</p><h2>DESCRIPTION</h2>
<p><b>systemd-ssh-issue</b> is a small tool that generates (when called with <b>make-vsock</b>) and removes (when called with <b>rm-vsock</b>) a /run/issue.d/50-ssh-vsock.issue drop-in file in case <b>AF_VSOCK</b> support is available in the kernel and the VM environment. The file contains brief information about how to contact the local system via SSH-over-<b>AF_VSOCK</b>, in particular it reports the system's <b>AF_VSOCK</b> CID. The file is typically read and displayed by <b><a href="/docs/linux/man/8-agetty/">agetty</a></b>(8) on console or serial login prompts.</p>
<p>This tool is automatically used by <b>systemd-ssh-generator</b>(8) in the <b>AF_VSOCK</b> socket units it generates.</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><b>--issue-path=</b></p>
<p>Changes the path to the issue file to write to/remove. If not specified, defaults to /run/issue.d/50-ssh-vsock.issue. If specified as empty string or &quot;-&quot; writes the issue file contents to standard output.</p><p>Added in version 258.</p> <p><b>-h</b>, <b>--help</b></p>
<p>Print a short help text and exit.</p>
<p><b>--version</b></p>
<p>Print a short version string and exit.</p> <h2>EXIT STATUS</h2>
<p>On success, 0 is returned, a non-zero failure code otherwise.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>systemd-ssh-generator</b>(8), <b><a href="/docs/linux/man/7-vsock/">vsock</a></b>(7), <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1), <b><a href="/docs/linux/man/8-sshd/">sshd</a></b>(8), <b><a href="/docs/linux/man/8-agetty/">agetty</a></b>(8)</p>
