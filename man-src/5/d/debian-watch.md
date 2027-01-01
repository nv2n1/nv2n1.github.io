---
title: "debian-watch(5)"
name: "debian-watch"
section: "5"
letter: "d"
url: "/docs/linux/man/5-debian-watch/"
description: "debian/watch – Format specification for version 5"
---

<p>debian/watch – Format specification for version 5</p> <h2>DESCRIPTION</h2>
<p>This document describes the version format of <i>debian/watch</i> <i>(version 5)</i>.</p> <h2>FORMAT OF THE WATCH FILE, VERSION 5</h2>
<p>The version 5 format of <i>debian/watch</i> can be summarized as follows:</p>
<ul> <li>File is written using rfc822-style, like other Debian files.</li> <li>Key names are case-insensitive.</li> <li>Hyphens in key names are ignored. <b>Matching-Pattern</b> is equivalent to <b>Matchingpattern</b></li> <li>A line started by <b>#</b> (hash) is a comment line and dropped.</li> <li>First paragraph</li>
</ul> <dl> 
<dt>•</dt> 
<dd>The first non-comment line of the first paragraph is:</dd>
</dl> <dl> 
<dt><b>Version: 5</b></dt> 

</dl> <p>This is a required line and the recommended version number.</p> <dl> 
<dt>•</dt> 
<dd>All other options inserted into first paragraph are used as default values for next paragraphs</dd>
</dl> 
<ul> <li>The following paragraphs (watch sources) specify the rules for the selection of the candidate upstream tarball URLs:</li> <li>You can disable uscan temporarily by adding &quot;Untrackable: &lt;reason&gt;&quot;  <pre>  Version: 5
  Untrackable: temporarily I don't want to update this
  Source: https://keeped-site-to-be-used-later/
  Matching-Pattern: .*@ANY_VERSION@@ARCHIVE_EXT@
    </pre> </li>
</ul> <ul> <li>The <b>Source:</b> field is required. It gives the URL where <b>uscan</b> will look at candidate upstream tarballs.</li> <li>The <b>Matching-Pattern</b> field is recommended. It specifies the full string matching pattern for hrefs in the web page. <b>uscan</b> provides also templates that fill this field automatically <i>(see below)</i>. Default value: &quot;(?:@PACKAGE@)?@ANY_VERSION@@ARCHIVE_EXT@&quot;.</li>
</ul> <p>Other available fields are described in <b>WATCH FILE OPTIONS</b>.</p> <h2>WATCH FILE OPTIONS</h2> <h3>Substitutions</h3>
<p>There are a few special strings which are substituted by <b>uscan</b> to make it easy to write the watch file.</p>
<dl> 
<dt><b>@PACKAGE</b><b>@</b></dt> 
<dd>This is substituted with the source package name found in the first line of the <i>debian/changelog</i> file.</dd> 
<dt><b>@COMPONENT</b><b>@</b></dt> 
<dd>This is substituted with the component name that uscan is currently handling. Value is empty if used in main paragraph.</dd> 
<dt><b>@ANY_VERSION</b><b>@</b></dt> 
<dd>This is substituted by the generic upstream version regex <i>(capturing)</i>.  <pre>  [-_]?[Vv]?(\d[\-+\.:\~\da-zA-Z]*)
    </pre> </dd> 
<dt><b>@SEMANTIC_VERSION</b><b>@</b></dt> 
<dd>This is substituted by the regex given by &lt;https://semver.org&gt; <i>(capturing)</i>.  <pre>  [-_]?[Vv]?((?:0|[1-9]\d*)\.(?:0|[1-9]\d*)\.(?:0|[1-9]\d*)(?:-(?:(?:0|[1-9]\d*|\d*[a-zA-Z-][0-9a-zA-Z-]*)(?:\.(?:0|[1-9]\d*|\d*[a-zA-Z-][0-9a-zA-Z-]*))*))?(?:\+(?:[0-9a-zA-Z-]+(?:\.[0-9a-zA-Z-]+)*))?)
    </pre> <p>This captures &quot;semantic versions&quot; <i>(i.e. &quot;</i><i>&quot;((MAJOR.MINOR.PATCH)(-PRERELEASE)?(+BUILD)?)&quot;</i><i>&quot;)</i>. For example:</p> </dd>
</dl> <ul> <li>1.2.3</li> <li>1.2.3-beta.1</li> <li>1.2.3-beta.1+build.20250720</li>
</ul> 
<dl> 
<dt><b>@STABLE_VERSION</b><b>@</b></dt> 
<dd>Stable versions according to the rules of semantic versioning <i>(see &lt;https://semver.org&gt;)</i>: this is substituted by pure digit upstream version regex with exactly 3 numbers: &quot;MAJOR.MINOR.PATCH&quot; <i>(capturing)</i>.  <pre>  [-_]?[Vv]?((?:[1-9]\d*)(?:\.\d+){2}))
    </pre> </dd> 
<dt><b>@ARCHIVE_EXT</b><b>@</b></dt> 
<dd>This is substituted by the typical archive file extension regex <i>(non-capturing)</i>.  <pre>  (?i)(?:\.(?:tar\.xz|tar\.bz2|tar\.gz|tar\.zstd?|zip|tgz|tbz|txz))
    </pre> </dd> 
<dt><b>@SIGNATURE_EXT</b><b>@</b></dt> 
<dd>This is substituted by the typical signature file extension regex <i>(non-capturing)</i>.  <pre>  (?i)(?:\.(?:tar\.xz|tar\.bz2|tar\.gz|tar\.zstd?|zip|tgz|tbz|txz))'(?:\.(?:asc|pgp|gpg|sig|sign))'
    </pre> </dd> 
<dt><b>@DEB_EXT</b><b>@</b></dt> 
<dd>This is substituted by the typical Debian extension regexp <i>(capturing)</i>.  <pre>  [\+~](debian|dfsg|ds|deb)(\.)?(\d+)?$
    </pre> </dd>
</dl>
<p>Some file extensions are not included in the above intentionally to avoid false positives. You can still set such file extension patterns manually.</p> <h3>Common options</h3>
<ul> <li><b>Template</b> <p>Templates simplify the write of <b>debian/watch</b> files. See <b>uscan-templates</b>(5).</p> </li> <li><b>Source</b> <i>&lt;url&gt;</i> <p>URL where <b>uscan</b> will look at candidate upstream tarballs <i>(required unless a template is used)</i></p> </li> <li><b>Matching-Pattern:</b> <i>&lt;regex&gt;</i> <p>It specifies the full string matching pattern for hrefs in the web page. <b>uscan</b> provides also templates that fill this field automatically <i>(see below)</i>:</p> </li> <li><b>Version-Schema</b> <i>&lt;schema&gt;</i> <p>The following values are accepted:</p> </li>
</ul> <ul> <li><b>previous</b>: used when previous source contains <b>Pgp-Mode</b> <i>(see &quot;GPG/PGP options&quot;)</i>.</li> <li><b>group</b>: Debian version is then built with all sources declared as &quot;<b>Version-Schema: group</b>&quot; <i>(see &quot;Grouped package&quot;)</i>.</li> <li><b>checksum</b>: see &quot;Grouped package&quot;. When &quot;<b>Version-Schema: checksum</b>&quot; is declared in global paragraph, it is applied to all source except the first one which is declared as &quot;group&quot;.</li>
</ul> 
<ul> <li><b>Version-Separator</b> <i>&lt;separator&gt;</i>: string used to assemble component versions when <b>Version-Schema</b> is set to &quot;group&quot; or &quot;checksum&quot;. The default value is &quot;<b>+~</b>&quot;. This parameter must be in the first paragraph <i>(just after &quot;Version&quot;)</i>, else it will be ignored.</li> <li><b>Update-Script:</b> <i>&lt;script&gt;</i>: <p>This optional line in <i>debian/watch</i> means to execute <i>script</i> with appropriate arguments provided by <b>uscan</b> <i>(default: no action)</i>. See &quot;Custom script&quot; in uscan for more details on these scripts and &quot;HISTORY AND UPGRADING&quot; in uscan for how <b>uscan</b> invokes the custom <i>script</i> (or uupdate).</p> </li>
</ul> <h3>Component options</h3>
<dl> 
<dt><b>Component:</b> <i>&lt;component&gt;</i></dt> 
<dd>Set the name of the secondary source tarball as &quot;<i>&lt;spkg&gt;_&lt;oversion&gt;.orig-&lt;component&gt;.tar.gz</i>&quot; for a <b>MUT</b> package <i>(multiple upstream tarballs package)</i>.</dd> 
<dt><b>Ctype:</b> <i>&lt;component-type&gt;</i></dt> 
<dd>Set the type of component <i>(only &quot;nodejs&quot; and &quot;perl&quot; are available for now)</i>. This will help uscan to find current version if component version is ignored. <p>When using <b>Ctype: nodejs</b>, uscan tries to find a version in &quot;package.json&quot;, when using <b>Ctype: perl</b>, uscan tries to find a version in &quot;META.json&quot;. If a version is found, it is used as current version for this component, regardless version found in Debian version string. This permits a better change detection when using <i>ignore</i> or <i>checksum</i> as Debian version.</p> </dd> 
<dt><b>Version-Constraint:</b> <i>&lt;type&gt;</i></dt> 
<dd>Add a constraint when downloading the component. Only one value is accepted for now:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>same</b>, version must be identic as main source version</dd>
</dl>  <h3>Repack options</h3>
<dl> 
<dt><b>Compression: </b><i>&lt;method&gt;</i></dt> 
<dd>Set the compression <i>method</i> when the tarball is repacked (persistent). <p>Available <i>method</i> values are what mk-origtargz supports, so <b>xz</b>, <b>gzip</b> (alias <b>gz</b>), <b>bzip2</b> (alias <b>bz2</b>), <b>lzma</b>, <b>default</b>. The default method is currently <b>xz</b>. When uscan is launched in a debian source repository which format is &quot;1.0&quot; or undefined, the method switches to <b>gzip</b>.</p> <p>Please note the repacking of the upstream tarballs by <b>mk-origtargz</b> happens only if one of the following conditions is satisfied:</p> </dd>
</dl> <ul> <li><b>USCAN_REPACK</b> is set in the devscripts configuration. See &quot;DEVSCRIPTS CONFIGURATION VARIABLES&quot; in <b><a href="/docs/linux/man/1-uscan/">uscan</a></b>(1).</li> <li><b>--repack</b> is set on the commandline. See &quot;COMMANDLINE OPTIONS&quot; in <b><a href="/docs/linux/man/1-uscan/">uscan</a></b>(1).</li> <li><b>repack</b> is set in the watch line as <b>Repack: yes</b>.</li> <li>The upstream archive is of <b>zip</b> type including <b>jar</b>, <b>xpi</b>, ...</li> <li>The upstream archive is of <b>zstd</b> (Zstandard) type.</li> <li><b>Files-Excluded</b> or <b>Files-Excluded-</b><i>component</i> stanzas are set in <i>debian/copyright</i> to make <b>mk-origtargz</b> invoked from <b>uscan</b> remove files from the upstream tarball and repack it. See &quot;COPYRIGHT FILE EXAMPLES&quot; in <b><a href="/docs/linux/man/1-uscan/">uscan</a></b>(1) and <b><a href="/docs/linux/man/1-mk-origtargz/">mk-origtargz</a></b>(1).</li>
</ul> 
<dl> 
<dt><b>Repack</b></dt> 
<dd>When set to <b>yes</b>, force repacking of the upstream tarball using the compression <i>method</i>.</dd> 
<dt><b>Repacksuffix:</b> <i>&lt;suffix&gt;</i></dt> 
<dd>Add <i>suffix</i> to the Debian package upstream version only when the source tarball is repackaged. This rule should be used only for a single upstream tarball package. &quot;+dfsg&quot; or &quot;+ds&quot; or &quot;+repack&quot; are the common values used here <i>(sometime followed by a digit)</i>.</dd>
</dl> <dl> 
<dt><b>+dfsg</b> is used when some non-free files are removed</dt> 
 
<dt><b>+ds</b> is used when some files are removed for another reason <i>(useless,...)</i>.</dt> 
 
<dt><b>+repack</b> is used when source was re-downloaded without version number change</dt> 
 
<dt><b>Unzip-Opt:</b> <i>&lt;options&gt;</i></dt> 
<dd>Add the extra options to use with the <b>unzip</b> command, such as <b>-a</b>, <b>-aa</b>, and <b>-b</b>, when executed by <b>mk-origtargz</b>.</dd>
</dl>  <h3>Download options</h3>
<dl> 
<dt><b>Mode:</b> <i>&lt;mode&gt;</i></dt> 
<dd>Set the archive download <i>mode</i>.</dd>
</dl> <dl> 
<dt><b>LWP</b></dt> 
<dd>This mode is the default one which downloads the specified tarball from the archive URL on the web. Automatically internal <b>mode</b> value is updated to either <b>http</b> or <b>ftp</b> by URL.</dd> 
<dt><b>git</b></dt> 
<dd>This mode accesses the upstream git repository directly with the <b>git</b> command and packs the source tree with the specified tag via <i>matching-pattern</i> into <i>spkg-version</i><b>.tar.xz</b>. <p>For git mode, <i>matching-pattern</i> specifies the full string matching pattern for tags instead of hrefs.</p> <p>Usually <i>matching-pattern</i> should be set to <b>refs/tags/</b><i>tag-matching-pattern</i>. Then <b>uscan</b> scans the repository for matching tags, using <b>git ls-remote</b>, and downloads source in git form with <b>git clone</b>, using the relevant tag. The upstream version is extracted from concatenating the matched parts in <b>(</b> ... <b>)</b> with <b>.</b> . See &quot;WATCH FILE EXAMPLES&quot;.</p> <p>If <i>matching-pattern</i> is set to <b>HEAD</b>, <b>uscan</b> downloads source from the <b>HEAD</b> of the git repository and the pertinent <i>version</i> is automatically generated with the date and hash of the <b>HEAD</b> of the git repository. If <i>matching-pattern</i> is set to <b>heads/</b><i>branch</i>, <b>uscan</b> downloads source from the named <i>branch</i> of the git repository. In both these cases, the upstream repository must be <b>git clone</b>'d even with <b>uscan --no-download</b>. This is very heavyweight, especially for Debian's QA infrastructure. So <b>this configuration is a last resort</b>: if the upstream publishes the released tarball via its web interface, please use it instead of git mode with <b>HEAD</b> or <b>heads</b>.</p> <p>When downloading, the local repository is created temporarily as either a bare git repository or a cloned git repository if <b>Git-Modules</b> is specified. The tarball is then generated from the temporary git repository and saved in the destination directory.</p> <p>The temporary repository is normally erased after <b>uscan</b> execution but is kept if the <b>--debug</b> option is specified.</p> <p>If the current directory is a git repository and the searched repository is listed among the registered &quot;remotes&quot;, then <b>uscan</b> will use it instead of cloning separately. The only local change is that <b>uscan</b> will run a &quot;fetch&quot; command to refresh the repository.</p> </dd> 
<dt><b>svn</b></dt> 
<dd>This mode accesses the upstream Subversion archive directly with the <b>svn</b> command and packs the source tree. <p>For svn mode, <i>matching-pattern</i> specifies the full string matching pattern for directories under Subversion repository directory, specified via URL. The upstream version is extracted from concatenating the matched parts in <b>(</b> ... <b>)</b> with <b>.</b> .</p> <p>If <i>matching-pattern</i> is set to <b>HEAD</b>, <b>uscan</b> downloads the latest source tree of the URL. The upstream version is then constructed by appending the last revision of the URL to <b>0.0~svn</b>.</p> <p>As commit signing is not possible with Subversion, the default <b>pgpmode</b> is set to <b>none</b> when <b>mode=svn</b>. Settings of <b>pgpmode</b> other than <b>default</b> and <b>none</b> are reported as errors.</p> </dd>
</dl> 
<p><i>Git options</i></p>
<dl> 
<dt><b>Git-Pretty:</b> <i>&lt;rule&gt;</i></dt> 
<dd>Set the upstream version string to an arbitrary format when the <i>matching-pattern</i> is <b>HEAD</b> or <b>heads/</b><i>branch</i> for <b>git</b> mode. For the exact syntax, see the <b>git-log</b> manpage under <b>tformat</b>. The default is <b>Git-Pretty: 0.0~git%cd.%h</b>. No version mangling rule is necessary for this case. <p>When <b>Git-Pretty: describe</b> is used, the upstream version string is the output of the &quot;<b>git describe --tags | sed s/-/./g</b>&quot; command instead. For example, if the commit is the <b>5</b>-th after the last tag <b>v2.17.12</b> and its short hash is <b>ged992511</b>, then the string is <b>v2.17.12.5.ged992511</b>. For this case, it is recommended to add <b>Filename-Mangle: s/^(@PACKAGE@)-/$1-0.0~/</b> or <b>Filename-Mangle: s/^(@PACKAGE@-)v/$1/</b> to make the upstream version string suitable for Debian. Please note that in order for <b>Git-Pretty: describe</b> to function well, upstream need to avoid tagging with random alphabetic tags.</p> <p>Using <b>Git-Pretty: describe</b> also sets <b>Git-Mode: full</b> to make a full local clone of the repository automatically.</p> </dd> 
<dt><b>Git-Date:</b> <i>&lt;rule&gt;</i></dt> 
<dd>Set the date string used by the <b>Git-Pretty</b> option to an arbitrary format when the <i>Matching-Pattern</i> is <b>HEAD</b> or <b>heads/</b><i>branch</i> for <b>git</b> mode. For the exact syntax, see the <b>strftime</b> manpage. The default is <b>date=%Y%m%d</b>.</dd> 
<dt><b>Git-Export:</b> <i>&lt;mode&gt;</i></dt> 
<dd>Set the git archive export operation <i>mode</i>. The default is <b>Git-Export: default</b>. Set this to <b>Git-Export: all</b> to include all files in the .orig.tar archive, ignoring any <i>export-ignore</i> git attributes defined by the upstream. This option also applies to submodules, if <b>Git-Modules</b> is specified. <p>This option is valid only in git mode.</p> </dd> 
<dt><b>Git-Mode:</b> <i>&lt;mode&gt;</i></dt> 
<dd>Set the git clone operation <i>mode</i>. The default is <b>Git-Mode=shallow</b>. For some dumb git server, you may need to manually set <b>Git-Mode=full</b> to force full clone operation. <p>If the current directory is a git repository and the searched repository is listed among the registered &quot;remotes&quot;, then <b>uscan</b> will use it instead of cloning separately.</p> </dd> 
<dt><b>Git-Modules:</b> <i>&lt;modules&gt;</i></dt> 
<dd>Clone one or more submodules after cloning the main git repository. By default, <b>uscan</b> will clone none of the linked submodules to the git repository. <p>To clone all submodules, set <b>Git-Modules: all</b>.</p> <p>To clone selected submodules, use a semicolon-separated list. For example: <b>Git-Modules: m4;doc/common</b>.</p> </dd> 
<dt><b>Bare</b></dt> 
<dd>When set to <b>yes</b>, disable all site specific special case code such as URL redirector uses and page content alterations. (persistent)</dd>
</dl>
<p><i>GPG/PGP options</i></p>
<dl> 
<dt><b>Pgp-Mode:</b> <i>&lt;mode&gt;</i></dt> 
<dd>Set the OpenPGP signature verification <b>mode</b>.</dd>
</dl> <dl> 
<dt><b>auto</b></dt> 
<dd><b>uscan</b> checks possible URLs for the signature file and autogenerates a <b>Pgp-Sig-Url-Mangle</b> rule to use it.</dd> 
<dt><b>default</b></dt> 
<dd>Use <b>Pgp-Sig-Url-Mangle:</b> <i>&lt;rules&gt;</i> to generate the candidate upstream signature file URL string from the upstream tarball URL. (default) <p>If the specified <b>Pgp-Sig-Url-Mangle</b> is missing, <b>uscan</b> checks possible URLs for the signature file and suggests adding a <b>Pgp-Sig-Url-Mangle</b> rule.</p> </dd> 
<dt><b>mangle</b></dt> 
<dd>Use <b>Pgp-Sig-Url-Mangle:</b> <i>&lt;rules&gt;</i> to generate the candidate upstream signature file URL string from the upstream tarball URL.</dd> 
<dt><b>next</b></dt> 
<dd>Verify this downloaded tarball file with the signature file specified in the next watch line. The next watch line must be <b>Pgp-Mode: previous</b>. Otherwise, no verification occurs.</dd> 
<dt><b>previous</b></dt> 
<dd>Verify the downloaded tarball file specified in the previous watch line with this signature file. The previous watch line must be <b>Pgp-Mode: next</b>.</dd> 
<dt><b>self</b></dt> 
<dd>Verify the downloaded file <i>foo.ext</i> with its self signature and extract its content tarball file as <i>foo</i>.</dd> 
<dt><b>gittag</b></dt> 
<dd>Verify tag signature if <b>mode=git</b>.</dd> 
<dt><b>none</b></dt> 
<dd>No signature available <i>(No warning)</i>.</dd>
</dl> 
<dl> 
<dt><b>Decompress</b></dt> 
<dd>When set to <b>yes</b>, decompress compressed archive before the OpenPGP signature verification.</dd>
</dl>
<p><i>Parsing options</i></p>
<dl> 
<dt><b>Search-Mode:</b> <i>&lt;mode&gt;</i></dt> 
<dd>Set the parsing search mode:</dd>
</dl> <dl> 
<dt><b>html</b> <i>(default)</i>: search pattern in &quot;href&quot; parameter of &lt;a&gt; HTML tags</dt> 
 
<dt><b>plain</b>: search pattern in the full page</dt> 
<dd>This is useful if page content is not HTML but JSON. Example with npmjs.com:  <pre>  Version: 5
  Search-Mode: plain
  Source: https://registry.npmjs.org/aes-js
  Matching-Pattern: https://registry.npmjs.org/aes-js/-/aes-js-(\d[\d\.]*)@ARCHIVE_EXT@
    </pre> </dd>
</dl> 
<p><i>HTTP options</i></p>
<dl> 
<dt><b>User-Agent:</b> <i>&lt;user-agent-string&gt;</i></dt> 
<dd>Set the user-agent string used to contact the HTTP(S) server as <i>user-agent-string</i>. (persistent)</dd>
</dl>
<p><i>Metacpan options</i></p>
<dl> 
<dt><b>Maturity:</b> <i>&lt;maturity&gt;</i></dt> 
<dd>Select the kind of CPAN releases to look at. This option is valid only in <b>metacpan</b> mode.</dd>
</dl> <dl> 
<dt><b>released</b> <i>(default)</i>: consider only stable releases</dt> 
 
<dt><b>developer</b>: consider only developer releases, <i>i.e.</i> releases whose version contains a <b>_</b> or whose archive name ends with <b>-TRIAL</b></dt> 
 
<dt><b>any</b>: consider all releases</dt> 

</dl> <p>MetaCPAN strips the developer suffix from the version it reports <i>(</i><b><i>v1.0.901</i></b><i> for Carton-v1.0.901-TRIAL.tar.gz)</i>; <b>uscan</b> restores it so that a developer release isn't mistaken for the final one. As a <b>-</b> can't be used in a Debian upstream version and always introduces a pre-release marker here <i>(</i><b><i>-TRIAL</i></b><i>, </i><b><i>-alpha1</i></b><i>, ...)</i>, it is replaced by a <b>~</b>, which sorts such a version before the matching final release.</p> <h3>Filename and version manipulations</h3>
<dl> 
<dt><b>Dversion-Mangle:</b> <i>&lt;rules&gt;</i></dt> 
<dd>Normalize the last upstream version string found in <i>debian/changelog</i> to compare it to the available upstream tarball version. Removal of the Debian specific suffix such as <b>s/@DEB_EXT@//</b> is usually done here. <p>You can also use &quot;<b>Dversion-Mangle: auto</b>&quot;, this is exactly the same than &quot;<b>Dversion-Mangle: s/@DEB_EXT@//</b>&quot;</p> </dd> 
<dt><b>Dirversion-Mangle:</b> <i>&lt;rules&gt;</i></dt> 
<dd>Normalize the directory path string matching the regex in a set of parentheses of <b>http://</b><i>URL</i> as the sortable version index string. This is used as the directory path sorting index only. <p>Substitution such as <b>s/PRE/~pre/; s/RC/~rc/</b> may help.</p> </dd> 
<dt><b>Page-Mangle:</b> <i>&lt;rules&gt;</i></dt> 
<dd>Normalize the downloaded web page string. (Don't use this unless this is absolutely needed. Generally, <b>g</b> flag is required for these <i>rules</i>.) <p>This is handy if you wish to access Amazon AWS or Subversion repositories in which &lt;a href=&quot;...&quot;&gt; is not used.</p> </dd> 
<dt><b>Uversion-Mangle:</b> <i>&lt;rules&gt;</i></dt> 
<dd>Normalize the candidate upstream version strings extracted from hrefs in the source of the web page. This is used as the version sorting index when selecting the latest upstream version. <p>Substitution such as <b>s/PRE/~pre/; s/RC/~rc/</b> may help.</p> <p>You can also use &quot;<b>Uversion-Mangle: auto</b>&quot;, this is exactly the same than &quot;<b>Uversion-Mangle: s/(\d)[_\.\-\+]?((?:RC|rc|pre|dev|beta|alpha)\d*)$/$1~$2/</b>&quot;</p> </dd> 
<dt><b>Version-Mangle:</b> <i>&lt;rules&gt;</i></dt> 
<dd>Syntactic shorthand for:  <pre>  Uversion-Mangle: &lt;rules&gt;
  Dversion-Mangle: &lt;rules&gt;
    </pre> </dd> 
<dt><b>hrefdecode=percent-encoding</b></dt> 
<dd>When set to <b>yes</b>, convert the selected upstream tarball href string from the percent-encoded hexadecimal string to the decoded normal URL string for obfuscated web sites. Only <b>percent-encoding</b> is available and it is decoded with <b>s/%([A-Fa-f\d]{2})/chr hex </b><b>$1</b><b>/eg</b>.</dd> 
<dt><b>Download-Url-Mangle:</b> <i>&lt;rules&gt;</i></dt> 
<dd>Convert the selected upstream tarball href string into the accessible URL for obfuscated web sites. This is run after <b>hrefdecode</b>.</dd> 
<dt><b>Filename-Mangle:</b> <i>&lt;rules&gt;</i></dt> 
<dd>Generate the upstream tarball filename from the selected href string if <i>matching-pattern</i> can extract the latest upstream version <i>&lt;uversion&gt;</i> from the selected href string. Otherwise, generate the upstream tarball filename from its full URL string and set the missing <i>&lt;uversion&gt;</i> from the generated upstream tarball filename. <p>Without this option, the default upstream tarball filename is generated by taking the last component of the URL and removing everything after any '?' or '#'.</p> <p>You can use here &quot;<b>Filename-Mangle: auto</b>&quot;, this is exactly the same than &quot;<b>Filename-Mangle: s/.*?(@ANY_VERSION@@ARCHIVE_EXT@)/@PACKAGE@-$1/</b>&quot; for main source or &quot;<b>Filename-Mangle: s/.*?(@ANY_VERSION@@ARCHIVE_EXT@)/@PACKAGE@-@COMPONENT@-$1/</b>&quot; for components.</p> </dd> 
<dt><b>Pgp-Sig-Url-Mangle:</b> <i>&lt;rules&gt;</i></dt> 
<dd>Generate the candidate upstream signature file URL string from the upstream tarball URL.</dd> 
<dt><b>Oversion-Mangle:</b> <i>&lt;rules&gt;</i></dt> 
<dd>Generate the version string <i>&lt;oversion&gt;</i> of the source tarball <i>&lt;spkg&gt;_&lt;oversion&gt;.orig.tar.gz</i> from <i>&lt;uversion&gt;</i>. This should be used to add a suffix such as <b>+dfsg</b> to a MUT package.</dd>
</dl>
<p>Here, the mangling rules apply the <i>rules</i> to the pertinent string. Multiple rules can be specified in a mangling rule string by making a concatenated string of each mangling <i>rule</i> separated by <b>;</b> (semicolon).</p>
<p>Each mangling <i>rule</i> cannot contain <b>;</b> (semicolon), <b>,</b> (comma), or <b>&quot;</b> (double quote).</p>
<p>Each mangling <i>rule</i> behaves as if a Perl command &quot;<i>$string</i><i></i> <b>=~</b> <i>rule</i>&quot; is executed. There are some notable details.</p>
<dl> 
<dt>•</dt> 
<dd><i>rule</i> may only use the <b>s</b>, <b>tr</b>, and <b>y</b> operations.</dd>
</dl> <dl> 
<dt><b>s/</b><i>regex</i><b>/</b><i>replacement</i><b>/</b><i>options</i></dt> 
<dd>Regex pattern match and replace the target string. Only the <b>g</b>, <b>i</b> and <b>x</b> flags are available. Use the <b>$1</b><b></b> syntax for back references (No <b>\1</b> syntax). Code execution is not allowed (i.e. no <b>(?{})</b> or <b>(??{})</b> constructs).</dd> 
<dt><b>y/</b><i>source</i><b>/</b><i>dest</i><b>/</b> or <b>tr/</b><i>source</i><b>/</b><i>dest</i><b>/</b></dt> 
<dd>Transliterate the characters in the target string.</dd>
</dl>  <h2>EXAMPLE OF EXECUTION</h2>
<p><b>uscan</b> reads the first entry in <i>debian/changelog</i> to determine the source package name and the last upstream version.</p>
<p>For example, if the first entry of <i>debian/changelog</i> is:</p>
<dl> 
<dt>•</dt> 
<dd><i>bar</i> (<b>3:2.03+dfsg-4</b>) unstable; urgency=low</dd>
</dl>
<p>then, the source package name is <i>bar</i> and the last Debian package version is <b>3:2.03+dfsg-4</b>.</p>
<p>The last upstream version is normalized to <b>2.03+dfsg</b> by removing the epoch and the Debian revision.</p>
<p>If the <b>Dversion-Mangle</b> rule exists, the last upstream version is further normalized by applying this rule to it. For example, if the last upstream version is <b>2.03+dfsg</b> indicating the source tarball is repackaged, the suffix <b>+dfsg</b> is removed by the string substitution <b>s/\+dfsg\d*$//</b> to make the (Dversion-Mangled) last upstream version <b>2.03</b> and it is compared to the candidate upstream tarball versions such as <b>2.03</b>, <b>2.04</b>, ... found in the remote site. Thus, set this rule as:</p>

<pre>  Dversion-Mangle: s/\+dfsg\d*$//
</pre>
<p><b>uscan</b> downloads a web page from <b>http://</b><i>URL</i> specified in <b>Source:</b> field.</p>
<ul> <li>If the directory name part of <b>Source:</b> has no parentheses, <b>(</b> and <b>)</b>, it is taken as verbatim.</li> <li>If the directory name part of <b>Source:</b> has parentheses, <b>(</b> and <b>)</b>, then <b>uscan</b> recursively searches all possible directories to find a page for the newest version. If a <b>Dirversion-Mangle</b> rule exists, the generated sorting index is used to find the newest version. If a specific version is specified for the download, the matching version string has priority over the newest version.</li>
</ul>
<p>For example, this <b>Source: http://</b><i>URL</i> may be specified as:</p>

<pre>  Source: http://www.example.org/@ANY_VERSION@/
</pre>
<p>Please note the trailing <b>/</b> in the above to make <b>@ANY_VERSION</b><b>@</b> as the directory.</p>
<p>If the <b>Page-Mangle</b> rule exists, the whole downloaded web page as a string is normalized by applying this rule to it. This is very powerful tool and needs to be used with caution. If other mangling rules can be used to address your objective, do not use this rule.</p>
<p>The downloaded web page is scanned for hrefs defined in the <b>&lt;a href=&quot;</b> <i>...</i> <b>&quot;&gt;</b> tag to locate the candidate upstream tarball hrefs. These candidate upstream tarball hrefs are matched by the Perl regex pattern <i>matching-pattern</i> such as <b>DL-(?:[\d\.]+?)/foo-(.+)\.tar\.gz</b> to narrow down the candidates. This pattern match needs to be anchored at the beginning and the end. For example, candidate hrefs may be:</p>
<ul> <li><b>DL-2.02/foo-2.02.tar.gz</b></li> <li><b>DL-2.03/foo-2.03.tar.gz</b></li> <li><b>DL-2.04/foo-2.04.tar.gz</b></li>
</ul>
<p>Here the matching string of <b>(.+)</b> in <i>matching-pattern</i> is considered as the candidate upstream version. If there are multiple matching strings of capturing patterns in <i>matching-pattern</i>, they are all concatenated with <b>.</b> (period) to form the candidate upstream version. Make sure to use the non-capturing regex such as <b>(?:[\d\.]+?)</b> instead for the variable text matching part unrelated to the version.</p>
<p>Then, the candidate upstream versions are:</p>
<ul> <li><b>2.02</b></li> <li><b>2.03</b></li> <li><b>2.04</b></li>
</ul>
<p>The downloaded tarball filename is basically set to the same as the filename in the remote URL of the selected href.</p>
<p>If the <b>Uversion-Mangle</b> rule exists, the candidate upstream versions are normalized by applying this rule to them. (This rule may be useful if the upstream version scheme doesn't sort correctly to identify the newest version.)</p>
<p>The upstream tarball href corresponding to the newest (Uversion-Mangled) candidate upstream version newer than the (Dversion-Mangled) last upstream version is selected.</p>
<p>If multiple upstream tarball hrefs corresponding to a single version with different extensions exist, the highest compression one is chosen. (Priority: <b>tar.xz &gt; tar.lzma &gt; tar.bz2 &gt; tar.gz</b>.)</p>
<p>If the selected upstream tarball href is the relative URL, it is converted to the absolute URL using the base URL of the web page. If the <b>&lt;base href=&quot;</b> <i> ... </i> <b>&quot;&gt;</b> tag exists in the web page, the selected upstream tarball href is converted to the absolute URL using the specified base URL in the base tag, instead.</p>
<p>If the <b>Download-Url-Mangle</b> rule exists, the selected upstream tarball href is normalized by applying this rule to it. (This is useful for some sites with the obfuscated download URL.)</p>
<p>If the <b>Filename-Mangle</b> rule exists, the downloaded tarball filename is generated by applying this rule to the selected href if <i>matching-pattern</i> can extract the latest upstream version <i>&lt;uversion&gt;</i> from the selected href string. Otherwise, generate the upstream tarball filename from its full URL string and set the missing <i>&lt;uversion&gt;</i> from the generated upstream tarball filename.</p>
<p>Without the <b>Filename-Mangle</b> rule, the default upstream tarball filename is generated by taking the last component of the URL and removing everything after any '?' or '#'.</p>
<p><b>uscan</b> downloads the selected upstream tarball to the parent <b>../</b> directory. For example, the downloaded file may be:</p>
<dl> 
<dt>•</dt> 
<dd><i>../foo-2.04.tar.gz</i></dd>
</dl>
<p>Let's call this downloaded version <b>2.04</b> in the above example generically as <i>&lt;uversion&gt;</i> in the following.</p>
<p>If the <b>Pgp-Sig-Url-Mangle</b> rule exists, the upstream signature file URL is generated by applying this rule to the (Download-Url-Mangled) selected upstream tarball href and the signature file is tried to be downloaded from it.</p>
<p>If the <b>Pgp-Sig-Url-Mangle</b> rule doesn't exist, <b>uscan</b> warns user if the matching upstream signature file is available from the same URL with their filename being suffixed by the 5 common suffix <b>asc</b>, <b>sig</b>, <b>sign</b>, <b>pgp</b> and <b>gpg</b>. (You can avoid this warning by setting <b>Pgp-Mode: none</b>.)</p>
<p>If the signature file is downloaded, the downloaded upstream tarball is checked for its authenticity against the downloaded signature file using the armored keyring <i>debian/upstream/signing-key.asc</i> (see &quot;KEYRING FILE EXAMPLES&quot; in <b><a href="/docs/linux/man/1-uscan/">uscan</a></b>(1)). If its signature is not valid, or not made by one of the listed keys, <b>uscan</b> will report an error.</p>
<p>If the <b>Oversion-Mangle</b> rule exists, the source tarball version <i>oversion</i> is generated from the downloaded upstream version <i>uversion</i> by applying this rule. This rule is useful to add suffix such as <b>+dfsg</b> to the version of all the source packages of the MUT package for which the <b>Repack-Suffix</b> mechanism doesn't work.</p>
<p><b>uscan</b> invokes <b>mk-origtargz</b> to create the source tarball properly named for the source package with <b>.orig.</b> (or <b>.orig-&lt;component&gt;.</b> for the secondary tarballs) in its filename.</p>
<dl> 
<dt>case A: packaging of the upstream tarball as is</dt> 
<dd><b>mk-origtargz</b> creates a symlink <i>../bar_&lt;oversion&gt;.orig.tar.gz</i> linked to the downloaded local upstream tarball. Here, <i>bar</i> is the source package name found in <i>debian/changelog</i>. The generated symlink may be:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd><i>../bar_2.04.orig.tar.gz</i> -&gt; <i>foo-2.04.tar.gz</i> (as is)</dd>
</dl> <p>Usually, there is no need to set up <b>Dversion-Mangle: </b><b><i>...</i></b> for this case.</p> <dl> 
<dt>case B: packaging of the upstream tarball after removing non-DFSG files</dt> 
<dd><b>mk-origtargz</b> checks the filename glob of the <b>Files-Excluded</b> stanza in the first section of <i>debian/copyright</i>, removes matching files to create a repacked upstream tarball. Normally, the repacked upstream tarball is renamed with <i>suffix</i> to <i>../bar_&lt;oversion&gt;&lt;suffix&gt;.orig.tar.gz</i> using the <b>Repack-Suffix:</b> option for the single upstream package. Here <i>&lt;oversion&gt;</i> is updated to be <i>&lt;oversion&gt;&lt;suffix&gt;</i>. <p>The removal of files is required if files are not DFSG-compliant. For such case, <b>+dfsg</b> is used as <i>suffix</i>.</p> <p>So the combined options are set as</p>  <pre>  Dversion-Mangle: s/\+dfsg\d*$//
  Repack-Suffix: +dfsg&quot;&gt;
    </pre> <p>For example, the repacked upstream tarball may be:</p> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd><i>../bar_2.04+dfsg.orig.tar.gz</i> (repackaged)</dd>
</dl> 
<p><b>uscan</b> normally invokes &quot;<b>uupdate</b> <b>--find --upstream-version</b> <i>oversion</i>&quot;.</p>
<p>Please note that <b>--find</b> option is used here since <b>mk-origtargz</b> has been invoked to make <b>*.orig.tar.gz</b> file already. <b>uscan</b> picks <i>bar</i> from <i>debian/changelog</i>.</p>
<p>It creates the new upstream source tree under the <i>../bar-&lt;oversion&gt;</i> directory and Debianize it leveraging the last package contents.</p> <h2>WATCH FILE EXAMPLES</h2>
<p>When writing the watch file, you should rely on the latest upstream source announcement web page. You should not try to second guess the upstream archive structure if possible. Here are the typical <i>debian/watch</i> files.</p>
<p>Please note that executing <b>uscan</b> with <b>-v</b> or <b>-vv</b> reveals what exactly happens internally.</p>
<p>The existence and non-existence of a space the before tailing <b>\</b> (back slash) are significant.</p>
<p>Some undocumented shorter configuration strings are used in the below EXAMPLES to help you with typing. These are intentional ones. <b>uscan</b> is written to accept such common sense abbreviations but don't push the limit.</p> <h3>HTTP site (basic)</h3>
<p>Here is an example for the basic single upstream tarball.</p>

<pre>  Version: 5
  Source: http://example.com/~user/release/@PACKAGE@.html
  Matching-Pattern: files/@PACKAGE@@ANY_VERSION@@ARCHIVE_EXT@
</pre>
<p>Or without using the substitution strings (not recommended):</p>

<pre>  Version: 5
  Source: http://example.com/~user/release/foo.html
  Matching-Pattern: files/foo-([\d\.]+)\.tar\.gz
</pre>
<p>For the upstream source package <b>foo-2.0.tar.gz</b>, this watch file downloads and creates the Debian <b>orig.tar</b> file <b>foo_2.0.orig.tar.gz</b>.</p> <h3>HTTP site (Pgp-Sig-Url-Mangle)</h3>
<p>Here is an example for the basic single upstream tarball with the matching signature file in the same file path.</p>

<pre>  Version: 5
  Source: http://example.com/release/@PACKAGE@.html
  Matching-Pattern: files/@PACKAGE@@ANY_VERSION@@ARCHIVE_EXT@
  Pgp-Sig-Url-Mangle: s%$%.asc%
</pre>
<p>For the upstream source package <b>foo-2.0.tar.gz</b> and the upstream signature file <b>foo-2.0.tar.gz.asc</b>, this watch file downloads these files, verifies the authenticity using the keyring <i>debian/upstream/signing-key.asc</i> and creates the Debian <b>orig.tar</b> file <b>foo_2.0.orig.tar.gz</b>.</p>
<p>Here is another example for the basic single upstream tarball with the matching signature file on decompressed tarball in the same file path.</p>

<pre>  Version: 5
  Source: http://example.com/release/@PACKAGE@.html
  Matching-Pattern: files/@PACKAGE@@ANY_VERSION@@ARCHIVE_EXT@
  Pgp-Sig-Url-Mangle: s%@ARCHIVE_EXT@$%.asc%
  Decompress: yes
</pre>
<p>For the upstream source package <b>foo-2.0.tar.gz</b> and the upstream signature file <b>foo-2.0.tar.asc</b>, this watch file downloads these files, verifies the authenticity using the keyring <i>debian/upstream/signing-key.asc</i> and creates the Debian <b>orig.tar</b> file <b>foo_2.0.orig.tar.gz</b>.</p> <h3>HTTP site (Pgp-Mode: next/previous)</h3>
<p>Here is an example for the basic single upstream tarball with the matching signature file in the unrelated file path.</p>

<pre>  Version: 5
  Source: http://example.com/release/@PACKAGE@.html
  Matching-Pattern: files/(?:\d+)/@PACKAGE@@ANY_VERSION@@ARCHIVE_EXT@
  Pgp-Mode: next
  Source: http://example.com/release/@PACKAGE@.html
  Matching-Pattern: .*?files/(?:\d+)/@PACKAGE@@ANY_VERSION@@SIGNATURE_EXT@
  Pgp-Mode: previous
  Version-Schema: previous
</pre>
<p><b>(?:\d+)</b> part can be any random value. The tarball file can have <b>53</b>, while the signature file can have <b>33</b>.</p>
<p><b>([\d\.]+)</b> part for the signature file has a strict requirement to match that for the upstream tarball specified in the previous line by having <b>previous</b> as <i>version</i> in the watch line.</p> <h3>HTTP site (flexible)</h3>
<p>Here is an example for the maximum flexibility of upstream tarball and signature file extensions.</p>

<pre>  Version: 5
  Source: http://example.com/DL/
  Matching-Pattern: files/(?:\d+)/@PACKAGE@@ANY_VERSION@@ARCHIVE_EXT@
  Pgp-Mode: next
  Source: http://example.com/DL/
  Matching-Pattern: files/(?:\d+)/@PACKAGE@@ANY_VERSION@@SIGNATURE_EXT@
  Pgp-Mode: previous
  Version-Schema: previous
</pre> <h3>HTTP site (basic MUT)</h3>
<p>Here is an example for the basic multiple upstream tarballs.</p>

<pre>  Version: 5
  Source: http://example.com/release/foo.html
  Matching-Pattern: files/foo-@ANY_VERSION@@ARCHIVE_EXT@
  Pgp-Sig-Url-Mangle: s%$%.sig%
  Component: bar
  Source: http://example.com/release/foo.html
  Matching-Pattern: files/foobar-@ANY_VERSION@@ARCHIVE_EXT@
  Pgp-Sig-Url-Mangle: s%$%.sig%
  Version-Constraint: same
  Component: baz
  Source: http://example.com/release/foo.html
  Matching-Pattern: files/foobaz-@ANY_VERSION@@ARCHIVE_EXT@
  Pgp-Sig-Url-Mangle: s%$%.sig%
  Version-Constraint: same
</pre>
<p>For the main upstream source package <b>foo-2.0.tar.gz</b> and the secondary upstream source packages <b>foobar-2.0.tar.gz</b> and <b>foobaz-2.0.tar.gz</b> which install under <i>bar/</i> and <i>baz/</i>, this watch file downloads and creates the Debian <b>orig.tar</b> file <b>foo_2.0.orig.tar.gz</b>, <b>foo_2.0.orig-bar.tar.gz</b> and <b>foo_2.0.orig-baz.tar.gz</b>. Also, these upstream tarballs are verified by their signature files.</p> <h3>HTTP site (recursive directory scanning)</h3>
<p>Here is an example with the recursive directory scanning for the upstream tarball and its signature files released in a directory named after their version.</p>

<pre>  Version: 5
  Source: http://tmrc.mit.edu/mirror/twisted/Twisted/@ANY_VERSION@/
  Matching-Pattern: Twisted-@ANY_VERSION@@ARCHIVE_EXT@
  Dirversion-Mangle: s/-PRE/~pre/;s/-RC/~rc/
  Pgp-Sig-Url-Mangle: s%$%.sig%
</pre>
<p>Here, the web site should be accessible at the following URL:</p>

<pre>  http://tmrc.mit.edu/mirror/twisted/Twisted/
</pre>
<p>Here, <b>Dirversion-Mangle</b> option is used to normalize the sorting order of the directory names.</p> <h3>HTTP site (alternative shorthand)</h3>
<p>For the bare HTTP site where you can directly see archive filenames, the normal watch file:</p>

<pre>  Version: 5
  Source: http://www.cpan.org/modules/by-module/Text/
  Matching-Pattern: Text-CSV_XS-@ANY_VERSION@@ARCHIVE_EXT@
  Pgp-Sig-Url-Mangle: s%$%.sig%
</pre>
<p>can be rewritten in an alternative shorthand form only with a single string covering URL and filename:</p>

<pre>  Version: 5
  Source: http://www.cpan.org/modules/by-module/Text/
  Matching-Pattern: Text-CSV_XS-@ANY_VERSION@@ARCHIVE_EXT@
  Pgp-Sig-Url-Mangle: s%$%.sig%
</pre> <h3>HTTP site (funny version)</h3>
<p>For a site which has funny version numbers, the parenthesized groups will be joined with <b>.</b> (period) to make a sanitized version number.</p>

<pre>  Version: 5
  Source: http://www.site.com/pub/foobar/
  Matching-Pattern: foobar_v(\d+)_(\d+)@ARCHIVE_EXT@
</pre> <h3>HTTP site (DFSG)</h3>
<p>The upstream part of the Debian version number can be mangled to indicate the source package was repackaged to clean up non-DFSG files:</p>

<pre>  Version: 5
  Source: http://some.site.org/some/path/
  Matching-Pattern: foobar-@ANY_VERSION@@ARCHIVE_EXT@
  Dversion-Mangle: s/\+dfsg\d*$//
  Repacksuffix: +dfsg
</pre>
<p>See &quot;COPYRIGHT FILE EXAMPLES&quot; in <b><a href="/docs/linux/man/1-uscan/">uscan</a></b>(1).</p> <h3>HTTP site (Filename-Mangle)</h3>
<p>The upstream tarball filename is found by taking the last component of the URL and removing everything after any '?' or '#'.</p>
<p>If this does not fit to you, use <b>Filename-Mangle</b>. For example, <i>&lt;A</i> <i>href=&quot;http://foo.bar.org/dl/?path=&amp;dl=foo-0.1.1.tar.gz&quot;&gt;</i> could be handled as:</p>

<pre>  Version: 5
  Source: http://foo.bar.org/dl/
  Matching-Pattern: \?path=&amp;dl=foo-@ANY_VERSION@@ARCHIVE_EXT@
  Filename-Mangle: s/.*=(.*)/$1/
</pre>
<p><i>&lt;A href=&quot;http://foo.bar.org/dl/?path=&amp;dl_version=0.1.1&quot;&gt;</i> could be handled as:</p>

<pre>  Version: 5
  Source: http://foo.bar.org/dl/
  Matching-Pattern: \?path=&amp;dl_version=@ANY_VERSION@
  Filename-Mangle: s/.*=(.*)/foo-$1\.tar\.gz/
</pre>
<p>If the href string has no version using <i>matching-pattern</i>, the version can be obtained from the full URL using <b>Filename-Mangle</b>.</p>

<pre>  Version: 5
  Source: http://foo.bar.org/dl/@ANY_VERSION@/
  Matching-Pattern: foo.tar.gz
  Filename-Mangle: s|.*/dl/(.*)/foo\.tar\.gz|foo-$1\.tar\.gz|
</pre> <h3>HTTP site (Download-Url-Mangle)</h3>
<p>The option <b>Download-Url-Mangle</b> can be used to mangle the URL of the file to download. This can only be used with <b>http://</b> URLs. This may be necessary if the link given on the web page needs to be transformed in some way into one which will work automatically, for example:</p>

<pre>  Version: 5
  Source: http://developer.berlios.de/project/showfiles.php?group_id=2051
  Matching-Pattern: http://prdownload.berlios.de/softdevice/vdr-softdevice-@ANY_VERSION@@ARCHIVE_EXT@
  Download-Url-Mangle: s/prdownload/download/
</pre> <h3>HTTP site (Oversion-Mangle, MUT)</h3>
<p>The option <b>Oversion-Mangle</b> can be used to mangle the version of the source tarball (<b>.orig.tar.gz</b> and <b>.orig-bar.tar.gz</b>). For example, <b>+dfsg</b> can be added to the upstream version as:</p>

<pre>  Version: 5
  Source: http://example.com/~user/release/foo.html
  Matching-Pattern: files/foo-@ANY_VERSION@@ARCHIVE_EXT@
  Oversion-Mangle: s/(.*)/$1+dfsg/
  Component: bar
  Source: http://example.com/~user/release/foo.html
  Matching-Pattern: files/bar-@ANY_VERSION@@ARCHIVE_EXT@
  Version-Constraint: same
</pre>
<p>See &quot;COPYRIGHT FILE EXAMPLES&quot; in <b><a href="/docs/linux/man/1-uscan/">uscan</a></b>(1).</p> <h3>HTTP site (Page-Mangle)</h3>
<p>The option <b>Page-Mangle</b> can be used to mangle the downloaded web page before applying other rules. The non-standard web page without proper <b>&lt;a href=&quot;</b> &lt;&lt; ... &gt;&gt; <b>&quot;&gt;</b> entries can be converted. For example, if <i>foo.html</i> uses <b>&lt;a bogus=&quot;</b> <i>...</i> <b>&quot;&gt;</b>, this can be converted to the standard page format with:</p>

<pre>  Version: 5
  Source: href=/g&quot;
  Matching-Pattern: http://example.com/release/foo.html
  Page-Mangle: &quot;s/&lt;a\s+bogus=/&lt;a
  Version-Constraint: files/@PACKAGE@@ANY_VERSION@@ARCHIVE_EXT@
</pre>
<p>Please note the use of <b>g</b> here to replace all occurrences.</p>
<p>If <i>foo.html</i> uses <b>&lt;Key&gt;</b> <i>...</i> <b>&lt;/Key&gt;</b>, this can be converted to the standard page format with:</p>

<pre>  Version: 5
  Source: http://example.com/release/foo.html
  Matching-Pattern: (?:.*)/@PACKAGE@@ANY_VERSION@@ARCHIVE_EXT@
  Page-Mangle: s%&lt;Key&gt;([^&lt;]*)&lt;/Key&gt;%&lt;Key&gt;&lt;a href=&quot;$1&quot;&gt;$1&lt;/a&gt;&lt;/Key&gt;%g
</pre> <h3>FTP site (basic):</h3>
<pre>  Version: 5
  Source: ftp://ftp.tex.ac.uk/tex-archive/web/c_cpp/cweb/
  Matching-Pattern: cweb-@ANY_VERSION@@ARCHIVE_EXT@
</pre> <h3>FTP site (regex special characters):</h3>
<pre>  Version: 5
  Source: ftp://ftp.worldforge.org/pub/worldforge/libs/Atlas-C++/transitional/
  Matching-Pattern: Atlas-C\+\+-@ANY_VERSION@@ARCHIVE_EXT@
</pre>
<p>Please note that this URL is connected to be <i> ... </i><b>libs/Atlas-C++/</b><i> ... </i> . For <b>++</b>, the first one in the directory path is verbatim while the one in the filename is escaped by <b>\</b>.</p> <h3>FTP site (funny version)</h3>
<p>This is another way of handling site with funny version numbers, this time using mangling. (Note that multiple groups will be concatenated before mangling is performed, and that mangling will only be performed on the basename version number, not any path version numbers.)</p>

<pre>  Version: 5
  Source: ftp://ftp.ibiblio.org/pub/Linux/ALPHA/wine/development/
  Matching-Pattern: Wine-@ANY_VERSION@@ARCHIVE_EXT@
  Uversion-Mangle: s/^/0.0./
</pre> <h3>sf.net</h3>
<p>For SourceForge based projects, qa.debian.org runs a redirector which allows a simpler form of URL. The format below will automatically be rewritten to use the redirector with the watch file:</p>

<pre>  Version: 5
  Source: https://sf.net/&lt;project&gt;/
  Matching-Pattern: &lt;tar-name&gt;-@ANY_VERSION@@ARCHIVE_EXT@
</pre>
<p>For <b>audacity</b>, set the watch file as:</p>

<pre>  Version: 5
  Source: https://sf.net/audacity/
  Matching-Pattern: audacity-minsrc-@ANY_VERSION@@ARCHIVE_EXT@
</pre>
<p>Please note, you can still use normal functionalities of <b>uscan</b> to set up a watch file for this site without using the redirector.</p>

<pre>  Version: 5
  Source: http://sourceforge.net/projects/audacity/files/audacity/@ANY_VERSION@/
  Matching-Pattern: (?:.*)audacity-minsrc-@ANY_VERSION@@ARCHIVE_EXT@/download
  Filename-Mangle: s%(?:.*)audacity-minsrc-(.+)\.tar\.xz/download%audacity-$1.tar.xz%
  Uversion-Mangle: s/-pre/~pre/
</pre>
<p>Here, <b>%</b> is used as the separator instead of the standard <b>/</b>.</p> <h3>GitHub</h3>
<p>For GitHub based projects, you can use the releases or tags API page. If upstream releases properly named tarballs on their releases page, you can search for the browser download URL (API key <i>browser_download_url</i>):</p>

<pre>  Version: 5
  Template: GitHub
  Dist: &lt;URL-to-the-project&gt;
</pre>
<p>or:</p>

<pre>  Version: 5
  Template: GitHub
  Owner: &lt;user&gt;
  Project: &lt;project&gt;
</pre>
<p>which is equivalent to:</p>

<pre>  Version: 5
  Source: https://api.github.com/repos/&lt;user&gt;/&lt;project&gt;/git/matching-refs/tags/
  Matching-Pattern: https://api.github.com/repos/[^/]+/[^/]+/git/refs/tags/@ANY_VERSION@
  Download-Url-Mangle: s%(api.github.com/repos/[^/]+/[^/]+)/git/refs/%$1/tarball/refs/%g
  Filename-Mangle: s%.*/@ANY_VERSION@%@PACKAGE@-$1.tar.gz%
  Search-Mode: plain
  Pgp-Mode: plain
</pre>
<p>See <b>uscan-templates</b>(5) for more.</p>
<p>It is also possible to filter tags by prefix. For example to get only tags starting by &quot;v1&quot;:</p>

<pre>  Version: 5
  Source: https://api.github.com/repos/&lt;user&gt;/&lt;project&gt;/git/matching-refs/tags/v1
  Matching-Pattern: https://api.github.com/repos/[^/]+/[^/]+/git/refs/tags/@ANY_VERSION@
  Download-Url-Mangle: s%(api.github.com/repos/[^/]+/[^/]+)/git/refs/%$1/tarball/refs/%g
  Filename-Mangle: s%.*/@ANY_VERSION@%@PACKAGE@-$1.tar.gz%
  Search-Mode: plain
</pre>
<p>Alternatives with releases only (if upstream does not delete tag after release):</p>

<pre>  Version: 5
  Source: https://api.github.com/repos/&lt;user&gt;/&lt;project&gt;/git/matching-refs/tags/
  Matching-Pattern: https://api.github.com/repos/[^/]+/[^/]+/git/refs/tags/@ANY_VERSION@
  Download-Url-Mangle: s%api.github.com/repos/([^/]+/[^/]+)/git/refs/tags/@ANY_VERSION@%github.com/$1/archive/refs/tags/$2.tar.gz%g
  Filename-Mangle: s%.*/@ANY_VERSION@%@PACKAGE@-$1.tar.gz%
  Search-Mode: plain
</pre>
<p>In case of release that does not use tags or deleted tags:</p>

<pre>  Version: 5
  Source: https://api.github.com/repos/&lt;user&gt;/&lt;project&gt;/releases?per_page=100
  Matching-Pattern: https://api.github.com/repos/&lt;user&gt;/&lt;project&gt;/tarball/@ANY_VERSION@
  Filename-Mangle: s%.*/@ANY_VERSION@%@PACKAGE@-$1.tar.gz%
  Search-Mode: plain
</pre>
<p>If upstream releases alpha/beta tarballs, you will need to make use of the <b>Uversion-Mangle</b> option: <i>Uversion-Mangle: s/(a|alpha|b|beta|c|dev|pre|rc)/~$1/</i></p>
<p>If upstream forget to tag a release for instance here the 1.2.3 version corresponding to commit &quot;0123456789abcdf01234567890abcef012345678&quot;, you could download it, using the following combination of <b>Oversion-Mangle</b>, <b>Filename-Mangle</b>, <b>Download-Url-Mangle</b> options:</p>

<pre>  Version: 5
  Source: https://api.github.com/repos/ImageMagick/ImageMagick/git/matching-refs/tags/
  Matching-Pattern: https://api.github.com/repos/[^/]+/[^/]+/git/refs/tags/@ANY_VERSION@
  Download-Url-Mangle: s%(api.github.com/repos/[^/]+/[^/]+)/git/refs/.*%$1/tarball/0123456789abcdf01234567890abcef012345678%g
  Filename-Mangle: s%.*%1.2.3~git.tar.gz%
  Oversion-Mangle: s/.*/1.2.3~git/g
  Search-Mode: plain
</pre>
<p>Remember, in this case, after <b>gbp</b> <b>import-orig</b> <b>--uscan</b> to revert the <i>debian/watch</i> file.</p> <h3>Forgejo (Codeberg)</h3>
<p>Releases with manually-attached tarballs (<i>assets[...].browser_download_url</i>):</p>

<pre>  Version: 5
  Source: https://codeberg.org/api/v1/repos/&lt;user&gt;/&lt;project&gt;/releases
  Matching-Pattern: https://codeberg.org/&lt;user&gt;/&lt;project&gt;/releases/download/[^/-_v]*@ANY_VERSION@/[^&quot;]*@ARCHIVE_EXT@
  Search-Mode: plain
</pre>
<p>Releases with automatically-generated tarballs (<i>tarball_url</i>):</p>

<pre>  Version: 5
  Source: https://codeberg.org/api/v1/repos/&lt;user&gt;/&lt;project&gt;/releases
  Matching-Pattern: https://codeberg.org/&lt;user&gt;/&lt;project&gt;/archive/[^&quot;-_v]*@ANY_VERSION@@ARCHIVE_EXT@
  Search-Mode: plain
  Filename-Mangle: s%.*/[^&quot;-_v]*@ANY_VERSION@%@PACKAGE@-$1%
</pre>
<p>Tags with automatically-generated tarballs (<i>tarball_url</i>):</p>

<pre>  Version: 5
  Source: https://codeberg.org/api/v1/repos/&lt;user&gt;/&lt;project&gt;/tags
  Matching-Pattern: https://codeberg.org/&lt;user&gt;/&lt;project&gt;/archive/[^&quot;-_v]*@ANY_VERSION@@ARCHIVE_EXT@
  Search-Mode: plain
  Filename-Mangle: s%.*/[^&quot;-_v]*@ANY_VERSION@%@PACKAGE@-$1%
</pre>
<p>Replace <i>codeberg.org</i> with the Forgejo instance in question.</p> <h3>PyPI</h3>
<p>For PyPI based projects, pypi.debian.net runs a redirector which allows a simpler form of URL. The format below will automatically be rewritten to use the redirector with the watch file:</p>

<pre>  Version: 5
  Source: https://pypi.python.org/packages/source/&lt;initial&gt;/&lt;project&gt;/
  Matching-Pattern: &lt;tar-name&gt;-@ANY_VERSION@@ARCHIVE_EXT@
</pre>
<p>For <b>cfn-sphere</b>, set the watch file as:</p>

<pre>  Version: 5
  Source: https://pypi.python.org/packages/source/c/cfn-sphere/
  Matching-Pattern: cfn-sphere-@ANY_VERSION@@ARCHIVE_EXT@
</pre>
<p>Please note, you can still use normal functionalities of <b>uscan</b> to set up a watch file for this site without using the redirector.</p>

<pre>  Version: 5
  Source: https://pypi.python.org/pypi/cfn-sphere/
  Matching-Pattern: https://pypi.python.org/packages/.*/.*/.*/cfn-sphere-@ANY_VERSION@@ARCHIVE_EXT@#.*
</pre> <h3>code.google.com</h3>
<p>Sites which used to be hosted on the Google Code service should have migrated to elsewhere (GitHub?). Please look for the newer upstream site if available.</p> <h3>npmjs.org (node modules)</h3>
<p>npmjs.org modules are published in JSON files. Here is a way to read them:</p>

<pre>  Version: 5
  Template: Npmregistry
  Dist: @lemonldap/handler
</pre>
<p>See <b>uscan-templates</b>(5) for more.</p> <h3>Grouped package</h3>
<p>Some node modules are split into multiple little upstream package. Here is a way to group them:</p>

<pre>  Version: 5
  Version-Schema: group
  Source: https://registry.npmjs.org/mongodb
  Matching-Pattern: https://registry.npmjs.org/mongodb/-/mongodb-@ANY_VERSION@@ARCHIVE_EXT@
  Search-Mode: plain
  Component: bson
  Source: https://registry.npmjs.org/bson
  Matching-Pattern: https://registry.npmjs.org/bson/-/bson-@ANY_VERSION@@ARCHIVE_EXT@
  Search-Mode: plain
  Component: mongodb-core
  Source: https://registry.npmjs.org/mongodb-core
  Matching-Pattern: https://registry.npmjs.org/mongodb-core/-/mongodb-core-@ANY_VERSION@@ARCHIVE_EXT@
  Search-Mode: plain
  Component: requireoptional
  Source: https://registry.npmjs.org/require_optional
  Matching-Pattern: https://registry.npmjs.org/require_optional/-/require_optional-@ANY_VERSION@@ARCHIVE_EXT@
  Search-Mode: plain
</pre>
<p>Package version is then the concatenation of upstream versions separated by &quot;+~&quot;.</p>
<p>To avoid having a too long version, the &quot;checksum&quot; method can be used. In this case, the main source is automatically declared as &quot;group&quot;:</p>

<pre>  Version: 5
  Version-Schema: checksum
  Source: https://registry.npmjs.org/mongodb
  Matching-Pattern: https://registry.npmjs.org/mongodb/-/mongodb-@ANY_VERSION@@ARCHIVE_EXT@
  Search-Mode: plain
  Component: bson
  Source: https://registry.npmjs.org/bson
  Matching-Pattern: https://registry.npmjs.org/bson/-/bson-@ANY_VERSION@@ARCHIVE_EXT@
  Search-Mode: plain
  Component: mongodb-core
  Source: https://registry.npmjs.org/mongodb-core
  Matching-Pattern: https://registry.npmjs.org/mongodb-core/-/mongodb-core-@ANY_VERSION@@ARCHIVE_EXT@
  Search-Mode: plain
  Component: requireoptional
  Source: https://registry.npmjs.org/require_optional
  Matching-Pattern: https://registry.npmjs.org/require_optional/-/require_optional-@ANY_VERSION@@ARCHIVE_EXT@
  Search-Mode: plain
</pre>
<p>The &quot;checksum&quot; is made up of the separate sum of each number composing the component versions and prefixed with ~cs (short for checksum). Following is an example with 3 components whose versions are &quot;1.2.4&quot;, &quot;2.0.1&quot; and &quot;10.0&quot;, with the main tarball having version &quot;2.0.6&quot;:</p>

<pre>  Main: 2.0.6
  Comp1:         1 .     2 .     4
  Comp2:         2 .     0 .     1
  Comp3:        10 .     0
  ================================
  Result  : 1+2+10 . 2+0+0 .   4+1
  Checksum:     13 .     2 .     5
  ================================
  Final Version:   2.0.6+~cs13.2.5
</pre>
<p>uscan will also display the original version string before being encoded into the checksum, which can for example be used in a debian/changelog entry to easily follow the changes:</p>

<pre>  2.0.6+~1.2.4+~2.0.1+~10.0
</pre>
<p><b>Note</b>: This feature currently accepts only versions composed of digits and full stops (`.`).</p> <h3>direct access to the git repository (tags)</h3>
<p>If the upstream only publishes its code via the git repository and its code has no web interface to obtain the release tarball, you can use <b>uscan</b> with the tags of the git repository to track and package the new upstream release.</p>

<pre>  Version: 5
  Source: http://git.ao2.it/tweeper.git
  Matching-Pattern: refs/tags/@ANY_VERSION@
  Git-Mode: full
  Mode: git
</pre>
<p>Please note &quot;<b>git ls-remote</b>&quot; is used to obtain references for tags.</p>
<p>If a tag <b>v20.5</b> is the newest tag, the above example downloads <i>spkg</i><b>-20.5.tar.xz</b> after making a full clone of the git repository which is needed for dumb git server.</p>
<p>If tags are signed, set <b>Pgp-Mode: gittag</b> to verify them.</p> <h3>direct access to the git repository (HEAD)</h3>
<p>If the upstream only publishes its code via the git repository and its code has no web interface nor the tags to obtain the released tarball, you can use <b>uscan</b> with the HEAD of the git repository to track and package the new upstream release with an automatically generated version string.</p>

<pre>  Version: 5
  Source: https://github.com/Debian/dh-make-golang
  Matching-Pattern: HEAD
  Mode: git
</pre>
<p>Please note that a local shallow copy of the git repository is made with &quot;<b>git</b> <b>clone --bare --depth=1</b> ...&quot; normally in the target directory. <b>uscan</b> generates the new upstream version with &quot;<b>git log --date=format:%Y%m%d</b> <b>--pretty=0.0~git%cd.%h</b>&quot; on this local copy of repository as its default behavior.</p>
<p>The generation of the upstream version string may the adjusted to your taste by adding <b>Git-Pretty</b> and <b>Git-Date</b> options.</p> <h3>direct access to the git repository (with submodules)</h3>
<p>If the upstream only publishes its code via a git repository and the repository includes submodules, you can use <b>uscan</b> with the tags or HEAD of the git repository to track and package the new upstream release.</p>
<p>Use <b>Git-Modules</b> to clone all submodules:</p>

<pre>  Version: 5
  Source: https://github.com/namespace/project
  Matching-Pattern: [refs/tags/@ANY_VERSION@|HEAD]
  Git-Mode: shallow
  Git-Modules: all
  Mode: git
</pre>
<p>To clone selected submodules (and exclude others), use <b>Git-Modules</b> with a semicolon-separated list:</p>

<pre>  Version: 5
  Source: https://github.com/namespace/project
  Matching-Pattern: [refs/tags/@ANY_VERSION@|HEAD]
  Git-Mode: shallow
  Git-Modules: m4;doc/common
  Mode: git
</pre> <h3>direct access to the Subversion repository (tags)</h3>
<p>If the upstream only publishes its code via the Subversion repository and its code has no web interface to obtain the release tarball, you can use <b>uscan</b> with the tags of the Subversion repository to track and package the new upstream release.</p>

<pre>  Version: 5
  Source: svn://svn.code.sf.net/p/jmol/code/tags/
  Matching-Pattern: @ANY_VERSION@\/
  Mode: svn
</pre> <h3>direct access to the Subversion repository (HEAD)</h3>
<p>If the upstream only publishes its code via the Subversion repository and its code has no web interface to obtain the release tarball, you can use <b>uscan</b> to get the most recent source of a subtree in the repository with an automatically generated version string.</p>

<pre>  Source: svn://svn.code.sf.net/p/jmol/code/trunk/
  Matching-Pattern: HEAD
  Mode: svn
</pre>
<p>By default, <b>uscan</b> generates the new upstream version by appending the revision number to &quot;0.0~svn&quot;. This can later be changed using <b>Filename-Mangle</b>.</p> <h3>Fossil</h3>
<p>For Fossil based projects, the tarball URL can be deduced from the taglist page.</p>

<pre>  Version: 5
  Source: http://grammalecte.net:8080/taglist
  Matching-Pattern: /timeline\?t=@ANY_VERSION@
  Download-Url-Mangle: s#/timeline\?t=(@ANY_VERSION@)#/tarball/Grammalecte.tar.gz?r=$1#
  Filename-Mangle: s/timeline\?t=(@ANY_VERSION@)/@PACKAGE@-$1.tar.gz/
  Search-Mode: plain
</pre> <h3>GitLab</h3>
<p>GitLab uses a specific way to expose archive corresponding to tags. Uscan embeds a <b>Mode: gitlab</b> to be able to download such archives. Examples:</p>
<ul> <li>Using templates  <pre>  Version: 5
  Template: GitLab
  Dist: https://salsa.debian.org/debian/devscripts
    </pre> </li> <li>Using <b>Mode: gitlab</b>  <pre>  Version: 5
  Source: https://salsa.debian.org/debian/devscripts
  Mode: gitlab
  Matching-Pattern: @STABLE_VERSION@
  Pgp-Mode: none
  Filename-Mangle: s/.*(@ARCHIVE_EXT@)/@PACKAGE@.tar.gz/
    </pre> </li>
</ul> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-uscan/">uscan</a></b>(1), <b>uscan-templates</b>(5), <b><a href="/docs/linux/man/1-mk-origtargz/">mk-origtargz</a></b>(1), <b><a href="/docs/linux/man/1-perlre/">perlre</a></b>(1), <b><a href="/docs/linux/man/1-uupdate/">uupdate</a></b>(1), <b>devscripts.conf</b>(5)</p> <h2>AUTHOR</h2>
<p>The original version of uscan was written by Christoph Lameter &lt;clameter@debian.org&gt;. Significant improvements, changes and bugfixes were made by Julian Gilbey &lt;jdg@debian.org&gt;. HTTP support was added by Piotr Roszatycki &lt;dexter@debian.org&gt;. The program was rewritten in Perl by Julian Gilbey. Xavier Guimard converted it in object-oriented Perl using Moo.</p>
