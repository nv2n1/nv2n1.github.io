---
title: "cgitrc(5)"
name: "cgitrc"
section: "5"
letter: "c"
url: "/docs/linux/man/5-cgitrc/"
description: "cgitrc – runtime configuration for cgit"
---

<p>cgitrc – runtime configuration for cgit</p> <h2>SYNOPSIS</h2>
<p>Cgitrc contains all runtime settings for cgit, including the list of git repositories, formatted as a line-separated list of NAME=VALUE pairs. Blank lines, and lines starting with #, are ignored.</p><h2>LOCATION</h2>
<p>The default location of cgitrc, defined at compile time, is /etc/cgitrc. At runtime, cgit will consult the environment variable CGIT_CONFIG and, if defined, use its value instead.</p> <h2>GLOBAL SETTINGS</h2>
<p>about-filter</p>
<p>Specifies a command which will be invoked to format the content of about pages (both top-level and for each repository). The command will get the content of the about-file on its STDIN, the name of the file as the first argument, and the STDOUT from the command will be included verbatim on the about page. Default value: none. See also: &quot;FILTER API&quot;.</p>
<p>agefile</p>
<p>Specifies a path, relative to each repository path, which can be used to specify the date and time of the youngest commit in the repository. The first line in the file is used as input to the &quot;parse_date&quot; function in libgit. Recommended timestamp-format is &quot;yyyy-mm-dd hh:mm:ss&quot;. You may want to generate this file from a post-receive hook. Default value: &quot;info/web/last-modified&quot;.</p>
<p>auth-filter</p>
<p>Specifies a command that will be invoked for authenticating repository access. Receives quite a few arguments, and data on both stdin and stdout for authentication processing. Details follow later in this document. If no auth-filter is specified, no authentication is performed. Default value: none. See also: &quot;FILTER API&quot;.</p>
<p>branch-sort</p>
<p>Flag which, when set to &quot;age&quot;, enables date ordering in the branch ref list, and when set to &quot;name&quot; enables ordering by branch name. Default value: &quot;name&quot;.</p>
<p>cache-about-ttl</p>
<p>Number which specifies the time-to-live, in minutes, for the cached version of the repository about page. See also: &quot;CACHE&quot;. Default value: &quot;15&quot;.</p>
<p>cache-dynamic-ttl</p>
<p>Number which specifies the time-to-live, in minutes, for the cached version of repository pages accessed without a fixed SHA1. See also: &quot;CACHE&quot;. Default value: &quot;5&quot;.</p>
<p>cache-repo-ttl</p>
<p>Number which specifies the time-to-live, in minutes, for the cached version of the repository summary page. See also: &quot;CACHE&quot;. Default value: &quot;5&quot;.</p>
<p>cache-root</p>
<p>Path used to store the cgit cache entries. Default value: &quot;/var/cache/cgit&quot;. See also: &quot;MACRO EXPANSION&quot;.</p>
<p>cache-root-ttl</p>
<p>Number which specifies the time-to-live, in minutes, for the cached version of the repository index page. See also: &quot;CACHE&quot;. Default value: &quot;5&quot;.</p>
<p>cache-scanrc-ttl</p>
<p>Number which specifies the time-to-live, in minutes, for the result of scanning a path for git repositories. See also: &quot;CACHE&quot;. Default value: &quot;15&quot;.</p>
<p>case-sensitive-sort</p>
<p>Sort items in the repo list case sensitively. Default value: &quot;1&quot;. See also: repository-sort, section-sort.</p>
<p>cache-size</p>
<p>The maximum number of entries in the cgit cache. When set to &quot;0&quot;, caching is disabled. See also: &quot;CACHE&quot;. Default value: &quot;0&quot;</p>
<p>cache-snapshot-ttl</p>
<p>Number which specifies the time-to-live, in minutes, for the cached version of snapshots. See also: &quot;CACHE&quot;. Default value: &quot;5&quot;.</p>
<p>cache-static-ttl</p>
<p>Number which specifies the time-to-live, in minutes, for the cached version of repository pages accessed with a fixed SHA1. See also: &quot;CACHE&quot;. Default value: -1&quot;.</p>
<p>clone-prefix</p>
<p>Space-separated list of common prefixes which, when combined with a repository url, generates valid clone urls for the repository. This setting is only used if repo.clone-url is unspecified. Default value: none.</p>
<p>clone-url</p>
<p>Space-separated list of clone-url templates. This setting is only used if repo.clone-url is unspecified. Default value: none. See also: &quot;MACRO EXPANSION&quot;, &quot;FILTER API&quot;.</p>
<p>commit-filter</p>
<p>Specifies a command which will be invoked to format commit messages. The command will get the message on its STDIN, and the STDOUT from the command will be included verbatim as the commit message, i.e. this can be used to implement bugtracker integration. Default value: none. See also: &quot;FILTER API&quot;.</p>
<p>commit-sort</p>
<p>Flag which, when set to &quot;date&quot;, enables strict date ordering in the commit log, and when set to &quot;topo&quot; enables strict topological ordering. If unset, the default ordering of &quot;git log&quot; is used. Default value: unset.</p>
<p>css</p>
<p>Url which specifies the css document to include in all cgit pages. Default value: &quot;/cgit.css&quot;. May be given multiple times, each css URL path is added in the head section of the document in turn.</p>
<p>email-filter</p>
<p>Specifies a command which will be invoked to format names and email address of committers, authors, and taggers, as represented in various places throughout the cgit interface. This command will receive an email address and an origin page string as its command line arguments, and the text to format on STDIN. It is to write the formatted text back out onto STDOUT. Default value: none. See also: &quot;FILTER API&quot;.</p>
<p>embedded</p>
<p>Flag which, when set to &quot;1&quot;, will make cgit generate a html fragment suitable for embedding in other html pages. Default value: none. See also: &quot;noheader&quot;.</p>
<p>enable-blame</p>
<p>Flag which, when set to &quot;1&quot;, will allow cgit to provide a &quot;blame&quot; page for files, and will make it generate links to that page in appropriate places. Default value: &quot;0&quot;.</p>
<p>enable-commit-graph</p>
<p>Flag which, when set to &quot;1&quot;, will make cgit print an ASCII-art commit history graph to the left of the commit messages in the repository log page. Default value: &quot;0&quot;.</p>
<p>enable-filter-overrides</p>
<p>Flag which, when set to &quot;1&quot;, allows all filter settings to be overridden in repository-specific cgitrc files. Default value: none.</p>
<p>enable-follow-links</p>
<p>Flag which, when set to &quot;1&quot;, allows users to follow a file in the log view. Default value: &quot;0&quot;.</p>
<p>enable-git-config</p>
<p>Flag which, when set to &quot;1&quot;, will allow cgit to use git config to set any repo specific settings. This option is used in conjunction with &quot;scan-path&quot;, and must be defined prior, to augment repo-specific settings. The keys gitweb.owner, gitweb.category, gitweb.description, and gitweb.homepage will map to the cgit keys repo.owner, repo.section, repo.desc, and repo.homepage respectively. All git config keys that begin with &quot;cgit.&quot; will be mapped to the corresponding &quot;repo.&quot; key in cgit. Default value: &quot;0&quot;. See also: scan-path, section-from-path.</p>
<p>enable-http-clone</p>
<p>If set to &quot;1&quot;, cgit will act as a dumb HTTP endpoint for git clones. You can add &quot;http://$HTTP_HOST$SCRIPT_NAME/$CGIT_REPO_URL&quot; to clone-url to expose this feature. If you use an alternate way of serving git repositories, you may wish to disable this. Default value: &quot;1&quot;.</p>
<p>enable-html-serving</p>
<p>Flag which, when set to &quot;1&quot;, will allow the /plain handler to serve mimetype headers that result in the file being treated as HTML by the browser. When set to &quot;0&quot;, such file types are returned instead as text/plain or application/octet-stream. Default value: &quot;0&quot;. See also: &quot;repo.enable-html-serving&quot;.</p>
<p>enable-index-links</p>
<p>Flag which, when set to &quot;1&quot;, will make cgit generate extra links for each repo in the repository index (specifically, to the &quot;summary&quot;, &quot;commit&quot; and &quot;tree&quot; pages). Default value: &quot;0&quot;.</p>
<p>enable-index-owner</p>
<p>Flag which, when set to &quot;1&quot;, will make cgit display the owner of each repo in the repository index. Default value: &quot;1&quot;.</p>
<p>enable-log-filecount</p>
<p>Flag which, when set to &quot;1&quot;, will make cgit print the number of modified files for each commit on the repository log page. Default value: &quot;0&quot;.</p>
<p>enable-log-linecount</p>
<p>Flag which, when set to &quot;1&quot;, will make cgit print the number of added and removed lines for each commit on the repository log page. Default value: &quot;0&quot;.</p>
<p>enable-remote-branches</p>
<p>Flag which, when set to &quot;1&quot;, will make cgit display remote branches in the summary and refs views. Default value: &quot;0&quot;. See also: &quot;repo.enable-remote-branches&quot;.</p>
<p>enable-subject-links</p>
<p>Flag which, when set to &quot;1&quot;, will make cgit use the subject of the parent commit as link text when generating links to parent commits in commit view. Default value: &quot;0&quot;. See also: &quot;repo.enable-subject-links&quot;.</p>
<p>enable-tree-linenumbers</p>
<p>Flag which, when set to &quot;1&quot;, will make cgit generate linenumber links for plaintext blobs printed in the tree view. Default value: &quot;1&quot;.</p>
<p>favicon</p>
<p>Url used as link to a shortcut icon for cgit. It is suggested to use the value &quot;/favicon.ico&quot; since certain browsers will ignore other values. Default value: &quot;/favicon.ico&quot;.</p>
<p>footer</p>
<p>The content of the file specified with this option will be included verbatim at the bottom of all pages (i.e. it replaces the standard &quot;generated by...&quot; message. Default value: none.</p>
<p>head-include</p>
<p>The content of the file specified with this option will be included verbatim in the html HEAD section on all pages. Default value: none.</p>
<p>header</p>
<p>The content of the file specified with this option will be included verbatim at the top of all pages. Default value: none.</p>
<p>include</p>
<p>Name of a configfile to include before the rest of the current config- file is parsed. Default value: none. See also: &quot;MACRO EXPANSION&quot;.</p>
<p>js</p>
<p>Url which specifies the javascript script document to include in all cgit pages. Default value: &quot;/cgit.js&quot;. Setting this to an empty string will disable generation of the link to this file in the head section.</p>
<p>local-time</p>
<p>Flag which, if set to &quot;1&quot;, makes cgit print commit and tag times in the servers timezone. Default value: &quot;0&quot;.</p>
<p>logo</p>
<p>Url which specifies the source of an image which will be used as a logo on all cgit pages. Default value: &quot;/cgit.png&quot;.</p>
<p>logo-link</p>
<p>Url loaded when clicking on the cgit logo image. If unspecified the calculated url of the repository index page will be used. Default value: none.</p>
<p>max-atom-items</p>
<p>Specifies the number of items to display in atom feeds view. Default value: &quot;10&quot;.</p>
<p>max-blob-size</p>
<p>Specifies the maximum size of a blob to display HTML for in KBytes. Default value: &quot;0&quot; (limit disabled).</p>
<p>max-commit-count</p>
<p>Specifies the number of entries to list per page in &quot;log&quot; view. Default value: &quot;50&quot;.</p>
<p>max-message-length</p>
<p>Specifies the maximum number of commit message characters to display in &quot;log&quot; view. Default value: &quot;80&quot;.</p>
<p>max-repo-count</p>
<p>Specifies the number of entries to list per page on the repository index page. The value &quot;0&quot; shows all repositories without limitation. Default value: &quot;50&quot;.</p>
<p>max-repodesc-length</p>
<p>Specifies the maximum number of repo description characters to display on the repository index page. Default value: &quot;80&quot;.</p>
<p>max-stats</p>
<p>Set the default maximum statistics period. Valid values are &quot;week&quot;, &quot;month&quot;, &quot;quarter&quot; and &quot;year&quot;. If unspecified, statistics are disabled. Default value: none. See also: &quot;repo.max-stats&quot;.</p>
<p>mimetype.&lt;ext&gt;</p>
<p>Set the mimetype for the specified filename extension. This is used by the plain command when returning blob content.</p>
<p>mimetype-file</p>
<p>Specifies the file to use for automatic mimetype lookup. If specified then this field is used as a fallback when no &quot;mimetype.&lt;ext&gt;&quot; match is found. If unspecified then no such lookup is performed. The typical file to use on a Linux system is /etc/mime.types. The format of the file must comply to:</p>
<p>•a comment line is an empty line or a line starting with a hash (#), optionally preceded by whitespace</p>

<p>•a non-comment line starts with the mimetype (like image/png), followed by one or more file extensions (like jpg), all separated by whitespace Default value: none. See also: &quot;mimetype.&lt;ext&gt;&quot;.</p> <p>module-link</p>
<p>Text which will be used as the formatstring for a hyperlink when a submodule is printed in a directory listing. The arguments for the formatstring are the path and SHA1 of the submodule commit. Default value: none.</p>
<p>noplainemail</p>
<p>If set to &quot;1&quot; showing full author email addresses will be disabled. Default value: &quot;0&quot;.</p>
<p>noheader</p>
<p>Flag which, when set to &quot;1&quot;, will make cgit omit the standard header on all pages. Default value: none. See also: &quot;embedded&quot;.</p>
<p>owner-filter</p>
<p>Specifies a command which will be invoked to format the Owner column of the main page. The command will get the owner on STDIN, and the STDOUT from the command will be included verbatim in the table. This can be used to link to additional context such as an owners home page. When active this filter is used instead of the default owner query url. Default value: none. See also: &quot;FILTER API&quot;.</p>
<p>project-list</p>
<p>A list of subdirectories inside of scan-path, relative to it, that should loaded as git repositories. This must be defined prior to scan-path. Default value: none. See also: scan-path, &quot;MACRO EXPANSION&quot;.</p>
<p>readme</p>
<p>Text which will be used as default value for &quot;repo.readme&quot;. Multiple config keys may be specified, and cgit will use the first found file in this list. This is useful in conjunction with scan-path. Default value: none. See also: scan-path, repo.readme.</p>
<p>remove-suffix</p>
<p>If set to &quot;1&quot; and scan-path is enabled, if any repositories are found with a suffix of &quot;.git&quot;, this suffix will be removed for the url and name. This must be defined prior to scan-path. Default value: &quot;0&quot;. See also: scan-path.</p>
<p>renamelimit</p>
<p>Maximum number of files to consider when detecting renames. The value &quot;-1&quot; uses the compiletime value in git (for further info, look at man git-diff). Default value: &quot;-1&quot;.</p>
<p>repository-sort</p>
<p>The way in which repositories in each section are sorted. Valid values are &quot;name&quot; for sorting by the repo name or &quot;age&quot; for sorting by the most recently updated repository. Default value: &quot;name&quot;. See also: section, case-sensitive-sort, section-sort.</p>
<p>robots</p>
<p>Text used as content for the &quot;robots&quot; meta-tag. Default value: &quot;index, nofollow&quot;.</p>
<p>root-desc</p>
<p>Text printed below the heading on the repository index page. Default value: &quot;a fast webinterface for the git dscm&quot;.</p>
<p>root-readme</p>
<p>The content of the file specified with this option will be included verbatim below the &quot;about&quot; link on the repository index page. Default value: none.</p>
<p>root-title</p>
<p>Text printed as heading on the repository index page. Default value: &quot;Git Repository Browser&quot;.</p>
<p>scan-hidden-path</p>
<p>If set to &quot;1&quot; and scan-path is enabled, scan-path will recurse into directories whose name starts with a period (<i>.</i>). Otherwise, scan-path will stay away from such directories (considered as &quot;hidden&quot;). Note that this does not apply to the &quot;.git&quot; directory in non-bare repos. This must be defined prior to scan-path. Default value: 0. See also: scan-path.</p>
<p>scan-path</p>
<p>A path which will be scanned for repositories. If caching is enabled, the result will be cached as a cgitrc include-file in the cache directory. If project-list has been defined prior to scan-path, scan-path loads only the directories listed in the file pointed to by project-list. Be advised that only the global settings taken before the scan-path directive will be applied to each repository. Default value: none. See also: cache-scanrc-ttl, project-list, &quot;MACRO EXPANSION&quot;.</p>
<p>section</p>
<p>The name of the current repository section - all repositories defined after this option will inherit the current section name. Default value: none.</p>
<p>section-sort</p>
<p>Flag which, when set to &quot;1&quot;, will sort the sections on the repository listing by name. Set this flag to &quot;0&quot; if the order in the cgitrc file should be preserved. Default value: &quot;1&quot;. See also: section, case-sensitive-sort, repository-sort.</p>
<p>section-from-path</p>
<p>A number which, if defined prior to scan-path, specifies how many path elements from each repo path to use as a default section name. If negative, cgit will discard the specified number of path elements above the repo directory. Default value: &quot;0&quot;.</p>
<p>side-by-side-diffs</p>
<p>If set to &quot;1&quot; shows side-by-side diffs instead of unidiffs per default. Default value: &quot;0&quot;.</p>
<p>snapshots</p>
<p>Text which specifies the default set of snapshot formats that cgit generates links for. The value is a space-separated list of zero or more of the values &quot;tar&quot;, &quot;tar.gz&quot;, &quot;tar.bz2&quot;, &quot;tar.lz&quot;, &quot;tar.xz&quot;, &quot;tar.zst&quot; and &quot;zip&quot;. The special value &quot;all&quot; enables all snapshot formats. Default value: none. All compressors use default settings. Some settings can be influenced with environment variables, for example set ZSTD_CLEVEL=10 in web server environment for higher (but slower) zstd compression.</p>
<p>source-filter</p>
<p>Specifies a command which will be invoked to format plaintext blobs in the tree view. The command will get the blob content on its STDIN and the name of the blob as its only command line argument. The STDOUT from the command will be included verbatim as the blob contents, i.e. this can be used to implement e.g. syntax highlighting. Default value: none. See also: &quot;FILTER API&quot;.</p>
<p>summary-branches</p>
<p>Specifies the number of branches to display in the repository &quot;summary&quot; view. Default value: &quot;10&quot;.</p>
<p>summary-log</p>
<p>Specifies the number of log entries to display in the repository &quot;summary&quot; view. Default value: &quot;10&quot;.</p>
<p>summary-tags</p>
<p>Specifies the number of tags to display in the repository &quot;summary&quot; view. Default value: &quot;10&quot;.</p>
<p>strict-export</p>
<p>Filename which, if specified, needs to be present within the repository for cgit to allow access to that repository. This can be used to emulate gitweb’s EXPORT_OK and STRICT_EXPORT functionality and limit cgit’s repositories to match those exported by git-daemon. This option must be defined prior to scan-path.</p>
<p>virtual-root</p>
<p>Url which, if specified, will be used as root for all cgit links. It will also cause cgit to generate <i>virtual urls</i>, i.e. urls like <i>/cgit/tree/README</i> as opposed to <i>?r=cgit&amp;p=tree&amp;path=README</i>. Default value: none. NOTE: cgit has recently learned how to use PATH_INFO to achieve the same kind of virtual urls, so this option will probably be deprecated.</p> <h2>REPOSITORY SETTINGS</h2>
<p>repo.about-filter</p>
<p>Override the default about-filter. Default value: none. See also: &quot;enable-filter-overrides&quot;. See also: &quot;FILTER API&quot;.</p>
<p>repo.branch-sort</p>
<p>Flag which, when set to &quot;age&quot;, enables date ordering in the branch ref list, and when set to &quot;name&quot; enables ordering by branch name. Default value: &quot;name&quot;.</p>
<p>repo.clone-url</p>
<p>A list of space-separated urls which can be used to clone this repo. Default value: none. See also: &quot;MACRO EXPANSION&quot;.</p>
<p>repo.commit-filter</p>
<p>Override the default commit-filter. Default value: none. See also: &quot;enable-filter-overrides&quot;. See also: &quot;FILTER API&quot;.</p>
<p>repo.commit-sort</p>
<p>Flag which, when set to &quot;date&quot;, enables strict date ordering in the commit log, and when set to &quot;topo&quot; enables strict topological ordering. If unset, the default ordering of &quot;git log&quot; is used. Default value: unset.</p>
<p>repo.defbranch</p>
<p>The name of the default branch for this repository. If no such branch exists in the repository, the first branch name (when sorted) is used as default instead. Default value: branch pointed to by HEAD, or &quot;master&quot; if there is no suitable HEAD.</p>
<p>repo.desc</p>
<p>The value to show as repository description. Default value: none.</p>
<p>repo.email-filter</p>
<p>Override the default email-filter. Default value: none. See also: &quot;enable-filter-overrides&quot;. See also: &quot;FILTER API&quot;.</p>
<p>repo.enable-blame</p>
<p>A flag which can be used to disable the global setting ‘enable-blame’. Default value: none.</p>
<p>repo.enable-commit-graph</p>
<p>A flag which can be used to disable the global setting ‘enable-commit-graph’. Default value: none.</p>
<p>repo.enable-follow-links</p>
<p>A flag which can be used to disable the global setting ‘enable-follow-links’. Default value: none.</p>
<p>repo.enable-html-serving</p>
<p>A flag which can be used to override the global setting enable-html-serving. Default value: none.</p>
<p>repo.enable-log-filecount</p>
<p>A flag which can be used to disable the global setting ‘enable-log-filecount’. Default value: none.</p>
<p>repo.enable-log-linecount</p>
<p>A flag which can be used to disable the global setting ‘enable-log-linecount’. Default value: none.</p>
<p>repo.enable-remote-branches</p>
<p>Flag which, when set to &quot;1&quot;, will make cgit display remote branches in the summary and refs views. Default value: &lt;enable-remote-branches&gt;.</p>
<p>repo.enable-subject-links</p>
<p>A flag which can be used to override the global setting ‘enable-subject-links’. Default value: none.</p>
<p>repo.extra-head-content</p>
<p>This value will be added verbatim to the head section of each page displayed for this repo. Default value: none.</p>
<p>repo.hide</p>
<p>Flag which, when set to &quot;1&quot;, hides the repository from the repository index. The repository can still be accessed by providing a direct path. Default value: &quot;0&quot;. See also: &quot;repo.ignore&quot;.</p>
<p>repo.homepage</p>
<p>The value to show as repository homepage. Default value: none.</p>
<p>repo.ignore</p>
<p>Flag which, when set to &quot;1&quot;, ignores the repository. The repository is not shown in the index and cannot be accessed by providing a direct path. Default value: &quot;0&quot;. See also: &quot;repo.hide&quot;.</p>
<p>repo.logo</p>
<p>Url which specifies the source of an image which will be used as a logo on this repo’s pages. Default value: global logo.</p>
<p>repo.logo-link</p>
<p>Url loaded when clicking on the cgit logo image. If unspecified the calculated url of the repository index page will be used. Default value: global logo-link.</p>
<p>repo.module-link</p>
<p>Text which will be used as the formatstring for a hyperlink when a submodule is printed in a directory listing. The arguments for the formatstring are the path and SHA1 of the submodule commit. Default value: &lt;module-link&gt;</p>
<p>repo.module-link.&lt;path&gt;</p>
<p>Text which will be used as the formatstring for a hyperlink when a submodule with the specified subdirectory path is printed in a directory listing. The only argument for the formatstring is the SHA1 of the submodule commit. Default value: none.</p>
<p>repo.max-stats</p>
<p>Override the default maximum statistics period. Valid values are equal to the values specified for the global &quot;max-stats&quot; setting. Default value: none.</p>
<p>repo.name</p>
<p>The value to show as repository name. Default value: &lt;repo.url&gt;.</p>
<p>repo.owner</p>
<p>A value used to identify the owner of the repository. Default value: none.</p>
<p>repo.owner-filter</p>
<p>Override the default owner-filter. Default value: none. See also: &quot;enable-filter-overrides&quot;. See also: &quot;FILTER API&quot;.</p>
<p>repo.path</p>
<p>An absolute path to the repository directory. For non-bare repositories this is the .git-directory. Default value: none.</p>
<p>repo.readme</p>
<p>A path (relative to &lt;repo.path&gt;) which specifies a file to include verbatim as the &quot;About&quot; page for this repo. You may also specify a git refspec by head or by hash by prepending the refspec followed by a colon. For example, &quot;master:docs/readme.mkd&quot;. If the value begins with a colon, i.e. &quot;:docs/readme.rst&quot;, the head giving in query or the default branch of the repository will be used. Sharing any file will expose that entire directory tree to the &quot;/about/PATH&quot; endpoints, so be sure that there are no non-public files located in the same directory as the readme file. Default value: &lt;readme&gt;.</p>
<p>repo.section</p>
<p>Override the current section name for this repository. Default value: none.</p>
<p>repo.snapshots</p>
<p>A mask of snapshot formats for this repo that cgit generates links for, restricted by the global &quot;snapshots&quot; setting. Default value: &lt;snapshots&gt;.</p>
<p>repo.snapshot-prefix</p>
<p>Prefix to use for snapshot links instead of the repository basename. For example, the &quot;linux-stable&quot; repository may wish to set this to &quot;linux&quot; so that snapshots are in the format &quot;linux-3.15.4&quot; instead of &quot;linux-stable-3.15.4&quot;. Default value: &lt;empty&gt; meaning to use the repository basename.</p>
<p>repo.source-filter</p>
<p>Override the default source-filter. Default value: none. See also: &quot;enable-filter-overrides&quot;. See also: &quot;FILTER API&quot;.</p>
<p>repo.url</p>
<p>The relative url used to access the repository. This must be the first setting specified for each repo. Default value: none.</p> <h2>REPOSITORY-SPECIFIC CGITRC FILE</h2>
<p>When the option &quot;scan-path&quot; is used to auto-discover git repositories, cgit will try to parse the file &quot;cgitrc&quot; within any found repository. Such a repo-specific config file may contain any of the repo-specific options described above, except &quot;repo.url&quot; and &quot;repo.path&quot;. Additionally, the &quot;filter&quot; options are only acknowledged in repo-specific config files when &quot;enable-filter-overrides&quot; is set to &quot;1&quot;.</p>
<p>Note: the &quot;repo.&quot; prefix is dropped from the option names in repo-specific config files, e.g. &quot;repo.desc&quot; becomes &quot;desc&quot;.</p> <h2>FILTER API</h2>
<p>By default, filters are separate processes that are executed each time they are needed. Alternative technologies may be used by prefixing the filter specification with the relevant string; available values are:</p>
<p><i>exec:</i></p>
<p>The default &quot;one process per filter&quot; mode.</p>
<p><i>lua:</i></p>
<p>Executes the script using a built-in Lua interpreter. The script is loaded once per execution of cgit, and may be called multiple times during cgit’s lifetime, making it a good choice for repeated filters such as the <i>email filter</i>. It responds to three functions:</p>
<p><i>filter_open(argument1, argument2, argument3, ...)</i></p>
<p>This is called upon activation of the filter for a particular set of data.</p>
<p><i>filter_write(buffer)</i></p>
<p>This is called whenever cgit writes data to the webpage.</p>
<p><i>filter_close()</i></p>
<p>This is called when the current filtering operation is completed. It must return an integer value. Usually 0 indicates success.</p> <pre>Additionally, cgit exposes to the Lua the following built-in functions:</pre> <p><i>html(str)</i></p>
<p>Writes <i>str</i> to the webpage.</p>
<p><i>html_txt(str)</i></p>
<p>HTML escapes and writes <i>str</i> to the webpage.</p>
<p><i>html_attr(str)</i></p>
<p>HTML escapes for an attribute and writes &quot;str' to the webpage.</p>
<p><i>html_url_path(str)</i></p>
<p>URL escapes for a path and writes <i>str</i> to the webpage.</p>
<p><i>html_url_arg(str)</i></p>
<p>URL escapes for an argument and writes <i>str</i> to the webpage.</p>
<p><i>html_include(file)</i></p>
<p>Includes <i>file</i> in webpage.</p>
<p>Parameters are provided to filters as follows.</p>
<p>about filter</p>
<p>This filter is given a single parameter: the filename of the source file to filter. The filter can use the filename to determine (for example) the type of syntax to follow when formatting the readme file. The about text that is to be filtered is available on standard input and the filtered text is expected on standard output.</p>
<p>auth filter</p>
<p>The authentication filter receives 12 parameters:</p>
<p>•filter action, explained below, which specifies which action the filter is called for</p>

<p>•http cookie</p>

<p>•http method</p>

<p>•http referer</p>

<p>•http path</p>

<p>•http https flag</p>

<p>•cgit repo</p>

<p>•cgit page</p>

<p>•cgit url</p>

<p>•cgit login url When the filter action is &quot;body&quot;, this filter must write to output the HTML for displaying the login form, which POSTs to the login url. When the filter action is &quot;authenticate-cookie&quot;, this filter must validate the http cookie and return a 0 if it is invalid or 1 if it is invalid, in the exit code / close function. If the filter action is &quot;authenticate-post&quot;, this filter receives POST’d parameters on standard input, and should write a complete CGI response, preferably with a 302 redirect, and write to output one or more &quot;Set-Cookie&quot; HTTP headers, each followed by a newline.</p> <pre>Please see `filters/simple-authentication.lua` for a clear example
script that may be modified.</pre> <p>commit filter</p>
<p>This filter is given no arguments. The commit message text that is to be filtered is available on standard input and the filtered text is expected on standard output.</p>
<p>email filter</p>
<p>This filter is given two parameters: the email address of the relevant author and a string indicating the originating page. The filter will then receive the text string to format on standard input and is expected to write to standard output the formatted text to be included in the page.</p>
<p>owner filter</p>
<p>This filter is given no arguments. The owner text is available on standard input and the filter is expected to write to standard output. The output is included in the Owner column.</p>
<p>source filter</p>
<p>This filter is given a single parameter: the filename of the source file to filter. The filter can use the filename to determine (for example) the syntax highlighting mode. The contents of the source file that is to be filtered is available on standard input and the filtered contents is expected on standard output.</p>
<p>All filters are handed the following environment variables:</p>

<p>•CGIT_REPO_URL (from repo.url)</p>

<p>•CGIT_REPO_NAME (from repo.name)</p>

<p>•CGIT_REPO_PATH (from repo.path)</p>

<p>•CGIT_REPO_OWNER (from repo.owner)</p>

<p>•CGIT_REPO_DEFBRANCH (from repo.defbranch)</p>

<p>•CGIT_REPO_SECTION (from repo.section)</p>

<p>•CGIT_REPO_CLONE_URL (from repo.clone-url)</p>
<p>If a setting is not defined for a repository and the corresponding global setting is also not defined (if applicable), then the corresponding environment variable will be unset.</p> <h2>MACRO EXPANSION</h2>
<p>The following cgitrc options support a simple macro expansion feature, where tokens prefixed with &quot;$&quot; are replaced with the value of a similarly named environment variable:</p>

<p>•cache-root</p>

<p>•include</p>

<p>•project-list</p>

<p>•scan-path</p>
<p>Macro expansion will also happen on the content of $CGIT_CONFIG, if defined.</p>
<p>One usage of this feature is virtual hosting, which in its simplest form can be accomplished by adding the following line to /etc/cgitrc:</p>
 <pre>include=/etc/cgitrc.d/$HTTP_HOST</pre> <p>The following options are expanded during request processing, and support the environment variables defined in &quot;FILTER API&quot;:</p>

<p>•clone-url</p>

<p>•repo.clone-url</p> <h2>CACHE</h2>
<p>All cache ttl values are in minutes. Negative ttl values indicate that a page type will never expire, and thus the first time a URL is accessed, the result will be cached indefinitely, even if the underlying git repository changes. Conversely, when a ttl value is zero, the cache is disabled for that particular page type, and the page type is never cached.</p> <h2>SIGNATURES</h2>
<p>Cgit can host .asc signatures corresponding to various snapshot formats, through use of git notes. For example, the following command may be used to add a signature to a .tar.xz archive:</p>
 <pre>git notes --ref=refs/notes/signatures/tar.xz add -C &quot;$(
    gpg --output - --armor --detach-sign cgit-1.1.tar.xz |
    git hash-object -w --stdin
)&quot; v1.1</pre> <p>If it is instead desirable to attach a signature of the underlying .tar, this will be linked, as a special case, beside a .tar.* link that does not have its own signature. For example, a signature of a tarball of the latest tag might be added with a similar command:</p>
 <pre>tag=&quot;$(git describe --abbrev=0)&quot;
git notes --ref=refs/notes/signatures/tar add -C &quot;$(
    git archive --format tar --prefix &quot;cgit-${tag#v}/&quot; &quot;$tag&quot; |
    gpg --output - --armor --detach-sign |
    git hash-object -w --stdin
)&quot; &quot;$tag&quot;</pre> <p>Since <a href="/docs/linux/man/1-git-archive/">git-archive</a>(1) is expected to produce stable output between versions, this allows one to generate a long-term signature of the contents of a given tag.</p> <h2>EXAMPLE CGITRC FILE</h2> <pre># Enable caching of up to 1000 output entries
cache-size=1000
# Specify some default clone urls using macro expansion
clone-url=git://foo.org/$CGIT_REPO_URL git@foo.org:$CGIT_REPO_URL
# Specify the css url
css=/css/cgit.css
# Show owner on index page
enable-index-owner=1
# Allow http transport git clone
enable-http-clone=1
# Show extra links for each repository on the index page
enable-index-links=1
# Enable blame page and create links to it from tree page
enable-blame=1
# Enable ASCII art commit history graph on the log pages
enable-commit-graph=1
# Show number of affected files per commit on the log pages
enable-log-filecount=1
# Show number of added/removed lines per commit on the log pages
enable-log-linecount=1
# Sort branches by date
branch-sort=age
# Add a cgit favicon
favicon=/favicon.ico
# Use a custom logo
logo=/img/mylogo.png
# Enable statistics per week, month and quarter
max-stats=quarter
# Set the title and heading of the repository index page
root-title=example.com git repositories
# Set a subheading for the repository index page
root-desc=tracking the foobar development
# Include some more info about example.com on the index page
root-readme=/var/www/htdocs/about.html
# Allow download of tar.gz, tar.bz2 and zip-files
snapshots=tar.gz tar.bz2 zip
##
## List of common mimetypes
##
mimetype.gif=image/gif
mimetype.html=text/html
mimetype.jpg=image/jpeg
mimetype.jpeg=image/jpeg
mimetype.pdf=application/pdf
mimetype.png=image/png
mimetype.svg=image/svg+xml
# Highlight source code with python pygments-based highlighter
source-filter=/var/www/cgit/filters/syntax-highlighting.py
# Format markdown, restructuredtext, manpages, text files, and html files
# through the right converters
about-filter=/var/www/cgit/filters/about-formatting.sh
##
## Search for these files in the root of the default branch of repositories
## for coming up with the about page:
##
readme=:README.md
readme=:readme.md
readme=:README.mkd
readme=:readme.mkd
readme=:README.rst
readme=:readme.rst
readme=:README.html
readme=:readme.html
readme=:README.htm
readme=:readme.htm
readme=:README.txt
readme=:readme.txt
readme=:README
readme=:readme
readme=:INSTALL.md
readme=:install.md
readme=:INSTALL.mkd
readme=:install.mkd
readme=:INSTALL.rst
readme=:install.rst
readme=:INSTALL.html
readme=:install.html
readme=:INSTALL.htm
readme=:install.htm
readme=:INSTALL.txt
readme=:install.txt
readme=:INSTALL
readme=:install
##
## List of repositories.
## PS: Any repositories listed when section is unset will not be
##     displayed under a section heading
## PPS: This list could be kept in a different file (e.g. '/etc/cgitrepos')
##      and included like this:
##        include=/etc/cgitrepos
##
repo.url=foo
repo.path=/pub/git/foo.git
repo.desc=the master foo repository
repo.owner=fooman@example.com
repo.readme=info/web/about.html
repo.url=bar
repo.path=/pub/git/bar.git
repo.desc=the bars for your foo
repo.owner=barman@example.com
repo.readme=info/web/about.html
# The next repositories will be displayed under the 'extras' heading
section=extras
repo.url=baz
repo.path=/pub/git/baz.git
repo.desc=a set of extensions for bar users
repo.url=wiz
repo.path=/pub/git/wiz.git
repo.desc=the wizard of foo
# Add some mirrored repositories
section=mirrors
repo.url=git
repo.path=/pub/git/git.git
repo.desc=the dscm
repo.url=linux
repo.path=/pub/git/linux.git
repo.desc=the kernel
# Disable adhoc downloads of this repo
repo.snapshots=0
# Disable line-counts for this repo
repo.enable-log-linecount=0
# Restrict the max statistics period for this repo
repo.max-stats=month</pre> <h2>BUGS</h2>
<p>Comments currently cannot appear on the same line as a setting; the comment will be included as part of the value. E.g. this line:</p>
 <pre>robots=index  # allow indexing</pre> <p>will generate the following html element:</p>
 <pre>&lt;meta name='robots' content='index  # allow indexing'/&gt;</pre> <h2>AUTHOR</h2>
<p>Lars Hjemli &lt;hjemli@gmail.com&gt; Jason A. Donenfeld &lt;Jason@zx2c4.com&gt;</p>
