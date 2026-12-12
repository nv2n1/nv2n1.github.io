---

title: "rpmrebuild(1)"
name: "rpmrebuild"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rpmrebuild/"
description: "rpmrebuild – a tool to build an rpm package from an installed package"
---

<p> rpmrebuild &#8211; a tool to build an rpm package from an installed package </p>
<h2>SYNOPSIS</h2>
<p> rpmrebuild [<i>option</i>] &lt;<i>packagename</i>&gt; </p>
<h2>DESCRIPTION</h2>
<p> rpmrebuild is a tool to build easily rpm package. it can be used to build an rpm file from an installed package (lost rpm) or to quickly make change to a package: just have your change on installed files and call rpmrebuild. </p>
<h2>OPTIONS</h2>
<dl>
<dt><code>-5 --md5-compat-digest</code></dt>
<dd> use rpm 4.4 compatible digest (md5)</dd>
<dt><code>-a, --additional</code>=&lt;<i>flags</i>&gt;</dt>
<dd> pass additional flags to <code>rpmbuild</code></dd>
<dt><code>-b, --batch</code></dt>
<dd> work in batch mode (no interactive query if files change)</dd>
<dt><code>--cap-from-db (default)</code></dt>
<dd> set files posix capabilities as saved in rpm database</dd>
<dt><code>--cap-from-fs</code></dt>
<dd> set files posix capabilities as installed files (do not force to original capabilities, saved in rpm database)</dd>
<dt><code>-c, --comment-missing</code>=&lt;<i>yes</i>|<i>no</i>&gt;</dt>
<dd> comment out in the specfile missing files. Default: <code>no</code>.</dd>
<dt><code>-D, --define</code>=&lt;<i>defines</i>&gt;</dt>
<dd> defines to be passed to rpmbuild.</dd>
<dt><code>-d, --directory</code>=&lt;<i>directory</i>&gt;</dt>
<dd> rpm package result will be written in <i>directory</i>.</dd>
<dt><code>-e, --edit-spec</code></dt>
<dd> alias to &#8211;edit-whole.</dd>
<dt><code>-f, --filter</code>=&lt;<i>command</i>&gt;</dt>
<dd> alias for <code>--change-spec-whole</code></dd>
<dt><code>-h, --help</code></dt>
<dd> output help information about all, but plugins option and exit.</dd>
<dt><code>--help-plugins</code></dt>
<dd> output help information about plugins options and exit.</dd>
<dt><code>-i, --include</code>=&lt;<i>file</i>&gt;</dt>
<dd> read more options from the file &#8216;file&#8217;.</dd>
<dt><code>-I, --install&gt;</dt>
<dd> install the created package</dd>
<dt>-k, --keep-perm</dt>
<dd> alias to --pug-from-fs</code></dd>
<dt><code>-l, --list-plugin</code></dt>
<dd> list installed plugins</dd>
<dt><code>-m, --modify</code>=&lt;<i>command</i>&gt;</dt>
<dd> alias to <code>--change-files</dd>
<dt>-n, --notest-install </code></dt>
<dd> do not test install at end of rpm building</dd>
<dt><code>-p, --package</code></dt>
<dd> use package file, not installed rpm (this option is like rpm&#8217;s -p option)</dd>
<dt><code>--pug-from-db (default)</code></dt>
<dd> set files permission, uid and gid as saved in rpm database</dd>
<dt><code>--pug-from-fs</code></dt>
<dd> keep installed files permission, uid and gid (do not force to original files permission, uid and gid saved in rpm database)</dd>
<dt><code>-P, --autoprovide</code></dt>
<dd> use rpm scripts to compute provides</dd>
<dt><code>-R, --autorequire</code></dt>
<dd> use rpm scripts to compute requires</dd>
<dt><code>-r, --release</code>=&lt;<i>version</i>&gt;</dt>
<dd> specify a release</dd>
<dt><code>-s, --spec-only</code>=&lt;<i>specfile</i>&gt;</dt>
<dd> do not rebuild package, only generate specfile. Can&#8217;t be used with <code>--change-files</code>.</dd>
<dt><code>-v, --verbose</code></dt>
<dd> verbose output</dd>
<dt><code>--debug</code></dt>
<dd> for debugging purposes : do not remove temporary files at end of work</dd>
<dt><code>-V, --version</code></dt>
<dd> output version information and exit.</dd>
<dt><code>-w, --warning</code></dt>
<dd> display some warnings if it detects a potential problem (for example, spec file which contains filename with globbing char).</dd>
<dt><code>-y, --verify</code>=&lt;<i>yes</i>|<i>no</i>&gt;</dt>
<dd> Turn on/off package verifying before processing. Default: <code>yes</code>. Can be turn off to get better performance.</dd></dl>
<p> PLUGINS OPTION </p>
<p> rpmrebuild use may be extended with plugins. Plugins are searched in <code>/usr/lib/rpmrebuild/plugins</code> and then in $PATH</p>
<dl>
<dt><code>--change-files</code>=&lt;<i>command</i>&gt;</dt>
<dd> Invoke plugin which change package&#8217;s files. Note, that these files are copied before to the temporary location, so installed package&#8217;s files not changed.<br/>
 Can&#8217;t be used with <code>--spec-only</code></dd></dl>
<p> <code>--change-spec-whole</code>=&lt;<i>command</i>&gt;<br/>
 <code>--edit-whole</p>
<dl>
<dd> Invoke plugin or editor to change specfile.</dd></dl>
<p> --change-spec-preamble</code>=&lt;<i>command</i>&gt;<br/>
 <code>--edit-preamble </p>
<p> --change-spec-conflicts</code>=&lt;<i>command</i>&gt;<br/>
 <code>--edit-conflicts </p>
<p> --change-spec-obsoletes</code>=&lt;<i>command</i>&gt;<br/>
 <code>--edit-obsoletes </p>
<p> --change-spec-provides</code>=&lt;<i>command</i>&gt;<br/>
 <code>--edit-provides </p>
<p> --change-spec-requires</code>=&lt;<i>command</i>&gt;<br/>
 <code>--edit-requires </p>
<p> --change-spec-suggests</code>=&lt;<i>command</i>&gt;<br/>
 <code>--edit-suggests </p>
<p> --change-spec-enhances</code>=&lt;<i>command</i>&gt;<br/>
 <code>--edit-enhances </p>
<p> --change-spec-description</code>=&lt;<i>command</i>&gt;<br/>
 <code>--edit-description </p>
<p> --change-spec-files</code>=&lt;<i>command</i>&gt;<br/>
 <code>--edit-files </p>
<p> --change-spec-triggers</code>=&lt;<i>command</i>&gt;<br/>
 <code>--edit-triggers </p>
<p> --change-spec-pre</code>=&lt;<i>command</i>&gt;<br/>
 <code>--edit-pre </p>
<p> --change-spec-post</code>=&lt;<i>command</i>&gt;<br/>
 <code>--edit-post </p>
<p> --change-spec-preun</code>=&lt;<i>command</i>&gt;<br/>
 <code>--edit-preun </p>
<p> --change-spec-postun</code>=&lt;<i>command</i>&gt;<br/>
 <code>--edit-postun </p>
<p> --change-spec-pretrans</code>=&lt;<i>command</i>&gt;<br/>
 <code>--edit-postrans </p>
<p> --change-spec-postrans</code>=&lt;<i>command</i>&gt;<br/>
 <code>--edit-postrans </p>
<p> --change-spec-verifyscript</code>=&lt;<i>command</i>&gt;<br/>
 <code>--edit-verifyscript </p>
<p> --change-spec-changelog</code>=&lt;<i>command</i>&gt;<br/>
 <code>--edit-changelog </p>
<dl>
<dd> Invoke plugin or editor to change preamble, conflicts, obsoletes, provides, requires, description, files, triggers, preinstall, postinstall, preuninstall, postuninstall, verifyscript or changelog.<br/>
 None of these options can be specified after --change-spec-whole</code> or <code>--edit-whole</code>. </dd>
</dl>
<h2>INCLUDE FILES</h2>
<p> Any of the rpmrebuild&#8217;s LONG option can be specified on the command line or in the include file (file specified with -i/&#8211;include option). </p>
<p> Include files are also searched in the <code>/usr/lib/rpmrebuild/plugins</code> directory. </p>
<p> Include file has following syntax.</p>
<dl>
<dt><code>comments</code></dt>
<dd> Any line begin with &#8216;#&#8217; or some number of whitespace and &#8216;#&#8217;.</dd>
<dt><code>empty line</code></dt>
<dd> empty line are ignored.</dd>
<dt><code>option line</code></dt>
<dd> option line is very similar to the option written on the command line. the limitation of the option line in the file are:</dd>
<dl>
<dl>
<dt>long option</dt>
<dd> should be used ONLY long options WITHOUT leading &#8211;.</dd>
<dt>option&#8217;s argument</dt>
<dd> option&#8217;s argument should not be quoted.</dd>
<dt>separator</dt>
<dd> option&#8217;s argument should be separated from option by spaces or tabs, not by equal (&#8216;=&#8217;) sign.</dd>
<dt>non-optional argument(s)</dt>
<dd> package name (non-optional argument) shouldn&#8217;t be specified in the include file.</dd></dl>
</dl>
</dl>
<p> For example, if command line looks like:</p>
<dl>
<dd> rpmrebuild &#8211;change-files=&quot;pgm1 a b c&quot; &#8211;change-spec-pre=&quot;pgm2 bb&quot; pkg</dd></dl>
<p> Then include file should be written like:</p>
<dl>
<dd> change-files pgm1 a b c<br/>
 change-spec-pre pgm2 bb
</dd></dl>
<h2>FILES</h2>
<dl>
<dt><code>~/.rpmmacros</code></dt>
<dd> is used by rpm when building packages (macros)</dd>
<dt><code>$RPMREBUILD_TMPDIR/work</code></dt>
<dd> directory where rpmrebuild put temporary files. </dd>
</dl>
<h2>ENVIRONMENT</h2>
<dl>
<dt><code>RPMREBUILD_TMPDIR</code></dt>
<dd> Directory for temporal files. If not set ~/.tmp/rpmrebuild.$$ is used.</dd>
<dt><code>RPMREBUILD_OPTS</code></dt>
<dd> This is another way to pass options to rpmrebuild (to use with care). It allows to change the default options on a host. For example to activate the un_prelink plugin, just set RPMREBUILD_OPTS=&quot;&#8211;include un_prelink.plug&quot;</dd>
<dt><code>VISUAL</code></dt>
<dd> used to specify an editor for specfile. if not set <code>EDITOR</code> variable examined.</dd>
<dt><code>EDITOR</code></dt>
<dd> used to specify an editor for specfile. if not set <code>vi</code> used. </dd>
</dl>
<h2>EXAMPLES</h2>
<p> Build an rpm package as closed as possible to original one: </p>
<p> <code>rpmrebuild --batch package</code> </p>
<p> Build a modified package: </p>
<p> <code>rpmrebuild --keep-perm package</code> </p>
<p> Build a rpm from another rpm file: </p>
<p> <code>rpmrebuild --package --filter filter /usr/src/redhat/i386/package-i386.rpm</code> </p>
<p> rebuild and sign the bash package </p>
<p> <code>rpmrebuild --additional &quot;--sign&quot; bash</code> </p>
<p> Rebuild rpm as legacy (rpm[23]) package: </p>
<p> <code>rpmrebuild --additional &quot;--nodirtokens&quot; bash</code> </p>
<p> Specify generated rpm name: </p>
<p> <code>rpmrebuild --define &quot;_rpmfilename %%{NAME}.rpm&quot; bash</code> </p>
<p> Change package interactive </p>
<p> <code>rpmrebuild --package --change-files &quot;/bin/bash&quot; /some/place/bash.rpm</code> </p>
<p> Change package non-interactive </p>
<p> <code>rpmrebuild --package --change-files &quot;a.sh &amp;&amp; b.sh&quot; /some/place/bash.rpm</code> </p>
<p> if you have problem with rpm building, and if you know specfile syntax, you can also edit it: </p>
<p> <code>rpmrebuild --edit-whole package</code> </p>
<p> batch change of version tag </p>
<p> <code>rpmrebuild --change-spec-preamble=&#8217;sed -e &quot;s/^Version:.*/Version: YourVersion/&quot;&#8217; YourPackage</code> </p>
<h2>AUTHORS</h2>
<p> Eric Gerbier &lt;gerbier [at] users.sourceforge.net&gt;<br/>
 Valery Reznic &lt;valery_reznic [at] users.sourceforge.net&gt;</p>
<dl>
<dt>See &lt;URL:<a rel="nofollow" href="http://rpmrebuild.sourceforge.net/">http://rpmrebuild.sourceforge.net/</a>&gt;.</dt>
</dl>
<h2>NOTES</h2>
<dl>
<dt>rpmrebuild can not reproduce exactly a package, so</dt>
<dd>
 &#8211; md5 checksum will not match original ones.<br/>
 &#8211; gpg or pgp signatures are lost</dd>
<dt>packages which contains file with globbing characters (* .. ? ) will not build</dt>
</dl>
<h2>COPYRIGHT</h2>
<p> rpmrebuild is copyright (C) 2002 by Eric Gerbier.<br/>
 this program is distributed under GNU General Public License<br/>
 It is provided &quot;as is&quot;, without any express or implied warranties.<br/>
 See the file COPYING for details. </p>
<h2>SEE ALSO</h2>
<p> <a href="/docs/linux/man/8-rpm/">rpm</a>(8), <a href="/docs/linux/man/8-rpmbuild/">rpmbuild</a>(8), <a href="/docs/linux/man/1-rpmrebuild_plugins/">rpmrebuild_plugins</a>(1), &#8216;man -k rrp&#8217; for plugins specific manpages. </p>
