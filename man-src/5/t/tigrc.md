---
title: "tigrc(5)"
name: "tigrc"
section: "5"
letter: "t"
url: "/docs/linux/man/5-tigrc/"
description: "tigrc – Tig configuration file"
---

<p>tigrc – Tig configuration file</p> <h2>SYNOPSIS</h2>
<pre><code>set   variable = value
bind  keymap key action
color area fgcolor bgcolor [attributes]
source path</code></pre><h2>DESCRIPTION</h2>
<p>You can permanently set an option by putting it in the ~/.tigrc file. The file consists of a series of <i>commands</i>. Each line of the file may contain only one command. Commands can span multiple lines if each line is terminated by a backslash (<i>\</i>) character.</p>
<p>The hash mark (<i>#</i>) is used as a <i>comment</i> character. All text after the comment character to the end of the line is ignored. You can use comments to annotate your initialization file.</p>
<p>Certain options can be manipulated at runtime via the option menu. In addition, options can also be toggled with the :toggle prompt command or by entering the configuration command into the prompt.</p>
<p>In some environments, a user’s configuration will be stored in the alternate location $XDG_CONFIG_HOME/tig/config. For brevity, this document will refer only to ~/.tigrc.</p> <h2>GIT CONFIGURATION</h2>
<p>Alternatively to using ~/.tigrc, Tig options can be set by putting them in one of the Git configuration files, which are read by Tig on startup. See <i><a href="/docs/linux/man/1-git-config/">git-config</a>(1)</i> for which files to use. The following example show the basic syntax to use for settings, bindings and colors.</p>
 <pre>[tig] show-changes = true
[tig &quot;color&quot;] cursor = yellow red bold
[tig &quot;bind&quot;] generic = P parent</pre> 
<p>In addition to tig-specific options, the following Git options are read from the Git configuration:</p>
<p><i>color.*</i></p>
<p>Colors for the various UI types. Can be configured via the <i>git-colors</i> setting.</p>
<p><i>core.abbrev</i></p>
<p>The width of the commit ID. See also <i>id-width</i> option.</p>
<p><i>core.editor</i></p>
<p>The editor command. Can be overridden by setting TIG_EDITOR or GIT_EDITOR.</p>
<p><i>core.worktree</i></p>
<p>The path to the root of the working tree.</p>
<p><i>gui.encoding</i></p>
<p>The encoding to use for displaying of file content.</p>
<p><i>i18n.commitencoding</i></p>
<p>The encoding used for commits. The default is UTF-8.</p> <h2>SET COMMAND</h2>
<p>A few selective variables can be configured via the set command. The syntax is:</p>
 <pre><b>set</b> variables <b>=</b> value</pre> 
<p>Use <b>+=</b> to append value to a string variable.</p>
<p>Examples:</p>
 <pre>set commit-order = topo         # Order commits topologically
set git-colors = no             # Do not read Git's color settings.
set horizontal-scroll = 33%     # Scroll 33% of the view width
set blame-options = -C -C -C    # Blame lines from other files
set log-options += --minimal    # Use minimal diff algorithm
# Wrap branch names with () and tags with &lt;&gt;
set reference-format = (branch) &lt;tag&gt;
# Configure blame view columns using command spanning multiple lines.
set blame-view = \
        date:default \
        author:abbreviated \
        committer:abbreviated \
        file-name:auto \
        id:yes,color \
        line-number:yes,interval=5 text</pre> 
<p>Or in the Git configuration files:</p>
 <pre>[tig]
        line-graphics = no      # Disable graphics characters
        tab-size = 8            # Number of spaces per tab</pre> 
<p>The type of variables is either bool, int, string, or mixed.</p>
<p>Valid bool values</p>
<p>To set a bool variable to true use either &quot;1&quot;, &quot;true&quot;, or &quot;yes&quot;. Any other value will set the variable to false.</p>
<p>Valid int values</p>
<p>A non-negative integer.</p>
<p>Valid string values</p>
<p>A string of characters. Optionally, use either ' or &quot; as delimiters.</p>
<p>Valid mixed values</p>
<p>These values are composites of the above types. The valid values are specified in the description.</p> <h3>Variables</h3>
<p>The following variables can be set:</p>
<p><i>diff-options</i> (string)</p>
<p>A space-separated string of diff options to use in the diff view. <a href="/docs/linux/man/1-git-show/">git-show</a>(1) is used for formatting and always passes --patch-with-stat. Can control display of commit header metadata, passing option --format. This option overrides any options specified in the TIG_DIFF_OPTS environment variable (described in <b><a href="/docs/linux/man/1-tig/">tig</a></b>(1)), but is itself overridden by diff flags given on the command line invocation.</p>
<p><i>blame-options</i> (string)</p>
<p>A space-separated string of default blame options. Can be used for telling <a href="/docs/linux/man/1-git-blame/">git-blame</a>(1) how to detect the origin of lines. The options are ignored when Tig is started in blame mode and given blame options on the command line.</p>
<p><i>log-options</i> (string)</p>
<p>A space-separated string of default options that should be passed to the <a href="/docs/linux/man/1-git-log/">git-log</a>(1) command used by the log view. Options can be overridden by command line options. Used internally override custom ‘pretty.format’ settings that break the log view.</p>
<p><i>main-options</i> (string)</p>
<p>A space-separated string of default options that should be passed to the <a href="/docs/linux/man/1-git-log/">git-log</a>(1) command used by the main view. Options can be overridden by command line options.</p>
<p><i>reference-format</i> (string)</p>
<p>A space-separated string of format strings used for formatting reference names. Wrap the name of the reference type with the characters you would like to use for formatting, e.g. [tag] and &lt;remote&gt;. If no format is specified for local-tag, the format for tag is used. Similarly, if no format is specified for tracked-remote, the format for remote is used, and if no format is specified for any other reference type, the format for branch is used. Prefix with hide: to not show that reference type, e.g. hide:remote. Supported reference types are:</p>
<p>•head : The current HEAD.</p>

<p>•tag : An annotated tag.</p>

<p>•local-tag : A lightweight tag.</p>

<p>•remote : A remote.</p>

<p>•tracked-remote : The remote tracked by current HEAD.</p>

<p>•replace : A replaced reference.</p>

<p>•branch : A branch.</p>

<p>•stash : The stash.</p>

<p>•note : Notes.</p>

<p>•prefetch : Refs prefetched by git maintenance.</p>

<p>•other : Any other reference.</p> <p><i>line-graphics</i> (mixed) [ascii|default|utf-8|auto|&lt;bool&gt;]</p>
<p>What type of character graphics for line drawing. &quot;auto&quot; means &quot;utf-8&quot; if the locale is UTF-8, &quot;default&quot; otherwise.</p>
<p><i>truncation-delimiter</i> (mixed) [utf-8|&lt;string&gt;]</p>
<p>A single character to draw where columns are truncated. The default is &quot;~&quot;. The special value &quot;utf-8&quot; refers to the character &quot;...&quot; (&quot;Midline Horizontal Ellipsis&quot;).</p>
<p><i>horizontal-scroll</i> (mixed)</p>
<p>Interval to scroll horizontally in each step. Can be specified either as the number of columns, e.g. <i>5</i>, or as a percentage of the view width, e.g. <i>33%</i>, where the maximum is 100%. For percentages it is always ensured that at least one column is scrolled. The default is to scroll <i>50%</i> of the view width.</p>
<p><i>git-colors</i> (list)</p>
<p>A space-separated list of &quot;key=value&quot; pairs where the key is a Git color name and the value is a Tig color name, e.g. &quot;branch.current=main-head&quot; and &quot;grep.filename=grep.file&quot;. Set to &quot;no&quot; to disable.</p>
<p><i>show-notes</i> (mixed) [&lt;reference&gt;|&lt;bool&gt;]</p>
<p>Whether to show notes for a commit. When set to a note reference the reference is passed to git show --notes=. Notes are enabled by default.</p>
<p><i>show-changes</i> (bool)</p>
<p>Whether to show staged and unstaged changes in the main view.</p>
<p><i>show-untracked</i> (bool)</p>
<p>Whether to show also untracked changes in the main view.</p>
<p><i>vertical-split</i> (mixed) [auto|&lt;bool&gt;]</p>
<p>Whether to split the view horizontally or vertically. &quot;auto&quot; (which is the default) means that it will depend on the window dimensions. When true vertical orientation is used, and false sets the orientation to horizontal.</p>
<p><i>split-view-height</i> (mixed)</p>
<p>The height of the bottom view in a horizontally split display. Can be specified either as the number of rows, e.g. <i>5</i>, or as a percentage of the view height, e.g. <i>80%</i>, where the maximum is 100%. It is always ensured that the smaller of the views is at least four rows high. The default is <i>67%</i>.</p>
<p><i>split-view-width</i> (mixed)</p>
<p>Width of the right-most view in a vertically split display. Can be specified either as the number of column, e.g. <i>5</i>, or as a percentage of the view width, e.g. <i>80%</i>, where the maximum is 100%. It is always ensured that the smaller of the views is at least four columns wide. The default is <i>50%</i>.</p>
<p><i>status-show-untracked-dirs</i> (bool)</p>
<p>Show untracked directories contents in the status view (analog to git ls-files --directory option). On by default.</p>
<p><i>status-show-untracked-files</i> (bool)</p>
<p>Show untracked files in the status view (mirrors Git’s status.showUntrackedFiles option). On by default.</p>
<p><i>tab-size</i> (int)</p>
<p>Number of spaces per tab. The default is 8 spaces.</p>
<p><i>diff-context</i> (int)</p>
<p>Number of context lines to show for diffs.</p>
<p><i>word-diff</i> (bool)</p>
<p>Show a word diff. Only plain mode is supported. Off by default.</p>
<p><i>diff-highlight</i> (mixed)</p>
<p>Whether to highlight diffs using Git’s <i>diff-highlight</i> program. Defaults to false. When set to true then <i>diff-highlight</i> is used, else the option value is used as the path. When this option is in effect, highlighted regions are governed by color diff-add-highlight and color diff-del-highlight.</p>
<p><i>diff-indicator</i> (bool)</p>
<p>Show +/- signs in the diff view. On by default.</p>
<p><i>ignore-space</i> (mixed) [no|all|some|at-eol|&lt;bool&gt;]</p>
<p>Ignore space changes in diff view. By default no space changes are ignored. Changing this to &quot;all&quot;, &quot;some&quot; or &quot;at-eol&quot; is equivalent to passing &quot;--ignore-all-space&quot;, &quot;--ignore-space&quot; or &quot;--ignore-space-at-eol&quot; respectively to git diff or git show.</p>
<p><b>Warning:</b> when ignore-space is set to some, all or at-eol, then the <b>status-update</b> and <b>status-revert</b> may fail when updating or reverting chunks containing lines with space changes. Similarly, <b>stage-update-line</b> may fail when updating a line adjacent to a line with space changes.</p> <p><i>commit-order</i> (enum) [auto|default|topo|date|author-date|reverse]</p>
<p>Commit ordering using the default (chronological reverse) order, topological order, date order or reverse order. When set to &quot;auto&quot; (which is the default), topological order is automatically used in the main view when the commit graph is enabled. In repositories with a long commit history it is advised to set this option to &quot;default&quot; to speed up loading of the main view.</p>
<p><i>ignore-case</i> (enum) [no|yes|smart-case]</p>
<p>Ignore case in searches. &quot;smart-case&quot; ignores case if the search string doesn’t contain any uppercase letters. By default, the search is case sensitive.</p>
<p><i>mailmap</i> (bool)</p>
<p>Read canonical name and email addresses for authors and committers from .mailmap. Off by default. See <a href="/docs/linux/man/1-git-shortlog/">git-shortlog</a>(1).</p>
<p><i>wrap-lines</i> (bool)</p>
<p>Wrap long lines. By default, lines are not wrapped. Not compatible with line numbers enabled.</p>
<p><i>wrap-search</i> (bool)</p>
<p>Wrap around to top/bottom of view when searching. On by default.</p>
<p><i>focus-child</i> (bool)</p>
<p>Whether to focus the child view when it is opened. When disabled the focus will remain in the parent view, avoiding reloads of the child view when navigating the parent view. True by default.</p>
<p><i>send-child-enter</i> (bool)</p>
<p>Whether to send &quot;enter&quot; key presses to the child view, even if parent view is active. When disabled the child view has to be explicitly focused to receive the &quot;enter&quot; key presses. In practice only relevant when set focus-child = no. True by default.</p>
<p><i>editor-line-number</i> (bool)</p>
<p>Whether to pass the selected line number to the editor command. The line number is passed as +&lt;line-number&gt; in front of the file name. Example: vim +10 tig.c</p>
<p><i>history-size</i> (int)</p>
<p>Size of the persistent ~/.tig_history file when compiled with readline support. Default is 500. Set to 0 to disable.</p>
<p><i>mouse</i> (bool)</p>
<p>Whether to enable mouse support. Off by default since it makes selecting text from the terminal less intuitive. When enabled hold down Shift (or Option on Mac) to select text. Mouse support requires that ncurses itself support mouse events.</p>
<p><i>mouse-scroll</i> (int)</p>
<p>Interval to scroll up or down using the mouse. The default is 3 lines. Mouse support requires that ncurses itself support mouse events and that you have enabled mouse support in ~/.tigrc with set mouse = true.</p>
<p><i>mouse-wheel-cursor</i> (bool)</p>
<p>Whether to prefer moving the cursor to scrolling the view when using the mouse wheel. Off by default. Combines well with set mouse-scroll = 1. Mouse support requires that ncurses itself support mouse events and that you have enabled mouse support in ~/.tigrc with set mouse = true.</p>
<p><i>pager-autoscroll</i> (bool)</p>
<p>Whether to scroll automatically the pager view while loading. Move the cursor out of the last line to stop scrolling and back in to resume.</p>
<p><i>recurse-tree</i> (bool)</p>
<p>Whether to show all files recursively in the tree view.</p>
<p><i>pgrp</i> (bool)</p>
<p>Make tig process-group leader when starting and clean all processes when exiting. Off by default. Do not enable this option if you are using a Zsh version affected by zsh-workers/43379. Run xclip with setsid to keep clipboard content after exiting tig. If you are using git-credential-cache helper, set option credentialCache.ignoreSIGHUP.</p>
<p><i>start-on-head</i> (bool)</p>
<p>Start with cursor on HEAD commit.</p>
<p><i>refresh-mode</i> (mixed) [manual|auto|after-command|periodic|&lt;bool&gt;]</p>
<p>Configures how views are refreshed based on modifications to watched files in the repository. When set to <i>manual</i>, nothing is refreshed automatically. When set to <i>auto</i>, views are refreshed when a modification is detected in another view. When set to <i>after-command</i> only refresh after returning from an external command. When set to <i>periodic</i>, visible views are refreshed periodically using <i>refresh-interval</i>.</p>
<p><i>refresh-interval</i> (int)</p>
<p>Interval in seconds between view refresh update checks when <i>refresh-mode</i> is set to <i>periodic</i>.</p>
<p><i>file-args</i> (args)</p>
<p>Command line arguments referring to files. These are filtered using <a href="/docs/linux/man/1-git-rev-parse/">git-rev-parse</a>(1).</p>
<p><i>rev-args</i> (args)</p>
<p>Command line arguments referring to revisions. These are filtered using <a href="/docs/linux/man/1-git-rev-parse/">git-rev-parse</a>(1).</p> <h3>View settings</h3>
<p>The view settings define the order and options for the different columns of a view. Each view setting expects a space-separated list of column specifications. Column specifications starts with the column type, and can optionally be followed by a colon (:) and a list of column options. E.g. the following column specification defines an <i>author</i> column displaying the author email and with a fixed width of 20 characters: author:email,width=20.</p>
<p>The first option value in a column specification is always the <i>display</i> option. When no <i>display</i> value is given, <i>yes</i> is assumed. For <i>display</i> options expecting an enumerated value this will automatically resolve to the default enum value. For example, file-name will automatically have its <i>display</i> setting resolve to <i>auto</i>.</p>
<p>Specifications can also be given for a single column, for example to override the defaults in the system tigrc file. To override a single column, use the column name as a suffix after the view setting name, e.g. main-view-date will allow to set the date in the main view.</p>
<p>Examples:</p>
 <pre># Enable both ID and line numbers in the blame view
set blame-view = date:default author:full committer:no file-name:auto \
                 id:yes,color line-number:yes,interval=5 text
# Change grep view to be similar to `git grep` format
set grep-view = file-name:yes line-number:yes,interval=1 text
# Show file sizes as units
set tree-view = line-number:no,interval=5 mode author:full committer:no \
                file-size:units date:default id:no file-name
# Show line numbers for every 10th line in the pager view
set pager-view = line-number:yes,interval=10 text
# Shorthands to change view settings for a previously defined column
set main-view-date = custom
set main-view-date-format = &quot;%Y-%m-%d %H:%M&quot;
set blame-view-line-number = no
# Use Git's default commit order, even when the commit graph is enabled.
set commit-order = default</pre> 
<p>The following list shows which the available view settings and what column types they support:</p>
<p>blob-view, diff-view, log-view, pager-view, stage-view</p>
<p>line-number, text</p>
<p>blame-view</p>
<p>author, committer, date, file-name, id, line-number, text</p>
<p>grep-view</p>
<p>file-name, line-number, text</p>
<p>main-view, reflog-view</p>
<p>author, committer, date, commit-title, id, line-number, ref</p>
<p>refs-view</p>
<p>author, committer, date, commit-title, id, line-number, ref</p>
<p>stash-view</p>
<p>author, date, commit-title, id, line-number</p>
<p>status-view</p>
<p>file-name, line-number, status</p>
<p>tree-view</p>
<p>author, committer, date, id, file-name, file-size, line-number, mode</p>
<p>Supported column types and their respective column options:</p>
<p>author, committer</p> 
<p>•<i>display</i> (mixed) [full|abbreviated|email|email-user|&lt;bool&gt;]: How to display author/committer names. If set to &quot;abbreviated&quot; author/committer initials will be shown.</p>

<p>•<i>width</i> (int): Fixed width for the column. When set to a value between 1 and 10, the author/committer name will be abbreviated to the author/committer’s initials. When set to zero, the width is automatically sized to fit the content.</p>

<p>•<i>maxwidth</i> (int): Maximum width of the column. Permit automatically sizing content, up to this limit. Can be specified either as the number of columns, e.g. <i>15</i>, or as a percentage of the view width, e.g. <i>20%</i>, where the maximum is 100%.</p> <p>commit-title</p> 
<p>•<i>graph</i> (mixed) [no|v2|v1]: Whether to show the revision graph in the main view on start-up. &quot;v1&quot; refers to the old graph rendering, which is less accurate but faster and thus recommended in large repositories. See also the <i>line-graphics</i> options.</p>

<p>•<i>refs</i> (bool): Whether to show references (branches, tags, and remotes) in the main view. Can be toggled.</p>

<p>•<i>overflow</i> (bool or int): Whether to highlight text in commit titles exceeding a given width. When set to a boolean, it enables or disables the highlighting using the default width of 50 character. When set to an int, the assigned value is used as the maximum character width.</p> <p>date</p> 
<p>•<i>display</i> (mixed) [relative|relative-compact|custom|default|&lt;bool&gt;]: How to display dates. If set to &quot;relative&quot; or &quot;relative-compact&quot; a relative date will be used, e.g. &quot;2 minutes ago&quot; or &quot;2m&quot;. If set to &quot;custom&quot;, the <a href="/docs/linux/man/3-strftime/">strftime</a>(3) string format specified in the &quot;format&quot; option is used.</p>

<p>•<i>use-author</i> (bool): Whether to show author date instead of committer date.</p>

<p>•<i>local</i> (bool): If true, use <a href="/docs/linux/man/3-localtime/">localtime</a>(3) to convert to local timezone. Note that relative dates always use local offsets.</p>

<p>•<i>format</i> (string): format string to pass to <a href="/docs/linux/man/3-strftime/">strftime</a>(3) when <i>custom</i> display mode has been selected.</p>

<p>•<i>width</i> (int): Fixed width for the column. When set to zero, the width is automatically sized to fit the content.</p> <p>file-name</p> 
<p>•<i>display</i> (mixed) [auto|always|&lt;bool&gt;]: When to display file names. If set to &quot;auto&quot; file names are shown only when needed, e.g. when running: tig blame -C &lt;file&gt;.</p>

<p>•<i>width</i> (int): Width of the column. When set to zero, the width is automatically sized to fit the content.</p>

<p>•<i>maxwidth</i> (int): Maximum width of the column. Permit automatically sizing content, up to this limit. Can be specified either as the number of columns, e.g. <i>15</i>, or as a percentage of the view width, e.g. <i>20%</i>, where the maximum is 100%.</p> <p>file-size</p> 
<p>•<i>display</i> (mixed) [default|units|&lt;bool&gt;]: How to display file sizes. When set to &quot;units&quot;, sizes are shown using binary prefixes, e.g. 12524 bytes is shown as &quot;12.2K&quot;.</p>

<p>•<i>width</i> (int): Fixed width for the filename column. When set to zero, the width is automatically sized to fit the content.</p> <p>id</p> 
<p>•<i>display</i> (bool): Whether to show commit IDs in the main view.</p>

<p>•<i>width</i> (int) : Fixed width for the commit ID column. When unset Tig will use the value of <i>core.abbrev</i> if found. See <a href="/docs/linux/man/1-git-config/">git-config</a>(1) on how to set <i>core.abbrev</i>. When set to zero the width is automatically sized to fit the content of reflog (e.g. ref/stash@{4}) IDs and otherwise default to 7.</p> <p>line-number</p> 
<p>•<i>display</i> (bool): Whether to show line numbers.</p>

<p>•<i>interval</i> (int): Interval between line numbers.</p>

<p>•<i>width</i> (int): Fixed width for the column. When set to zero, the width is automatically sized to fit the content.</p> <p>mode</p> 
<p>•<i>display</i> (bool): Whether to show file modes.</p>

<p>•<i>width</i> (int): Fixed width for the column. When set to zero, the width is automatically sized to fit the content.</p> <p>ref</p> 
<p>•<i>display</i> (bool): Whether to show the reference name.</p>

<p>•<i>width</i> (int): Fixed width for the column. When set to zero, the width is automatically sized to fit the content.</p>

<p>•<i>maxwidth</i> (int): Maximum width of the column. Permit automatically sizing content, up to this limit. Can be specified either as the number of columns, e.g. <i>15</i>, or as a percentage of the view width, e.g. <i>20%</i>, where the maximum is 100%.</p> <p>status</p> 
<p>•<i>display</i> (mixed) [no|short|long|&lt;bool&gt;]: How to display the status label.</p> <p>text</p> 
<p>•<i>commit-title-overflow</i> (bool or int): Whether to highlight commit titles exceeding a given width in the diff view. When set to a boolean, it enables or disables the highlighting using the default width of 50 character. When set to an int, the assigned value is used as the maximum character width.</p> <p>All column options can be toggled. For <i>display</i> options, use the option name as the prefix followed by a dash and the column name. E.g. :toggle author-display will toggle the <i>display</i> option in the <i>author</i> column. For all other options use the column name followed by a dash and then the option name as the suffix. E.g. :toggle commit-title-graph will toggle the <i>graph</i> option in the <i>commit-title</i> column. Alternatively, use the option menu to manipulate options.</p> <h2>BIND COMMAND</h2>
<p>Using bind commands, keys can be mapped to an action when pressed in a given key map. The syntax is:</p>
 <pre><b>bind</b> <i>keymap</i> <i>key</i> <i>action</i></pre> 
<p>Examples:</p>
 <pre># Add keybinding to quickly jump to the next diff chunk in the stage view
bind stage &lt;Enter&gt; :/^@@
# Disable the default mapping for running git-gc
bind generic G none
# User-defined external command to amend the last commit
bind status + !git commit --amend
# User-defined internal command that reloads ~/.tigrc
bind generic S :source ~/.tigrc
# UTF8-encoded characters can be used as key values.
bind generic ø @sh -c &quot;printf '%s' %(commit) | pbcopy&quot;</pre> 
<p>Or in the Git configuration files:</p>
 <pre>[tig &quot;bind&quot;]
        # 'unbind' the default quit key binding
        generic = Q none
        # Cherry-pick current commit onto current branch
        main = C !git cherry-pick %(commit)</pre> 
<p>Keys are mapped by first searching the keybindings for the current view, then the keybindings for the <b>generic</b> keymap, and last the default keybindings. Thus, the view keybindings override the generic keybindings which override the built-in keybindings.</p>
<p>Clear keybinding (unbind) from all keymaps at once with bind <b>generic</b> <i>key</i> <b>none</b>.</p>
<p>Keybindings at the line-entry prompt are typically governed by the readline library, and are configured separately in ~/.inputrc. See <i>readline(1)</i>. Tig respects but does not require an $if tig section in ~/.inputrc.</p>
<p>Keymaps</p>
<p>Valid keymaps are: <b>main</b>, <b>diff</b>, <b>log</b>, <b>reflog</b>, <b>help</b>, <b>pager</b>, <b>status</b>, <b>stage</b>, <b>tree</b>, <b>blob</b>, <b>blame</b>, <b>refs</b>, <b>stash</b>, <b>grep</b> and <b>generic</b>. Use <b>generic</b> to set key mapping in all keymaps (which may still be overridden by a specific view keybinding). Use <b>search</b> to define keys for navigating search results during search.</p>
<p>Key values</p>
<p>Key values should never be quoted. Use either an ASCII or UTF8-encoded character or one of the following symbolic key names. Symbolic key names are case insensitive and starts with &quot;&lt;&quot; and ends with &quot;&gt;&quot;. Use <b>&lt;Hash&gt;</b> to bind to the # key, since the hash mark is used as a comment character. Use <b>&lt;LessThan&gt;</b> to bind to the &lt; key.</p>
<p><b>&lt;Enter&gt;</b>, <b>&lt;Space&gt;</b>, <b>&lt;Backspace&gt;</b>, <b>&lt;Tab&gt;</b>, <b>&lt;Escape&gt;</b> or <b>&lt;Esc&gt;</b>, <b>&lt;Left&gt;</b>, <b>&lt;Right&gt;</b>, <b>&lt;Up&gt;</b>, <b>&lt;Down&gt;</b>, <b>&lt;Insert&gt;</b> or <b>&lt;Ins&gt;</b>, <b>&lt;Delete&gt;</b> or <b>&lt;Del&gt;</b>, <b>&lt;Hash&gt;</b>, <b>&lt;LessThan&gt;</b> or <b>&lt;LT&gt;</b>, <b>&lt;Home&gt;</b>, <b>&lt;End&gt;</b>, <b>&lt;PageUp&gt;</b> or <b>&lt;PgUp&gt;</b>, <b>&lt;PageDown&gt;</b> or <b>&lt;PgDown&gt;</b>, <b>&lt;ScrollBack&gt;</b> or <b>&lt;SBack&gt;</b>, <b>&lt;ScrollFwd&gt;</b> or <b>&lt;SFwd&gt;</b>, <b>&lt;ShiftTab&gt;</b> or <b>&lt;BackTab&gt;</b>, <b>&lt;ShiftLeft&gt;</b>, <b>&lt;ShiftRight&gt;</b>, <b>&lt;ShiftDelete&gt;</b> or <b>&lt;ShiftDel&gt;</b>, <b>&lt;ShiftHome&gt;</b>, <b>&lt;ShiftEnd&gt;</b>, <b>&lt;SingleQuote&gt;</b>, <b>&lt;DoubleQuote&gt;</b>, <b>&lt;F1&gt;</b> ... <b>&lt;F19&gt;</b></p>
<p>To define key mappings with the Ctrl key, use &lt;Ctrl-key&gt;. In addition, key combos consisting of an initial Escape key followed by a normal key value can be bound using &lt;Esc&gt;key.</p>
<p>Examples:</p>
 <pre>bind main R             refresh
bind main &lt;Down&gt;        next
bind main &lt;Ctrl-f&gt;      scroll-page-down
bind main &lt;Esc&gt;o        options
bind main &lt;ShiftTab&gt;    parent</pre> 
<p>Notes</p>

<p>•Tig reads keystrokes via ncurses and is subject to various limitations. See <i>ncurses(3x)</i> and <i><a href="/docs/linux/man/5-terminfo/">terminfo</a>(5)</i> (or termcap).</p>

<p>•Ctrl-m and Ctrl-i cannot be bound as they conflict with <i>Enter</i> and <i>Tab</i> respectively.</p>

<p>•Case differences cannot be distinguished in control sequences such as Ctrl-f and Ctrl-F.</p>

<p>•Ctrl-&lt;Space&gt; is typically translated to Ctrl-@, which is available for binding.</p>

<p>•Only some subset of special symbolic keys such as &lt;ShiftTab&gt; will be available in any given terminal emulator.</p>

<p>•Ctrl-z is automatically used for process control and will suspend Tig and open a subshell (use fg to reenter Tig).</p><p>Actions</p>
<p>Actions are either specified as user-defined commands (external or internal) or using action names as described in the following sections.</p> <h3>External user-defined command</h3>
<p>These actions start with one or more of the following option flags followed by the command that should be executed.</p>
<table> <tr> <td style="vertical-align: top;">!</td> <td style="vertical-align: top;">Run the command in the foreground with output shown.</td> </tr> <tr> <td style="vertical-align: top;">@</td> <td style="vertical-align: top;">Run the command in the background with no output.</td> </tr> <tr> <td style="vertical-align: top;">+</td> <td style="vertical-align: top;">Run the command synchronously, and echo the first line of output to the status bar.</td> </tr> <tr> <td style="vertical-align: top;">?</td> <td style="vertical-align: top;">Prompt the user before executing the command.</td> </tr> <tr> <td style="vertical-align: top;">&lt;</td> <td style="vertical-align: top;">Exit Tig after executing the command.</td> </tr> <tr> <td style="vertical-align: top;">&gt;</td> <td style="vertical-align: top;">Re-open Tig instantly in the last displayed view after executing the command.</td> </tr>
</table>

<p>Unless otherwise specified, commands are run in the foreground with their console output shown (as if <i>!</i> was specified). When multiple command options are specified their behavior are combined, e.g. &quot;?&lt;git commit&quot; will prompt the user whether to execute the command and will exit Tig after completion.</p>
<p>Note that if you want to use pipes or redirection in your commands then you must run them in a subshell, i.e. embed your commands in sh -c '&lt;commands&gt;'.</p>
<p><b>Browsing state variables</b> <br/>
</p> <p>User-defined commands can optionally refer to Tig’s internal state using the following variable names, which are substituted before commands are run:</p>
<table> <tr> <td style="vertical-align: top;">%(head)</td> <td style="vertical-align: top;">The currently viewed <i>head</i> ID. Defaults to HEAD</td> </tr> <tr> <td style="vertical-align: top;">%(commit)</td> <td style="vertical-align: top;">The currently selected commit ID.</td> </tr> <tr> <td style="vertical-align: top;">%(blob)</td> <td style="vertical-align: top;">The currently selected blob ID.</td> </tr> <tr> <td style="vertical-align: top;">%(branch)</td> <td style="vertical-align: top;">The currently selected branch name.</td> </tr> <tr> <td style="vertical-align: top;">%(remote)</td> <td style="vertical-align: top;">The currently selected remote name. For remote branches %(branch) will contain the branch name.</td> </tr> <tr> <td style="vertical-align: top;">%(tag)</td> <td style="vertical-align: top;">The currently selected tag name.</td> </tr> <tr> <td style="vertical-align: top;">%(refname)</td> <td style="vertical-align: top;">The currently selected reference name including the remote name for remote branches.</td> </tr> <tr> <td style="vertical-align: top;">%(stash)</td> <td style="vertical-align: top;">The currently selected stash name.</td> </tr> <tr> <td style="vertical-align: top;">%(directory)</td> <td style="vertical-align: top;">The current directory path in the tree view or &quot;.&quot; if undefined.</td> </tr> <tr> <td style="vertical-align: top;">%(file)</td> <td style="vertical-align: top;">The currently selected file.</td> </tr> <tr> <td style="vertical-align: top;">%(file_old)</td> <td style="vertical-align: top;">The old filename of the currently selected file.</td> </tr> <tr> <td style="vertical-align: top;">%(lineno)</td> <td style="vertical-align: top;">The currently selected line number. Defaults to 0.</td> </tr> <tr> <td style="vertical-align: top;">%(lineno_old)</td> <td style="vertical-align: top;">The currently selected line number, before the diff was applied. Defaults to 0.</td> </tr> <tr> <td style="vertical-align: top;">%(status)</td> <td style="vertical-align: top;">The staging status of the currently selected line.</td> </tr> <tr> <td style="vertical-align: top;">%(ref)</td> <td style="vertical-align: top;">The reference given to blame or HEAD if undefined.</td> </tr> <tr> <td style="vertical-align: top;">%(revargs)</td> <td style="vertical-align: top;">The revision arguments passed on the command line.</td> </tr> <tr> <td style="vertical-align: top;">%(fileargs)</td> <td style="vertical-align: top;">The file arguments passed on the command line.</td> </tr> <tr> <td style="vertical-align: top;">%(cmdlineargs)</td> <td style="vertical-align: top;">All other options passed on the command line.</td> </tr> <tr> <td style="vertical-align: top;">%(diffargs)</td> <td style="vertical-align: top;">Options from <i>diff-options</i> or <i>TIG_DIFF_OPTS</i> used by the diff and stage view.</td> </tr> <tr> <td style="vertical-align: top;">%(blameargs)</td> <td style="vertical-align: top;">Options from <i>blame-options</i> used by the blame view.</td> </tr> <tr> <td style="vertical-align: top;">%(logargs)</td> <td style="vertical-align: top;">Options from <i>log-options</i> used by the log view.</td> </tr> <tr> <td style="vertical-align: top;">%(mainargs)</td> <td style="vertical-align: top;">Options from <i>main-options</i> used by the main view.</td> </tr> <tr> <td style="vertical-align: top;">%(prompt)</td> <td style="vertical-align: top;">Prompt for the argument value. Optionally specify a custom prompt using &quot;%(prompt Enter branch name: )&quot;</td> </tr> <tr> <td style="vertical-align: top;">%(text)</td> <td style="vertical-align: top;">The text column of the currently selected line.</td> </tr> <tr> <td style="vertical-align: top;">%(repo:head)</td> <td style="vertical-align: top;">The name of the checked out branch, e.g. master</td> </tr> <tr> <td style="vertical-align: top;">%(repo:head-id)</td> <td style="vertical-align: top;">The commit ID of the checked out branch.</td> </tr> <tr> <td style="vertical-align: top;">%(repo:remote)</td> <td style="vertical-align: top;">The remote name associated with the checked out branch, e.g. origin.</td> </tr> <tr> <td style="vertical-align: top;">%(repo:upstream)</td> <td style="vertical-align: top;">The upstream branch associated with the checked out branch, e.g. origin/master.</td> </tr> <tr> <td style="vertical-align: top;">%(repo:cdup)</td> <td style="vertical-align: top;">The path to change directory to the repository root, e.g. ../</td> </tr> <tr> <td style="vertical-align: top;">%(repo:prefix)</td> <td style="vertical-align: top;">The path prefix of the current work directory, e.g subdir/.</td> </tr> <tr> <td style="vertical-align: top;">%(repo:git-dir)</td> <td style="vertical-align: top;">The path to the Git directory, e.g. /src/repo/.git.</td> </tr> <tr> <td style="vertical-align: top;">%(repo:worktree)</td> <td style="vertical-align: top;">The worktree path, if defined.</td> </tr> <tr> <td style="vertical-align: top;">%(repo:is-inside-work-tree)</td> <td style="vertical-align: top;">Whether Tig is running inside a work tree, either true or false.</td> </tr>
</table>

<p>Examples:</p>
 <pre># Save the current commit as a patch file when the user selects a commit
# in the main view and presses 'S'.
bind main S !git format-patch -1 %(commit)
# Create and checkout a new branch; specify custom prompt
bind main B ?git checkout -b &quot;%(prompt Enter new branch name: )&quot;
# Show commit statistics for the author under the cursor
bind main U +sh -c 'git --no-pager shortlog -s --author=&quot;$(git show -s --format=%aE %(commit))&quot; &lt;/dev/tty'</pre>  <p><b>Advanced shell-like commands</b> <br/>
</p> <p>If your command requires use of dynamic features, such as subshells, expansion of environment variables and process control, this can be achieved by using a shell command:</p>
<p><b>Example 1. Configure a binding to copy the current commit ID to the clipboard.</b></p>
 <pre>bind generic I @sh -c &quot;echo -n %(commit) | xclip -selection c&quot;</pre> 

<p>Or by using a combination of Git aliases and Tig external commands. The following example entries can be put in either the .gitconfig or .git/config file:</p>
<p><b>Example 2. Git configuration which binds Tig keys to Git command aliases.</b></p>
 <pre>[alias]
        gitk-bg = !&quot;gitk HEAD --not $(git rev-parse --remotes) &amp;&quot;
        publish = !&quot;for i in origin public; do git push $i; done&quot;
[tig &quot;bind&quot;]
        generic = V @git gitk-bg
        generic = &gt; !git publish</pre> 
 <h3>Internal user-defined commands</h3>
<p>Actions beginning with a <i>:</i> will be run and interpreted as internal commands and act similar to commands run via Tig’s prompt. Valid internal commands are configuration file options (as described in this document) and pager view commands. Examples:</p>
 <pre># Reload ~/.tigrc when 'S' is pressed
bind generic S :source .tigrc
# Change diff view to show all commit changes regardless of file limitations
bind diff F :set diff-options = --full-diff
# Show the output of git-reflog(1) in the pager view
bind generic W :!git reflog
# Search for previous diff (c)hunk and next diff header
bind stage 2 :?^@@
bind stage D :/^diff --(git|cc)
bind main I :toggle id                          # Show/hide the ID column
bind diff D :toggle diff-options --minimal      # Use minimal diff algorithm
bind diff [ :toggle diff-context -3             # Decrease context (-U arg)
bind diff ] :toggle diff-context +3             # Increase context
bind generic V :toggle split-view-height -10%   # Decrease split height</pre> 
<p>Similar to external commands, pager view commands can contain variable names that will be substituted before the command is run.</p> <h3>Action names</h3>
<p>Valid action names are described below. Note, all action names are case-insensitive, and you may use <i>-</i>, <i>_</i>, and <i>.</i> interchangeably, e.g. &quot;view-main&quot;, &quot;View.Main&quot;, and &quot;VIEW_MAIN&quot; are the same.</p>
<p><b>View switching</b> <br/>
</p> <table> <tr> <td style="vertical-align: top;">view-main</td> <td style="vertical-align: top;">Show main view</td> </tr> <tr> <td style="vertical-align: top;">view-diff</td> <td style="vertical-align: top;">Show diff view</td> </tr> <tr> <td style="vertical-align: top;">view-log</td> <td style="vertical-align: top;">Show log view</td> </tr> <tr> <td style="vertical-align: top;">view-reflog</td> <td style="vertical-align: top;">Show reflog view</td> </tr> <tr> <td style="vertical-align: top;">view-tree</td> <td style="vertical-align: top;">Show tree view</td> </tr> <tr> <td style="vertical-align: top;">view-blob</td> <td style="vertical-align: top;">Show blob view</td> </tr> <tr> <td style="vertical-align: top;">view-blame</td> <td style="vertical-align: top;">Show blame view</td> </tr> <tr> <td style="vertical-align: top;">view-refs</td> <td style="vertical-align: top;">Show refs view</td> </tr> <tr> <td style="vertical-align: top;">view-status</td> <td style="vertical-align: top;">Show status view</td> </tr> <tr> <td style="vertical-align: top;">view-stage</td> <td style="vertical-align: top;">Show stage view</td> </tr> <tr> <td style="vertical-align: top;">view-stash</td> <td style="vertical-align: top;">Show stash view</td> </tr> <tr> <td style="vertical-align: top;">view-grep</td> <td style="vertical-align: top;">Show grep view</td> </tr> <tr> <td style="vertical-align: top;">view-pager</td> <td style="vertical-align: top;">Show pager view</td> </tr> <tr> <td style="vertical-align: top;">view-help</td> <td style="vertical-align: top;">Show help view</td> </tr>
</table>
 <p><b>View manipulation</b> <br/>
</p> <table> <tr> <td style="vertical-align: top;">enter</td> <td style="vertical-align: top;">Enter and open selected line</td> </tr> <tr> <td style="vertical-align: top;">back</td> <td style="vertical-align: top;">Go back to the previous view state</td> </tr> <tr> <td style="vertical-align: top;">next</td> <td style="vertical-align: top;">Move to next</td> </tr> <tr> <td style="vertical-align: top;">previous</td> <td style="vertical-align: top;">Move to previous</td> </tr> <tr> <td style="vertical-align: top;">parent</td> <td style="vertical-align: top;">Move to parent</td> </tr> <tr> <td style="vertical-align: top;">view-next</td> <td style="vertical-align: top;">Move focus to the next view</td> </tr> <tr> <td style="vertical-align: top;">refresh</td> <td style="vertical-align: top;">Reload and refresh view</td> </tr> <tr> <td style="vertical-align: top;">maximize</td> <td style="vertical-align: top;">Maximize the current view</td> </tr> <tr> <td style="vertical-align: top;">view-close</td> <td style="vertical-align: top;">Close the current view</td> </tr> <tr> <td style="vertical-align: top;">view-close-no-quit</td> <td style="vertical-align: top;">Close the current view without quitting</td> </tr> <tr> <td style="vertical-align: top;">quit</td> <td style="vertical-align: top;">Close all views and quit</td> </tr>
</table>
 <p><b>View-specific actions</b> <br/>
</p> <table> <tr> <td style="vertical-align: top;">status-update</td> <td style="vertical-align: top;">Stage/unstage chunk or file changes</td> </tr> <tr> <td style="vertical-align: top;">status-revert</td> <td style="vertical-align: top;">Revert chunk or file changes</td> </tr> <tr> <td style="vertical-align: top;">status-merge</td> <td style="vertical-align: top;">Merge file using external tool</td> </tr> <tr> <td style="vertical-align: top;">stage-update-line</td> <td style="vertical-align: top;">Stage/unstage single line</td> </tr> <tr> <td style="vertical-align: top;">stage-update-part</td> <td style="vertical-align: top;">Stage/unstage part of a chunk</td> </tr> <tr> <td style="vertical-align: top;">stage-split-chunk</td> <td style="vertical-align: top;">Split current diff chunk</td> </tr>
</table>
 <p><b>Cursor navigation</b> <br/>
</p> <table> <tr> <td style="vertical-align: top;">move-up</td> <td style="vertical-align: top;">Move cursor one line up</td> </tr> <tr> <td style="vertical-align: top;">move-down</td> <td style="vertical-align: top;">Move cursor one line down</td> </tr> <tr> <td style="vertical-align: top;">move-page-up</td> <td style="vertical-align: top;">Move cursor one page up</td> </tr> <tr> <td style="vertical-align: top;">move-page-down</td> <td style="vertical-align: top;">Move cursor one page down</td> </tr> <tr> <td style="vertical-align: top;">move-half-page-up</td> <td style="vertical-align: top;">Move cursor half a page up</td> </tr> <tr> <td style="vertical-align: top;">move-half-page-down</td> <td style="vertical-align: top;">Move cursor half a page down</td> </tr> <tr> <td style="vertical-align: top;">move-first-line</td> <td style="vertical-align: top;">Move cursor to first line</td> </tr> <tr> <td style="vertical-align: top;">move-last-line</td> <td style="vertical-align: top;">Move cursor to last line</td> </tr> <tr> <td style="vertical-align: top;">move-next-merge</td> <td style="vertical-align: top;">Move cursor to next merge commit</td> </tr> <tr> <td style="vertical-align: top;">move-prev-merge</td> <td style="vertical-align: top;">Move cursor to previous merge commit</td> </tr>
</table>
 <p><b>Scrolling</b> <br/>
</p> <table> <tr> <td style="vertical-align: top;">scroll-line-up</td> <td style="vertical-align: top;">Scroll one line up</td> </tr> <tr> <td style="vertical-align: top;">scroll-line-down</td> <td style="vertical-align: top;">Scroll one line down</td> </tr> <tr> <td style="vertical-align: top;">scroll-page-up</td> <td style="vertical-align: top;">Scroll one page up</td> </tr> <tr> <td style="vertical-align: top;">scroll-page-down</td> <td style="vertical-align: top;">Scroll one page down</td> </tr> <tr> <td style="vertical-align: top;">scroll-half-page-up</td> <td style="vertical-align: top;">Scroll half a page up</td> </tr> <tr> <td style="vertical-align: top;">scroll-half-page-down</td> <td style="vertical-align: top;">Scroll half a page down</td> </tr> <tr> <td style="vertical-align: top;">scroll-first-col</td> <td style="vertical-align: top;">Scroll to the first line columns</td> </tr> <tr> <td style="vertical-align: top;">scroll-left</td> <td style="vertical-align: top;">Scroll two columns left</td> </tr> <tr> <td style="vertical-align: top;">scroll-right</td> <td style="vertical-align: top;">Scroll two columns right</td> </tr>
</table>
 <p><b>Searching</b> <br/>
</p> <table> <tr> <td style="vertical-align: top;">search</td> <td style="vertical-align: top;">Search the view</td> </tr> <tr> <td style="vertical-align: top;">search-back</td> <td style="vertical-align: top;">Search backwards in the view</td> </tr> <tr> <td style="vertical-align: top;">find-next</td> <td style="vertical-align: top;">Find next search match</td> </tr> <tr> <td style="vertical-align: top;">find-prev</td> <td style="vertical-align: top;">Find previous search match</td> </tr>
</table>
 <p><b>Misc</b> <br/>
</p> <table> <tr> <td style="vertical-align: top;">edit</td> <td style="vertical-align: top;">Open in editor</td> </tr> <tr> <td style="vertical-align: top;">prompt</td> <td style="vertical-align: top;">Open the prompt</td> </tr> <tr> <td style="vertical-align: top;">options</td> <td style="vertical-align: top;">Open the options menu</td> </tr> <tr> <td style="vertical-align: top;">screen-redraw</td> <td style="vertical-align: top;">Redraw the screen</td> </tr> <tr> <td style="vertical-align: top;">stop-loading</td> <td style="vertical-align: top;">Stop all loading views</td> </tr> <tr> <td style="vertical-align: top;">show-version</td> <td style="vertical-align: top;">Show version information</td> </tr> <tr> <td style="vertical-align: top;">none</td> <td style="vertical-align: top;">Do nothing</td> </tr>
</table>
 <h2>COLOR COMMAND</h2>
<p>Color commands control highlighting and the user interface styles. If your terminal supports color and the NO_COLOR environment variable is unset or empty, these commands can be used to assign foreground and background combinations to certain areas. Optionally, an attribute can be given as the last parameter. The syntax is:</p>
 <pre><b>color</b> <i>area</i> <i>fgcolor</i> <i>bgcolor</i> <i>[attributes]</i></pre> 
<p>Examples:</p>
 <pre># Override the default terminal colors to white on black.
color default           white   black
# Diff colors
color diff-header       yellow  default
color diff-index        blue    default
color diff-chunk        magenta default
color &quot;Reported-by:&quot;    green   default
# View-specific color
color tree.date         black   cyan    bold
# Custom color
color &quot;/(note|warning|error):/&quot; yellow  default bold</pre> 
<p>Or in the Git configuration files:</p>
 <pre>[tig &quot;color&quot;]
        # A strange looking cursor line
        cursor          = red   default underline
        # UI colors
        title-blur      = white blue
        title-focus     = white blue    bold
# View-specific color
[tig &quot;color.tree&quot;]
        date            = cyan  default bold</pre> 

<p>Area names</p>
<p>Can be either a built-in area name or a custom quoted string. The latter allows custom color rules to be added for lines matching a quoted string. Strings of the form &quot;/.../&quot; are interpreted as regular expressions. Valid built-in area names are described below. Note, all names are case-insensitive, and you may use <i>-</i>, and <i>_</i> interchangeably, e.g. &quot;Diff-Header&quot; and &quot;DIFF_HEADER&quot; are the same. View-specific colors can be defined by prefixing the view name to the area name, e.g. &quot;stage.diff-chunk&quot; and &quot;diff.diff-chunk&quot;.</p>
<p>Color names</p>
<p>Valid colors include: <b>white</b>, <b>black</b>, <b>green</b>, <b>magenta</b>, <b>blue</b>, <b>cyan</b>, <b>yellow</b>, <b>red</b>, <b>default</b>. Use <b>default</b> to refer to the default terminal colors, for example, to keep the background transparent when you are using a terminal with a transparent background.</p><p>Colors can also be specified using the keywords <b>color0</b>, <b>color1</b>, ..., <b>colorN-1</b> (where <b>N</b> is the number of colors supported by your terminal). This is useful when you remap the colors for your display or want to enable colors supported by 88-color and 256-color terminals. Note that the <i>color</i> prefix is optional. If you prefer, you can specify colors directly by their numbers <b>0</b>, <b>1</b>, ..., <b>N-1</b> instead, just like in the configuration file of Git.</p> <p>Attribute names</p>
<p>Valid attributes include: <b>normal</b>, <b>blink</b>, <b>bold</b>, <b>dim</b>, <b>reverse</b>, <b>standout</b>, and <b>underline</b>. Note, not all attributes may be supported by the terminal.</p> <h3>UI colors</h3>
<p>The colors and attributes to be used for the text that is not highlighted or that specify the use of the default terminal colors can be controlled by setting the <b>default</b> color option.</p>
<p><b>Table 1. General</b></p>
<table> <tr> <td style="vertical-align: top;">default</td> <td style="vertical-align: top;">Override default terminal colors (see above).</td> </tr> <tr> <td style="vertical-align: top;">cursor</td> <td style="vertical-align: top;">The cursor line for the current view.</td> </tr> <tr> <td style="vertical-align: top;">cursor-blur</td> <td style="vertical-align: top;">The cursor line of any backgrounded view.</td> </tr> <tr> <td style="vertical-align: top;">status</td> <td style="vertical-align: top;">The status window showing info messages.</td> </tr> <tr> <td style="vertical-align: top;">title-focus</td> <td style="vertical-align: top;">The title window for the current view.</td> </tr> <tr> <td style="vertical-align: top;">title-blur</td> <td style="vertical-align: top;">The title window of any backgrounded view.</td> </tr> <tr> <td style="vertical-align: top;">search-result</td> <td style="vertical-align: top;">Highlighted search result.</td> </tr> <tr> <td style="vertical-align: top;">delimiter</td> <td style="vertical-align: top;">Delimiter shown for truncated lines.</td> </tr> <tr> <td style="vertical-align: top;">header</td> <td style="vertical-align: top;">The view header lines. Use <i>status.header</i> to color the staged, unstaged, and untracked sections in the status view. Use <i>help.header</i> to color the keymap sections in the help view.</td> </tr> <tr> <td style="vertical-align: top;">line-number</td> <td style="vertical-align: top;">Line numbers.</td> </tr> <tr> <td style="vertical-align: top;">id</td> <td style="vertical-align: top;">The commit ID.</td> </tr> <tr> <td style="vertical-align: top;">date</td> <td style="vertical-align: top;">The committer date or author date.</td> </tr> <tr> <td style="vertical-align: top;">author</td> <td style="vertical-align: top;">The commit author.</td> </tr> <tr> <td style="vertical-align: top;">committer</td> <td style="vertical-align: top;">The committer.</td> </tr> <tr> <td style="vertical-align: top;">mode</td> <td style="vertical-align: top;">The file mode holding the permissions and type.</td> </tr> <tr> <td style="vertical-align: top;">overflow</td> <td style="vertical-align: top;">Title text overflow.</td> </tr> <tr> <td style="vertical-align: top;">directory</td> <td style="vertical-align: top;">The directory name.</td> </tr> <tr> <td style="vertical-align: top;">file</td> <td style="vertical-align: top;">The file name.</td> </tr> <tr> <td style="vertical-align: top;">file-size</td> <td style="vertical-align: top;">File size.</td> </tr>
</table>

<p><b>Table 2. Main view colors</b></p>
<table> <tr> <td style="vertical-align: top;">graph-commit</td> <td style="vertical-align: top;">The commit dot in the revision graph.</td> </tr> <tr> <td style="vertical-align: top;">palette-[0-13]</td> <td style="vertical-align: top;">14 different colors, used for distinguishing branches or commits. By default, the palette uses the ASCII colors, where the second half of them have the bold attribute enabled to give a brighter color. Example: palette-0 = red</td> </tr> <tr> <td style="vertical-align: top;">main-commit</td> <td style="vertical-align: top;">The commit comment.</td> </tr> <tr> <td style="vertical-align: top;">main-annotated</td> <td style="vertical-align: top;">The commit comment of an annotated commit.</td> </tr> <tr> <td style="vertical-align: top;">main-head</td> <td style="vertical-align: top;">Label of the current branch.</td> </tr> <tr> <td style="vertical-align: top;">main-remote</td> <td style="vertical-align: top;">Label of a remote.</td> </tr> <tr> <td style="vertical-align: top;">main-tracked</td> <td style="vertical-align: top;">Label of the remote tracked by the current branch.</td> </tr> <tr> <td style="vertical-align: top;">main-tag</td> <td style="vertical-align: top;">Label of a signed tag.</td> </tr> <tr> <td style="vertical-align: top;">main-local-tag</td> <td style="vertical-align: top;">Label of a local tag.</td> </tr> <tr> <td style="vertical-align: top;">main-ref</td> <td style="vertical-align: top;">Label of a branch.</td> </tr> <tr> <td style="vertical-align: top;">main-replace</td> <td style="vertical-align: top;">Label of replaced reference.</td> </tr> <tr> <td style="vertical-align: top;">main-stash</td> <td style="vertical-align: top;">Label of the stash.</td> </tr> <tr> <td style="vertical-align: top;">main-note</td> <td style="vertical-align: top;">Label of notes.</td> </tr> <tr> <td style="vertical-align: top;">main-prefetch</td> <td style="vertical-align: top;">Label of reference prefetched by git maintenance.</td> </tr> <tr> <td style="vertical-align: top;">main-other</td> <td style="vertical-align: top;">Label of any other reference.</td> </tr>
</table>

<p><b>Table 3. Status view</b></p>
<table> <tr> <td style="vertical-align: top;">stat-none</td> <td style="vertical-align: top;">Empty status label.</td> </tr> <tr> <td style="vertical-align: top;">stat-staged</td> <td style="vertical-align: top;">Status flag of staged files.</td> </tr> <tr> <td style="vertical-align: top;">stat-unstaged</td> <td style="vertical-align: top;">Status flag of unstaged files.</td> </tr> <tr> <td style="vertical-align: top;">stat-untracked</td> <td style="vertical-align: top;">Status flag of untracked files.</td> </tr>
</table>

<p><b>Table 4. Help view</b></p>
<table> <tr> <td style="vertical-align: top;">help-group</td> <td style="vertical-align: top;">Help group name.</td> </tr> <tr> <td style="vertical-align: top;">help-action</td> <td style="vertical-align: top;">Help action name.</td> </tr>
</table>
 <h3>Highlighting</h3>
<p>Diff markup <br/>
</p>
<p>Options concerning diff start, chunks and lines added and deleted.</p>
<p><b>diff-header</b>, <b>diff-chunk</b>, <b>diff-stat</b>, <b>diff-add</b>, <b>diff-add2</b>, <b>diff-del</b>, <b>diff-del2</b>, <b>diff-add-highlight</b>, <b>diff-del-highlight</b></p>
<p>Enhanced Git diff markup</p>
<p>Extra diff information emitted by the Git diff machinery, such as mode changes, rename detection, and similarity.</p>
<p><b>diff-oldmode</b>, <b>diff-newmode</b>, <b>diff-copy-from</b>, <b>diff-copy-to</b>, <b>diff-similarity</b>, <b>diff-index</b></p>
<p>Pretty print commit headers</p>
<p>Commit diffs and the revision logs are usually formatted using pretty printed headers , unless --pretty=raw was given. This includes lines, such as merge info, commit ID, and author and committer date.</p>
<p><b>pp-refs</b>, <b>pp-reflog</b>, <b>pp-reflogmsg</b>, <b>pp-merge</b></p>
<p>Raw commit header</p>
<p>Usually shown when --pretty=raw is given, however <i>commit</i> is pretty much omnipresent.</p>
<p><b>commit</b>, <b>parent</b>, <b>tree</b>, <b>author</b>, <b>committer</b></p>
<p>Commit message</p>
<p>Most common trailer lines (e.g. Signed-off-by) are colorized. Characters in the commit title exceeding a predefined width can be highlighted.</p>
<p>Tree markup</p>
<p>Colors for information of the tree view.</p>
<p><b>tree-dir</b>, <b>tree-file</b></p> <h2>SOURCE COMMAND</h2>
<p>Source commands make it possible to read additional configuration files. Sourced files are included in-place, meaning when a <i>source</i> command is encountered the file will be immediately read. Any commands later in the current configuration file will take precedence.</p>
<p>If the given path does not exist, tig will proceed with a warning. Give the -q parameter to suppress the warning.</p>
<p>The syntax is:</p>
 <pre><b>source</b> <i>[-q]</i> <i>path</i></pre> 
<p>Examples:</p>
 <pre>source ~/.tig/colorscheme.tigrc
source ~/.tig/keybindings.tigrc</pre>  <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006-2026 Jonas Fonseca &lt;<b>jonas.fonseca@gmail.com</b>[1]&gt;</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-tig/">tig</a></b>(1), <b><a href="/docs/linux/man/7-tigmanual/">tigmanual</a></b>(7), git(7), <a href="/docs/linux/man/1-git-config/">git-config</a>(1)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>jonas.fonseca@gmail.com</dd>
</dl>
<p>mailto:jonas.fonseca@gmail.com</p>
