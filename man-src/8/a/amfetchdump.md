---
title: "amfetchdump(8)"
name: "amfetchdump"
section: "8"
letter: "a"
url: "/docs/linux/man/8-amfetchdump/"
description: "amfetchdump – extract backup images from multiple Amanda tapes."
---

<p>amfetchdump – extract backup images from multiple Amanda tapes.</p> <h2>SYNOPSIS</h2>
<pre><code>amfetchdump [-c | -C | -l] [-p | -n] [-a] [-O directory] [-d device] [-h | --header-file filename | --header-fd fd] [--release-tapes | --reserve-tapes] [--decompress | --no-decompress | --server-decompress | --client-decompress] [{--extract | --extract-client=HOSTNAME} --target target [--data-path amanda|directtcp] [--run-client-scripts] [--prev-level level] [--next-level level] [--application-property NAME=VALUE]* [--include-file file]* [--include-list filename]* [--include-list-glob filename]* [--exclude-file file]* [--exclude-list filename]* [--exclude-list-glob filename]*] [--init] [--restore] [--decrypt | --no-decrypt | --server-decrypt | --client-decrypt] [--exact_match] [-o configoption...] config hostname [disk [ date [ level [ hostname [...] ] ] ]]</code></pre><h2>DESCRIPTION</h2>
<p><b>Amfetchdump</b> pulls one or more matching dumps from tape or from the holding disk, handling the reassembly of multi-tape split dump files as well as any tape autochanger operations. The dump are by default decompressed and decrypted.</p>
<p>It will automatically use the Amanda catalog to locate available dumps on tape, in the same way that the <b>find</b> feature of <b><a href="/docs/linux/man/8-amadmin/">amadmin</a></b>(8) lists available dumps.</p>
<p>The <i>hostname</i>, <i>diskname</i>, <i>datestamp</i>, and <i>level</i> dump specifications are further described in <b><a href="/docs/linux/man/7-amanda-match/">amanda-match</a></b>(7). Note that at minimum a <i>hostname</i> must be specified.</p>
<p>Unless <b>-p</b> is used, backup images are extracted to files in the current directory named:</p>
<p><i>hostname.diskname.datestamp.dumplevel</i></p>
<p>If a changer error occurs, or the <b>-d</b> option is given, then amfetchdump prompts for each required volume.</p> <h2>OPTIONS</h2>
<p><b>-p</b></p>
<p>Pipe exactly one complete dump file to <i>stdout</i>, instead of writing the file to disk. This will restore only the first matching dumpfile (where &quot;first&quot; is determined by the dump log search facility).</p>
<p><b>-h</b></p>
<p>Output the amanda header as a 32K block to same output as the image.</p>
<p><b>--header-fd</b> <i>fd</i></p>
<p>Output the amanda header to the numbered file descriptor.</p>
<p><b>--header-file</b> <i>filename</i></p>
<p>Output the amanda header to the filename.</p>
<p><b>-d</b> <i>device_or_changer</i></p>
<p>Restore from this device or changer instead of the default, prompting for each volume.</p>
<p><b>-O</b> <i>directory</i></p>
<p>Output restored files to this directory, instead of to the current working directory.</p>
<p><b>-c</b></p>
<p>Compress output, fastest method available.</p>
<p><b>-C</b></p>
<p>Compress output, smallest file size method available.</p>
<p><b>--decompress</b></p>
<p>Always do the decompression, this is the default.</p>
<p><b>--no-decompress</b></p>
<p>Never do the decompression.</p>
<p><b>--server-decompress</b></p>
<p>Do the decompression only if the compression was done on the server.</p>
<p><b>--client-decompress</b></p>
<p>Do the decompression only if the compression was done on the client.</p>
<p><b>--decrypt</b></p>
<p>Always do the decryption, this is the default.</p>
<p><b>--no-decrypt</b></p>
<p>Never do the decryption.</p>
<p><b>--server-decrypt</b></p>
<p>Do the decryption only if the encryption was done on the server.</p>
<p><b>--client-decrypt</b></p>
<p>Do the decryption only if the encryption was done on the client.</p>
<p><b>--init</b></p>
<p>Prepare for a restore, some device require it for faster restore.</p>
<p><b>--no-restore</b></p>
<p>Do not start the restore, useful with --init.</p>
<p><b>--exact-match</b></p>
<p>The host and disk are parsed as exact values</p>
<p><b>--extract</b></p>
<p>Extract the backup on the server in the <i>target</i> path.</p>
<p><b>--directory</b> <i>directory</i></p>
<p>Deprecated, use --target</p>
<p><b>--target</b> <i>target</i></p>
<p>Where to extract the backup with the <b>--extract</b> option.</p><p>Warning: All files in that path can be removed.</p> <p><b>--data-path</b> amanda|directtcp</p>
<p>The data path to use with <b>--extract</b>, the default is to use the fatest data path.</p>
<p><b>--run-client-scripts</b></p>
<p>Run the client script if it is set.</p>
<p><b>--prev-level</b> <i>level</i></p>
<p>The previous level that was restored for this dle. If not set, run the pre-recover script. If set, run the inter-level-recover script.</p>
<p><b>--next-level</b> <i>level</i></p>
<p>The next level we will restore for this dle. If not set, run the post-recover script.</p>
<p><b>--application-property</b> <i>NAME=VALUE</i></p>
<p>Application property to send to the application with <b>--extract.</b></p>
<p><b>--include-file</b> <i>file</i></p>
<p>The name of a file to restore.</p>
<p><b>--include-list</b> <i>filename</i></p>
<p>The name of a file containing file to restore.</p>
<p><b>--include-list-glob</b> <i>filename</i></p>
<p>The name of a file containing file to restore using --include-list-glob of the application.</p>
<p><b>--exclude-file</b> <i>file</i></p>
<p>The name of a file to exclude from the restore list.</p>
<p><b>--exclude-list</b> <i>filename</i></p>
<p>The name of a file containing file to exclude from the restore list.</p>
<p><b>--exclude-list-glob</b> <i>filename</i></p>
<p>The name of a file containing file to exclude from the restore list using --exclude-list-glob of the application.</p>
<p><b>--release-tapes</b></p>
<p>Release the tapes already reserved for the restore.</p>
<p><b>--reserve-tapes</b></p>
<p>Reserve the tapes needed for the restore.</p>
<p><b>-l</b></p>
<p>Leave dumps in the compressed/uncompressed and encrypted/unencrypted state in which they were found on tape. It is a synonym for <b>--no-decompression</b> and <b>--no-decryption</b></p>
<p><b>-a</b></p>
<p>Assume that all tapes are already available, via tape changer or otherwise, instead of prompting the operator to ensure that all tapes are loaded.</p>
<p><b>-n</b></p>
<p>Do not reassemble split dump files at all, just restore each piece as an individual file.</p>
<p><b>-o</b> <i>configoption</i></p>
<p>See the &quot;<b>CONFIGURATION OVERRIDE</b>&quot; section in <b><a href="/docs/linux/man/8-amanda/">amanda</a></b>(8).</p> <h2>EXAMPLES</h2>
<p>All the examples here assume your configuration is called <i>SetA</i>.</p>
<p>Here's a simple case, restoring all known dumps of the host vanya to the current working directory.</p>
<pre>$ amfetchdump SetA vanya</pre>
<p>A more likely scenario involves restoring a particular dump from a particular date. We'll pipe this one to <b>GNU-tar</b> as well, to automatically extract the dump.</p>
<pre>$ amfetchdump -p SetA vanya /home 20051020 | gtar -xvpf -</pre> <h2>CAVEATS</h2>
<p><b>Amfetchdump</b> is dependent on accessing your server's config, tape changer, and (normally) dump logs. As such, it's not necessarily the most useful tool when those have all been wiped out and you desperately need to pull things from your tape. Pains have been taken to make it as capable as possible, but for seriously minimialist restores, look to <b><a href="/docs/linux/man/8-amrestore/">amrestore</a></b>(8) or <b>dd</b>(8) instead.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-amanda/">amanda</a></b>(8), <b><a href="/docs/linux/man/7-amanda-match/">amanda-match</a></b>(7), <b><a href="/docs/linux/man/8-amadmin/">amadmin</a></b>(8), <b><a href="/docs/linux/man/8-amrestore/">amrestore</a></b>(8)</p>
<p>The Amanda Wiki: : http://wiki.zmanda.com/</p> <h2>AUTHORS</h2>
<p><b>John Stange</b> &lt;building@nap.edu&gt;</p>
<p>National Academies Press</p>
<p><b>Ian Turner</b> &lt;ian@zmanda.com&gt;</p>
<p>Zmanda, Inc. (http://www.zmanda.com)</p>
