---

title: "lxc-top(1)"
name: "lxc-top"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lxc-top/"
description: "lxc-top – monitor container statistics"
---

<p>lxc-top – monitor container statistics</p> <h2>SYNOPSIS</h2>
<pre><code>lxc-top
[--help] [--delay delay] [--sort sortby] [--reverse]</code></pre><h2>DESCRIPTION</h2>
<p><b>lxc-top</b> displays container statistics. The output is updated every <i>delay</i> seconds, and is ordered according to the <i>sortby</i> value given. <b>lxc-top</b> will display as many containers as can fit in your terminal. Press 'q' to quit. Press one of the sort key letters to sort by that statistic. Pressing a sort key letter a second time reverses the sort order.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d, --delay </b><i>delay</i></dt> 
<dd>Amount of time in seconds to delay between screen updates. The default is 3 seconds.</dd> 
<dt><b>-s, --sort </b><i>sortby</i></dt> 
<dd>Sort the containers by name, cpu use, or memory use. The <i>sortby</i> argument should be one of the letters n,c,b,m,k to sort by name, cpu use, block I/O, memory, or kernel memory use respectively. The default is 'n'.</dd> 
<dt><b>-r, --reverse</b></dt> 
<dd>Reverse the default sort order. By default, names sort in ascending alphabetical order and values sort in descending amounts (ie. largest value first).</dd>
</dl> <h2>EXAMPLE</h2>
<dl> 
<dt>lxc-top --delay 1 --sort m</dt> 
<dd>Display containers, updating every second, sorted by memory use.</dd>
</dl> <h2>NOTES</h2>
<p>For performance reasons the kernel does not account kernel memory use unless a kernel memory limit is set. If a limit is not set, <b></b> <b>lxc-top</b> will display kernel memory use as 0. If no containers are being accounted, the KMem column will not be displayed. A limit can be set by specifying</p>

<pre>      lxc.cgroup.memory.kmem.limit_in_bytes = <i>number</i>
      </pre>
<p>in your container configuration file, see <b><a href="/docs/linux/man/5-lxc-conf/">lxc.conf</a></b>(5).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-lxc/">lxc</a></b>(7), <b><a href="/docs/linux/man/1-lxc-create/">lxc-create</a></b>(1), <b>lxc-copy</b>(1), <b><a href="/docs/linux/man/1-lxc-destroy/">lxc-destroy</a></b>(1), <b><a href="/docs/linux/man/1-lxc-start/">lxc-start</a></b>(1), <b><a href="/docs/linux/man/1-lxc-stop/">lxc-stop</a></b>(1), <b><a href="/docs/linux/man/1-lxc-execute/">lxc-execute</a></b>(1), <b><a href="/docs/linux/man/1-lxc-console/">lxc-console</a></b>(1), <b><a href="/docs/linux/man/1-lxc-monitor/">lxc-monitor</a></b>(1), <b><a href="/docs/linux/man/1-lxc-wait/">lxc-wait</a></b>(1), <b><a href="/docs/linux/man/1-lxc-cgroup/">lxc-cgroup</a></b>(1), <b><a href="/docs/linux/man/1-lxc-ls/">lxc-ls</a></b>(1), <b><a href="/docs/linux/man/1-lxc-info/">lxc-info</a></b>(1), <b><a href="/docs/linux/man/1-lxc-freeze/">lxc-freeze</a></b>(1), <b><a href="/docs/linux/man/1-lxc-unfreeze/">lxc-unfreeze</a></b>(1), <b><a href="/docs/linux/man/1-lxc-attach/">lxc-attach</a></b>(1), <b><a href="/docs/linux/man/5-lxc-conf/">lxc.conf</a></b>(5)</p>
