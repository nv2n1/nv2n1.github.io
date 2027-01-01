---
title: "git-difftool--helper(1)"
name: "git-difftool--helper"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-difftool--helper/"
description: "git-cola – The highly caffeinated Git GUI"
---

<p>git-cola – The highly caffeinated Git GUI</p> <h2>SYNOPSIS</h2>
<pre><code>git cola [options] [sub-command]</code></pre><h2>DESCRIPTION</h2>
<p>Git Cola is a sleek and powerful Git GUI.</p> <h2>OPTIONS</h2> <h3><b>--amend</b></h3>
<p>Start <i>git cola</i> in amend mode.</p> <h3><b>--prompt</b></h3>
<p>Prompt for a Git repository. Defaults to the current directory.</p> <h3><b>-r,</b> <b>--repo</b> <b>&lt;path&gt;</b></h3>
<p>Open the Git repository at <i>&lt;path&gt;</i>. Defaults to the current directory.</p> <h3><b>-s,</b> <b>--status-filter</b> <b>&lt;filter&gt;</b></h3>
<p>Apply the path filter to the status widget.</p> <h3><b>--version</b></h3>
<p>Print the <i>git cola</i> version and exit.</p> <h3><b>-h,</b> <b>--help</b></h3>
<p>Show usage and optional arguments.</p> <h3><b>--help-commands</b></h3>
<p>Show available sub-commands.</p> <h2>SUB-COMMANDS</h2>
<p>Run <b>git cola --help-commands</b> to list all sub-commands.</p>
<p>The following sub-commands can be launched directly from the command-line. For example, <b>git cola diff</b> will launch the <b>diff</b> sub-command.</p> <h3>am</h3>
<p>Apply patches. This sub-command is named after the <b>git am</b> command. <b>git cola am</b> is an entry point for the <b>File &gt; Patches &gt; Apply Patches...</b> main menu action.</p> <h3>archive</h3>
<p>Export tarballs from Git. <b>git cola archive</b> is an entry point for the <b>File &gt; Save As Tarball/Zip...</b> main menu action.</p> <h3>branch</h3>
<p>Create branches. <b>git cola branch</b> is an entry point for the <b>Branch &gt; Create...</b> main menu action.</p> <h3>browse</h3>
<p>Browse tracked files. <b>git cola browse</b> is an entry point for the <b>View &gt; File Browser...</b> main menu action.</p> <h3>config</h3>
<p>Configure settings. <b>git cola config</b> is an entry point for the <b>File &gt; Preferences</b> main menu action.</p> <h3>dag</h3>
<p>Start the <b>git dag</b> Git history browser. <b>git cola dag</b> is an entry point for the <b>View &gt; DAG...</b> main menu action and can also be launched as <b>git dag</b> command.</p> <h3>diff</h3>
<p>Diff changed files. <b>git cola diff</b> is an entry point for the <b>Diff &gt; Expression...</b> main menu action.</p> <h3>fetch</h3>
<p>Fetch history from remote repositories. <b>git cola fetch</b> is an entry point for the <b>Actions &gt; Fetch...</b> main menu action.</p> <h3>grep</h3>
<p>Use <i>git grep</i> to search for content. <b>git cola grep</b> is an entry point for the <b>Actions &gt; Grep</b> main menu action.</p> <h3>merge</h3>
<p>Merge branches. <b>git cola merge</b> is an entry point for the <b>Actions &gt; Merge...</b> main menu action.</p> <h3>open</h3>
<p>Launch the &quot;Quick Open&quot; dialog to open bookmarked and recently-opened repositories.</p> <h3>pull</h3>
<p>Fetch and merge remote branches. <b>git cola pull</b> is an entry point for the <b>Actions &gt; Pull...</b> main menu action.</p> <h3>push</h3>
<p>Push branches to remotes. <b>git cola push</b> is an entry point for the <b>Actions &gt; Push...</b> main menu action.</p> <h3>rebase</h3>
<p>Start an interactive rebase. <b>git cola rebase</b> is an entry point for the <b>Rebase &gt; Start Interactive Rebase...</b> main menu action.</p> <h3>remote</h3>
<p>Create and edit remotes. <b>git cola remote</b> is an entry point for the <b>File &gt; Edit Remotes...</b> main menu action.</p> <h3>search</h3>
<p>Search for commits. <b>git cola search</b> is an entry point for the <b>Actions &gt; Search...</b> main menu action.</p> <h3>stash</h3>
<p>Stash uncommitted modifications. <b>git cola stash</b> is an entry point for the <b>Actions &gt; Stash...</b> main menu action.</p> <h3>tag</h3>
<p>Create tags. <b>git cola tag</b> is an entry point for the <b>Actions &gt; Create Tag...</b> main menu action.</p> <h3>version</h3>
<p>Print the Git Cola version. <b>git cola version</b> displays has options for printing the current version in different formats. Version details about Git Cola and its dependencies can also be found in the <b>Help &gt; About</b> dialog's <b>Version</b> tab.</p> <h2>CONFIGURE YOUR EDITOR</h2>
<p>The editor used by <i>Ctrl-e</i> is configured from the Preferences screen.</p>
<p>The following environment variables are consulted when no editor is configured. If defined, the first of these variables is used:</p> <ul> <li><i>GIT_VISUAL</i></li> <li><i>VISUAL</i></li> <li><i>GIT_EDITOR</i></li> <li><i>EDITOR</i></li>
</ul><p>The <i>*VISUAL</i> variables are consulted before the <i>*EDITOR</i> variables so that you can configure a graphical editor independently of the editor used by the Git CLI.</p>
<p><i>Pro Tip</i>: Configuring your editor to <i>gvim -f -p</i> will open multiple tabs when editing files. <i>gvim -f -o</i> uses splits.</p>
<p><i>git cola</i> is {vim, emacs, textpad, notepad++}-aware. When you select a line in the diff or grep screens and press any of <i>Enter</i>, <i>Ctrl-e</i>, or the <i>Edit</i> button, you are taken to that exact line.</p>
<p>The editor preference is saved in the <i>gui.editor</i> variable using git config &lt;https://git-scm.com/docs/git-config&gt;.</p>
<p>The following are some recommend editor configurations.</p> <dl> 
<dt>•</dt> 
<dd>Neovim + Neovim-Qt</dd>
</dl>
<pre>git config --global core.editor nvim
git config --global gui.editor 'nvim-qt --nofork'
</pre>
<dl> 
<dt>•</dt> 
<dd>Vim + gvim</dd>
</dl>
<pre>git config --global core.editor vim
git config --global gui.editor 'gvim -f'
</pre>
<dl> 
<dt>•</dt> 
<dd>Sublime Text</dd>
</dl>
<pre>git config --global gui.editor 'subl --wait'
</pre>
<h2>KEYBOARD SHORTCUTS</h2>
<p><i>git cola</i> has many useful keyboard shortcuts.</p>
<p>Many of <i>git cola</i>'s editors understand vim-style hotkeys, e.g. <i>{h,j,k,l}</i> for navigating in the diff, status, grep, and file browser widgets.</p>
<p><i>{d,u}</i> move down/up one half page at a time (similar to vim's <i>ctrl-{d,u}</i>). The <i>space</i> and <i>shift-space</i> hotkeys are mapped to the same operations.</p>
<p><i>Shift-{j,k,d,u,f,b,page-up,page-down,left,right,up,down}</i> can be be used in the diff editor to select lines while navigating.</p>
<p><i>s</i> is a useful hotkey in the diff editor. It stages/unstages the current selection when a selection is present. When nothing is selected, the diff hunk at the current text cursor position is staged. This makes it very easy to review changes by selecting good hunks with <i>s</i> while navigating down and over hunks that are not going to be staged.</p>
<p><i>Ctrl-u</i> in the diff editor reverts unstaged edits, and respects the selection. This is useful for selectively reverted edits from the worktree. This same hotkey reverts the entire file when used from the status tool.</p>
<p><i>Ctrl-s</i> in the diff editor and status tools stages/unstages the entire file.</p>
<p>You can see the available shortcuts by pressing pressing the <b>?</b> key, choosing <b>Help &gt; Keyboard shortcuts</b> from the main menu, or by consulting the git cola keyboard shortcuts reference &lt;https://git-cola.github.io/share/doc/git-cola/hotkeys.html&gt;.</p> <h2>TOOLS</h2>
<p>The <i>git cola</i> interface is composed of various cooperating tools. Double-clicking a tool opens it in its own subwindow. Dragging it around moves and places it within the main window.</p>
<p>Tools can be hidden and rearranged however you like. <i>git cola</i> carefully remembers your window layout and restores it the next time it is launched.</p>
<p>The <i>Control-{1, 2, 3, ...}</i> hotkey gives focus to a specific tool. A hidden tool can be re-opened using the <i>Tools</i> menu or the <i>Shift+Control-{1, 2, 3, ...}</i> shortcut keys.</p>
<p>The Diff editor can be focused with <i>Ctrl-j</i>. The Status tool can be focused with <i>Ctrl-k</i>. The Commit tool can be focused with <i>Ctrl-l</i>.</p> <h2>STATUS</h2>
<p>The <i>Status</i> tool provides a visual analog to the git status &lt;https://git-scm.com/docs/git-status&gt; command.</p>
<p><i>Status</i> displays files that are <i>modified</i> relative to the staging area, <i>staged</i> for the next commit, <i>unmerged</i> files from an in-progress merge, and files that are <i>untracked</i> to git.</p>
<p>These are the same categories one sees when running git status &lt;https://git-scm.com/docs/git-status&gt; on the command line.</p>
<p>You can navigate through the list of files using keyboard arrows as well as the ergonomic and vim-like <i>j</i> and <i>k</i> shortcut keys.</p>
<p>There are several convenient ways to interact with files in the <i>Status</i> tool.</p>
<p>Selecting a file displays its diff in the <i>Diff</i> viewer. Double-clicking a file stages its contents, as does the <i>Ctrl-s</i> shortcut key.</p>
<p><i>Ctrl-e</i> opens selected files in the configured editor, and <i>Ctrl-d</i> opens selected files using git difftool &lt;https://git-scm.com/docs/git-difftool&gt;</p>
<p>Additional actions can be performed using the right-click context menu.</p> <h3>Drag and Drop</h3>
<p>Files can be dragged from the <i>Status</i> tool onto other applications.</p>
<p>Some terminals will treat a drag with multiple files by separating them with newlines, which is less amenable for pasting command-line arguments.</p>
<p>To avoid this issue, hold down <i>Alt / Option</i> when dragging from the <i>Status</i> tool. The drag and drop payload will no longer contain local file URLs -- it will contain plain text that is amenable for use on a command-line.</p>
<p>Note: if drag and drop is not working and you are on Wayland then you may need to <b>export QT_QPA_PLATFORM=wayland</b> in your environment.</p> <h3>Actions</h3>
<p>Clicking the <i>Staged</i> folder shows a diffstat for the index.</p>
<p>Clicking the <i>Modified</i> folder shows a diffstat for the worktree.</p>
<p>Clicking individual files sends diffs to the <i>Diff Display</i>.</p>
<p>Double-clicking individual files adds and removes their content from the index.</p>
<p>Various actions are available through the right-click context menu. Different actions are available depending a file's status.</p> <h3>Stage Selected</h3>
<p>Add to the staging area using git add &lt;https://git-scm.com/docs/git-add&gt; Marks unmerged files as resolved.</p> <h3>Launch Editor</h3>
<p>Launches the configured visual text editor</p> <h3>Launch Difftool</h3>
<p>Visualize changes using <b>git difftool</b>.</p> <h3>Revert Unstaged Edits</h3>
<p>Reverts unstaged content by checking out selected paths from the index/staging area</p> <h3>Revert Uncommitted Edits</h3>
<p>Throws away uncommitted edits</p> <h3>Unstage Selected</h3>
<p>Remove from the index/staging area with git reset &lt;https://git-scm.com/docs/git-reset&gt;</p> <h3>Launch Merge Tool</h3>
<p>Resolve conflicts using git mergetool &lt;https://git-scm.com/docs/git-mergetool&gt;.</p> <h3>Delete File(s)</h3>
<p>Delete untracked files from the filesystem.</p> <h3>Add to .gitignore</h3>
<p>Adds untracked files to to the <b>.gitignore</b> file.</p> <h2>DIFF</h2>
<p>The diff viewer/editor displays diffs for selected files. Additions are shown in green and removals are displayed in light red. Extraneous whitespace is shown with a pure-red background.</p>
<p>Right-clicking in the diff provides access to additional actions that use either the cursor location or text selection.</p>
<p>The &quot;Copy Diff&quot; action at <b>Alt + Shift + C</b> copies the selected lines to the clipboard. The <b>+</b>, <b>-</b> and `` `` diff line prefixes are stripped from each line when copying diffs using the &quot;Copy Diff&quot; action.</p> <h3>Staging content for commit</h3>
<p>The <b>@@</b> patterns denote a new diff hunk. Selecting lines of diff and using the <i>Stage Selected Lines</i> command will stage just the selected lines. Clicking within a diff hunk and selecting <i>Stage Diff Hunk</i> stages the entire patch diff hunk.</p>
<p>The corresponding opposite commands can be performed on staged files as well, e.g. staged content can be selectively removed from the index when we are viewing diffs for staged content.</p> <h3>Diff Against Commit (Diff Mode)</h3>
<p><i>Diff Mode</i> allows you to selectively unstage and revert edits from arbitrary commits so that you can bring these edits back into your worktree.</p>
<p>You can use the diff editor to unstage edits against arbitrary commits by using the <b>Diff &gt; Against Commit... (Diff Mode)</b> menu action.</p>
<p>You can exit <i>Diff Mode</i> by clicking on the red circle-slash icon on the Status widget, by using the <b>Diff &gt; Exit Diff mode</b> menu action, or by clicking in an empty area in the <i>Status</i> tool.</p> <h2>COMMIT MESSAGE EDITOR</h2>
<p>The commit message editor is a simple text widget for entering commit messages.</p>
<p>You can navigate between the <i>Subject</i> and <i>Extended description...</i> fields using the keyboard arrow keys.</p>
<p>Pressing enter when inside the <i>Subject</i> field jumps down to the extended description field.</p>
<p>The <i>Options</i> button menu to the left of the subject field provides access to the additional actions.</p>
<p>The <i>Ctrl+i</i> keyboard shortcut adds a standard &quot;Signed-off-by: &quot; line, and <i>Ctrl+Enter</i> creates a new commit using the commit message and staged content.</p>
<p>The commit message is saved to <i>.git/GIT_COLA_MSG</i> when <i>git cola</i> closes and restored from it on the next startup. In addition this file is checked on updates (Ctrl+R) and if modified by any tool and not conflicting with manual changes the commit message will be updated on the next refresh. This feature is useful as it allows scripts or agents to prepare a message for manual review.</p> <h3>Sign Off</h3>
<p>The <i>Sign Off</i> button adds a sign-off to the bottom of the commit message:</p> 
<pre>Signed-off-by: A. U. Thor &lt;a.u.thor@example.com&gt;
</pre>
<p>Invoking this action is equivalent to passing the <b>-s</b> option to git commit &lt;https://git-scm.com/docs/git-commit&gt;.</p>
<p>Signing-off on commits is a common practice in projects that use Developer Certificate of Origin &lt;https://developercertificate.org/&gt; attestations in their contribution process.</p> <h3>Commit</h3>
<p>The commit button runs git commit &lt;https://git-scm.com/docs/git-commit&gt;. The contents of the commit message editor is provided as the commit message.</p>
<p>Only staged files are included in the commit -- this is the same behavior as running <b>git commit</b> on the command-line.</p> <h3>Line and Column Display</h3>
<p>The current line and column number is displayed by the editor. E.g. a <b>5,0</b> display means that the cursor is located at line five, column zero.</p>
<p>The display changes colors when lines get too long. Yellow indicates the safe boundary for sending patches to a mailing list while keeping space for inline reply markers.</p>
<p>Orange indicates that the line is starting to run a bit long and should break soon.</p>
<p>Red indicates that the line is running up against the standard 80-column limit for commit messages.</p>
<p>Keeping commit messages less than 76-characters wide is encouraged. git log &lt;https://git-scm.com/docs/git-log&gt; is a great tool but long lines mess up its formatting for everyone else, so please be mindful when writing commit messages.</p> <h3>Amend Last Commit</h3>
<p>Clicking on <i>Amend Last Commit</i> makes <i>git cola</i> amend the previous commit instead of creating a new one. <i>git cola</i> loads the previous commit message into the commit message editor when this option is selected.</p>
<p>The <i>Status</i> tool will display all of the changes for the amended commit.</p> <h3>Create Signed Commit</h3>
<p>Tell <i>git commit</i> and <i>git merge</i> to sign commits using GPG.</p>
<p>Using this option is equivalent to passing the <b>--gpg-sign</b> option to git commit &lt;https://git-scm.com/docs/git-commit&gt; and git merge &lt;https://git-scm.com/docs/git-merge&gt;.</p>
<p>This option's default value can be configured using the <i>cola.signcommits</i> configuration variable.</p> <h3>Prepare Commit Message</h3>
<p>The <b>Commit &gt; Prepare Commit Message</b> action or <i>Ctrl-Shift-Return</i> keyboard shortcut runs the <i>cola-prepare-commit-msg</i> hook if it is available in <i>.git/hooks/</i>. This is a <i>git cola</i>-specific hook that takes the same parameters as Git's prepare-commit-msg hook &lt;https://git-scm.com/book/en/v2/Customizing-Git-Git-Hooks&gt;</p>
<p>The hook is passed the path to <i>.git/GIT_COLA_MSG</i> as the first argument and the hook is expected to write an updated commit message to specified path. After running this action, the commit message editor is updated with the new commit message.</p>
<p>To override the default path to this hook set the <i>cola.prepareCommitMessageHook</i> <i>git config</i> variable to the path to the hook script. This is useful if you would like to use a common hook across all repositories.</p> <h3>Set Commit Date</h3>
<p>The tool menu's &quot;Set Commit Date&quot; action displays a dialog that lets you set the commit time for the next commit. Once enabled, the checkbox next to the menu action will be checked.</p>
<p>The commit date option is disabled once a commit is performed.</p> <h3>Set Commit Author</h3>
<p>The tool menu's &quot;Set Commit Author&quot; action displays a dialog that lets you set the commit author for the next commit. Once enabled, the checkbox next to the menu action will be checked.</p>
<p>This setting persists across commits. Clear the tool menu's checkbox to disable the action.</p> <h2>BRANCHES</h2>
<p>The <i>Branches</i> tool provides a visual tree to navigate branches. The tree has three main sections: <i>Local Branches</i>, <i>Remote Branches</i> and <i>Tags</i>. Branches are grouped by their name divided by the character <b>/</b>. For example, in a repo with the following list of branches:</p> 
<pre>branch/doe
branch/feature/foo
branch/feature/bar
</pre>
<p>The branches widget will display the following hierarchy:</p> 
<pre>branch
    - doe
    + feature
        - bar
        - foo
</pre>
<p>The current branch is decorated with a star icon. If the current branch has commits ahead or behind the remote then an up or down arrow will be displayed alongside a number showing the number of commits.</p> <h3>Actions</h3>
<p>Various actions are available through the right-click context menu. Different actions are available depending on the selected branch's status.</p> <h3>Checkout</h3>
<p>The checkout action runs git checkout [&lt;branchname&gt;] &lt;https://git-scm.com/docs/git-checkout&gt;.</p> <h3>Merge into current branch</h3>
<p>The merge action runs git merge --no-commit [&lt;branchname&gt;] &lt;https://git-scm.com/docs/git-merge&gt;.</p> <h3>Pull</h3>
<p>The pull action runs git pull --no-ff [&lt;remote&gt;] [&lt;branchname&gt;] &lt;https://git-scm.com/docs/git-pull&gt;.</p> <h3>Push</h3>
<p>The push action runs git push [&lt;remote&gt;] [&lt;branchname&gt;] &lt;https://git-scm.com/docs/git-push&gt;.</p> <h3>Rename Branch</h3>
<p>The rename branch action runs git branch -M [&lt;branchname&gt;] &lt;https://git-scm.com/docs/git-push&gt;.</p> <h3>Delete Branch</h3>
<p>The delete branch branch action runs git branch -D [&lt;branchname&gt;] &lt;https://git-scm.com/docs/git-branch&gt;.</p> <h3>Delete Remote Branch</h3>
<p>The remote branch action runs git push --delete [&lt;remote&gt;] [&lt;branchname&gt;] &lt;https://git-scm.com/docs/git-push&gt;.</p> <h2>APPLY PATCHES</h2>
<p>Use the <b>File &gt; Apply Patches</b> menu item to begin applying patches.</p>
<p>Dragging and dropping patches onto the <i>git cola</i> interface adds the patches to the list of patches to apply using git am &lt;https://git-scm.com/docs/git-am&gt;.</p>
<p>You can drag either a set of patches or a directory containing patches. Patches can be sorted using in the interface and are applied in the same order as is listed in the list.</p>
<p>When a directory is dropped <i>git cola</i> walks the directory tree in search of patches. <i>git cola</i> sorts the list of patches after they have all been found. This allows you to control the order in which patches are applied by placing patch sets into alphanumerically-sorted directories.</p> <h2>STASH</h2>
<p>Use the <b>git cola stash</b> sub-command or the <b>Actions &gt; Stash...</b> menu action to open the <i>Stash</i> tool.</p>
<p>Stashing is a quick way of removing changes from your worktree so that you can restore the changes later. You can learn about the use cases for stashes in the git stash documentation &lt;https://git-scm.com/docs/git-stash#_description&gt;.</p>
<p>The list on the left displays all of your saved stashes.</p>
<p>Selecting a stash from the list allows you to <i>Rename</i>, <i>Apply</i>, <i>Pop</i>, or <i>Drop</i> the content from the selected stash.</p>
<p>The <i>Save</i> button saves uncommitted content from your worktree to a new stash.</p>
<p>The content to stash is controlled by the <i>Keep Index</i> and <i>Save Index</i> options. By default, all uncommitted changes, including staged content, will be saved to the stash and removed from your working copy.</p> <h3>Options</h3> <ul> <li><i>Keep Index</i>: Stash everything that has not been staged. Only content in the <i>Modified</i> state will be saved to the stash. Staged content will not be stashed.</li> <li><i>Save Index</i>: Only stash the content that has been staged. Only content in the <i>Staged</i> state will be saved to the stash. Modified content will not be stashed.</li>
</ul><h2>WORKFLOW FAQ</h2> <dl> 
<dt>•</dt> 
<dd>How do I stash some but not all modified files / lines? <p>There are two ways of stashing a subset of changes.</p> <p>You can either <i>Stage</i> the content you want to keep un-stashed, or you can <i>Stage</i> the content that you want to stash away.</p> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>Method 1: Stage the content that you want to keep.</b> <p>This method is analogous to the <b>git stash --keep-index</b> option.</p> </dd>
</dl> <dl> 
<dt>1.</dt> 
<dd>Stage the content that you want to keep using the <i>Diff</i> and <i>Status</i> tools.</dd> 
<dt>2.</dt> 
<dd>Launch the <i>Stash</i> tool.</dd> 
<dt>3.</dt> 
<dd>Enable the <i>Keep Index</i> option and <i>Save</i> the stash.</dd>
</dl>
<p>Modified changes will be stashed away. Staged changes will remain in your worktree.</p>
<dl> 
<dt>•</dt> 
<dd><b>Method 2: Stage the content that you want to stash.</b> <p>This workflow is unique to Git Cola. There is currently no equivalent Git builtin command for stashing the staging area.</p> </dd>
</dl> <dl> 
<dt>1.</dt> 
<dd>Stage the content that you want to stash using the <i>Diff</i> and <i>Status</i> tools.</dd> 
<dt>2.</dt> 
<dd>Launch the <i>Stash</i> tool.</dd> 
<dt>3.</dt> 
<dd>Enable the <i>Stash Index`</i> option and <i>Save</i> the stash.</dd>
</dl>
<p>Staged changes will be stashed away. Modified changes will remain in your worktree.</p>
<h2>CUSTOM WINDOW SETTINGS</h2>
<p><i>git cola</i> remembers modifications to the layout and arrangement of tools within the <i>git cola</i> interface. Changes are saved and restored at application shutdown/startup.</p>
<p><i>git cola</i> can be configured to not save custom layouts by disabling the <i>Save Window Settings</i> option in the <i>git cola</i> preferences.</p>
<p>You can save your current layout configuration to <b>*.layout</b> files using the <b>View &gt; Layouts &gt; Save Layout</b> menu action.</p>
<p>You can load arbitrary layout files using the <b>View &gt; Layouts &gt; Load Layout</b> menu action.</p>
<p>By default, layouts are saved to the <b>~/.config/git-cola/layouts</b> directory. Layouts saved to this directory will appear in the <b>View &gt; Layouts</b> menu for quick loading and switching of layouts.</p> <h2>DARK MODE AND WINDOW MANAGER THEMES</h2>
<p>Git Cola contains a <b>default</b> theme which follows the current Qt style and a handful of built-in color themes. See cola.theme for more details.</p>
<p>To use icons appropriate for a dark application theme, configure <b>git config --global cola.icontheme dark</b> to use the dark icon theme. See cola.icontheme for more details.</p>
<p>On macOS, using the <b>default</b> theme will automatically inherit &quot;Dark Mode&quot; color themes when configured via System Preferences. You will need to configure the dark icon theme as noted above when dark mode is enabled.</p>
<p>On Linux, you may want Qt to follow the Window manager theme by configuring it to do so using the <b>qt5ct</b> Qt5 configuration tool. Install <b>qt5ct</b> on Debian/Ubuntu systems to make this work.:</p> 
<pre>sudo apt install qt5ct
</pre>
<p>Once installed, update your <i>~/.bash_profile</i> to activate <b>qt5ct</b>:</p> 
<pre># Use the style configured using the qt5ct tool
export QT_QPA_PLATFORMTHEME=qt5ct
</pre>
<p>This only work with the <i>default</i> theme. The other themes replace the color palette with theme-specific colors.</p>
<p>Some systems may require that you override <i>QT_STYLE_OVERRIDE</i> in order to use a dark theme or to better interact with the Desktop environment. Some systems provide a theme that you can install:</p> 
<pre>sudo apt-get install adwaita-qt
</pre>
<p>You can activate the theme using the following environment variable:</p> 
<pre># Override the default theme to adwaita-dark
export QT_STYLE_OVERRIDE=adwaita-dark
</pre>
<p><i>QT_STYLE_OVERRIDE</i> may already be set in your Desktop Environment, so check that variable for reference if you get unexpected hangs when launching <i>git-cola</i> or when the default theme does not follow the desktop's theme on Linux.</p>
<p>If you don't want to set this variable globally then you can set it when launching cola from the command-line:</p> 
<pre>QT_STYLE_OVERRIDE=adwaita-dark git cola
</pre>
<p>The following is a user-contributed custom <i>git-cola.desktop</i> file that can be used to launch Git Cola with these settings preset for you:</p> 
<pre>[Desktop Entry]
Name=Git Cola (dark)
Comment=The highly caffeinated Git GUI
TryExec=git-cola
Exec=env QT_STYLE_OVERRIDE=adwaita-dark git-cola --prompt --icon-theme dark
Icon=git-cola
StartupNotify=true
Terminal=false
Type=Application
Categories=Development;RevisionControl;
X-KDE-SubstituteUID=false
</pre>
<p>You may also want to customize the diff colors when using a dark theme:</p> 
<pre>git config --global cola.color.add 86c19f
git config --global cola.color.remove c07067
</pre>
<p>Please see #760 &lt;https://github.com/git-cola/git-cola/issues/760&gt; for more details.</p> <h3>Custom Themes</h3>
<p>To create your own custom theme for Git Cola just create a QSS file and put it in <b>~/.config/themes/</b>. You can add as many files as you want. Each file will become an option in <b>Menu &gt; File &gt; Preferences &gt; Appearance &gt; GUI theme</b>.</p>
<p>Some examples can be found here Qt Style Sheets Examples &lt;https://doc.qt.io/qt-5/stylesheet-examples.html&gt;.</p> <h2>CONFIGURATION VARIABLES</h2>
<p>These variables can be set using <i>git config</i> or from the settings.</p> <h3>cola.aspell.enabled</h3>
<p>Set to <i>true</i> to enable support for <b>aspell</b> spellcheck dictionaries. When <i>false</i>, spellcheck dictionaries are read from <b>/usr/share/dict/words</b> by default. When <i>true</i> Git Cola will run <b>aspell dump master --lang=$lang</b> for each of the installed languages to gather words. Defaults to <i>false</i>.</p> <h3>cola.aspell.lang</h3>
<p>Configure the language names that are queried using <b>aspell</b>. For example, <b>git config --global --add cola.aspell.lang en_US</b> will make it so that only the <b>en_US</b> language is used.</p>
<p>This is a multi-valued configuration value. <b>git config --global --add cola.aspell.lang $lang</b> can be run once for each language to specify multiple languages to use.</p>
<p>When unset, all of the two-letter language names from the output of <b>aspell dicts</b> will be used.</p> <h3>cola.autodetectproxy</h3>
<p>Set to <i>false</i> to disable auto-configuration of HTTP proxy settings based on the configured Gnome and KDE Desktop Environment proxy settings. The core Git <i>http.proxy</i> configuration overrides this value. Defaults to <i>true</i>.</p> <h3>cola.autocompletepaths</h3>
<p>Set to <i>false</i> to disable auto-completion of filenames in completion widgets. This can speed up operations when working in large repositories. Defaults to <i>true</i>.</p> <h3>cola.autoloadCommitTemplate</h3>
<p>Set to <i>true</i> to automatically load the commit template in the commit message editor If the commit.template variable has not been configured, raise the corresponding error. Defaults to <i>false</i>.</p> <h3>cola.blameviewer</h3>
<p>The command used to blame files. Defaults to <i>git gui blame</i>.</p> <h3>cola.blockcursor</h3>
<p>Whether to use a &quot;block&quot; cursor in diff editors. The block cursor is easier to see compared to a line cursor. Set to <i>false</i> to use a thin &quot;line&quot; cursor. Defaults to <i>true</i>.</p> <h3>cola.boldfonts</h3>
<p>Use bold fonts throughout the entire interface to increase usability on small screens. Defaults to <i>false</i>.</p> <h3>cola.boldheaders</h3>
<p>Whether to use bold headers on a dark background instead of italics in the Status tool. Defaults to <i>false</i>.</p> <h3>cola.browserdockable</h3>
<p>Whether to create a dock widget with the <i>Browser</i> tool. Defaults to <i>false</i> to speedup startup time.</p> <h3>cola.checkconflicts</h3>
<p>Inspect unmerged files for conflict markers before staging them. This feature helps prevent accidental staging of unresolved merge conflicts. Defaults to <i>true</i>.</p> <h3>cola.defaultrepo</h3>
<p><i>git cola</i>, when run outside of a Git repository, prompts the user for a repository. Set <i>cola.defaultrepo</i> to the path of a Git repository to make <i>git cola</i> attempt to use that repository before falling back to prompting the user for a repository.</p> <h3>cola.dictionary</h3>
<p>Specifies additional dictionaries for <i>git cola</i> to use in its spell checker. This should be configured to the path of a newline-separated list of words. <b>*.dic</b> dictionary files used by <b>hunspell</b> are also supported.</p>
<p>By default, <i>git cola</i> searches for <i>dict/words</i> and <i>dict/propernames</i> dictionary files in <i>~/.local/share</i> and <i>$XDG_DATA_DIRS</i>.</p>
<p>If <i>$XDG_DATA_DIRS</i> is undefined or set to an empty value then <i>/usr/local/share</i> and <i>/usr/share</i> are searched for dictionary files.</p>
<p>Dictionary files are newline-separated and contain one word per line. Dictionary files must be UTF-8 encoded.</p>
<p>If you have multiple dictionaries that you would like <i>git cola</i> to use then you can specify multiple dictionaries using <b>git config --global --add</b>. <b>cola.dictionary</b> is a configuration value that can contain multiple values.</p> 
<pre>git config --global --add cola.dictionary /path/to/dictionary1
git config --global --add cola.dictionary /path/to/dictionary2
</pre>
<p>Users on Debian-based systems can install additional <b>hunspell</b> dictionary files to make them available in <b>/usr/share/hunspell/*.dic</b>. For example, to install the Spanish dictionary, run:</p> 
<pre>sudo apt install hunspell-es
</pre>
<h3>cola.enablepopups</h3>
<p>Actions such as &quot;Fetch&quot;, &quot;Push&quot;, &quot;Pull&quot;, &quot;Sync&quot; and &quot;Sync Out&quot; display desktop notifications on Linux when either the <i>notify2</i> or <i>notifypy</i> modules are installed. The message are logged to the Console otherwise.</p>
<p>Messages are displayed using popup dialogs when <b>cola.enablepopups</b> is set to <b>true</b>. Defaults to <i>false</i>.</p> <h3>cola.expandtab</h3>
<p>Expand tabs into spaces in the commit message editor. When set to <i>true</i>, <i>git cola</i> will insert a configurable number of spaces when tab is pressed. The number of spaces is determined by <i>cola.tabwidth</i>. Defaults to <i>false</i>.</p> <h3>cola.gravatar</h3>
<p>Use the <i>gravatar.com</i> service to lookup icons for author emails. Gravatar icons work by sending an MD5 hash of an author's email to <i>gravatar.com</i> when requesting an icon. Warning: this feature can leak information. Network requests to <i>gravatar.com</i> are disabled when set to <i>false</i>. Defaults to <i>true</i>.</p> <h3>cola.fileattributes</h3>
<p>Enables per-file gitattributes encoding and binary file support. This tells <i>git cola</i> to honor the configured encoding when displaying and applying diffs.</p>
<p>A <i>.gitattributes</i> file can set the <b>binary</b> attribute in order to force specific untracked paths to be treated as binary files when diffing. Binary files are displayed using a hex-dump display.</p> 
<pre># Treat *.exr files as binary files.
*.exr binary
</pre>
<h3>cola.fixupcommitcount</h3>
<p>The number of commits to display in the &quot;Fixup Previous Commit&quot; menu in the commit message editor. Defaults to <i>10</i>.</p> <h3>cola.fontdiff</h3>
<p>Specifies the font to use for <i>git cola</i>'s diff display.</p> <h3>cola.fontsize</h3>
<p>Specifies the font size that is used for the Status, Submodules, Branches, Recent, and Favorites widgets.</p> <h3>cola.hidpi</h3>
<p>Specifies the High DPI displays scale factor. Set <i>0</i> to automatically scaled. Setting value between 0 and 1 is undefined. This option requires at least Qt 5.6 to work. See Qt QT_SCALE_FACTOR documentation &lt;https://doc.qt.io/qt-5/highdpi.html&gt; for more information.</p> <h3>cola.icontheme</h3>
<p>Specifies the icon themes to use throughout <i>git cola</i>. The theme specified must be the name of the subdirectory containing the icons, which in turn must be placed in the inside the main &quot;icons&quot; directory in <i>git cola</i>'s installation prefix.</p>
<p>If unset, or set either &quot;light&quot; or &quot;default&quot;, then the default style will be used. If set to &quot;dark&quot; then the built-in &quot;dark&quot; icon theme, which is suitable for a dark window manager theme, will be used.</p>
<p>If set to an absolute directory path then icons in that directory will be used. This value can be set to multiple values using, <b>git config --add cola.icontheme $theme</b>.</p>
<p>This setting can be overridden by the <i>GIT_COLA_ICON_THEME</i> environment variable, which can specify multiple themes using a colon-separated value.</p>
<p>The icon theme can also be specified by passing <b>--icon-theme=&lt;theme&gt;</b> on the command line, once for each icon theme, in the order that they should be searched. This can be used to override a subset of the icons, and fallback to the built-in icons for the remainder.</p> <h3>cola.imagediff.[extension]</h3>
<p>Enable image diffs for the specified file extension. For example, configuring <i>git config --global cola.imagediff.svg false</i> will disable use of the visual image diff for <i>.svg</i> files in all repos until is is explicitly toggled on. Defaults to <i>true</i>.</p> <h3>cola.inotify</h3>
<p>Set to <i>false</i> to disable file system change monitoring. Defaults to <i>true</i>, but also requires either Linux with inotify support or Windows with <i>pywin32</i> installed for file system change monitoring to actually function.</p> <h3>cola.inotifydelay</h3>
<p>How long to wait, in milliseconds, between file system change notifications. Defaults to <i>888</i>.</p> <h3>cola.refreshonfocus</h3>
<p>Set to <i>true</i> to automatically refresh when <i>git cola</i> gains focus. Defaults to <i>false</i> because this can cause a pause whenever switching to <i>git cola</i> from another application.</p> <h3>cola.linebreak</h3>
<p>Whether to automatically break long lines while editing commit messages. Defaults to <i>true</i>. This setting is configured using the <i>Preferences</i> dialog, but it can be toggled for one-off usage using the commit message editor's options sub-menu.</p> <h3>cola.loadcommitmsgcount</h3>
<p>The number of commits to display in the &quot;Load Previous Commit Message&quot; menu in the commit message editor. Defaults to <i>10</i>.</p> <h3>cola.logdate</h3>
<p>Set the default date-time mode for the DAG display. This value is passed to <i>git log --date=&lt;format&gt;</i>. See git log(1) &lt;https://git-scm.com/docs/git-log#Documentation/git-log.txt---dateltformatgt&gt; for more details.</p> <h3>cola.maxrecent</h3>
<p><i>git cola</i> caps the number of recent repositories to avoid cluttering the start and recent repositories menu. The maximum number of repositories to remember is controlled by <i>cola.maxrecent</i> and defaults to <i>8</i>.</p> <h3>cola.mousezoom</h3>
<p>Controls whether zooming text using Ctrl + MouseWheel scroll is enabled. Set to <b>false</b> to disable scrolling with the mouse wheel. Defaults to <b>true</b>.</p> <h3>cola.notifyonpush</h3>
<p>Enable desktop notifications when commits are pushed using the &quot;Push&quot; dialog. Set to <b>true</b> to enable desktop notifications. Defaults to <b>false</b>.</p> <h3>cola.dragencoding</h3>
<p><i>git cola</i> encodes paths dragged from its widgets into <i>utf-16</i> when adding them to the drag-and-drop mime data (specifically, the <i>text/x-moz-url</i> entry). <i>utf-16</i> is used to make <i>gnome-terminal</i> see the right paths, but other terminals may expect a different encoding. If you are using a terminal that expects a modern encoding, e.g. <i>terminator</i>, then set this value to <i>utf-8</i>.</p> <h3>cola.readsize</h3>
<p><i>git cola</i> avoids reading large binary untracked files. The maximum size to read is controlled by <i>cola.readsize</i> and defaults to <i>2048</i>.</p> <h3>cola.resizebrowsercolumns</h3>
<p><i>git cola</i> will automatically resize the file browser columns as folders are expanded/collapsed when <b>cola.resizebrowsercolumns</b> is set to <i>true</i>. Defaults to <i>false</i>.</p> <h3>cola.patchesdirectory</h3>
<p>The default directory to use when exporting patches. Relative paths are treated as being relative to the current repository. Absolute paths are used as-is. Defaults to <i>patches</i>.</p> <h3>cola.safemode</h3>
<p>The &quot;Stage&quot; button in the <i>git cola</i> Actions panel stages all files when it is activated and no files are selected. This can be problematic if it is accidentally triggered after carefully preparing the index with staged changes. &quot;Safe Mode&quot; is enabled by setting <i>cola.safemode</i> to <i>true</i>. When enabled, <i>git cola</i> will do nothing when &quot;Stage&quot; is activated without a selection. Defaults to <i>false</i>.</p> <h3>cola.savewindowsettings</h3>
<p><i>git cola</i> will remember its window settings when set to <i>true</i>. Window settings and X11 sessions are saved in <i>$HOME/.config/git-cola</i>.</p> <h3>cola.showpath</h3>
<p><i>git cola</i> displays the absolute path of the repository in the window title. This can be disabled by setting <i>cola.showpath</i> to <i>false</i>. Defaults to <i>true</i>.</p> <h3>cola.signcommits</h3>
<p><i>git cola</i> will sign commits by default when set <i>true</i>. Defaults to <i>false</i>. See the section below on setting up GPG for more details.</p> <h3>cola.startupmode</h3>
<p>Control how the list of repositories is displayed in the startup dialog. Set to <i>list</i> to view the list of repositories as a list, or <i>folder</i> to view the list of repositories as a collection of folder icons. Defaults to <i>list</i>.</p> <h3>cola.statusindent</h3>
<p>Set to <i>true</i> to indent files in the Status widget. Files in the <i>Staged</i>, <i>Modified</i>, etc. categories will be grouped in a tree-like structure. Defaults to <i>false</i>.</p> <h3>cola.statusshowtotals</h3>
<p>Set to <i>true</i> to display files counts in the Status widget's category titles. Defaults to <i>false</i>.</p> <h3>cola.sync</h3>
<p>Set to <i>false</i> to disable calling <i>os.fdatasync()</i> / <i>os.fdata()</i> when saving settings. Defaults to <i>true</i>, which means that these functions are called when windows are closed and their settings are saved.</p> <h3>cola.tabwidth</h3>
<p>The number of columns occupied by a tab character. Defaults to 8.</p> <h3>cola.terminal</h3>
<p>The command to use when launching commands within a graphical terminal.</p>
<p><i>cola.terminal</i> defaults to <i>xterm -e</i> when unset. e.g. when opening a shell, <i>git cola</i> will run <i>xterm -e $SHELL</i>.</p>
<p><i>git cola</i> has built-in support for <i>xterm</i>, <i>gnome-terminal</i>, <i>konsole</i>. If either <i>gnome-terminal</i>, <i>xfce4-terminal</i>, or <i>konsole</i> are installed then they will be preferred over <i>xterm</i> when <i>cola.terminal</i> is unset.</p>
<p>The table below shows the built-in values that are used for the respective terminal. You can force the use of a specific terminal by configuring cola accordingly.</p> <h3>cola.terminalshellquote</h3>
<p>Some terminal require that the command string get passed as a string. For example, <b>xfce4-terminal -e &quot;git difftool&quot;</b> requires shell quoting, whereas <b>gnome-terminal -- git difftool</b> does not.</p>
<p>You should not need to set this variable for the built-in terminals cola knows about -- it will behave correctly without configuration. For example, when not configured, cola already knows that xfce4-terminal requires shell quoting.</p>
<p>This configuration variable is for custom terminals outside of the builtin set. The table below shows the builtin configuration.</p> 
<pre>Terminal            cola.terminal           cola.terminalshellquote
--------            -------------           -----------------------
gnome-terminal      &quot;gnome-terminal --&quot;     false
konsole             &quot;konsole -e&quot;            false
xfce4-terminal      &quot;xfce4-terminal -e&quot;     true
xterm               &quot;xterm -e&quot;              false
</pre>
<h3>cola.textwidth</h3>
<p>The number of columns used for line wrapping. Tabs are counted according to <i>cola.tabwidth</i>.</p> <h3>cola.theme</h3>
<p>Specifies the GUI theme to use throughout <i>git cola</i>. The theme specified must be one of the following values:</p> <ul> <li><i>default</i> – default Qt theme, may appear different on various systems</li> <li><i>flat-dark-blue</i></li> <li><i>flat-dark-green</i></li> <li><i>flat-dark-grey</i></li> <li><i>flat-dark-red</i></li> <li><i>flat-light-blue</i></li> <li><i>flat-light-green</i></li> <li><i>flat-light-grey</i></li> <li><i>flat-light-red</i></li>
</ul>
<pre>git config --global cola.theme flat-dark-blue
</pre>
<p>If unset, or set to an invalid value, then the default style will be used. The <i>default</i> theme is generated by Qt internal engine and should look native but may look noticeably different on different platforms. The flat themes on the other hand should look similar (but not identical) on various systems.</p>
<p>The GUI theme can also be specified by passing <b>--theme=&lt;name&gt;</b> on the command line.</p> <h3>cola.turbo</h3>
<p>Set to <i>true</i> to enable &quot;turbo&quot; mode. &quot;Turbo&quot; mode disables some features that can slow things down when operating on huge repositories. &quot;Turbo&quot; mode will skip loading Git commit messages, author details, status information, and commit date details in the <i>File Browser</i> tool. Defaults to <i>false</i>.</p> <h3>cola.color.text</h3>
<p>The default diff text color, in hexadecimal #RRGGBB notation. Defaults to &quot;#030303&quot;:</p> 
<pre>git config cola.color.text '#030303'
</pre>
<h3>cola.color.add</h3>
<p>The default diff &quot;add&quot; background color, in hexadecimal #RRGGBB notation. Defaults to &quot;#d2ffe4&quot;:</p> 
<pre>git config cola.color.add '#d2ffe4'
</pre>
<h3>cola.color.remove</h3>
<p>The default diff &quot;remove&quot; background color, in hexadecimal #RRGGBB notation. Defaults to &quot;#fee0e4&quot;:</p> 
<pre>git config cola.color.remove '#fee0e4'
</pre>
<h3>cola.color.header</h3>
<p>The default diff header text color, in hexadecimal #RRGGBB notation. Defaults to &quot;#bbbbbb&quot;:</p> 
<pre>git config cola.color.header '#bbbbbb'
</pre>
<h3>cola.updateindex</h3>
<p>Git's index is refreshed during application startup. You can disable this behavior by configuring <b>cola.updateindex</b> to <b>false</b>. This is useful in some scenarios such as when accessing Git repositories over a Samba share. If you have this enabled then you can use the <b>ctrl-r</b> &quot;Refresh&quot; action to force the index to be refreshed instead. Defaults to <b>true</b>.</p> <h3>cola.verbosity</h3>
<p>Increase the verbosity of the Console tool by logging <b>git</b> commands with a <b>[git]</b> prefix when set to a value of <b>1</b> or higher. This setting allows users to more easily discover which <b>git</b> commands are being run under the hood. Defaults to <b>0</b>.</p> <h3>commit.cleanup</h3>
<p>Configure whether commit messages should be stripped of whitespace and comments.</p>
<p>Valid values are <b>strip</b>, <b>whitespace</b>, <b>verbatim</b>, <b>scissors</b> or <b>default</b>.</p>
<p>The <b>default</b> mode uses the <b>whitespace</b> mode when committing through Git Cola and the <b>strip</b> mode when committing using the <b>git commit</b> command-line.</p> <ul> <li><b>strip</b> - Strip leading and trailing empty lines, trailing whitespace, commentary and collapse consecutive empty lines.</li> <li><b>whitespace</b> - Same as strip except <b># commentary</b> is not removed. This is the <b>default</b> behavior when committing through <i>Git Cola</i>.</li> <li><b>verbatim</b> - Do not change the message at all.</li> <li><b>scissors</b> - Same as whitespace except that everything from (and including) the line found below is truncated, if the message is to be edited. &quot;#&quot; can be customized with <b>core.commentChar</b>:</li>
</ul> 
<pre># ------------------------ &gt;8 ------------------------
Scissor-lines and all following lines are removed.
</pre>
<p>Changing the mode to <b>whitespace</b> can be useful when you always want to keep lines that begin with comment character <b>#</b> in your log message, even when committing using the command-line <b>git commit</b>.</p>
<p>On the contrary, if you always want to always strip comments, even when committing through Git Cola, then configure <b>commit.cleanup</b> to <b>strip</b>.</p>
<p>Please see the git commit cleanup mode documentation &lt;https://git-scm.com/docs/git-commit#Documentation/git-commit.txt---cleanupltmodegt&gt; for more details.</p> <h3>core.commentChar</h3>
<p>Commit messages can contain comments that start with this character. Defaults to <b>#</b>.</p>
<p>Please see the git config documentation &lt;https://git-scm.com/docs/git-config#Documentation/git-config.txt-corecommentChar&gt; for more details.</p> <h3>core.hooksPath</h3>
<p>Hooks are programs you can place in a hooks directory to trigger actions at certain points in git’s execution. Hooks that don’t have the executable bit set are ignored.</p>
<p>By default the hooks directory is <b>$GIT_DIR/hooks</b>, but that can be changed via the <b>core.hooksPath</b> configuration variable</p>
<p>The <b>cola-prepare-commit-msg</b> hook functionality and Cola's Git LFS detection honors this configuration.</p>
<p>Please see the git hooks documentation &lt;https://git-scm.com/docs/githooks&gt; for more details.</p> <h3>gui.diffcontext</h3>
<p>The number of diff context lines to display.</p> <h3>gui.displayuntracked</h3>
<p><i>git cola</i> avoids showing untracked files when set to <i>false</i>.</p> <h3>gui.editor</h3>
<p>The default text editor to use is defined in <i>gui.editor</i>. The config variable overrides the VISUAL environment variable. Defaults to <i>gvim -f -p</i>.</p> <h3>gui.historybrowser</h3>
<p>The history browser to use when visualizing history. Defaults to <i>gitk</i>.</p> <h3>diff.tool</h3>
<p>The default diff tool to use.</p> <h3>merge.tool</h3>
<p>The default merge tool to use.</p> <h3>user.email</h3>
<p>Your email address to be recorded in any newly created commits. Can be overridden by the 'GIT_AUTHOR_EMAIL', 'GIT_COMMITTER_EMAIL', and 'EMAIL' environment variables.</p> <h3>user.name</h3>
<p>Your full name to be recorded in any newly created commits. Can be overridden by the 'GIT_AUTHOR_NAME' and 'GIT_COMMITTER_NAME' environment variables.</p> <h2>ENVIRONMENT VARIABLES</h2> <h3>GIT_ASKPASS</h3>
<p>Specify the OpenSSH <i>askpass</i> program to use when prompting for credentials. This environment variable has the highest priority when specifying an <i>askpass</i> program.</p>
<p>The <b>SSH_ASKPASS</b> environment variable is considered alongside <b>GIT_ASKPASS</b> nd has the 2nd-highest priority.</p>
<p>See Git's askpass documentation &lt;https://git-scm.com/docs/gitcredentials.html#_requesting_credentials&gt; for more details.</p>
<p>Debian users can either <b>sudo apt install ssh-askpass-gnome</b> or <b>sudo apt install ksshaskpass</b> to install a suitable askpass credential helper. When installed, these programs will be used by default when the environment variables have not been set.</p>
<p>If no <i>askpass</i> program can be found then cola's builtin <i>ssh-askpass</i> program will by used, but using an external program is highly encouraged.</p> <h3>GIT_COLA_ICON_THEME</h3>
<p>When set in the environment, <i>GIT_COLA_ICON_THEME</i> overrides the theme specified in the <i>cola.icontheme</i> configuration. Read cola.icontheme for more details.</p> <h3>GIT_COLA_SCALE</h3>
<p><b>Important:</b></p> <p><i>GIT_COLA_SCALE</i> should not be used with newer versions of Qt.</p><p>Set <i>QT_AUTO_SCREEN_SCALE_FACTOR</i> to <i>1</i> and Qt will automatically scale the interface to the correct size based on the display DPI. This option is also available by setting <i>cola.hidpi</i> configuration.</p>
<p>See the Qt High DPI documentation &lt;https://doc.qt.io/qt-5/highdpi.html&gt; for more details.</p>
<p><i>git cola</i> can be made to scale its interface for HiDPI displays. When defined, <i>git cola</i> will scale icons, radio buttons, and checkboxes according to the scale factor. The default value is <i>1</i>. A good value is <i>2</i> for high-resolution displays.</p>
<p>Fonts are not scaled, as their size can already be set in the settings.</p> <h3>GIT_COLA_TRACE</h3>
<p>When defined, <i>git cola</i> logs <i>git</i> commands to stdout. When set to <i>full</i>, <i>git cola</i> also logs the exit status and output. When set to <i>trace</i>, <i>git cola</i> logs to the <i>Console</i> widget.</p> <h3>VISUAL</h3>
<p>Specifies the default editor to use. This is ignored when the <i>gui.editor</i> configuration variable is defined.</p> <h2>LANGUAGE SETTINGS</h2>
<p><i>git cola</i> automatically detects your language and presents some translations when available. This may not be desired, or you may want <i>git cola</i> to use a specific language.</p>
<p>You can make <i>git cola</i> use an alternative language by creating a <i>~/.config/git-cola/language</i> file containing the standard two-letter gettext language code, e.g. &quot;en&quot;, &quot;de&quot;, &quot;ja&quot;, &quot;zh&quot;, etc.:</p> 
<pre>mkdir -p ~/.config/git-cola &amp;&amp;
echo en &gt;~/.config/git-cola/language
</pre>
<p>Alternatively you may also use LANGUAGE environmental variable to temporarily change <i>git cola</i>'s language just like any other gettext-based program. For example to temporarily change <i>git cola</i>'s language to English:</p> 
<pre>LANGUAGE=en git cola
</pre>
<p>To make <i>git cola</i> use the zh_TW translation with zh_HK, zh, and en as a fallback.:</p> 
<pre>LANGUAGE=zh_TW:zh_HK:zh:en git cola
</pre>
<h2>CUSTOM GUI ACTIONS</h2>
<p><i>git cola</i> allows you to define custom GUI actions by setting <i>git config</i> variables. The &quot;name&quot; of the command appears in the &quot;Actions&quot; menu.</p> <h3>guitool.&lt;name&gt;.cmd</h3>
<p>Specifies the shell command line to execute when the corresponding item of the Tools menu is invoked. This option is mandatory for every tool. The command is executed from the root of the working directory, and in the environment it receives the name of the tool as GIT_GUITOOL, the name of the currently selected file as FILENAME, and the name of the current branch as CUR_BRANCH (if the head is detached, CUR_BRANCH is empty).</p>
<p>If <b>&lt;name&gt;</b> contains slashes (<b>/</b>) then the leading part of the name, up until the final slash, is treated like a path of sub-menus under which the actions will be created.</p>
<p>For example, configuring <b>guitool.Commands/Util/echo.cmd</b> creates a <b>Commands</b> menu inside the top-level <b>Actions</b> menu, a <b>Util</b> menu inside the <b>Commands</b> menu and an <b>echo</b> action inside the <b>Commands</b> sub-menu.</p> <h3>guitool.&lt;name&gt;.background</h3>
<p>Run the command in the background (similar to editing and difftool actions). This avoids blocking the GUI. Setting <i>background</i> to <i>true</i> implies <i>noconsole</i> and <i>norescan</i>.</p> <h3>guitool.&lt;name&gt;.needsfile</h3>
<p>Run the tool only if a diff is selected in the GUI. It guarantees that FILENAME is not empty.</p> <h3>guitool.&lt;name&gt;.noconsole</h3>
<p>Run the command silently, without creating a window to display its output.</p> <h3>guitool.&lt;name&gt;.norescan</h3>
<p>Don’t rescan the working directory for changes after the tool finishes execution.</p> <h3>guitool.&lt;name&gt;.confirm</h3>
<p>Show a confirmation dialog before actually running the tool.</p> <h3>guitool.&lt;name&gt;.argprompt</h3>
<p>Request a string argument from the user, and pass it to the tool through the ARGS environment variable. Since requesting an argument implies confirmation, the confirm option has no effect if this is enabled. If the option is set to true, yes, or 1, the dialog uses a built-in generic prompt; otherwise the exact value of the variable is used.</p> <h3>guitool.&lt;name&gt;.revprompt</h3>
<p>Request a single valid revision from the user, and set the REVISION environment variable. In other aspects this option is similar to argprompt, and can be used together with it.</p> <h3>guitool.&lt;name&gt;.revunmerged</h3>
<p>Show only unmerged branches in the revprompt sub-dialog. This is useful for tools similar to merge or rebase, but not for things like checkout or reset.</p> <h3>guitool.&lt;name&gt;.title</h3>
<p>Specifies the title to use for the prompt dialog. Defaults to the tool name.</p> <h3>guitool.&lt;name&gt;.prompt</h3>
<p>Specifies the general prompt string to display at the top of the dialog, before subsections for argprompt and revprompt. The default value includes the actual command.</p> <h3>guitool.&lt;name&gt;.shortcut</h3>
<p>Specifies a keyboard shortcut for the custom tool.</p>
<p>The value must be a valid string understood by the <i>QAction::setShortcut()</i> API. See &lt;https://doc.qt.io/qt-6/qkeysequence.html#toString&gt; for more details about the supported values.</p>
<p>Avoid creating shortcuts that conflict with existing built-in <i>git cola</i> shortcuts. Creating a conflict will result in no action when the shortcut is used.</p> <h2>SETTING UP CREDENTIAL HELPERS</h2>
<p>Git has robust support for automatically handling credentials.</p>
<p>The recommended approach is to use SSH keys and an SSH agent, but any of the core Git Credentials helpers will get used automatically by Git Cola.</p>
<p>See &lt;https://git-scm.com/doc/credential-helpers&gt; for more details.</p> <h2>SETTING UP GPG FOR SIGNED COMMITS</h2>
<p>When creating signed commits, <i>gpg</i> will attempt to read your password from the terminal from which <i>git cola</i> was launched. The way to make this work smoothly is to use a GPG agent so that you can avoid needing to re-enter your password every time you commit.</p>
<p>This also gets you a graphical passphrase prompt instead of getting prompted for your password in the terminal.</p> <h3>Install gpg-agent and friends</h3>
<p>On Mac OS X, you may need to <i>brew install gpg-agent</i> and install the Mac GPG Suite &lt;https://gpgtools.org/macgpg2/&gt;.</p>
<p>On Linux use your package manager to install gnupg2, gnupg-agent and pinentry-qt, e.g.:</p> 
<pre>sudo apt-get install gnupg2 gnupg-agent pinentry-qt
</pre>
<p>On Linux, you should also configure Git so that it uses gpg2 (gnupg2), otherwise you will get errors mentioning, &quot;unable to open /dev/tty&quot;. Set Git's <i>gpg.program</i> to <i>gpg2</i>:</p> 
<pre>git config --global gpg.program gpg2
</pre>
<h3>Configure gpg-agent and a pin-entry program</h3>
<p>On Mac OS X, edit <i>~/.gnupg/gpg.conf</i> to include the line,:</p> 
<pre>use-agent
</pre>
<p>This is typically not needed on Linux, where <i>gpg2</i> is used, as this is the default value when using <i>gpg2</i>.</p>
<p>Next, edit <i>~/.gnupg/gpg-agent.conf</i> to contain a pinentry-program line pointing to the pinentry program for your platform.</p>
<p>The following example <i>~/.gnupg/gpg-agent.conf</i> shows how to use pinentry-gtk-2 on Linux:</p> 
<pre>pinentry-program /usr/bin/pinentry-gtk-2
default-cache-ttl 3600
</pre>
<p>This following example <i>.gnupg/gpg-agent.conf</i> shows how to use MacGPG2's pinentry app on On Mac OS X:</p> 
<pre>pinentry-program /usr/local/MacGPG2/libexec/pinentry-mac.app/Contents/MacOS/pinentry-mac
default-cache-ttl 3600
enable-ssh-support
use-standard-socket
</pre>
<p>Once this has been set up then you will need to reload your gpg-agent config:</p> 
<pre>echo RELOADAGENT | gpg-connect-agent
</pre>
<p>If you see the following output:</p> 
<pre>OK
</pre>
<p>Then the daemon is already running, and you do not need to start it yourself.</p>
<p>If it is not running, eval the output of <b>gpg-agent --daemon</b> in your shell prior to launching <i>git cola</i>.:</p> 
<pre>eval $(gpg-agent --daemon)
git cola
</pre>
<h2>SHELL COMPLETIONS</h2>
<p>Git Cola provides shell completions for zsh and bash. The completion scripts and instructions are included in Git Cola's <i>contrib</i> directory.</p> <ul> <li>Shell completion scripts &lt;https://gitlab.com/git-cola/git-cola/-/tree/main/contrib&gt;</li> <li>Setup instructions &lt;https://gitlab.com/git-cola/git-cola/-/blob/main/contrib/README.md&gt;</li>
</ul><h2>MACOS NOTES</h2>
<p>A <b>git-cola.app</b> bundle can be built using <b>garden macos/app</b>. See the <b>garden.yaml</b> file for more details.</p>
<p>Older versions of the <b>git-cola.app</b> may have caused macOS to launch Git Cola using Rosetta even though Python is arm64 native. This is a macOS / Apple bug.</p>
<p>A stub <b>git-cola-macos</b> binary is now provided in <b>git-cola.app/Contents/MacOS</b> as a workaround to prevent this behavior.</p>
<p>If you launched an older version of the <b>git-cola.app</b> bundle you may have encountered this macOS bug:</p>
<p>&lt;https://apple.stackexchange.com/questions/457171/shell-script-application-bundle-prompts-for-rosetta-installation&gt;</p>
<p>Per the discussion above, you can clear the buggy cache using this command:</p> 
<pre>/usr/libexec/PlistBuddy -c 'Delete :&quot;Architectures for arm64&quot;:com.justroots.git-cola' \
~/Library/Preferences/com.apple.LaunchServices/com.apple.LaunchServices.plist
</pre>
<p>Reboot after running this command and Git Cola should launch natively without Rosetta.</p> <h2>WINDOWS NOTES</h2> <h3>Git Installation</h3>
<p>If Git is installed in a custom location, e.g. not installed in <i>C:/Git</i> or Program Files, then the path to Git must be configured by creating a file in your home directory <i>~/.config/git-cola/git-bindir</i> that points to your git installation, e.g.:</p> 
<pre>C:/Tools/Git/bin
</pre>
<h3>SSH Agents for Key-based Authentication</h3>
<p>You may need to setup ssh-agent in order to use SSH key-based authentication on Windows. It has been reported that starting OpenSSH agent in Windows Services and adding the key using Powershell are necessary in order to get things working.</p>
<p>Please see the following links for more details.</p>
<p>&lt;https://stackoverflow.com/questions/18683092/how-to-run-ssh-add-on-windows&gt;</p> <h3>Samba</h3>
<p>Core Git has issues when operating over a Samba file share. This can lead to <b>.git/index.lock</b> lingering around and preventing <b>git</b> commands from working correctly.</p>
<p>To avoid these issues, operate on repositories from a local filesystem.</p> <h2>FIPS SECURITY MODE</h2>
<p>FIPS Security Mode &lt;https://github.com/python/cpython/issues/53462&gt; is available in newer versions of Python. These include Python 3.9+ and the patched Python 3.6 used by CentOS8/RHEL8 (and possibly others).</p>
<p>Git Cola uses the <b>hashlib.md5</b> function and adheres to the FIPS security mode when available. Git Cola does not use the MD5 value for security purposes. MD5 is used only for the purposes of implementing the <b>cola/gravatar.py</b> Gravatar client.</p> <h2>LINKS</h2> <h3>Git Cola's Git Repository</h3> <ul> <li><i>Primary repository &lt;https://gitlab.com/git-cola/git-cola/&gt;_</i>.</li> <li><i>Mirror repository &lt;https://github.com/git-cola/git-cola/&gt;_</i>.</li>
</ul><h3>Git Cola Homepage</h3>
<p>&lt;https://git-cola.gitlab.io/&gt;</p> <h2>Author</h2>
<p>David Aguilar and contributors</p>
