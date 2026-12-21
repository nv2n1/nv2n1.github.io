---

title: "namei(1)"
name: "namei"
section: "1"
letter: "n"
url: "/docs/linux/man/1-namei/"
description: "namei – follow a pathname until a terminal point is found"
---

<p>namei – follow a pathname until a terminal point is found</p> <h2>SYNOPSIS</h2>
<pre><code>namei [options] pathname...</code></pre><h2>DESCRIPTION</h2>
<p><b>namei</b> interprets its arguments as pathnames to any type of Unix file (symlinks, files, directories, and so forth). <b>namei</b> then follows each pathname until an endpoint is found (a file, a directory, a device node, etc). If it finds a symbolic link, it shows the link, and starts following it, indenting the output to show the context.</p>
<p>This program is useful for finding &quot;too many levels of symbolic links&quot; problems.</p>
<p>For each line of output, <b>namei</b> uses the following characters to identify the file type found:</p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;">f:</td> <td style="vertical-align: top;">the pathname currently being resolved</td> </tr> <tr> <td style="vertical-align: top;">d</td> <td style="vertical-align: top;">directory</td> </tr> <tr> <td style="vertical-align: top;">l</td> <td style="vertical-align: top;">symbolic link (both the link and its contents are output)</td> </tr> <tr> <td style="vertical-align: top;">s</td> <td style="vertical-align: top;">socket</td> </tr> <tr> <td style="vertical-align: top;">b</td> <td style="vertical-align: top;">block device</td> </tr> <tr> <td style="vertical-align: top;">c</td> <td style="vertical-align: top;">character device</td> </tr> <tr> <td style="vertical-align: top;">p</td> <td style="vertical-align: top;">FIFO (named pipe)</td> </tr> <tr> <td style="vertical-align: top;">-</td> <td style="vertical-align: top;">regular file</td> </tr> <tr> <td style="vertical-align: top;">?</td> <td style="vertical-align: top;">an error of some kind</td> </tr>
</table>

<p><b>namei</b> prints an informative message when the maximum number of symbolic links this system can have has been exceeded.</p> <h2>OPTIONS</h2>
<p><b>-l</b>, <b>--long</b></p>
<p>Use the long listing format (same as <b>-m -o -v</b>).</p>
<p><b>-m</b>, <b>--modes</b></p>
<p>Show the mode bits of each file type in the style of <b><a href="/docs/linux/man/1-ls/">ls</a></b>(1), for example 'rwxr-xr-x'.</p>
<p><b>-n</b>, <b>--nosymlinks</b></p>
<p>Don’t follow symlinks.</p>
<p><b>-o</b>, <b>--owners</b></p>
<p>Show owner and group name of each file.</p>
<p><b>-v</b>, <b>--vertical</b></p>
<p>Vertically align the modes and owners.</p>
<p><b>-x</b>, <b>--mountpoints</b></p>
<p>Show mountpoint directories with a 'D' rather than a 'd'.</p>
<p><b>-Z</b>, <b>--context</b></p>
<p>Show security context of the file or &quot;?&quot; if not available. The support for security contexts is optional and does not have to be compiled to the <b>namei</b> binary.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display help text and exit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Display version and exit.</p> <h2>BUGS</h2>
<p>To be discovered.</p> <h2>AUTHORS</h2>
<p>The original <b>namei</b> program was written by <i>Roger Southwick</i> &lt;rogers@amadeus.wr.tek.com&gt;.</p>
<p>The program was rewritten by <i>Karel Zak</i> &lt;kzak@redhat.com&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ls/">ls</a></b>(1), <b><a href="/docs/linux/man/1-stat/">stat</a></b>(1), <b><a href="/docs/linux/man/7-symlink/">symlink</a></b>(7)</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>namei</b> command is part of the util-linux package which can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>
