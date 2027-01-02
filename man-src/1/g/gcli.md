---
title: "gcli(1)"
name: "gcli"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gcli/"
description: "gcli – interact with git forges without using a web-browser"
---

<p><code>gcli</code> – interact with git forges without using a web-browser</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>gcli</code></td> <td>[overrides] <code>subcommand</code> [<var>forge-path</var>] [options]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>gcli</code> can be used to interact with <a href="/docs/linux/man/1-git/">git</a>(1) forges like GitHub, GitLab and Gitea from the command line in order to make many tasks like managing issues and pull requests easier.</p>
<p>If you're looking for a guided tutorial either go to <a href="https://herrhotzenplotz.de/gcli/tutorial">https://herrhotzenplotz.de/gcli/tutorial</a> or read the offline version gcli-tutorial(1).</p>
<p>Calls to <code>gcli</code> usually consist of either only the subcommand to list requested data or the subcommand plus further subcommands or options to perform various tasks. Some commands may also take an item to operate on and accept multiple actions that will be performed on the item (e.g. PRs may be summarised, comments fetched and a diff printed all in one command).</p>
<p>The default behaviour of <code>gcli</code> can be overridden to accommodate more nuanced use cases. Manual overrides must be passed before subcommands and their options.</p> <h2>SUBCOMMANDS</h2>
<p>Most of these subcommands are documented in dedicated man pages.</p>
<dl> 
<dt><code>issues</code></dt> 
<dd>Issues in repositories. See gcli-issues(1).</dd> 
<dt><code>pulls</code></dt> 
<dd>Pull Requests on repositories. See gcli-pulls(1).</dd> 
<dt><code>labels</code></dt> 
<dd>Manage labels for issues and pull/merge requests on repositories. See gcli-labels(1).</dd> 
<dt><code>forks</code></dt> 
<dd>Forking repositories. See gcli-forks(1).</dd> 
<dt><code>gists</code></dt> 
<dd>GitHub Gists are like paste bins to where you can dump code snippets etc. See gcli-gists(1).</dd> 
<dt><code>snippets</code></dt> 
<dd>Support for GitLab snippets. See gcli-snippets(1).</dd> 
<dt><code>repos</code></dt> 
<dd>Manage your own or other repositories. See gcli-repos(1).</dd> 
<dt><code>comment</code></dt> 
<dd>Submit comments under issues and PRs. See gcli-comment(1).</dd> 
<dt><code>status</code></dt> 
<dd>Print a list of TODOs and/or notifications. See gcli-status(1).</dd> 
<dt><code>pipelines</code></dt> 
<dd>Inspect and manage GitLab Pipelines. See gcli-pipelines(1).</dd> 
<dt><code>releases</code></dt> 
<dd>Create and manage releases. See gcli-releases(1).</dd> 
<dt><code>milestones</code></dt> 
<dd>List and manage milestones. See gcli-milestones(1).</dd> 
<dt><code>attachments</code></dt> 
<dd>Work with Bugzilla attachments. See gcli-attachments(1).</dd> 
<dt><code>config</code></dt> 
<dd>Change user settings for the forge. Allows you to e.g. upload or delete ssh keys. See gcli-config(1).</dd> 
<dt><code>api</code></dt> 
<dd>Perform direct queries to the API and dump the JSON response to stdout. This is primarily intended to assist debugging gcli. See gcli-api(1).</dd> 
<dt><code>version</code></dt> 
<dd>Print version and exit.</dd>
</dl> <h2>OPTIONS</h2>
<p><code>gcli</code> overrides are:</p>
<dl> 
<dt><code>-a</code>, <code>--account</code> <var>override-account</var></dt> 
<dd>Manually override the default account. <var>override-account</var> must name a config section for an account in the global config file. See FILES.</dd> 
<dt><code>-r</code>, <code>--remote</code> <var>override-remote</var></dt> 
<dd>Use <var>override-remote</var> as the remote when trying to infer repository data.</dd> 
<dt><code>-c</code>, <code>--colours</code></dt> 
<dd>Ignore <code>NO_COLOR</code> as well as whether the output is not tty and print ANSI escape sequences for changing text formatting. Default is to output colours unless stdout is not a tty. See <a href="/docs/linux/man/3-isatty/">isatty</a>(3). This is useful in combination with modern pagers such as <a href="/docs/linux/man/1-less/">less</a>(1).</dd> 
<dt><code>--no-spinner</code></dt> 
<dd>Disable the animated spinner that is displayed when <code>gcli</code> is making network requests. This is useful inside dumb terminals or in editors such as acme. See also <code>GCLI_NOSPINNER</code> in ENVIRONMENT.</dd> 
<dt><code>--no-markdown</code></dt> 
<dd>Disable automatic markdown rendering. This is useful in case improperly formatted markdown is causing unreadable output or if messages aren't markdown at all. See also <code>GCLI_RENDER_MARKDOWN</code> in ENVIRONMENT.</dd> 
<dt><code>-q</code>, <code>--quiet</code></dt> 
<dd>Suppresses most output of <code>gcli</code>.</dd> 
<dt><code>-v</code>, <code>--verbose</code></dt> 
<dd>Be very verbose. This means that warnings about missing config files and request steps are printed to stderr.</dd> 
<dt><code>-t</code>, <code>--type</code> <var>forge-type</var></dt> 
<dd>Forcefully override the forge type. Set <var>forge-type</var> to ‘github’, ‘gitlab’ ‘gitea’, or ‘bugzilla’ to connect to the corresponding services.</dd>
</dl>
<p>Common options across almost all of the subcommands are:</p>
<dl> 
<dt><code>-s</code>, <code>--sorted</code></dt> 
<dd>Reverse the output such that most recent items appear at the bottom.</dd> 
<dt><code>-n</code>, <code>--count</code> <var>n</var></dt> 
<dd>Fetch multiple items of data. The default is usually 30 items, but this parameter allows to fetch more than that. Setting <var>n</var> to -1 will result in all pages being queried and all items being read. However, be careful with that, since if there is a lot of data to be fetched, it may result in rate limiting by the GitHub API, aside from the fact that it may also take a considerable amount of time to process.</dd> 
<dt><code>-a</code>, <code>--all</code></dt> 
<dd>Fetch all data, including closed issues and closed/merged PRs.</dd> 
<dt><code>-y</code>, <code>--yes</code></dt> 
<dd>Do not ask for confirmation when performing destructive operations or performing submissions. Always assume yes.</dd> 
<dt><code>-o</code>, <code>--owner</code> <var>owner</var></dt> 
<dd>Operate on the given owner (organisation or user). Can only be used in combination with <code>-r</code>.</dd> 
<dt><code>-r</code>, <code>--repo</code> <var>repo</var></dt> 
<dd>Operate on the given repository. Can only be used in combination with <code>-o</code>.</dd> 
<dt><code>-i</code> <var>id</var></dt> 
<dd>Operate on the given numeric identifier.</dd>
</dl>
<p>Other options specific to the context are documented in the respective man pages.</p> <h3>Forge path shorthand</h3>
<p>Many subcommands accept an optional <var>forge-path</var> argument immediately following the subcommand name and before any flags. When present it overrides the default owner, repository and/or forge selection. The following forms are recognised:</p>
<dl> 
<dt><code>gh</code>:<var>owner</var>/<var>repo</var></dt> 
<dd>Use GitHub and operate on the repository <var>owner</var>/<var>repo</var>.</dd> 
<dt><code>gl</code>:<var>owner</var>/<var>repo</var></dt> 
<dd>Use GitLab and operate on the repository <var>owner</var>/<var>repo</var>.</dd> 
<dt><code>cb</code>:<var>owner</var>/<var>repo</var></dt> 
<dd>Use Codeberg and operate on the repository <var>owner</var>/<var>repo</var>.</dd> 
<dt><var>account</var>:<var>owner</var>/<var>repo</var></dt> 
<dd>Use the named config <var>account</var> and operate on the repository <var>owner</var>/<var>repo</var>. <var>account</var> must be a section name in the user config file. See gcli(5).</dd> 
<dt><var>account</var></dt> 
<dd>Switch to the named config <var>account</var> while inferring the repository from the git remote as usual. This is useful when multiple accounts of the same forge type are configured.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><code>GIT_EDITOR, VISUAL, EDITOR</code></dt> 
<dd>If the gcli config file does not name an editor, <code>gcli</code> will search the named environment variables in this order and use the first that is set as the editor.</dd> 
<dt><code>XDG_CONFIG_HOME</code></dt> 
<dd>There should be a subdirectory called gcli in the directory this environment variable points to where <code>gcli</code> will go looking for its configuration file. See FILES.</dd> 
<dt><code>GCLI_ACCOUNT</code></dt> 
<dd>Specifies an account name that should be used instead of an inferred one. The value of <code>GCLI_ACCOUNT</code> can be overridden again by using <code>-a</code> <var>account-name</var>. This is helpful in cases where you have multiple accounts of the same forge-type configured and you don't want to use the default.</dd> 
<dt><code>NO_COLOR</code></dt> 
<dd>If set to ‘1’, ‘y or’ ‘yes’ (capitalisation ignored) this will suppress output of ANSI colour escape sequences. See OPTIONS (--colours).</dd> 
<dt><code>GCLI_NOSPINNER</code></dt> 
<dd>If set to ‘1’, ‘y or’ ‘yes’ (capitalisation ignored) this will disable the animated spinner when gcli is making requests. See OPTIONS (--disable-spinner)</dd> 
<dt><code>GCLI_RENDER_MARKDOWN</code></dt> 
<dd>If this is set to ‘0’, ‘n or’ ‘no’ (capitalisation ignored) this will disable markdown rendering in gcli's output. See OPTIONS (--no-markdown).</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>${XDG_CONFIG_HOME}/gcli/config</dt> 
<dd>The user configuration file for gcli. It contains account definitions as well as sensible default values. See gcli(5).  </dd> 
<dt>.gcli</dt> 
<dd>A repo-specific config file intended to be committed into the repo so that users don't have to manually specify all the options like <code>--in</code>, <code>--from</code>, <code>--base</code> <code>-etc.</code> when creating pull requests. See gcli(5) for details about this file.</dd>
</dl> <h2>EXAMPLES</h2>
<p>List recently opened issues in the current upstream repository:</p> <pre>$ gcli issues</pre> <p>Merge upstream PR #22:</p> <pre>$ gcli pulls -p 22 merge</pre> <p>Get a summary and comments of upstream PR #22:</p> <pre>$ gcli pulls -p 22 summary comments</pre> <p>Establish a connection to GitHub and print the last 10 pull requests in contour-terminal/contour regardless of their state.</p> <pre>$ gcli -t github pulls -o contour-terminal -r contour -a -n10</pre> <p>This can be useful if neither your config file nor the directory you're working from contain the relevant forge and repository information.</p>
<p>List issues in herrhotzenplotz/gcli on GitLab:</p> <pre>$ gcli issues gl:herrhotzenplotz/gcli</pre> <p>List open PRs using a named config account:</p> <pre>$ gcli pulls myaccount:owner/repo</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git/">git</a>(1), gcli-issues(1), gcli-pulls(1), gcli-labels(1), gcli-comment(1), gcli-review(1), gcli-forks(1), gcli-repos(1), gcli-gists(1), gcli-releases(1), gcli-comment(1) gcli-pipelines(1) gcli-config(1)</p> <h2>HISTORY</h2>
<p>The idea for <code>gcli</code> appeared during a long rant on IRC where the issue with the official tool written by GitHub became clear to be the manual dialling and DNS resolving by the Go runtime, circumventing almost the entirety of the IP and DNS services of the operating system and leaking sensitive information when using Tor.</p>
<p>Implementation started in October 2021 with the goal of having a decent, sufficiently portable and secure version of a cli utility to interact with the GitHub world without using the inconvenient web interface.</p>
<p>Later, support for GitLab and Gitea (Codeberg) were added.</p> <h2>AUTHORS</h2>
<p>Nico Sonack aka. herrhotzenplotz &lt;<a href="mailto:nsonack@herrhotzenplotz.de">nsonack@herrhotzenplotz.de</a>&gt; and contributors.</p> <h2>CAVEATS</h2>
<p>Not all features that are available from the web version are available in <code>gcli</code>. However, it is a non-goal of the project to provide all this functionality.</p> <h2>BUGS</h2>
<p>Please report bugs via E-Mail to <a href="mailto:https://lists.sr.ht/~herrhotzenplotz/gcli-discuss">https://lists.sr.ht/~herrhotzenplotz/gcli-discuss</a>.</p>
<p>Alternatively you can report them on any of the forges linked at <a href="https://sr.ht/~herrhotzenplotz/gcli">https://sr.ht/~herrhotzenplotz/gcli</a>. However, the preferred and quickest method is to use the mailing list.</p>
<p>You may also report an issue like so:</p> <pre>$ gcli -a some-gitlab-account \
        issues create \
        -o herrhotzenplotz -r gcli \
        &quot;BUG : ...&quot;</pre>
