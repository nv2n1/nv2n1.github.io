---
title: "tigmanual(7)"
name: "tigmanual"
section: "7"
letter: "t"
url: "/docs/linux/man/7-tigmanual/"
description: "tigmanual – text-mode interface for Git"
---

<p>tigmanual – text-mode interface for Git</p> <h2>SYNOPSIS</h2>
<pre><code>tig        [options] [revisions] [--] [paths]
tig show   [options] [revisions] [--] [paths]
tig blame  [options] [rev] [--] path
tig status
tig &lt;      [Git command output]</code></pre><h2>DESCRIPTION</h2>
<p>This is the manual for Tig, the ncurses-based text-mode interface for git. Tig allows you to browse changes in a Git repository and can additionally act as a pager for output of various Git commands. When used as a pager, it will display input from stdin and colorize it.</p>
<p>When browsing repositories, Tig uses the underlying Git commands to present the user with various views, such as summarized commit log and showing the commit with the log message, diffstat, and the diff.</p> <h2>CALLING CONVENTIONS</h2> <h3>Pager Mode</h3>
<p>If stdin is a pipe, any log or diff options will be ignored and the pager view will be opened loading data from stdin. The pager mode can be used for colorizing output from various Git commands.</p>
<p>Example on how to colorize the output of <a href="/docs/linux/man/1-git-show/">git-show</a>(1):</p>
 <pre>$ git show | tig</pre>  <h3>Git Command Options</h3>
<p>All Git command options specified on the command line will be passed to the given command and all will be shell quoted before they are passed to the shell.</p>

<p><br/>
<b>Note</b></p><p>If you specify options for the main view, you should not use the --pretty option as this option will be set automatically to the format expected by the main view.</p>
 <p>Example on how to view a commit and show both author and committer information:</p>
 <pre>$ tig show --pretty=fuller</pre> 
<p>See the section on specifying revisions for an introduction to revision options supported by the Git commands. For details on specific Git command options, refer to the man page of the command in question.</p> <h2>THE VIEWER</h2>
<p>The display consists of a status window on the last line of the screen and one or more views. The default is to only show one view at a time but it is possible to split both the main and log view to also show the commit diff.</p>
<p>If you are in the log view and press <i>Enter</i> when the current line is a commit line, such as:</p>
 <pre>commit 4d55caff4cc89335192f3e566004b4ceef572521</pre> 
<p>You will split the view so that the log view is displayed in the top window and the diff view in the bottom window. You can switch between the two views by pressing <i>Tab</i>. To maximize the log view again, simply press <i>l</i>.</p> <h3>Views</h3>
<p>Various <i>views</i> of a repository are presented. Each view is based on output from an external command, most often <i>git log</i>, <i>git diff</i>, or <i>git show</i>.</p>
<p>The main view</p>
<p>Is the default view, and it shows a one line summary of each commit in the chosen list of revisions. The summary includes committer or author date, author, committer, and the first line of the log message. Additionally, any repository references, such as tags, will be shown.</p>
<p>The log view</p>
<p>Presents a more rich view of the revision log showing the whole log message and the diffstat.</p>
<p>The reflog view</p>
<p>Presents a view of the reflog allowing to navigate the repo history.</p>
<p>The diff view</p>
<p>Shows either the diff of the current working tree, that is, what has changed since the last commit, or the commit diff complete with log message, diffstat and diff.</p>
<p>The tree view</p>
<p>Lists directory trees associated with the current revision allowing subdirectories to be descended or ascended and file blobs to be viewed.</p>
<p>The blob view</p>
<p>Displays the file content or &quot;blob&quot; of data associated with a file name.</p>
<p>The blame view</p>
<p>Displays the file content annotated or blamed by commits.</p>
<p>The refs view</p>
<p>Displays the branches, remotes and tags in the repository.</p>
<p>The status view</p>
<p>Displays status of files in the working tree and allows changes to be staged/unstaged as well as adding of untracked files.</p>
<p>The stage view</p>
<p>Displays diff changes for staged or unstaged files being tracked or file content of untracked files.</p>
<p>The stash view</p>
<p>Displays the list of stashes in the repository.</p>
<p>The grep view</p>
<p>Displays a list of files and all the lines that matches a search pattern.</p>
<p>The pager view</p>
<p>Is used for displaying both input from stdin and output from Git commands entered in the internal prompt.</p>
<p>The help view</p>
<p>Displays a quick reference of key bindings.</p> <h3>Browsing State and User-defined Commands</h3>
<p>The viewer keeps track of both what head and commit ID you are currently viewing. The commit ID will follow the cursor line and change every time you highlight a different commit. Whenever you reopen the diff view it will be reloaded, if the commit ID changed. The head ID is used when opening the main and log view to indicate from what revision to show history.</p>
<p>Some of the commands used or provided by Tig can be configured. This goes for some of the environment variables as well as the external commands. These user-defined commands can use arguments that refer to the current browsing state by using one of the following variables.</p>
<p><b>Table 1. Browsing state variables</b></p>
<table> <tr> <td style="vertical-align: top;">%(head)</td> <td style="vertical-align: top;">The currently viewed <i>head</i> ID. Defaults to HEAD</td> </tr> <tr> <td style="vertical-align: top;">%(commit)</td> <td style="vertical-align: top;">The currently selected commit ID.</td> </tr> <tr> <td style="vertical-align: top;">%(blob)</td> <td style="vertical-align: top;">The currently selected blob ID.</td> </tr> <tr> <td style="vertical-align: top;">%(branch)</td> <td style="vertical-align: top;">The currently selected branch name.</td> </tr> <tr> <td style="vertical-align: top;">%(remote)</td> <td style="vertical-align: top;">The currently selected remote name. For remote branches %(branch) will contain the branch name.</td> </tr> <tr> <td style="vertical-align: top;">%(tag)</td> <td style="vertical-align: top;">The currently selected tag name.</td> </tr> <tr> <td style="vertical-align: top;">%(refname)</td> <td style="vertical-align: top;">The currently selected reference name including the remote name for remote branches.</td> </tr> <tr> <td style="vertical-align: top;">%(stash)</td> <td style="vertical-align: top;">The currently selected stash name.</td> </tr> <tr> <td style="vertical-align: top;">%(directory)</td> <td style="vertical-align: top;">The current directory path in the tree view or &quot;.&quot; if undefined.</td> </tr> <tr> <td style="vertical-align: top;">%(file)</td> <td style="vertical-align: top;">The currently selected file.</td> </tr> <tr> <td style="vertical-align: top;">%(file_old)</td> <td style="vertical-align: top;">The old filename of the currently selected file.</td> </tr> <tr> <td style="vertical-align: top;">%(lineno)</td> <td style="vertical-align: top;">The currently selected line number. Defaults to 0.</td> </tr> <tr> <td style="vertical-align: top;">%(lineno_old)</td> <td style="vertical-align: top;">The currently selected line number, before the diff was applied. Defaults to 0.</td> </tr> <tr> <td style="vertical-align: top;">%(ref)</td> <td style="vertical-align: top;">The reference given to blame or HEAD if undefined.</td> </tr> <tr> <td style="vertical-align: top;">%(revargs)</td> <td style="vertical-align: top;">The revision arguments passed on the command line.</td> </tr> <tr> <td style="vertical-align: top;">%(fileargs)</td> <td style="vertical-align: top;">The file arguments passed on the command line.</td> </tr> <tr> <td style="vertical-align: top;">%(cmdlineargs)</td> <td style="vertical-align: top;">All other options passed on the command line.</td> </tr> <tr> <td style="vertical-align: top;">%(diffargs)</td> <td style="vertical-align: top;">Options from <i>diff-options</i> or <i>TIG_DIFF_OPTS</i> used by the diff and stage view.</td> </tr> <tr> <td style="vertical-align: top;">%(blameargs)</td> <td style="vertical-align: top;">Options from <i>blame-options</i> used by the blame view.</td> </tr> <tr> <td style="vertical-align: top;">%(logargs)</td> <td style="vertical-align: top;">Options from <i>log-options</i> used by the log view.</td> </tr> <tr> <td style="vertical-align: top;">%(mainargs)</td> <td style="vertical-align: top;">Options from <i>main-options</i> used by the main view.</td> </tr> <tr> <td style="vertical-align: top;">%(prompt)</td> <td style="vertical-align: top;">Prompt for the argument value. Optionally specify a custom prompt using &quot;%(prompt Enter branch name: )&quot;</td> </tr> <tr> <td style="vertical-align: top;">%(text)</td> <td style="vertical-align: top;">The text column of the currently selected line.</td> </tr> <tr> <td style="vertical-align: top;">%(repo:head)</td> <td style="vertical-align: top;">The name of the checked out branch, e.g. master</td> </tr> <tr> <td style="vertical-align: top;">%(repo:head-id)</td> <td style="vertical-align: top;">The commit ID of the checked out branch.</td> </tr> <tr> <td style="vertical-align: top;">%(repo:remote)</td> <td style="vertical-align: top;">The remote name associated with the checked out branch, e.g. origin.</td> </tr> <tr> <td style="vertical-align: top;">%(repo:upstream)</td> <td style="vertical-align: top;">The upstream branch associated with the checked out branch, e.g. origin/master.</td> </tr> <tr> <td style="vertical-align: top;">%(repo:cdup)</td> <td style="vertical-align: top;">The path to change directory to the repository root, e.g. ../</td> </tr> <tr> <td style="vertical-align: top;">%(repo:prefix)</td> <td style="vertical-align: top;">The path prefix of the current work directory, e.g subdir/.</td> </tr> <tr> <td style="vertical-align: top;">%(repo:git-dir)</td> <td style="vertical-align: top;">The path to the Git directory, e.g. /src/repo/.git.</td> </tr> <tr> <td style="vertical-align: top;">%(repo:worktree)</td> <td style="vertical-align: top;">The worktree path, if defined.</td> </tr> <tr> <td style="vertical-align: top;">%(repo:is-inside-work-tree)</td> <td style="vertical-align: top;">Whether Tig is running inside a work tree, either true or false.</td> </tr>
</table>

<p>Example user-defined commands:</p>

<p>•Allow to amend the last commit:</p> <pre>bind generic + !git commit --amend</pre> 
<p>•Copy commit ID to clipboard:</p> <pre>bind generic 9 @sh -c &quot;echo -n %(commit) | xclip -selection c&quot;</pre> 
<p>•Add/edit notes for the current commit used during a review:</p> <pre>bind generic T !git notes edit %(commit)</pre> 
<p>•Enter Git’s interactive add for fine-grained staging of file content:</p> <pre>bind generic I !git add -i %(file)</pre> 
<p>•Rebase current branch on top of the selected branch:</p> <pre>bind refs 3 !git rebase -i %(branch)</pre> <h3>Title Windows</h3>
<p>Each view has a title window which shows the name of the view, current commit ID if available, and where the view is positioned:</p>
 <pre>[main] c622eefaa485995320bc743431bae0d497b1d875 - commit 1 of 61             1%</pre> 
<p>By default, the title of the current view is highlighted using bold font. For long loading views (taking over 3 seconds) the time since loading started will be appended:</p>
 <pre>[main] 77d9e40fbcea3238015aea403e06f61542df9a31 - commit 1 of 779 loading 5s 0%</pre>  <h2>ENVIRONMENT VARIABLES</h2>
<p>Several options related to the interface with Git can be configured via environment options.</p> <h3>Configuration Files</h3>
<p>Upon startup, Tig first reads the system wide configuration file ({sysconfdir}/tigrc by default) and then proceeds to read the user’s configuration file (~/.tigrc or $XDG_CONFIG_HOME/tig/config by default). The paths to either of these files can be overridden through the following environment variables:</p>
<p>TIGRC_USER</p>
<p>Path of the user configuration file.</p>
<p>TIGRC_SYSTEM</p>
<p>Path of the system wide configuration file.</p> <h3>History Files</h3>
<p>If compiled with readline support, Tig writes a persistent command and search history to ~/.tig_history or $XDG_DATA_HOME/tig/history.</p> <h3>Repository References</h3>
<p>Commits that are referenced by tags and branch heads will be marked by the reference name surrounded by <i>[</i> and <i>]</i>:</p>
 <pre>2006-03-26 19:42 Petr Baudis         | [cogito-0.17.1] Cogito 0.17.1</pre> 
<p>If you want to limit what branches are shown, say only show branches named master or those which start with the feature/ prefix, you can do it by setting the following variable:</p>
 <pre>$ TIG_LS_REMOTE=&quot;git ls-remote . master feature/*&quot; tig</pre> 
<p>Or set the variable permanently in your environment.</p>
<p>TIG_LS_REMOTE</p>
<p>Command for retrieving all repository references. The command should output data in the same format as <a href="/docs/linux/man/1-git-ls-remote/">git-ls-remote</a>(1). Defaults to:</p>
 <pre>git ls-remote .</pre>  <h3>Diff options</h3>
<p>It is possible to alter how diffs are shown by the diff view. If for example you prefer to have commit and author dates shown as relative dates, use:</p>
 <pre>$ TIG_DIFF_OPTS=&quot;--relative-date&quot; tig</pre> 
<p>Or set the variable permanently in your environment.</p> <h2>DEFAULT KEYBINDINGS</h2>
<p>Below the default key bindings are shown.</p> <h3>View Switching</h3>
<table> <tr> <td style="vertical-align: top;"><b>Key</b></td> <td style="vertical-align: top;"><b>Action</b></td> </tr> <tr> <td style="vertical-align: top;">m</td> <td style="vertical-align: top;">Switch to main view.</td> </tr> <tr> <td style="vertical-align: top;">d</td> <td style="vertical-align: top;">Switch to diff view.</td> </tr> <tr> <td style="vertical-align: top;">l</td> <td style="vertical-align: top;">Switch to log view.</td> </tr> <tr> <td style="vertical-align: top;">p</td> <td style="vertical-align: top;">Switch to pager view.</td> </tr> <tr> <td style="vertical-align: top;">t</td> <td style="vertical-align: top;">Switch to (directory) tree view.</td> </tr> <tr> <td style="vertical-align: top;">f</td> <td style="vertical-align: top;">Switch to (file) blob view.</td> </tr> <tr> <td style="vertical-align: top;">g</td> <td style="vertical-align: top;">Switch to grep view.</td> </tr> <tr> <td style="vertical-align: top;">b</td> <td style="vertical-align: top;">Switch to blame view.</td> </tr> <tr> <td style="vertical-align: top;">r</td> <td style="vertical-align: top;">Switch to refs view.</td> </tr> <tr> <td style="vertical-align: top;">y</td> <td style="vertical-align: top;">Switch to stash view.</td> </tr> <tr> <td style="vertical-align: top;">h</td> <td style="vertical-align: top;">Switch to help view</td> </tr> <tr> <td style="vertical-align: top;">s</td> <td style="vertical-align: top;">Switch to status view</td> </tr> <tr> <td style="vertical-align: top;">c</td> <td style="vertical-align: top;">Switch to stage view</td> </tr>
</table>
 <h3>View Manipulation</h3>
<table> <tr> <td style="vertical-align: top;"><b>Key</b></td> <td style="vertical-align: top;"><b>Action</b></td> </tr> <tr> <td style="vertical-align: top;">q</td> <td style="vertical-align: top;">Close view, if multiple views are open it will jump back to the previous view in the view stack. If it is the last open view it will quit. Use <i>Q</i> to quit all views at once.</td> </tr> <tr> <td style="vertical-align: top;">Enter</td> <td style="vertical-align: top;">This key is &quot;context sensitive&quot; depending on what view you are currently in. When in log view on a commit line or in the main view, split the view and show the commit diff. In the diff view pressing Enter will simply scroll the view one line down.</td> </tr> <tr> <td style="vertical-align: top;">Tab</td> <td style="vertical-align: top;">Switch to next view.</td> </tr> <tr> <td style="vertical-align: top;">R</td> <td style="vertical-align: top;">Reload and refresh the current view.</td> </tr> <tr> <td style="vertical-align: top;">O</td> <td style="vertical-align: top;">Maximize the current view to fill the whole display.</td> </tr> <tr> <td style="vertical-align: top;">Up</td> <td style="vertical-align: top;">This key is &quot;context sensitive&quot; and will move the cursor one line up. However, if you opened a split view it will change the cursor to point to the previous commit in the parent view and update the child view to display it. If you prefer this key to move the cursor or scroll within the diff view instead, use bind diff &lt;Up&gt; move-up or bind diff &lt;Up&gt; scroll-line-up, respectively.</td> </tr> <tr> <td style="vertical-align: top;">Down</td> <td style="vertical-align: top;">Similar to <i>Up</i> but will move down.</td> </tr> <tr> <td style="vertical-align: top;">,</td> <td style="vertical-align: top;">Move to parent. In the tree view, this means switch to the parent directory. In the blame view it will load blame for the parent commit. For merges the parent is queried.</td> </tr>
</table>
 <h3>View Specific Actions</h3>
<table> <tr> <td style="vertical-align: top;"><b>Key</b></td> <td style="vertical-align: top;"><b>Action</b></td> </tr> <tr> <td style="vertical-align: top;">u</td> <td style="vertical-align: top;">Update status of file. In the status view, this allows you to add an untracked file or stage changes to a file for next commit (similar to running git-add &lt;filename&gt;). In the stage view, when pressing this on a diff chunk line stages only that chunk for next commit, when not on a diff chunk line all changes in the displayed diff are staged.</td> </tr> <tr> <td style="vertical-align: top;">M</td> <td style="vertical-align: top;">Resolve unmerged file by launching <a href="/docs/linux/man/1-git-mergetool/">git-mergetool</a>(1). Note, to work correctly this might require some initial configuration of your preferred merge tool. See the manpage of <a href="/docs/linux/man/1-git-mergetool/">git-mergetool</a>(1).</td> </tr> <tr> <td style="vertical-align: top;">!</td> <td style="vertical-align: top;">Checkout file with unstaged changes. This will reset the file to contain the content it had at last commit.</td> </tr> <tr> <td style="vertical-align: top;">1</td> <td style="vertical-align: top;">Stage single diff line.</td> </tr> <tr> <td style="vertical-align: top;">@</td> <td style="vertical-align: top;">Move to next chunk in the stage view.</td> </tr> <tr> <td style="vertical-align: top;">]</td> <td style="vertical-align: top;">Increase the diff context.</td> </tr> <tr> <td style="vertical-align: top;">[</td> <td style="vertical-align: top;">Decrease the diff context.</td> </tr>
</table>
 <h3>Cursor Navigation</h3>
<table> <tr> <td style="vertical-align: top;"><b>Key</b></td> <td style="vertical-align: top;"><b>Action</b></td> </tr> <tr> <td style="vertical-align: top;">k</td> <td style="vertical-align: top;">Move cursor one line up.</td> </tr> <tr> <td style="vertical-align: top;">j</td> <td style="vertical-align: top;">Move cursor one line down.</td> </tr> <tr> <td style="vertical-align: top;">PgUp, -</td> <td style="vertical-align: top;">Move cursor one page up.</td> </tr> <tr> <td style="vertical-align: top;">PgDown, Space</td> <td style="vertical-align: top;">Move cursor one page down.</td> </tr> <tr> <td style="vertical-align: top;">Home</td> <td style="vertical-align: top;">Jump to first line.</td> </tr> <tr> <td style="vertical-align: top;">End</td> <td style="vertical-align: top;">Jump to last line.</td> </tr>
</table>
 <h3>Scrolling</h3>
<table> <tr> <td style="vertical-align: top;"><b>Key</b></td> <td style="vertical-align: top;"><b>Action</b></td> </tr> <tr> <td style="vertical-align: top;">Insert</td> <td style="vertical-align: top;">Scroll view one line up.</td> </tr> <tr> <td style="vertical-align: top;">Delete</td> <td style="vertical-align: top;">Scroll view one line down.</td> </tr> <tr> <td style="vertical-align: top;">ScrollBack</td> <td style="vertical-align: top;">Scroll view one page up.</td> </tr> <tr> <td style="vertical-align: top;">ScrollFwd</td> <td style="vertical-align: top;">Scroll view one page down.</td> </tr> <tr> <td style="vertical-align: top;">Left</td> <td style="vertical-align: top;">Scroll view one column left.</td> </tr> <tr> <td style="vertical-align: top;">Right</td> <td style="vertical-align: top;">Scroll view one column right.</td> </tr> <tr> <td style="vertical-align: top;">|</td> <td style="vertical-align: top;">Scroll view to the first column.</td> </tr>
</table>
 <h3>Searching</h3>
<table> <tr> <td style="vertical-align: top;"><b>Key</b></td> <td style="vertical-align: top;"><b>Action</b></td> </tr> <tr> <td style="vertical-align: top;">/</td> <td style="vertical-align: top;">Search the view. Opens a prompt for entering search regexp to use.</td> </tr> <tr> <td style="vertical-align: top;">?</td> <td style="vertical-align: top;">Search backwards in the view. Also prompts for regexp.</td> </tr> <tr> <td style="vertical-align: top;">n</td> <td style="vertical-align: top;">Find next match for the current search regexp.</td> </tr> <tr> <td style="vertical-align: top;">N</td> <td style="vertical-align: top;">Find previous match for the current search regexp.</td> </tr>
</table>

<p>The format for patterns is either POSIX.2 “extended” REs or PCRE / PCRE2 if Tig was compiled with PCRE / PCRE2 support (check with tig -v). See the manpage of <a href="/docs/linux/man/7-re_format/">re_format</a>(7) or <a href="/docs/linux/man/3-pcrepattern/">pcrepattern</a>(3) / <a href="/docs/linux/man/3-pcre2pattern/">pcre2pattern</a>(3).</p>
<p>Case sensitivity can be controlled with variable ignore-case.</p> <h3>Misc</h3>
<table> <tr> <td style="vertical-align: top;"><b>Key</b></td> <td style="vertical-align: top;"><b>Action</b></td> </tr> <tr> <td style="vertical-align: top;">Q</td> <td style="vertical-align: top;">Quit.</td> </tr> <tr> <td style="vertical-align: top;">&lt;C-L&gt;</td> <td style="vertical-align: top;">Redraw screen.</td> </tr> <tr> <td style="vertical-align: top;">z</td> <td style="vertical-align: top;">Stop all background loading. This can be useful if you use Tig in a repository with a long history without limiting the revision log.</td> </tr> <tr> <td style="vertical-align: top;">v</td> <td style="vertical-align: top;">Show version.</td> </tr> <tr> <td style="vertical-align: top;">o</td> <td style="vertical-align: top;">Open option menu</td> </tr> <tr> <td style="vertical-align: top;">#</td> <td style="vertical-align: top;">Toggle line numbers on/off.</td> </tr> <tr> <td style="vertical-align: top;">D</td> <td style="vertical-align: top;">Toggle date display on/off/relative/relative-compact/custom</td> </tr> <tr> <td style="vertical-align: top;">A</td> <td style="vertical-align: top;">Toggle author display on/off/abbreviated/email/email user name.</td> </tr> <tr> <td style="vertical-align: top;">T</td> <td style="vertical-align: top;">Toggle committer display on/off/abbreviated/email/email user name.</td> </tr> <tr> <td style="vertical-align: top;">G</td> <td style="vertical-align: top;">Toggle revision graph visualization on/off.</td> </tr> <tr> <td style="vertical-align: top;">~</td> <td style="vertical-align: top;">Toggle (line) graphics mode</td> </tr> <tr> <td style="vertical-align: top;">F</td> <td style="vertical-align: top;">Toggle reference display on/off (tag and branch names).</td> </tr> <tr> <td style="vertical-align: top;">W</td> <td style="vertical-align: top;">Toggle ignoring whitespace on/off for diffs</td> </tr> <tr> <td style="vertical-align: top;">X</td> <td style="vertical-align: top;">Toggle commit ID display on/off</td> </tr> <tr> <td style="vertical-align: top;">%</td> <td style="vertical-align: top;">Toggle file filtering in order to see the full diff instead of only the diff concerning the currently selected file.</td> </tr> <tr> <td style="vertical-align: top;">^</td> <td style="vertical-align: top;">Toggle revision filtering in the main view.</td> </tr> <tr> <td style="vertical-align: top;">$</td> <td style="vertical-align: top;">Toggle highlighting of commit title overflow.</td> </tr> <tr> <td style="vertical-align: top;">H</td> <td style="vertical-align: top;">Go to the HEAD commit.</td> </tr> <tr> <td style="vertical-align: top;">:</td> <td style="vertical-align: top;">Open prompt. This allows you to specify what command to run and also to jump to a specific line, e.g. :23</td> </tr> <tr> <td style="vertical-align: top;">e</td> <td style="vertical-align: top;">Open file in editor.</td> </tr>
</table>
 <h3>Prompt</h3>
<table> <tr> <td style="vertical-align: top;"><b>Key</b></td> <td style="vertical-align: top;"><b>Action</b></td> </tr> <tr> <td style="vertical-align: top;">:&lt;number&gt;</td> <td style="vertical-align: top;">Jump to the specific line number, e.g. :80.</td> </tr> <tr> <td style="vertical-align: top;">:&lt;sha&gt;</td> <td style="vertical-align: top;">Jump to a specific commit, e.g. :2f12bcc.</td> </tr> <tr> <td style="vertical-align: top;">:&lt;x&gt;</td> <td style="vertical-align: top;">Execute the corresponding key binding, e.g. :q.</td> </tr> <tr> <td style="vertical-align: top;">:!&lt;command&gt;</td> <td style="vertical-align: top;">Execute a system command in a pager, e.g. :!git log -p.</td> </tr> <tr> <td style="vertical-align: top;">:&lt;action&gt;</td> <td style="vertical-align: top;">Execute a Tig command, e.g. :edit.</td> </tr> <tr> <td style="vertical-align: top;">:goto &lt;rev&gt;</td> <td style="vertical-align: top;">Jump to a specific revision, e.g. :goto %(commit)^2 to goto the current commit’s 2nd parent or :goto some/branch to goto the commit denoting the branch some/branch.</td> </tr> <tr> <td style="vertical-align: top;">:save-display &lt;file&gt;</td> <td style="vertical-align: top;">Save current display to &lt;file&gt;.</td> </tr> <tr> <td style="vertical-align: top;">:save-options &lt;file&gt;</td> <td style="vertical-align: top;">Save current options to &lt;file&gt;.</td> </tr> <tr> <td style="vertical-align: top;">:save-view &lt;file&gt;</td> <td style="vertical-align: top;">Save view info to &lt;file&gt; (for testing purposes).</td> </tr> <tr> <td style="vertical-align: top;">:script &lt;file&gt;</td> <td style="vertical-align: top;">Execute commands from &lt;file&gt;.</td> </tr> <tr> <td style="vertical-align: top;">:exec &lt;flags&gt;&lt;args...&gt;</td> <td style="vertical-align: top;">Execute command using &lt;args&gt; with external user-defined command option flags defined in &lt;flags&gt;.</td> </tr> <tr> <td style="vertical-align: top;">:echo &lt;args...&gt;</td> <td style="vertical-align: top;">Display text in the status bar.</td> </tr>
</table>
 <h3>External Commands</h3>
<p>For more custom needs, external commands provide a way to easily execute a script or program. They are bound to keys and use information from the current browsing state, such as the current commit ID. Tig comes with the following built-in external commands:</p>
<table> <tr> <td style="vertical-align: top;"><b>Keymap</b></td> <td style="vertical-align: top;"><b>Key</b></td> <td style="vertical-align: top;"><b>Action</b></td> </tr> <tr> <td style="vertical-align: top;">main</td> <td style="vertical-align: top;">C</td> <td style="vertical-align: top;">git cherry-pick %(commit)</td> </tr> <tr> <td style="vertical-align: top;">status</td> <td style="vertical-align: top;">C</td> <td style="vertical-align: top;">git commit</td> </tr> <tr> <td style="vertical-align: top;">generic</td> <td style="vertical-align: top;">G</td> <td style="vertical-align: top;">git gc</td> </tr>
</table>
 <h2>REVISION SPECIFICATION</h2>
<p>This section describes various ways to specify what revisions to display or otherwise limit the view to. Tig does not itself parse the described revision options so refer to the relevant Git man pages for further information. Relevant man pages besides <a href="/docs/linux/man/1-git-log/">git-log</a>(1) are <a href="/docs/linux/man/1-git-diff/">git-diff</a>(1) and <a href="/docs/linux/man/1-git-rev-list/">git-rev-list</a>(1).</p>
<p>You can tune the interaction with Git by making use of the options explained in this section. For example, by configuring the environment variable described in the section on diff options.</p> <h3>Limit by Path Name</h3>
<p>If you are interested only in those revisions that made changes to a specific file (or even several files) list the files like this:</p>
 <pre>$ tig Makefile README</pre> 
<p>To avoid ambiguity with Tig’s subcommands or repository references such as tag names, be sure to separate file names from other Git options using &quot;--&quot;. So if you have a file named <i>status</i> it will clash with the <i>status</i> subcommand, and thus you will have to use:</p>
 <pre>$ tig -- status</pre>  <h3>Limit by Date or Number</h3>
<p>To speed up interaction with Git, you can limit the amount of commits to show both for the log and main view. Either limit by date using e.g. --since=1.month or limit by the number of commits using -n400.</p>
<p>If you are only interested in changes that happened between two dates you can use:</p>
 <pre>$ tig --after=&quot;May 5th&quot; --before=&quot;2006-05-16 15:44&quot;</pre> 

<p><br/>
<b>Note</b></p><p>If you want to avoid having to quote dates containing spaces you can use &quot;.&quot; instead, e.g. --after=May.5th.</p>
 <h3>Limiting by Commit Ranges</h3>
<p>Alternatively, commits can be limited to a specific range, such as &quot;all commits between <i>tag-1.0</i> and <i>tag-2.0</i>&quot;. For example:</p>
 <pre>$ tig tag-1.0..tag-2.0</pre> 
<p>This way of commit limiting makes it trivial to only browse the commits which haven’t been pushed to a remote branch. Assuming <i>origin</i> is your upstream remote branch, using:</p>
 <pre>$ tig origin..HEAD</pre> 
<p>will list what will be pushed to the remote branch. Optionally, the ending <i>HEAD</i> can be left out since it is implied.</p> <h3>Limiting by Reachability</h3>
<p>Git interprets the range specifier &quot;tag-1.0..tag-2.0&quot; as &quot;all commits reachable from <i>tag-2.0</i> but not from <i>tag-1.0</i>&quot;. Where reachability refers to what commits are ancestors (or part of the history) of the branch or tagged revision in question.</p>
<p>If you prefer to specify which commit to preview in this way use the following:</p>
 <pre>$ tig tag-2.0 ^tag-1.0</pre> 
<p>You can think of <i>^</i> as a negation operator. Using this alternate syntax, it is possible to further prune commits by specifying multiple branch cut offs.</p> <h3>Combining Revisions Specification</h3>
<p>Revision options can to some degree be combined, which makes it possible to say &quot;show at most 20 commits from within the last month that changed files under the Documentation/ directory.&quot;</p>
 <pre>$ tig --since=1.month -n20 -- Documentation/</pre>  <h3>Examining All Repository References</h3>
<p>In some cases, it can be useful to query changes across all references in a repository. An example is to ask &quot;did any line of development in this repository change a particular file within the last week&quot;. This can be accomplished using:</p>
 <pre>$ tig --all --since=1.week -- Makefile</pre>  <h2>MORE INFORMATION</h2>
<p>Please visit Tig’s <b>home page</b>[1] for information about new releases and how to report bugs and feature requests.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006-2026 Jonas Fonseca &lt;<b>jonas.fonseca@gmail.com</b>[2]&gt;</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p> <h2>SEE ALSO</h2>
<p>Manpages:</p>

<p>•<b><a href="/docs/linux/man/1-tig/">tig</a></b>(1)</p>

<p>•<b><a href="/docs/linux/man/5-tigrc/">tigrc</a></b>(5)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>home page</dd>
</dl>
<p>https://github.com/jonas/tig</p>
<dl> 
<dt> 2.</dt> 
<dd>jonas.fonseca@gmail.com</dd>
</dl>
<p>mailto:jonas.fonseca@gmail.com</p>
