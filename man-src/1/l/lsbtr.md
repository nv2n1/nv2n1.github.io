---
title: "lsbtr(1)"
name: "lsbtr"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lsbtr/"
description: "lsbtr – list btrfs subvolumes"
---

<p>lsbtr – list btrfs subvolumes</p> <h2>SYNOPSIS</h2>
<pre><code>lsbtr [-h|--help] [--version]
      [-l|--long] [-u|--uuid] [-1|--single-column] [--raw]
      [--format &lt;output-format&gt;]
      [-v|--verbose]
      [-c|--config &lt;file&gt;]
      [--override &lt;config_option&gt;=&lt;value&gt;]
      [[--] &lt;path&gt;|&lt;url&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p>List btrfs subvolumes and their mount points visible by the file system below <i>&lt;path&gt;</i>.</p>
<p><b>lsbtr</b> is part of <b>btrbk</b> (basically a shortcut for &quot;btrbk ls&quot;), and takes some global configuration options from btrbk.conf(5) if present.</p>
<p><b>lsbtr</b> requires <i>root privileges</i> to run correctly. Alternatively, consider using &quot;btrfs-progs-sudo&quot; or &quot;btrfs-progs-btrbk&quot; backends, both of which allows you to run lsbtr as a regular user. Refer to configuration option <i>backend</i> in btrbk.conf(5) for more details.</p> <h2>OPTIONS</h2>
<p>-h, --help</p>
<p>Prints the synopsis and a list of the commands.</p>
<p>--version</p>
<p>Prints the btrbk version.</p>
<p>-l, --long</p>
<p>Print output in long table format (additionally print subvolume path).</p>
<p>-u, --uuid</p>
<p>Print UUID table (parent/received relations).</p>
<p>-1, --single-column</p>
<p>Print path column only (delimited by newline).</p>
<p>--raw</p>
<p>Print space-separated key=&quot;value&quot; pairs (machine readable).</p>
<p>--format table|long|raw|col:[h:]&lt;columns&gt;</p>
<p>Print output in specified format. If set to &quot;raw&quot;, prints space-separated key=&quot;value&quot; pairs (machine readable).</p><p>If set to &quot;col:&quot;, prints only the &lt;columns&gt; specified (comma-separated list). Header lines are ommitted if the &quot;h:&quot; modifier is present. Columns prefixed with &quot;-&quot; are collapsed if empty. Columns postfixed with &quot;:RALIGN&quot; are right-aligned.</p> <p>-v, --verbose</p>
<p>Increase the level of verbosity.</p>
<p>-c, --config &lt;file&gt;</p>
<p>Read the configuration from &lt;file&gt;.</p>
<p>--override &lt;config_option&gt;=&lt;value&gt;</p>
<p>Override a configuration option &lt;config_option&gt; with &lt;value&gt;.</p> <h2>FILES</h2>
<p>/etc/btrbk.conf, /etc/btrbk/btrbk.conf</p>
<p>Default configuration file. The file format and configuration options are described in <b>btrbk.conf</b>(5).</p> <h2>EXIT STATUS</h2>
<p><b>lsbtr</b> returns the following error codes:</p>
<p>0</p>
<p>No problems occurred.</p>
<p>1</p>
<p>Generic error code.</p>
<p>2</p>
<p>Parse error: when parsing command-line options or configuration file.</p>
<p>255</p>
<p>Script error.</p> <h2>AVAILABILITY</h2>
<p>Please refer to the btrbk project page <b></b><b></b><i></i><b> &lt;https://digint.ch/btrbk/&gt;</b><i></i> <i>for further details.</i></p> <h2>SEE ALSO</h2>
<p><b>btrbk</b>(1), <b>btrbk.conf</b>(5), <b><a href="/docs/linux/man/8-btrfs/">btrfs</a></b>(8)</p> <h2>AUTHOR</h2>
<p>Axel Burri <i></i> &lt;axel@tty0.ch&gt;</p>
