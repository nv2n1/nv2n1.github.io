---

title: "shtool-tarball(1)"
name: "shtool-tarball"
section: "1"
letter: "s"
url: "/docs/linux/man/1-shtool-tarball/"
description: "shtool-tarball – GNU shtool command for rolling standardized tarballs"
---

<p>shtool-tarball – GNU shtool command for rolling standardized tarballs</p> <h2>SYNOPSIS</h2>
<pre><code>shtool tarball [-t|--trace] [-v|--verbose] [-o|--output tarball] [-c|--compress prog] [-d|--directory directory] [-u|--user user] [-g|--group group] [-e|--exclude pattern] path [path ...]</code></pre><h2>DESCRIPTION</h2>
<p>This command is for rolling input files under <i>path</i> into a distribution tarballs which can be extracted by <b><a href="/docs/linux/man/1-tar/">tar</a></b>(1).</p>
<p>The four important aspects of good open source software tarballs are: (1) unpack into a single top-level directory, (2) top-level directory corresponds to the tarball filename, (3) tarball files should be sorted and (4) arbitrary names for file owner and group.</p> <h2>OPTIONS</h2>
<p>The following command line options are available.</p>
<dl> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Display some processing information.</dd> 
<dt><b>-t</b>, <b>--trace</b></dt> 
<dd>Enable the output of the essential shell commands which are executed.</dd> 
<dt><b>-o</b>, <b>--output</b> <i>tarball</i></dt> 
<dd>Output tarball to file <i>tarball</i>.</dd> 
<dt><b>-c</b>, <b>--compress</b> <i>prog</i></dt> 
<dd>Pipe resulting tarball through compression program <i>prog</i>.</dd> 
<dt><b>-d</b>, <b>--directory</b> <i>directory</i></dt> 
<dd>Sets the top-level directory into which the tarball unpacks. By default it is <i>tarball</i> without the trailing &quot;.tar.*&quot; extension.</dd> 
<dt><b>-u</b>, <b>--user</b> <i>user</i></dt> 
<dd>The user (owner) of files and directories in the tarball to <i>user</i>.</dd> 
<dt><b>-g</b>, <b>--group</b> <i>group</i></dt> 
<dd>The group of files and directories in the tarball to <i>group</i>.</dd> 
<dt><b>-e</b>, <b>--exclude</b> <i>pattern</i></dt> 
<dd>Exclude files and directories matching comma-separated list of regex <i>pattern</i> from the tarball. Directories are expanded before the filtering takes place. The default filter pattern is &quot;&quot;CVS,\\.cvsignore,\\.svn,\\.[oa]\$&quot;&quot;.</dd>
</dl> <h2>EXAMPLE</h2>
<pre> #   Makefile.in
 dist:
     ...
     V=`shtool version -d short ...`; \
     shtool tarball -o foobar-$$V.tar.gz -c 'gzip -9' \
                    -u bar -g gnu -e 'CVS,\.cvsignore' .
</pre> <h2>HISTORY</h2>
<p>The <b>GNU shtool</b> <b>tarball</b> command was originally written by Ralf S. Engelschall &lt;rse@engelschall.com&gt; in 1999 for <b>GNU shtool</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-shtool/">shtool</a></b>(1), <b><a href="/docs/linux/man/1-tar/">tar</a></b>(1), <b><a href="/docs/linux/man/1-compress/">compress</a></b>(1).</p>
