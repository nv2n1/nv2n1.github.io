---

title: "getfattr(1)"
name: "getfattr"
section: "1"
letter: "g"
url: "/docs/linux/man/1-getfattr/"
description: "getfattr – get extended attributes of filesystem objects"
---

<p>getfattr – get extended attributes of filesystem objects</p> <h2>SYNOPSIS</h2>
<pre><code>getfattr [-hRLP] -n name [-e en] 
pathname...
getfattr [-hRLP] -d [-e en] 
[-m pattern] pathname...</code></pre><h2>DESCRIPTION</h2>
<p>For each file, <b>getfattr</b> displays the file name, and the set of extended attribute names (and optionally values) which are associated with that file. Per default only attributes in the user namespace are displayed, see <b>-m</b>.</p>
<p>The output format of <b>getfattr -d</b> is as follows:</p> <pre> 1:  # file: somedir/
 2:  user.name0=&quot;value0&quot;
 3:  user.name1=&quot;value1&quot;
 4:  user.name2=&quot;value2&quot;
 5:  ...</pre> <p>Line 1 identifies the file name for which the following lines are being reported. The remaining lines (lines 2 to 4 above) show the <i>name</i> and <i>value</i> pairs associated with the specified file.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-n</b> <i>name</i>, <b>--name</b>=<i>name</i></dt> 
<dd>Dump the value of the named extended attribute.</dd> 
<dt><b>-d</b>, <b>--dump</b></dt> 
<dd>Dump the values of all matched extended attributes.</dd> 
<dt><b>-e</b> <i>en</i>, <b>--encoding</b>=<i>en</i></dt> 
<dd>Encode values after retrieving them. Valid values of <i>en</i> are &quot;text&quot;, &quot;hex&quot;, and &quot;base64&quot;. Values encoded as text strings are enclosed in double quotes (&quot;), while strings encoded as hexadecimal and base64 are prefixed with 0x and 0s, respectively.</dd> 
<dt><b>-h</b>, <b>--no-dereference</b></dt> 
<dd>Do not dereference symlinks. Instead of the file a symlink refers to, the symlink itself is examined.</dd> 
<dt><b>-m</b> <i>pattern</i>, <b>--match</b>=<i>pattern</i></dt> 
<dd>Only include attributes with names matching the regular expression <i>pattern</i>. The default value for <i>pattern</i> is &quot;^user\\.&quot;, which includes all the attributes in the user namespace. Specify &quot;-&quot; for including all attributes. Refer to <b><a href="/docs/linux/man/7-xattr/">xattr</a></b>(7) for a more detailed discussion of namespaces.</dd> 
<dt><b>--absolute-names</b></dt> 
<dd>Do not strip leading slash characters ('/'). The default behaviour is to strip leading slash characters.</dd> 
<dt><b>--only-values</b></dt> 
<dd>Dump out the raw extended attribute value(s) without encoding them.</dd> 
<dt><b>-R</b>, <b>--recursive</b></dt> 
<dd>List the attributes of all files and directories recursively. This option is commonly used together with option -h.</dd> 
<dt><b>-L</b>, <b>--logical</b></dt> 
<dd>Logical walk, recurse into symbolic links that refer to a directory. Only effective in combination with -R. The default behaviour is to recurse into symbolic links given on the command line, and not to recurse into symbolic links encountered in subdirectories.</dd> 
<dt><b>-P</b>, <b>--physical</b></dt> 
<dd>Physical walk, do not recurse into symbolic links that refer to a directory. Only effective in combination with -R. (For pathnames given on the command line, this option applies only to the final component; preceding path components may still be symbolic links.)</dd> 
<dt><b>--version</b></dt> 
<dd>Print the version of <b>getfattr</b> and exit.</dd> 
<dt><b>--help</b></dt> 
<dd>Print help explaining the command line options.</dd> 
<dt><b>--</b></dt> 
<dd>End of command line options. All remaining parameters are interpreted as file names, even if they start with a dash character.</dd>
</dl> <h2>AUTHOR</h2>
<p>Andreas Gruenbacher, &lt;<i>andreas.gruenbacher@gmail.com</i>&gt; and the SGI XFS development team, &lt;<i>linux-xfs@oss.sgi.com</i>&gt;.</p>
<p>Please send your bug reports or comments to &lt;<i>https://savannah.nongnu.org/bugs/?group=attr</i>&gt; or &lt;<i>acl-devel@nongnu.org</i>&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-setfattr/">setfattr</a></b>(1), <b><a href="/docs/linux/man/7-xattr/">xattr</a></b>(7)</p>
