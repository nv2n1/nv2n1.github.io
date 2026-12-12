---

title: "repoquery(1)"
name: "repoquery"
section: "1"
letter: "r"
url: "/docs/linux/man/1-repoquery/"
description: "repoquery – query information from Yum repositories"
---

<p> repoquery &#8211; query information from Yum repositories</p>
<h2>SYNOPSIS</h2>
<p> <code>repoquery</code> [options] &lt;item &#8230;&gt;<br/>
 <code>repoquery</code> -a [options]</p>
<h2>DESCRIPTION</h2>
<p> <code>repoquery</code> is a program for querying information from YUM repositories similarly to rpm queries. </p>
<h2>GENERAL OPTIONS</h2>
<dl>
<dt><code>--querytags</code></dt>
<dd> List valid queryformat tags and exit..</dd>
<dt><code>--version</code></dt>
<dd> Report program version and exit.</dd>
<dt><code>--repoid=&lt;repo&gt;</code></dt>
<dd> Specify which repository to query. Using this option disables all repositories not explicitly enabled with &#8211;repoid option (can be used multiple times). By default repoquery uses whatever repositories are enabled in YUM configuration.</dd>
<dt><code>--enablerepo=&lt;repo&gt;</code></dt>
<dd> In addition to the default set, query the given additional repository, even if it is disabled in YUM configuration. Can be used multiple times.</dd>
<dt><code>--disablerepo=&lt;repo&gt;</code></dt>
<dd> Do not query the given repository, even if it is enabled in YUM configuration. Can be used multiple times.</dd>
<dt><code>--repofrompath=&lt;repoid&gt;,&lt;path/url&gt;</code></dt>
<dd> Specify a path or url to a repository (same path as in a baseurl) to add to the repositories for this query. This option can be used multiple times. If you want to view only the pkgs from this repository combine this with &#8211;repoid. The repoid for the repository is specified by &lt;repoid&gt;.</dd>
<dt><code>--plugins</code></dt>
<dd> Enable YUM plugin support.</dd>
<dt><code>-q, --query</code></dt>
<dd> For rpmquery compatibility, doesn&#8217;t do anything.</dd>
<dt><code>-h, --help</code></dt>
<dd> Help; display a help message and then quit.</dd>
<dt><code>--quiet</code></dt>
<dd> Run quietly: no warnings printed to stderr.</dd>
<dt><code>--verbose</code></dt>
<dd> Produce verbose output.</dd>
<dt><code>-C, --cache</code></dt>
<dd> Tells repoquery to run entirely from YUM cache &#8211; does not download any metadata or update the cache. Queries in this mode can fail or give partial/incorrect results if the cache isn&#8217;t fully populated beforehand with eg &quot;yum makecache&quot;.</dd>
<dt><code>--tempcache</code></dt>
<dd> Create and use a private cache instead of the main YUM cache. This is used by default when run as non-root user.</dd>
<dt><code>-c &lt;config file&gt;, --config=&lt;config file&gt;</code></dt>
<dd> Use alternative config file (default is /etc/yum.conf).</dd>
<dt><code>--releasever=version</code></dt>
<dd> Pretend the current release version is the given string. This is very useful when combined with &#8211;installroot. You can also use &#8211;releasever=/ to take the releasever information from outside the installroot. Note that with the default upstream cachedir, of /var/cache/yum, using this option will corrupt your cache (and you can use $releasever in your cachedir configuration to stop this).</dd>
<dt><code>--installroot=root</code></dt>
<dd> Specifies an alternative installroot, relative to which all packages will be installed. Think of this like doing &quot;chroot &lt;root&gt; yum&quot; except using &#8211;installroot allows yum to work before the chroot is created. Note: You may also want to use the option &#8211;releasever=/ when creating the installroot as otherwise the $releasever value is taken from the rpmdb within the installroot (and thus. will be empty, before creation).</dd>
<dt><code>--setopt=option=value</code></dt>
<dd> Set any config option in yum config or repo files. For options in the global config just use: &#8211;setopt=option=value for repo options use: &#8211;setopt=repoid.option=value </dd>
</dl>
<h2>PACKAGE QUERY OPTIONS</h2>
<dl>
<dt><code>-i, --info</code></dt>
<dd> Show general information about package similarly to &quot;rpm -qi&quot;</dd>
<dt><code>-l, --list</code></dt>
<dd> List files in package.</dd>
<dt><code>-R, --requires</code></dt>
<dd> List package dependencies.</dd>
<dt><code>--resolve</code></dt>
<dd> When used with &#8211;requires, resolve capabilities to originating packages.</dd>
<dt><code>--provides</code></dt>
<dd> List capabilities package provides.</dd>
<dt><code>--obsoletes</code></dt>
<dd> List capabilities obsoleted by package.</dd>
<dt><code>--conflicts</code></dt>
<dd> List capabilities conflicting with package.</dd>
<dt><code>--changelog</code></dt>
<dd> List package changelog.</dd>
<dt><code>--location</code></dt>
<dd> Show a location where the package could be downloaded from. For example: <code>wget `repoquery --location yum`</code></dd>
<dt><code>-s, --source</code></dt>
<dd> Show package source RPM name.</dd>
<dt><code>--srpm</code></dt>
<dd> Operate on corresponding source RPM.</dd>
<dt><code>--groupmember PACKAGE</code></dt>
<dd> List the repodata groups (yumgroups.xml) belongs to (if any).</dd>
<dt><code>--nvr</code></dt>
<dd> Use name-version-release output format (rpm query default)</dd>
<dt><code>--nevra</code></dt>
<dd> Use name-epoch:version-release.architecture output format (default)</dd>
<dt><code>--envra</code></dt>
<dd> Use epoch:name-version-release.architecture output format (easier to parse than nevra)</dd>
<dt><code>--qf=FORMAT, --queryformat=FORMAT</code></dt>
<dd> Specify custom output format for queries. You can add &quot;:date&quot;, &quot;:day&quot; and &quot;:isodate&quot; to all the tags that are a time, and you can add &quot;:k&quot;, &quot;:m&quot;, &quot;:g&quot;, &quot;:t&quot; and &quot;:h&quot; to sizes. You can also specify field width as in sprintf (Eg. %-20{name})</dd>
<dt><code>--output [text|ascii-tree|dot-tree]</code></dt>
<dd> Output format which can be used with &#8211;requires/&#8211;whatrequires/&#8211;obsoletes/&#8211;conflicts. Default output is &#8216;text&#8217;.</dd>
<dt><code>--level [all|any int]</code></dt>
<dd> In combination with &#8211;output ascii-tree|dot-tree this option specifies the number of level to print on the tree. Default level is &#8216;all&#8217;.</dd></dl>
<h2>PACKAGE SELECTION OPTIONS</h2>
<dl>
<dt><code>-a, --all</code></dt>
<dd> Query all available packages (for rpmquery compatibility / shorthand for repoquery &#8216;*&#8217;)</dd>
<dt><code>--show-duplicates</code></dt>
<dd> Query all versions of packages.</dd>
<dt><code>-f, --file FILE</code></dt>
<dd> Query package owning FILE.</dd>
<dt><code>--whatobsoletes CAPABILITY</code></dt>
<dd> Query all packages that obsolete CAPABILITY.</dd>
<dt><code>--whatconflicts CAPABILITY</code></dt>
<dd> Query all packages that conflict with CAPABILITY.</dd>
<dt><code>--whatprovides CAPABILITY</code></dt>
<dd> Query all packages that provide CAPABILITY.</dd>
<dt><code>--whatrequires CAPABILITY</code></dt>
<dd> Query all packages that require CAPABILITY.</dd>
<dt><code>--alldeps</code></dt>
<dd> When used with &#8211;whatrequires, look for non-explicit dependencies in addition to explicit ones (e.g. files and Provides in addition to package names). This is the default.</dd>
<dt><code>--exactdeps</code></dt>
<dd> When used with &#8211;whatrequires, search for dependencies only exactly as given. This is effectively the opposite of &#8211;alldeps.</dd>
<dt><code>--recursive</code></dt>
<dd> When used with &#8211;whatrequires, and &#8211;requires &#8211;resolve, query packages recursively.</dd>
<dt><code>--archlist=ARCH1[,ARCH2&#8230;]</code></dt>
<dd> Limit the query to packages of given architecture(s). Valid values are all architectures known to rpm/yum such as &#8216;i386&#8217; and &#8216;src&#8217; for source RPMS. Note that repoquery will now change yum&#8217;s &quot;arch&quot; to the first value in the archlist. So &quot;&#8211;archlist=i386,i686&quot; will change yum&#8217;s canonical arch to i386, but allow packages of i386 and i686.</dd>
<dt><code>--pkgnarrow=WHAT</code></dt>
<dd> Limit what packages are considered for the query. Valid values for WHAT are: installed, available, recent, updates, extras, all and repository (default).</dd>
<dt><code>--installed</code></dt>
<dd> Restrict query ONLY to installed pkgs &#8211; disables all repos and only acts on rpmdb. </dd>
</dl>
<h2>GROUP QUERY OPTIONS</h2>
<dl>
<dt><code>-i, --info</code></dt>
<dd> Show general information about group.</dd>
<dt><code>-l, --list</code></dt>
<dd> List packages belonging to (required by) group.</dd>
<dt><code>--grouppkgs=WHAT</code></dt>
<dd> Specify what type of packages are queried from groups. Valid values for WHAT are all, mandatory, default, optional.</dd>
<dt><code>--requires</code></dt>
<dd> List groups required by group.</dd></dl>
<h2>GROUP SELECTION OPTIONS</h2>
<dl>
<dt><code>-a</code></dt>
<dd> Query all available groups.</dd>
<dt><code>-g, --group</code></dt>
<dd> Query groups instead of packages.</dd></dl>
<h2>EXAMPLES</h2>
<dl>
<dt>List all packages whose name contains &#8216;perl&#8217;:</dt>
<dd> <code>repoquery &#8216;*perl*&#8217;</code></dd>
<dt>List all packages depending on openssl:</dt>
<dd> <code>repoquery --whatrequires openssl</code></dd>
<dt>List all package names and the repository they come from, nicely formatted:</dt>
<dd> <code>repoquery -a --qf &quot;%-20{repoid} %{name}&quot;</code></dd>
<dt>List name and summary of all available updates (if any), nicely formatted:</dt>
<dd> <code>repoquery -a --pkgnarrow=updates --qf &quot;%{name}:
%{summary}
&quot;</code></dd>
<dt>List optional packages in base group:</dt>
<dd> <code>repoquery -g --grouppkgs=optional -l base</code></dd>
<dt>List build requirements from &#8216;anaconda&#8217; source rpm:</dt>
<dd> <code>repoquery --requires anaconda.src</code></dd>
<dt>List packages which BuildRequire gail-devel</dt>
<dd> <code>repoquery --archlist=src --whatrequires gail-devel</code><br/>
&nbsp;&nbsp;NB: This command will only work if you have repositories enabled which include srpms. </dd>
</dl>
<h2>MISC</h2>
<dl>
<dt><code>Specifying package names</code></dt>
<dd> A package can be referred to in all queries with any of the following:</dd>
<dd>
 <code>name</code><br/>
 <code>name.arch</code><br/>
 <code>name-ver</code><br/>
 <code>name-ver-rel</code><br/>
 <code>name-ver-rel.arch</code><br/>
 <code>name-epoch:ver-rel.arch</code><br/>
 <code>epoch:name-ver-rel.arch</code></dd>
<dd> For example: <code>repoquery -l kernel-2.4.1-10.i686</code><br/>
 Additionally wildcards (shell-style globs) can be used. </dd>
</dl>
<h2>FILES</h2>
<p> As repoquery uses YUM libraries for retrieving all the information, it relies on YUM configuration for its default values like which repositories to use. Consult YUM documentation for details: </p>
<pre>
/etc/yum.conf
/etc/yum/repos.d/
/var/cache/yum/
</pre>
<h2>SEE ALSO</h2>
<pre>
<i>yum.conf (5)</i>
<a rel="nofollow" href="http://yum.baseurl.org/">http://yum.baseurl.org/</a>
</pre>
<h2>AUTHORS</h2>
<pre>
See the Authors file included with this program.
</pre>
<h2>BUGS</h2>
<p> There are of course no bugs, but should you find any, you should first consult the FAQ section on <a rel="nofollow" href="http://yum.baseurl.org/wiki/Faq">http://yum.baseurl.org/wiki/Faq</a> and if unsuccessful in finding a resolution contact the mailing list: yum-devel [at] lists.baseurl.org. To file a bug use <a rel="nofollow" href="http://bugzilla.redhat.com">http://bugzilla.redhat.com</a> for Fedora/RHEL/Centos related bugs and <a rel="nofollow" href="http://yum.baseurl.org/report">http://yum.baseurl.org/report</a> for all other bugs. </p>
