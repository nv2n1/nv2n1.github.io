---
title: "nscd(8)"
name: "nscd"
section: "8"
letter: "n"
url: "/docs/linux/man/8-nscd/"
description: "nscd – name service caching daemon"
---

<p><code>nscd</code> – name service caching daemon</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>nscd</code></td> <td>[OPTION...]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>Nscd</code> caches libc-issued requests to the Name Service. If retrieving NSS data is fairly expensive, <code>nscd</code> is able to speed up consecutive access to the same data dramatically and increase overall system performance. <code>Nscd</code> should be run at boot time by /etc/init.d/nscd.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-d</code>, <code>--debug</code></dt> 
<dd>Do not fork and display messages on the current tty.</dd>
</dl>
<dl> 
<dt><code>-f</code>, <code>--config-file</code> <var>NAME</var></dt> 
<dd>Read configuration data from NAME. For a description of the config file format, see <a href="/docs/linux/man/5-nscd-conf/">nscd.conf</a>(5).</dd>
</dl>
<dl> 
<dt><code>-g</code>, <code>--statistic</code></dt> 
<dd>Print current configuration statistics.</dd>
</dl>
<dl> 
<dt><code>-i</code>, <code>--invalidate</code> <var>TABLE</var></dt> 
<dd>Invalidate the specified TABLE, i. e. forget all data cached therein. This should be used if the database storing this information has been changed.</dd>
</dl>
<dl> 
<dt><code>-K</code>, <code>--shutdown</code></dt> 
<dd>Quit a running <code>nscd</code> process.</dd>
</dl>
<dl> 
<dt><code>-S</code>, <code>--secure</code> <var>TABLE</var></dt> 
<dd>Use a separate cache for each user.</dd>
</dl>
<dl> 
<dt><code>-t</code>, <code>--nthreads</code> <var>NUMBER</var></dt> 
<dd>Start NUMBER threads. This denotes the maximum number of requests that can be handled simultaneously. The default is set in the configuration file. (See <a href="/docs/linux/man/5-nscd-conf/">nscd.conf</a>(5).)</dd>
</dl>
<dl> 
<dt><code>-</code>?, <code>--help</code></dt> 
<dd>Print the list of available options.</dd>
</dl>
<dl> 
<dt><code>--usage</code></dt> 
<dd>Print a short usage message.</dd>
</dl>
<dl> 
<dt><code>-V</code>, <code>--version</code></dt> 
<dd>Print program version.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><var>/etc/nscd.conf</var></dt> 
<dd><code>Nscd</code> configuration file. See <a href="/docs/linux/man/5-nscd-conf/">nscd.conf</a>(5) for more information.</dd>
</dl>
<dl> 
<dt><var>/etc/nsswitch.conf</var></dt> 
<dd>Name Service Switch configuration. See <a href="/docs/linux/man/5-nsswitch-conf/">nsswitch.conf</a>(5) for more information.</dd>
</dl> <h2>SEE ALSO</h2>
<p>GNU C Library info file, <a href="/docs/linux/man/5-nscd-conf/">nscd.conf</a>(5), <a href="/docs/linux/man/5-nsswitch-conf/">nsswitch.conf</a>(5)</p>
