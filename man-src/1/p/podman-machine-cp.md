---
title: "podman-machine-cp(1)"
name: "podman-machine-cp"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-machine-cp/"
description: "podman-machine-cp – Securely copy contents between the host and the virtual machine"
---

<p>podman-machine-cp – Securely copy contents between the host and the virtual machine</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman machine cp [options] src_path dest_path</code></pre><h2>DESCRIPTION</h2>
<p>Use secure copy (scp) to copy files or directories between the virtual machine and your host machine.</p>

<p><b>podman machine cp</b> does not support copying between two virtual machines, which would require two machines running simultaneously.</p>

<p>Additionally, <b>podman machine cp</b> will automatically do a recursive copy of files and directories.</p>
 <h2>OPTIONS</h2> <h3><b>--help</b></h3>
<p>Print usage statement.</p>
 <h3><b>--quiet</b>, <b>-q</b></h3>
<p>Suppress copy status output.</p>
 <h2>EXAMPLES</h2>
<p>Copy a file from your host to the running Podman Machine.</p>

<pre>$ podman machine cp ~/configuration.txt podman-machine-default:~/configuration.txt
...
Copy Successful
</pre>

<p>Copy a file from the running Podman Machine to your host.</p>

<pre>$ podman machine cp podman-machine-default:~/logs/log.txt ~/logs/podman-machine-default.txt
...
Copy Successful
</pre>

<p>Copy a directory from your host to the running Podman Machine.</p>

<pre>$ podman machine cp ~/.config podman-machine-default:~/.config
...
Copy Successful
</pre>

<p>Copy a directory from the running Podman Machine to your host.</p>

<pre>$ podman machine cp podman-machine-default:~/.config ~/podman-machine-default.config
...
Copy Successful
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-machine(1)</b></p>
 <h2>HISTORY</h2>
<p>February 2025, Originally compiled by Jake Correnti jcorrent@redhat.com ⟨mailto:jcorrent@redhat.com⟩</p>
