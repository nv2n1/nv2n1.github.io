---
title: "gbp-rpm-ch(1)"
name: "gbp-rpm-ch"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gbp-rpm-ch/"
description: "gbp-rpm-ch; – Generate the RPM changelog from git commit messages"
---

<p>gbp-rpm-ch; – Generate the RPM changelog from git commit messages</p> <h2>SYNOPSIS</h2>
<pre><code>gbp rpm-ch
[--version] [--help] [--verbose] [--color=[auto|on|off]] [--color-scheme= COLOR_SCHEME] [--tmp-dir= DIRECTORY] [--vendor= VENDOR] [--packaging-branch= BRANCH-NAME] [--packaging-tag= TAG-FORMAT] [--ignore-branch] [--packaging-dir= DIRECTORY] [--changelog-file= FILEPATH] [--spec-file= FILEPATH] [--since= COMMIT-ISH] [--no-release] [--[no-]git-author] [--[no-]full] [--id-length= NUMBER] [--ignore-regex= REGEX] [--changelog-revision= REV-FORMAT] [--git-log= GIT-LOG-OPTIONS] [--spawn-editor=[always|release|no]] [--editor-cmd= EDITOR] [--customizations= CUSTOMIZATION-FILE] [PATH1 PATH2]</code></pre><h2>DESCRIPTION</h2>
<p><b>gbp rpm-ch</b> reads git commit messages up to the current tip of the current branch and updates the RPM changelog from them.</p>
<p>By default, <b>gbp rpm-ch</b> tries to guess the last Git commit documented in the changelog. Alternatively, <b>--since</b> can be used to tell <b>gbp rpm-ch</b> at which point it should start in the Git history, or, <b>--all</b> to use all commits from the Git history.</p>
<p>The additional path arguments can be used to restrict the repository paths <b>gbp rpm-ch</b> looks at. For even more detailed control, you can use <b>--git-log</b> to restrict the generated changelog entries further. E.g. by using <b>--git-log=</b><i>&quot;--author=Foo Bar&quot;</i>.</p> <h2>OPTIONS</h2>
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
<dt><b>--git-tmp-dir</b>=<i>DIRECTORY</i></dt> 
<dd>Base directory under which temporary directories are created.</dd> 
<dt><b>--vendor</b>=<i>VENDOR</i></dt> 
<dd>Distribution vendor name.</dd> 
<dt><b>--packaging-branch</b>=<i>BRANCH-NAME</i></dt> 
<dd>The branch in the Git repository the package is being developed on, default is <i>master</i>.</dd> 
<dt><b>--ignore-branch</b></dt> 
<dd>Don't check if the current branch matches <i>PACKAGING-BRANCH</i>.</dd> 
<dt><b>--packaging-tag=</b><i>TAG-FORMAT</i></dt> 
<dd>Tag format used, when tagging releases, default is <i>%(vendor)s/%(version)s</i></dd> 
<dt><b>--packaging-dir=</b><i>DIRECTORY</i></dt> 
<dd>Subdirectory that contains the RPM packaging files.</dd> 
<dt><b>--changelog-file=</b><i>FILEPATH</i></dt> 
<dd>Relative path to the changelog file to use. Special value <i>auto</i> causes <b>gbp</b> to guess, <i>SPEC</i> uses the spec file, <i>CHANGES</i> uses a separate changelog file (name derived spec file name with .spec suffix replaced by .changes). Guessing logic is simple: use separate changelog file if it is found, otherwise use the spec file.</dd> 
<dt><b>--spec-file=</b><i>FILEPATH</i></dt> 
<dd>Relative path to the spec file to use. Special value <i>auto</i> causes <b>gbp</b> to search and guess. Other values cause the <b>--packaging-dir</b> option to be ignored: the directory of the spec file is used, instead.</dd> 
<dt><b>--since=</b><i>COMMIT-ISH</i></dt> 
<dd>Start reading commit messages at <i>COMMIT-ISH</i>.</dd> 
<dt><b>--no-release</b></dt> 
<dd>Do not create a new changelog section, just update the last changelog section.</dd> 
<dt><b>--[no-]full</b></dt> 
<dd>Include the full commit message in the changelog output.</dd> 
<dt><b>--git-log=</b><i>GIT-LOG-OPTIONS</i></dt> 
<dd>Options passed on verbatim to <a href="/docs/linux/man/1-git-log/">git-log</a>(1).</dd> 
<dt><b>--id-length=</b><i>N</i></dt> 
<dd>Include <i>N</i> digits of the commit id in the changelog entry. Default is to not include any commit ids at all.</dd> 
<dt><b>--ignore-regex=</b><i>REGEX</i></dt> 
<dd>Ignore lines in commit message matching <i>REGEX</i> when generating the changelog.</dd> 
<dt><b>--changelog-revision=</b><i>REV-FORMAT</i></dt> 
<dd>Format string to use for revision field in the changelog header. The following string fields are accepted: <i>%(upstreamversion)s</i> the upstream version; <i>%(release)s</i> the rpm patchlevel, i.e. Release; <i>%(version)s</i> full rpm package version; <i>%(tagname)s</i> tag/commit, i.e. basically what <b>git-describe</b> would give. If empty or not defined the default from packaging policy is used.</dd> 
<dt><b>--ignore-regex=</b><i>REGEX</i></dt> 
<dd>Ignore commit lines matching <i>REGEX</i> when generating the changelog.</dd> 
<dt><b>--[no-]git-author</b></dt> 
<dd>Use user.name and user.email from <a href="/docs/linux/man/1-git-config/">git-config</a>(1) for the changelog header.</dd> 
<dt><b>--spawn-editor=</b><i>[always|release|no]</i></dt> 
<dd>Whether to spawn an editor: always, when doing a release or never.</dd> 
<dt><b>--editor-cmd=</b><i>EDITOR</i></dt> 
<dd>The editor to use for editing the changelog.</dd> 
<dt><b>--customizations=</b><i>CUSTOMIZATION-FILE</i></dt> 
<dd>Load Python code from <i>CUSTOMIZATION-FILE</i>. At the moment, the only useful thing the code can do is define a custom ChangelogEntryFormatter class.</dd>
</dl> <h2>META TAGS</h2>
<p>Additional to the above options the formatting of the new changelog entries (one-per-commit) in the changelog can be modified by special tags (called Meta Tags) given in the git commit message. The tags must start at the first column of a commit message but can appear on any line. They are of the form <b>Tagname</b>: <i>VALUE</i>. Valid Meta Tags are:</p>
<dl> 
<dt><b>Git-Rpm-Ch</b>: <i>ACTION</i></dt> 
<dd>Supported actions are: <i>Ignore</i> which will ignore this commit when generating new changelog entries. <i>Short</i> which will only use the description (the first line) of the commit message when generating the changelog entry (useful when <b>--full</b> is given) and <i>Full</i> which will use the full commit message when generating the changelog entry (useful when <b>--full</b> is not given).</dd> 
<dt><b>[Close|Closes|...]</b>: <i>BUGNUMBER</i></dt> 
<dd>Indicate in the changelog entry that bug <i>BUGNUMBER</i> was addressed in this commit.</dd>
</dl>
<p>The following git commit message:</p>

<pre>      Document meta tags
      so one doesn't have to consult the manual
      Git-Rpm-Ch: Short
      Closes: #636088
    </pre>
<p>Results in this changelog entry:</p>

<pre>      - Document meta tags (Closes: #636088)
    </pre> <h2>CONFIGURATION FILES</h2>
<p>Several <i>gbp.conf</i> files are parsed to set defaults for the above command-line arguments. See the <b>gbp.conf</b>(5) manpage for details.</p> <h2>SEE ALSO</h2>
<p><b>gbp-buildpackage-rpm</b>(1), <b>gbp-import-srpm</b>(1), <b>gbp.conf</b>(5), <b><a href="/docs/linux/man/1-debuild/">debuild</a></b>(1), <b><a href="/docs/linux/man/1-git/">git</a></b>(1), <b>pristine-tar</b>(1), <br/> The Git-Buildpackage Manual ⟨file:///usr/share/doc/git-buildpackage/manual-html/index.html⟩ <br/> Cl2vcs ⟨https://honk.sigxcpu.org/cl2vcs⟩ ,</p> <h2>AUTHOR</h2>
<p>Markus Lehtonen &lt;markus.lehtonen@linux.intel.com&gt;</p>
