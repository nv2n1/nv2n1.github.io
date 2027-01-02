---
title: "gbp-dch(1)"
name: "gbp-dch"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gbp-dch/"
description: "gbp-dch – Generate the debian/changelog from Git commit history"
---

<p>gbp-dch – Generate the debian/changelog from Git commit history</p> <h2>SYNOPSIS</h2>
<pre><code>gbp dch
[--version] [--help] [--verbose] [--color=[auto|on|off]] [--color-scheme= COLOR_SCHEME] [--debian-branch= branch_name] [--debian-tag= tag-format] [--upstream-branch= branch_name] [--upstream-tag= tag-format] [--ignore-branch] [-s commit-ish | --since= commit-ish] [[-S | --snapshot] | [-R | --release]] [-N version | --new-version= version] [--bpo | --nmu | --qa | --security | --team | --lts | --stable | --local= suffix] [--distribution= name] [--force-distribution] [-U level | --urgency= level] [--[no-]full] [--[no-]meta] [--meta-closes=bug-close-tags] [--meta-closes-bugnum=bug-number-format] [--snapshot-number= expression] [--id-length= number] [--git-log= git-log-options] [--[no-]git-author] [--[no-]multimaint] [--[no-]multimaint-merge] [--spawn-editor=[always|never|snapshot|release]] [--commit-msg= msg-format] [-c | --commit] [--customizations= customization-file] [--postedit= COMMAND] [--dch-opt= dch-options]... [--verbose] path1 path2</code></pre><h2>DESCRIPTION</h2>
<p><b>gbp dch</b> reads git commit messages and generates the Debian changelog from it. It starts at a given commit specified by the <b>--since</b> option up to the current <i>HEAD</i>. For each commit found it adds the commit message to the changelog. If <b>--since</b> is not given the commit to start from is determined by the following rules (first one matches):</p>
<dl> 
<dt>1.</dt> 
<dd>The start commit is read from the snapshot banner (see below for details)</dd> 
<dt>2.</dt> 
<dd>If the topmost version of the <i>debian/changelog</i> is already tagged. Use the commit the tag points to as start commit.</dd> 
<dt>3.</dt> 
<dd>The last commit that modified <i>debian/changelog</i> is used as start commit.</dd>
</dl>
<p>This is called automatic mode.</p>
<p>If the distribution of the topmost section in <i>debian/changelog</i> is <i>UNRELEASED</i>, the changelog entries will be inserted into this section. Otherwise a new section will be created.</p>
<p>If one or more paths are given as arguments <b>gbp dch</b> will only include changes in <i>debian/changelog</i> that affect these paths. E.g. using <i>debian/</i> is a good choice if upstream uses Git and you don't want the upstream history to end up in <i>debian/changelog</i>.</p>
<p>To restrict the selected changes even further you can use use the <b>--git-log</b> option which is passed on verbatim to <b>git log</b>. E.g. by using <b>--git-log=</b><i>&quot;--author=Foo</i> <i>Bar&quot;</i>.</p>
<p>The above relies on the <b>--debian-branch</b> option pointing to the current branch and <b>--upstream-branch</b> pointing to the corresponding upstream branch in order to find the right merge points of these branches. Furthermore <b>gbp dch</b> must be able to identify git tags from upstream and Debian version numbers. If you're not using the defaults check the <b>--upstream-tag</b> and <b>--debian-tag</b> options and make sure they match the tags created by e.g. <b>gbp import-orig</b> (when using tarballs) or upstream's tagging pattern (when using upstream's git directly).</p>
<p>If not changelog exists yet it is created and the version number is derived from the last upstream tag if found.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--version</b></dt> 
<dd>Print version of the program, i.e. version of the git-buildpackage suite</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Verbose execution</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help and exit</dd> 
<dt><b>--color=</b>[auto|on|off]</dt> 
<dd>Whether to use colored output.</dd> 
<dt><b>--color-scheme=</b><i>COLOR_SCHEME</i></dt> 
<dd>Colors to use in output (when color is enabled). The format for COLOR_SCHEME is '&lt;debug&gt;:&lt;info&gt;:&lt;warning&gt;:&lt;error&gt;'. Numerical values and color names are accepted, empty fields imply the default color. For example, <b>--git-color-scheme=</b>'cyan:34::' would show debug messages in cyan, info messages in blue and other messages in default (i.e. warning and error messages in red).</dd> 
<dt><b>--debian-branch</b>=<i>branch_name</i></dt> 
<dd>The branch in the Git repository the Debian package is being developed on, default is <i>master</i>.</dd> 
<dt><b>--upstream-branch</b>=<i>branch_name</i></dt> 
<dd>Branch to determine the upstream version from. Default is <i>upstream</i>.</dd> 
<dt><b>--git-upstream-tag=</b><i>TAG-FORMAT</i></dt> 
<dd>Use this tag format when looking for tags of upstream versions, default is <i>upstream/%(version)s</i>.</dd> 
<dt><b>--ignore-branch</b></dt> 
<dd>Don't check if the current branch matches <i>debian-branch</i>.</dd> 
<dt><b>--debian-tag=</b><i>tag-format</i></dt> 
<dd>Tag format used, when tagging debian versions, default is <i>debian/%(version)s</i></dd> 
<dt><b>--since=</b><i>commit-ish</i></dt> 
<dd>Start reading commit messages at <i>commit-ish</i>. This option can't be set via <i>gbp.conf</i>.</dd> 
<dt><b>--auto</b>, <b>-a</b></dt> 
<dd>This option is ignored for compatibility with older versions. It used to trigger automatic mode.</dd> 
<dt><b>--[no-]meta</b></dt> 
<dd>Parse meta tags like <b>Closes:</b>, <b>Thanks:</b> and <b>Gbp-Dch:</b>. See META TAGS below.</dd> 
<dt><b>--meta-closes=</b><i>bug-close-tags</i></dt> 
<dd>What meta tags to look for to generate bug-closing changelog entries. The default is 'Closes|LP' to support Debian and Launchpad.</dd> 
<dt><b>--meta-closes-bugnum=</b><i>bug-number-format</i></dt> 
<dd>What regular expression should be used to parse out the bug number. The default is '(?:bug|issue)?\#?\s?\d+'. Note: the regex should suppress all portions of the bug number that are not wanted using &quot;(?:)&quot;, see Python regex manual for details. <p>Example: <b>--meta-closes-bugnum=</b>&quot;(?:bug)?\s*ex-\d+&quot; would match all of the following:</p>  <pre>                 Possible Txt  Match?    Result
                 ------------  ------    ------
                 bug EX-12345    Y       EX-12345
                 ex-01273        Y       ex-01273
                 bug ex-1ab      Y       ex-1
                 EX--12345       N</pre> </dd> 
<dt><b>--[no-]full</b></dt> 
<dd>Include the full commit message in the changelog output.</dd> 
<dt><b>--snapshot</b>, <b>-S</b></dt> 
<dd>Create a snapshot release entry. It uses a snapshot release number which is smaller than the final release number and adds a warning banner to the changelog entry. The version number is being auto incremented with every new snapshot release. <p>The snapshot banner is also used by <b>gbp dch</b> to determine which entries are already in the changelog. This prevents duplicated entries in <i>debian/changelog</i> when you did not commit the changelog yet.</p> </dd> 
<dt><b>--snapshot-number=</b><i>expression</i></dt> 
<dd>Python expression that gets eval()ed to the new snapshot number.</dd> 
<dt><b>--release</b>, <b>-R</b></dt> 
<dd>Remove any snapshot release banners and version suffixes (if any), set the current distribution to <i>unstable</i>, and open the changelog for final tweaking. This option can't be set via <i>gbp.conf</i>. It's usually used to finalize the changelog before making a release.</dd> 
<dt><b>--new-version=</b><i>version</i>, <b>-N</b> <i>version</i></dt> 
<dd>Add a new changelog section with version <i>newversion</i>. Together with <b>--snapshot</b>, the snapshot number will be appended to <i>newversion</i>. This option can't be set via <i>gbp.conf</i>.</dd> 
<dt><b>--team</b></dt> 
<dd>Create a Team upload changelog entry. This option can't be set via <i>gbp.conf</i>.</dd> 
<dt><b>--bpo</b></dt> 
<dd>Increment the Debian release number for an upload to backports, and add a backport upload changelog comment. This option can't be set via <i>gbp.conf</i>.</dd> 
<dt><b>--nmu</b></dt> 
<dd>Increment the Debian release number for a non-maintainer upload. This option can't be set via <i>gbp.conf</i>.</dd> 
<dt><b>--qa</b></dt> 
<dd>Increment the Debian release number for a Debian QA Team upload, and add a QA upload changelog comment. This option can't be set via <i>gbp.conf</i>.</dd> 
<dt><b>--security</b></dt> 
<dd>Increment the Debian release number for a Debian Security Team non-maintainer upload, and add a &quot;Security Team upload&quot; changelog comment. This option can't be set via <i>gbp.conf</i>.</dd> 
<dt><b>--lts</b></dt> 
<dd>Increment the Debian release number for a Debian LTS Team upload, and add a LTS upload changelog comment. This option can't be set via <i>gbp.conf</i>.</dd> 
<dt><b>--stable</b></dt> 
<dd>Increment the Debian release number for an upload to the current stable release. This option can't be set via <i>gbp.conf</i>.</dd> 
<dt><b>--local=</b><i>suffix</i>, <b>-l</b> <i>suffix</i></dt> 
<dd>Increment the Debian release number for a local build using the specified suffix. This option can't be set via <i>gbp.conf</i>.</dd> 
<dt><b>--distribution=</b><i>name</i></dt> 
<dd>Set the distribution field to <i>name</i>. This option can't be set via <i>gbp.conf</i>.</dd> 
<dt><b>--force-distribution</b></dt> 
<dd>Force the distribution specified with <b>--distribution</b> to be used, even if it doesn't match the list of known distributions. This option can't be set via <i>gbp.conf</i>.</dd> 
<dt><b>--urgency=</b><i>level</i></dt> 
<dd>Set the urgency field to <i>level</i>.</dd> 
<dt><b>--git-log=</b><i>git-log-options</i></dt> 
<dd>Options passed on verbatim to <a href="/docs/linux/man/1-git-log/">git-log</a>(1).</dd> 
<dt><b>--id-length=</b><i>N</i></dt> 
<dd>Include <i>N</i> digits of the commit id in the changelog entry. Default is to not include any commit ids at all.</dd> 
<dt><b>--ignore-regex=</b><i>regex</i></dt> 
<dd>Ignore commit lines matching <i>regex</i> when generating the changelog.</dd> 
<dt><b>--git-author</b></dt> 
<dd>Use user.name and user.email from <a href="/docs/linux/man/1-git-config/">git-config</a>(1) for changelog trailer.</dd> 
<dt><b>--[no-]multimaint-merge</b></dt> 
<dd>This option is passed verbatim to <a href="/docs/linux/man/1-dch/">dch</a>(1) and is enabled by default.</dd> 
<dt><b>--spawn-editor=</b><i>[always|never|snapshot|release]</i></dt> 
<dd>Whether to spawn an editor: always, never, when doing snapshots or when doing a release.</dd> 
<dt><b>--commit-msg=</b><i>msg-format</i></dt> 
<dd>Use this format string for the commit message when committing the generated changelog file (when <b>--commit</b> is given). Default is <i>Update changelog for %(version)s release</i></dd> 
<dt><b>--commit</b></dt> 
<dd>Commit the generated changelog.</dd> 
<dt><b>--customizations=</b><i>customization-file</i></dt> 
<dd>Load Python code from <i>customization-file</i>. At the moment, the only useful thing the code can do is define a custom format_changelog_entry() function.</dd> 
<dt><b>--postedit=</b><i>COMMAND</i></dt> 
<dd>Run<i>COMMAND</i> after changes to the changelog file have been finalized, That is, after dch has been run and possible text editor has been exited, but, before changes are (possibly) committed to git.</dd> 
<dt><b>--dch-opt=</b><i>dch-option</i></dt> 
<dd>Pass option to dch verbatim. Note that <b>gbp dch</b> invokes dch multiple times and the option is passed to all invocations so not all dch options make sense here. Options may also conflict with options picked by <b>gbp dch</b>.</dd>
</dl> <h2>SNAPSHOT MODE</h2>
<p>Snapshot mode can be used for quick test and install cycles without having to worry about version numbers or changelog entries.</p>
<p>When using <b>--snapshot</b> or <b>-S</b>, <b>gbp dch</b> uses a pseudo header in the Debian changelog to remember the last git commit it added a changelog entry for. It also sets a version number ending in <i>~&lt;snaspshotnumber&gt;.gbp&lt;commitid&gt;</i>. It automatically increments the snapshot number on subsequent invocations of <b>gbp dch</b> <b>-S</b> so that later snapshots automatically have a higher version number. To leave snapshot mode, invoke <b>gbp dch</b> with the <b>--release</b> option. This removes the pseudo header and unmangles the version number so the released version has a higher version number than the snapshots.</p> <h2>META TAGS</h2>
<p>Additional to the above options, the formatting of the commit message in <i>debian/changelog</i> can be modified by special tags (called Meta Tags) given in the git commit message. Meta Tag processing can be activated via the <b>--meta</b> option. The tags must start at the first column of a commit message but can appear on any line. They are of the form <b>Tagname</b>: <i>value</i>. Valid Meta Tags are:</p>
<dl> 
<dt><b>Gbp-Dch</b>: <i>action</i></dt> 
<dd>Supported actions are: <i>Ignore</i> which will ignore this commit when generating <i>debian/changelog</i>, <i>Short</i> which will only use the description (the first line) of the commit message when generating the changelog entry (useful when <b>--full</b> is given), and <i>Full</i> which will use the full commit message when generating the changelog entry (useful when <b>--full</b> is not given). <p>In addition to <b>Gbp-Dch</b>, the deprecated <b>Git-Dch</b> is still supported.</p> </dd> 
<dt><b>Thanks</b>: <i>msg</i></dt> 
<dd>Add a thanks message after the commit message.</dd> 
<dt><b>Closes</b>: <i>bugnumber</i></dt> 
<dd>Indicate in the <i>debian/changelog</i> that the bug was closed by this commit. See the <b>--meta-closes</b> on how to extend this for other bugtrackers.</dd>
</dl>
<p>The following git commit message:</p>

<pre>      Document meta tags
      so one doesn't have to consult the manual
      Gbp-Dch: Short
      Closes: #636088
      Thanks: Raphaël Hertzog for the suggestion</pre>
<p>Results in this <i>debian/changelog</i> entry:</p>

<pre>      * Document meta tags.
        Thanks to Raphaël Hertzog for the suggestion (Closes: #636088)</pre> <h2>EXAMPLES</h2>
<p>Update the latest <i>debian/changelog</i> so package is ready for release, and commit the change. A editor will be spawned so the entry can be reviewed and manually refined easily.</p>

<pre>       gbp dch --release --commit</pre>
<p>Right after running <b>git import-orig --uscan</b>, create a new <i>debian/changelog</i> entry for UNRELEASED, and include only commits that modified something in the <i>debian/</i> subdirectory so all upstream commits are ignored:</p>

<pre>      gbp dch --distribution=UNRELEASED \
      --commit --commit-msg=&quot;Update changelog after new upstream version import&quot; \
      -- debian</pre> <h2>CONFIGURATION FILES</h2>
<p>Several <i>gbp.conf</i> files are parsed to set defaults for the above command-line arguments. See the <b>gbp.conf</b>(5) manpage for details.</p> <h2>SEE ALSO</h2>
<p><b>gbp-buildpackage</b>(1), <b>gbp-import-dsc</b>(1), <b>gbp-import-dscs</b>(1), <b>gbp-import-orig</b>(1), <b>gbp.conf</b>(5), <b><a href="/docs/linux/man/1-debuild/">debuild</a></b>(1), <b><a href="/docs/linux/man/1-git/">git</a></b>(1), <b>pristine-tar</b>(1), <br/> The Git-Buildpackage Manual ⟨file:///usr/share/doc/git-buildpackage/manual-html/index.html⟩ <br/> Cl2vcs ⟨https://honk.sigxcpu.org/cl2vcs⟩ ,</p> <h2>AUTHOR</h2>
<p>Guido Günther &lt;agx@sigxcpu.org&gt;</p>
