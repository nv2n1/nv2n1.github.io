---
title: "mkjigsnap(8)"
name: "mkjigsnap"
section: "8"
letter: "m"
url: "/docs/linux/man/8-mkjigsnap/"
description: "mkjigsnap – Create a snapshot tree on a jigdo server"
---

<p>mkjigsnap – Create a snapshot tree on a jigdo server</p> <h2>SYNOPSIS</h2>
<pre><code>mkjigsnap [OPTIONS] &lt;-d snapshot_dir&gt; &lt;-j jigdo_file&gt; &lt;-k keyword&gt; &lt;-m mirror&gt; &lt;-n CD_name&gt; &lt;-o output_directory&gt; &lt;-t template_file&gt;
mkjigsnap [OPTIONS] &lt;-b backref_file&gt; &lt;-d snapshot_dir&gt; &lt;-m mirror&gt; &lt;-J jigdo_list&gt; &lt;-j jigdo_file&gt; &lt;-k keyword&gt;</code></pre><h2>DESCRIPTION</h2>
<p>mkjigsnap creates snapshot directories for use by other jigdo tools. It can be run in two distinct modes:</p>
 <h3>Jigit / single-jigdo mode</h3>
<p>To build a jigit .conf file for a single jigdo file: add the &quot;-n&quot; option with a CD name on the command line and only specify a single jigdo to work with using &quot;-j&quot;.</p>
<p>Required arguments for this mode:</p>
<dl> 
<dt><b>-d snapshot_dir</b></dt> 
<dd>Specify the output directory name to be used for the snapshot tree (e.g. 20041011, rc1). In single-jigdo mode this will be <b>relative</b> to the output directory.</dd> 
<dt><b>-j jigdo_file</b></dt> 
<dd>Specify the location of the jigdo file to be used.</dd> 
<dt><b>-m mirror</b></dt> 
<dd>Specify the location of the mirror containing all the files needed. This <b>must</b> be on the same filesystem as the output directory, as hard links will be used to create the snapshot efficiently.</dd> 
<dt><b>-n CD_name</b></dt> 
<dd>Specify the output name of the CD for jigit (e.g. warty, sarge-i386-1).</dd> 
<dt><b>-o output_directory</b></dt> 
<dd>Specify the output location for the jigdo, template, conf and snapshot. This <b>must</b> be on the same filesystem as the mirror, as hard links will be used to create the snapshot efficiently.</dd> 
<dt><b>-t template_file</b></dt> 
<dd>Specify the location of the template file to be used.  </dd>
</dl> <h3>Multi-jigdo mode</h3>
<p>To build a snapshot tree for (potentially multiple) jigdo files: do not specify the &quot;-n&quot; option, and list as many jigdo files as desired, either on the command line using multiple &quot;-j &lt;jigdo&gt;&quot; options or (better) via a file listing them with the &quot;-J&quot; option.</p>
<p>Required arguments for this mode:</p>
<dl> 
<dt><b>-d snapshot_dir</b></dt> 
<dd>Specify the output directory name to be used for the snapshot tree (e.g. 20041011, rc1).</dd> 
<dt><b>-J jigdo_list</b></dt> 
<dd>Specify the location of a file listing the jigdo files to be used. May be repeated multiple times for multiple list files if desired.</dd> 
<dt><b>-j jigdo_file</b></dt> 
<dd>Specify the location of the jigdo file to be used. May be repeated multiple times for multiple jigdo files, but it's better to use the &quot;-J&quot; option to point at a file containing a list of jigdo files instead.</dd> 
<dt><b>-k keyword</b></dt> 
<dd>Specify the &quot;keywords&quot; which are used in the jigdo files (e.g. Debian, Non-US, Ubuntu).</dd> 
<dt><b>-m mirror</b></dt> 
<dd>Specify the location of the mirror containing all the files needed. This <b>must</b> be on the same filesystem as the snapshot directory, as hard links will be used to create the snapshot efficiently.  </dd>
</dl> <h3>Options</h3>
<p>Optional arguments for both modes:</p>
<dl> 
<dt><b>-b backref_file</b></dt> 
<dd>If using a fail_log, also keep track of which jigdo files correspond to each missing file, and output the details in the backref_file.</dd> 
<dt><b>-f fail_log</b></dt> 
<dd>If any files are required by the specific jigdo files but are not available in the mirror, list them in the output file fail_log for reference.</dd> 
<dt><b>-i ignore_list</b></dt> 
<dd>If any files are required by the specific jigdo files but are not available in the mirror, list them in the ignore_list file to supress errors about them.  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>mkjigsnap -o /tmp/mjs-test -n mjs-test -m /tmp/mirror -j</dt> 
<dd>~/jigdo/update/debian-update-3.0r2.01-i386.jigdo -t ~/jigdo/update/debian-update-3.0r2.01-i386.template -k Debian -k Non-US -d 20041017 <p>This command is an example of single-jigdo mode, used for Ubuntu jigit generation. It creates a single jigit conf file using the supplied jigdo/template file pair, looking for jigdo references to files in the &quot;Debian&quot; and &quot;Non-US&quot; areas. Output the files into /tmp/mjs-test and call them &quot;mjs-test.&lt;ext&gt;&quot;, creating a snapshot of the needed files in /tmp/mjs-test/20041017 by linking files from /tmp/mirror as needed.</p>  </dd> 
<dt>mkjigsnap -m /org/ftp/debian -J ~/jigdo.list -k Debian</dt> 
<dd>-d /org/jigdo-area/snapshot/Debian -f ~/mkjigsnap-failed.log -i ~/mkjigsnap-ignore.list <p>This command is an example of multi-jigdo mode, as run to keep http://us.cdimage.debian.org/cdimage/snapshot/ up to date. This reads in all the jigdo files listed in ~/jigdo.list, building a list of all the files referenced in the &quot;Debian&quot; area. It will then attempt to build a snapshot tree of all those files under /org/jigdo-area/snapshot/Debian by linking from /org/ftp/debian. Any files that are missing will be listed into the output &quot;missing&quot; file ~/mkjigsnap-failed.log for later checking, UNLESS they are already listed in the &quot;ignore&quot; file ~/mkjigsnap-ignore.list.</p>  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-jigdo-file/">jigdo-file</a></b>(1), <b>jigit</b>(1), <b>jigdump</b>(1) and <b><a href="/docs/linux/man/1-mkimage/">mkimage</a></b>(1).</p> <h2>COPYRIGHT</h2>
<p>Copyright 2004 - 2014 Steve McIntyre (steve@einval.com)</p>
<p>mkjigsnap may be copied under the terms and conditions of version 2 of the GNU General Public License, as published by the Free Software Foundation (Cambridge, MA, USA).</p> <h2>AUTHOR</h2>
<p>Written by Steve McIntyre (steve@einval.com)</p>
