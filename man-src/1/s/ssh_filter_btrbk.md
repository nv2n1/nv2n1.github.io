---
title: "ssh_filter_btrbk(1)"
name: "ssh_filter_btrbk"
section: "1"
letter: "s"
url: "/docs/linux/man/1-ssh_filter_btrbk/"
description: "ssh_filter_btrbk – ssh command filter script for btrbk"
---

<p>ssh_filter_btrbk – ssh command filter script for btrbk</p> <h2>SYNOPSIS</h2>
<pre><code>ssh_filter_btrbk.sh [-s|--source] [-t|--target] [-d|--delete]
    [-i|--info] [--snapshot] [--send] [--receive]
    [-p|--restrict-path &lt;path&gt;] [-l|--log] [--sudo]</code></pre><h2>DESCRIPTION</h2>
<p><b>ssh_filter_btrbk.sh</b> restricts SSH commands to commands used by <i>btrbk</i>. It examines the SSH_ORIGINAL_COMMAND environment variable (set by sshd) and executes it only if it contains commands used by <i>btrbk</i>.</p>
<p>The accepted commands are specified by the &quot;--source&quot;, &quot;--target&quot;, &quot;--delete&quot; and &quot;--info&quot; options.</p>
<p>The following commands are always allowed:</p>

<p>•&quot;btrfs subvolume show&quot; (not affected by &quot;--restrict-path&quot;)</p>

<p>•&quot;btrfs subvolume list&quot; (not affected by &quot;--restrict-path&quot;)</p>

<p>•&quot;readlink&quot;</p>

<p>•&quot;test -d&quot; (only if &quot;compat busybox&quot; configuration option is set)</p>

<p>•&quot;cat /proc/self/mountinfo&quot;</p>

<p>•pipes through &quot;gzip&quot;, &quot;pigz&quot;, &quot;bzip2&quot;, &quot;pbzip2&quot;, &quot;bzip3&quot;, &quot;xz&quot;, &quot;lzop&quot;, &quot;lz4&quot;, &quot;zstd&quot; (stream_compress)</p>

<p>•pipes through &quot;mbuffer&quot; (stream_buffer, rate_limit)</p>
<p>Example line in /root/.ssh/authorized_keys on a backup target host:</p>
 <pre>command=&quot;ssh_filter_btrbk.sh --target --delete --restrict-path /mnt/btr_backup&quot;,restrict ssh-rsa AAAAB3NzaC1...hwumXFRQBL btrbk@example.org</pre> <h2>OPTIONS</h2>
<p>-s, --source</p>
<p>Allow commands for backup source: &quot;btrfs subvolume snapshot&quot;, &quot;btrfs send&quot;. Equivalent to &quot;--snapshot --send&quot;.</p>
<p>-t, --target</p>
<p>Allow commands for backup and archive target: &quot;btrfs receive&quot;, &quot;mkdir&quot;.</p>
<p>-d, --delete</p>
<p>Allow commands for subvolume deletion: &quot;btrfs subvolume delete&quot;. This is used for backup source if <i>snapshot_preserve_daily</i> is not set to “all”, and for backup targets if <i>target_preserve_daily</i> is not set to “all”.</p>
<p>-i, --info</p>
<p>Allow informative commands: &quot;btrfs subvolume find-new&quot;, &quot;btrfs filesystem usage&quot;. This is used by btrbk <i>info</i> and <i>diff</i> commands.</p>
<p>--snapshot</p>
<p>Allow btrfs snapshot command: &quot;btrfs subvolume snapshot&quot;.</p>
<p>--send</p>
<p>Allow btrfs send command: &quot;btrfs send&quot;.</p>
<p>--receive</p>
<p>Allow btrfs receive command: &quot;btrfs receive&quot;.</p>
<p>-p, --restrict-path &lt;path&gt;</p>
<p>Restrict commands to &lt;path&gt;. Note that &quot;btrfs subvolume show&quot;, &quot;btrfs subvolume list&quot; are NOT affected by this option.</p><p>It is not possible to restrict commands to exact subvolume names, as <a href="/docs/linux/man/8-btrfs-receive/">btrfs-receive</a>(8) takes a &lt;path&gt; as argument (directory, not including the subvolume file name to be created, this is encoded in the send-stream).</p> <p>-l, --log</p>
<p>Log ACCEPT and REJECT messages to the system log.</p>
<p>--sudo</p>
<p>Allow btrfs commands to be called via sudo. Enable this if you have &quot;backend btrfs-progs-sudo&quot; in your btrbk configuration file.</p> <h2>AVAILABILITY</h2>
<p>Please refer to the btrbk project page <b></b><b></b><i></i><b> &lt;https://digint.ch/btrbk/&gt;</b><i></i> <i>for further details.</i></p> <h2>SEE ALSO</h2>
<p><b>btrbk</b>(1), <b>btrbk.conf</b>(5), <b><a href="/docs/linux/man/8-btrfs/">btrfs</a></b>(8)</p> <h2>AUTHOR</h2>
<p>Axel Burri <i></i> &lt;axel@tty0.ch&gt;</p>
