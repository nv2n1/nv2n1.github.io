---

title: "ginstall-info(1)"
name: "ginstall-info"
section: "1"
letter: "g"
url: "/docs/linux/man/1-ginstall-info/"
description: "install-info – update info/dir entries"
---

<p> install-info &#8211; update info/dir entries </p>
<h2>SYNOPSIS</h2>
<p> <code>install-info</code> [<i>OPTION</i>]&#8230; [<i>INFO-FILE </i>[<i>DIR-FILE</i>]]</p>
<h2>DESCRIPTION</h2>
<p> Add or remove entries in INFO-FILE from the Info directory DIR-FILE. INFO-FILE and DIR-FILE are required unless the <code>--info-file</code> or <code>--dir-file</code> (or <code>--info-dir</code>) options are given, respectively.</p>
<h2>OPTIONS</h2>
<dl>
<dt><code>--add-once</code></dt>
<dd> add only to first matching section, not all.</dd>
<dt><code>--align</code>=<i>COL</i></dt>
<dd> start description of new entries at column COL.</dd>
<dt><code>--calign</code>=<i>COL</i></dt>
<dd> format second and subsequent description lines to start at column COL.</dd>
<dt><code>--debug</code></dt>
<dd> report what is being done.</dd>
<dt><code>--delete</code></dt>
<dd> delete existing entries for INFO-FILE from DIR-FILE; don&#8217;t insert any new entries.</dd>
<dt><code>--defsection</code>=<i>TEXT</i></dt>
<dd> like <code>--section</code>, but only use TEXT if no sections are present in INFO-FILE (replacing &quot;Miscellaneous&quot;).</dd>
<dt><code>--description</code>=<i>TEXT</i></dt>
<dd> the description of the entry is TEXT; used with the <code>--name</code> option to become synonymous with the <code>--entry</code> option.</dd>
<dt><code>--dir-file</code>=<i>NAME</i></dt>
<dd> specify file name of Info directory file; equivalent to using the DIR-FILE argument.</dd>
<dt><code>--dry-run</code></dt>
<dd> same as <code>--test</code>.</dd>
<dt><code>--entry</code>=<i>TEXT</i></dt>
<dd> insert TEXT as an Info directory entry, overriding any corresponding entry from DIR-FILE. TEXT is written as an Info menu item line followed</dd>
<dt>by zero or more extra lines starting with whitespace.</dt>
<dd> If you specify more than one entry, all are added. If you don&#8217;t specify any entries, they are determined</dd>
<dd> from information in the Info file itself.</dd>
<dt><code>--help</code></dt>
<dd> display this help and exit.</dd>
<dt><code>--info-dir</code>=<i>DIR</i></dt>
<dd> same as <code>--dir-file</code>=<i>DIR</i>/dir.</dd>
<dt><code>--info-file</code>=<i>FILE</i></dt>
<dd> specify Info file to install in the directory; equivalent to using the INFO-FILE argument.</dd>
<dt><code>--item</code>=<i>TEXT</i></dt>
<dd> same as <code>--entry</code>=<i>TEXT</i>.</dd>
<dt><code>--keep-old</code></dt>
<dd> do not replace entries, or remove empty sections.</dd>
<dt><code>--maxwidth</code>, <code>--max-width</code>=<i>COL</i></dt>
<dd> wrap description at column COL.</dd>
<dt><code>--menuentry</code>=<i>TEXT</i></dt>
<dd> same as <code>--name</code>=<i>TEXT</i>.</dd>
<dt><code>--name</code>=<i>TEXT</i></dt>
<dd> the name of the entry is TEXT; used with <code>--description</code> to become synonymous with the <code>--entry</code> option.</dd>
<dt><code>--no-indent</code></dt>
<dd> do not format new entries in the DIR file.</dd>
<dt><code>--quiet</code></dt>
<dd> suppress warnings.</dd>
<dt><code>--regex</code>=<i>R</i></dt>
<dd> put this file&#8217;s entries in all sections that match the regular expression R (ignoring case).</dd>
<dt><code>--remove</code></dt>
<dd> same as <code>--delete</code>.</dd>
<dt><code>--remove-exactly</code></dt>
<dd> only remove if the info file name matches exactly; suffixes such as .info and .gz are not ignored.</dd>
<dt><code>--section</code>=<i>SEC</i></dt>
<dd> put entries in section SEC of the directory. If you specify more than one section, all the entries</dd>
<dt>are added in each of the sections.</dt>
<dd> If you don&#8217;t specify any sections, they are determined</dd>
<dt>from information in the Info file itself;</dt>
<dd> if nothing is available there, the <code>--defsection</code> value is used; if that is not specified, the final default is &quot;Miscellaneous&quot;.</dd>
<dt><code>--section</code> R SEC</dt>
<dd> equivalent to <code>--regex</code>=<i>R</i> <code>--section</code>=<i>SEC</i> <code>--add-once</code>.</dd>
<dt><code>--silent</code></dt>
<dd> suppress warnings.</dd>
<dt><code>--test</code></dt>
<dd> suppress updating of DIR-FILE.</dd>
<dt><code>--version</code></dt>
<dd> display version information and exit.</dd></dl>
<h2>REPORTING BUGS</h2>
<p> Email bug reports to bug-texinfo [at] gnu.org, general questions and discussion to help-texinfo [at] gnu.org.<br/>
 Texinfo home page: <a rel="nofollow" href="http://www.gnu.org/software/texinfo/">http://www.gnu.org/software/texinfo/</a></p>
<h2>COPYRIGHT</h2>
<p> Copyright &#169; 2021 Free Software Foundation, Inc. License GPLv3+: GNU GPL version 3 or later &lt;<a rel="nofollow" href="http://gnu.org/licenses/gpl.html">http://gnu.org/licenses/gpl.html</a>&gt;<br/>
 This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
<h2>SEE ALSO</h2>
<p> The full documentation for <code>install-info</code> is maintained as a Texinfo manual. If the <code>info</code> and <code>install-info</code> programs are properly installed at your site, the command</p>
<dl>
<dd> <code>info install-info</code></dd></dl>
<p> should give you access to the complete manual. </p>
