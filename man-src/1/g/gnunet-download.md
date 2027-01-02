---
title: "gnunet-download(1)"
name: "gnunet-download"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gnunet-download/"
description: "gnunet-download – a command line interface for downloading files from GNUnet"
---

<p><code>gnunet-download</code> – a command line interface for downloading files from GNUnet</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>gnunet-download</code></td> <td>[<code>-a</code> <var>LEVEL</var> | <code>--anonymity=</code><var>LEVEL</var>] [<code>-c</code> <var>FILENAME</var> | <code>--config=</code><var>FILENAME</var>] [<code>-D</code> | <code>--delete-incomplete</code>] [<code>-h</code> | <code>--help</code>] [<code>-L</code> <var>LOGLEVEL</var> | <code>--loglevel=</code><var>LOGLEVEL</var>] [<code>-n</code> | <code>--no-network</code>] [<code>-o</code> <var>FILENAME</var> | <code>--output=</code><var>FILENAME</var>] [<code>-p</code> <var>DOWNLOADS</var> | <code>--parallelism=</code><var>DOWNLOADS</var>] [<code>-r</code> <var>REQUESTS</var> | <code>--request-parallelism=</code><var>REQUESTS</var>] [<code>-R</code> | <code>--recursive</code>] [<code>-v</code> | <code>--version</code>] [<code>-V</code> | <code>--verbose</code>] ⟨<var>GNUNET_URI</var>⟩</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Download files from GNUnet. The options are as follows:</p>
<dl> 
<dt><code>-a</code> <var>LEVEL</var> | <code>--anonymity=</code><var>LEVEL</var></dt> 
<dd>This option can be used to specify additional anonymity constraints. The default is 1. If set to 0, GNUnet will publish the file non-anonymously and in fact sign the advertisement for the file using your peer's private key. This will allow other users to download the file as fast as possible, including using non-anonymous methods (discovery via DHT and CADET transfer). If you set it to 1 (default), you use the standard anonymous routing algorithm (which does not explicitly leak your identity). However, a powerful adversary may still be able to perform traffic analysis (statistics) to over time discovery your identity. You can gain better privacy by specifying a higher level of anonymity (using values above 1). This tells FS that it must hide your own requests in equivalent-looking cover traffic. This should confound an adversaries traffic analysis, increasing the time and effort it would take to discover your identity. However, it also can significantly reduce performance, as your requests will be delayed until sufficient cover traffic is available. The specific numeric value (for anonymity levels above 1) is simple: Given an anonymity level L (above 1), each request FS makes on your behalf must be hidden in L-1 equivalent requests of cover traffic (traffic your peer routes for others) in the same time-period. The time-period is twice the average delay by which GNUnet artificially delays traffic. Note that regardless of the anonymity level you choose, peers that cache content in the network always use anonymity level 1.</dd> 
<dt><code>-c</code> <var>FILENAME</var> | <code>--config=</code><var>FILENAME</var></dt> 
<dd>Use config file (default: ~/.config/gnunet.conf)</dd> 
<dt><code>-D</code> | <code>--delete-incomplete</code></dt> 
<dd>Causes gnunet-download to delete incomplete downloads when aborted with CTRL-C. Note that complete files that are part of an incomplete recursive download will not be deleted even with this option. Without this option, terminating gnunet-download with a signal will cause incomplete downloads to stay on disk. If gnunet-download runs to (normal) completion finishing the download, this option has no effect.</dd> 
<dt><code>-h</code> | <code>--help</code></dt> 
<dd>Print the help page.</dd> 
<dt><code>-L</code> <var>LOGLEVEL</var> | <code>--loglevel=</code><var>LOGLEVEL</var></dt> 
<dd>Change the loglevel. Possible values for LOGLEVEL are ERROR, WARNING, INFO and DEBUG.</dd> 
<dt><code>-n</code> | <code>--no-network</code></dt> 
<dd>Only search locally, do not forward requests to other peers.</dd> 
<dt><code>-o</code> <var>FILENAME</var> | <code>--output=</code><var>FILENAME</var></dt> 
<dd>Write the file to <var>FILENAME</var>. Hint: when recursively downloading a directory, append a '/' to the end of the FILENAME to create a directory of that name. If no FILENAME is specified, gnunet-download constructs a temporary ID from the URI of the file. The final filename is constructed based on meta-data extracted using libextractor(1) (if available).</dd> 
<dt><code>-p</code> <var>DOWNLOADS</var> | <code>--parallelism=</code><var>DOWNLOADS</var></dt> 
<dd>Set the maximum number of allowed parallel downloads to <var>DOWNLOADS</var>. More parallel downloads can, to some extent, improve the overall time to download content. However, parallel downloads also take more memory (see also <code>-r</code> which can be used to limit memory utilization) and more sockets. This option is used to limit the number of files that are downloaded in parallel. <code>-r</code> can be used to limit the number of blocks that are concurrently requested. As a result, the value only matters for recursive downloads. The default value is 32.</dd> 
<dt><code>-r</code> <var>REQUESTS</var> | <code>--request-parallelism=</code><var>REQUESTS</var></dt> 
<dd>Set the maximum number of parallel requests that is allowed. If multiple files are downloaded, gnunet-download will not run them in parallel if this would cause the number of pending requests to possibly exceed the given value. This is useful since, for example, downloading dozens of multi-gigabyte files in parallel could exhaust memory resources and would hardly improve performance. Note that the limit only applies to this specific process and that other download activities by other processes are not included in this limit. Consider raising this limit for large recursive downloads with many large files if memory and network bandwidth are not fully utilized and if the parallelism limit (<code>-p</code>) is not reached. This option also only matters for recursive downloads. The default value is 4092.</dd> 
<dt><code>-R</code> | <code>--recursive</code></dt> 
<dd>Download directories recursively (and in parallel). Note that the URI must belong to a GNUnet directory and that the filename given to <code>-o</code> must end in '.gnd' — otherwise, you will receive an error. You may want to use &quot;DIRNAME/.gnd&quot; for the filename, this way a directory &quot;DIRNAME/&quot; will be created, and GNUnet's internal directory information will be stored in &quot;DIRNAME/.gnd&quot;. However, it is also possible to specify &quot;DIRNAME.gnd&quot;, in which case the files from the directory will end up in &quot;DIRNAME/&quot;, while GNUnet's directory meta data will be in &quot;DIRNAME.gnd&quot;.</dd> 
<dt><code>-v</code> | <code>--version</code></dt> 
<dd>Print the version number.</dd> 
<dt><code>-V</code> | <code>--verbose</code></dt> 
<dd>Print progress information.</dd>
</dl> <h3>NOTES</h3>
<p>The GNUNET_URI is typically obtained from gnunet-search(1). gnunet-fs-gtk(1) can also be used instead of gnunet-download. If you ever have to abort a download, you can at any time continue it by re-issuing gnunet-download with the same filename. In that case GNUnet will not download blocks again that are already present. GNUnet's file-encoding will ensure file integrity, even if the existing file was not downloaded from GNUnet in the first place. Temporary information will be appended to the target file until the download is completed.</p> <h2>FILES</h2>
<p>~/.config/gnunet.conf GNUnet configuration file</p> <h2>SEE ALSO</h2>
<p>gnunet-fs-gtk(1), gnunet-publish(1), gnunet-search(1), gnunet-service-fs(1), gnunet.conf(5)</p>
<p>The full documentation for gnunet is maintained as a Texinfo manual. If the <a href="/docs/linux/man/1-info/">info</a>(1) and gnunet programs are properly installed at your site, the command</p>

<p><code>info gnunet</code></p>
<p>should give you access to the complete handbook,</p>

<p><code>info gnunet-c-tutorial</code></p>
<p>will give you access to a tutorial for developers.</p>
<p>Depending on your installation, this information is also available in gnunet(7) and gnunet-c-tutorial(7).</p> <h2>BUGS</h2>
<p>Report bugs by using <a href="https://bugs.gnunet.org">https://bugs.gnunet.org</a> or by sending electronic mail to &lt;<a href="mailto:gnunet-developers@gnu.org">gnunet-developers@gnu.org</a>&gt;.</p>
