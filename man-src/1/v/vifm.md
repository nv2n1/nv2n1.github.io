---
title: "vifm(1)"
name: "vifm"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vifm/"
description: "vifm – vi file manager"
---

<p>vifm – vi file manager</p> <h2>SYNOPSIS</h2>
<pre><code>vifm [OPTION]...
vifm [OPTION]... path
vifm [OPTION]... path path</code></pre><h2>DESCRIPTION</h2>
<p>Vifm is an ncurses based file manager with vi like keybindings. If you use vi, vifm gives you complete keyboard control over your files without having to learn a new set of commands.</p> <h2>OPTIONS</h2>
<p>vifm starts in the current directory unless it is given a different directory on the command line or 'vifminfo' option includes &quot;savedirs&quot; (in which case last visited directories are used as defaults).</p>
<dl> 
<dt><b>-</b></dt> 
<dd>Read list of files from standard input stream and compose custom view out of them (see &quot;Custom views&quot; section). Current working directory is used as a base for relative paths.</dd> 
<dt><b>&lt;path&gt;</b></dt> 
<dd>Starts Vifm in the specified path.</dd> 
<dt><b>&lt;path&gt; &lt;path&gt;</b></dt> 
<dd>Starts Vifm in the specified paths.</dd>
</dl>
<p>Specifying two directories triggers split view even when vifm was in single-view mode on finishing previous run. To suppress this behaviour :only command can be put in the vifmrc file.</p>
<p>When only one path argument is found on command-line, the left/top pane is automatically set as the current view.</p>
<p>Paths to files are also allowed in case you want vifm to start with some archive opened.</p>
<dl> 
<dt><b>--select &lt;path&gt;</b></dt> 
<dd>Open parent directory of the given path and select specified file in it.</dd> 
<dt><b>-f</b></dt> 
<dd>Makes vifm instead of opening files write selection to $VIFM/vimfiles and quit.</dd> 
<dt><b>--choose-files &lt;path&gt;|-</b></dt> 
<dd>Sets output file to write selection into on exit instead of opening files. &quot;-&quot; means standard output. Use empty value to disable it.</dd> 
<dt><b>--choose-dir &lt;path&gt;|-</b></dt> 
<dd>Sets output file to write last visited directory into on exit. &quot;-&quot; means standard output. Use empty value to disable it.</dd> 
<dt><b>--delimiter &lt;delimiter&gt;</b></dt> 
<dd>Sets separator for list of file paths written out by vifm. Empty value means null character. Default is new line character.</dd> 
<dt><b>--on-choose &lt;command&gt;</b></dt> 
<dd>Sets command to be executed on selected files instead of opening them. The command may use any of macros described in &quot;Command macros&quot; section below. The command is executed once for whole selection.</dd> 
<dt><b>--plugins-dir &lt;path&gt;</b></dt> 
<dd>Additional plugins directory (can appear multiple times). The last one added has the highest priority.</dd> 
<dt><b>--logging[=&lt;startup log path&gt;]</b></dt> 
<dd>Log some operational details to $XDG_DATA_HOME/vifm/log or $VIFM/log. If the optional startup log path is specified and permissions allow one to open it for writing, then logging of early initialization (before configuration directories are determined) is put there.</dd> 
<dt><b>--server-list</b></dt> 
<dd>List available server names and exit.</dd> 
<dt><b>--server-name &lt;name&gt;</b></dt> 
<dd>Name of target or this instance (sequential numbers are appended on name conflict).</dd> 
<dt><b>--remote</b></dt> 
<dd>Sends the rest of the command line to another instance of vifm, --server-name is treated just like any other argument and should precede --remote on the command line. When there is no server, quits silently. There is no limit on how many arguments can be processed. One can combine --remote with -c &lt;command&gt; or +&lt;command&gt; to execute commands in already running instance of vifm. See also &quot;Client-Server&quot; section below.</dd> 
<dt><b>--remote-expr</b></dt> 
<dd>passes expression to vifm server and prints result. See also &quot;Client-Server&quot; section below.</dd> 
<dt><b>-c &lt;command&gt; or +&lt;command&gt;</b></dt> 
<dd>Run command-line mode &lt;command&gt; on startup. Commands in such arguments are executed in the order they appear in command line. Commands with spaces or special symbols must be enclosed in double or single quotes or all special symbols should be escaped (the exact syntax strongly depends on shell). &quot;+&quot; argument is equivalent to &quot;$&quot; and thus picks last item of of the view.</dd> 
<dt><b>--help, -h</b></dt> 
<dd>Show a brief command summary and exit vifm.</dd> 
<dt><b>--version, -v</b></dt> 
<dd>Show version information and quit.</dd> 
<dt><b>--no-configs</b></dt> 
<dd>Skip reading vifmrc and vifminfo.  </dd>
</dl>
<p>See &quot;Startup&quot; section below for the explanations on $VIFM. <br/>
</p> <h2>General keys</h2>
<dl> 
<dt><b>Ctrl-C or Escape</b></dt> 
<dd>cancel most operations (see &quot;Cancellation&quot; section below), clear all selected files. In addition to that Escape also aborts waiting for more input when the current input is insufficient for determining the shortcut.</dd> 
<dt><b>Ctrl-L</b></dt> 
<dd>clear and redraw the screen. Can also reload file list in appropriate modes (like normal and visual).</dd>
</dl> <h2>Basic Movement</h2>
<p>The basic vi key bindings are used to move through the files and pop-up windows.</p>
<dl> 
<dt><b>k, gk, or Ctrl-P</b></dt> 
<dd>move cursor up one line.</dd> 
<dt><b>j, gj or Ctrl-N</b></dt> 
<dd>move cursor down one line.</dd> 
<dt><b>h</b></dt> 
<dd>when 'lsview' is off move up one directory (moves to parent directory node in tree view), otherwise move left one file.</dd> 
<dt><b>l</b></dt> 
<dd>when 'lsview' is off move into a directory or launch a file, otherwise move right one file. See &quot;Selection&quot; section below.</dd> 
<dt><b>gg</b></dt> 
<dd>move to the first line of the file list.</dd> 
<dt><b>G</b></dt> 
<dd>move to the last line in the file list.</dd> 
<dt><b>gh</b></dt> 
<dd>go up one directory regardless of view representation (regular, ls-like). Also can be used to leave custom views including tree view.</dd> 
<dt><b>gl or Enter</b></dt> 
<dd>enter directory or launch a file. See &quot;Selection&quot; section below.</dd> 
<dt><b>H</b></dt> 
<dd>move to the first file in the window.</dd> 
<dt><b>M</b></dt> 
<dd>move to the file in the middle of the window.</dd> 
<dt><b>L</b></dt> 
<dd>move to the last file in the window.</dd> 
<dt><b>Ctrl-F or Page Down</b></dt> 
<dd>move forward one page.</dd> 
<dt><b>Ctrl-B or Page Up</b></dt> 
<dd>move back one page.</dd> 
<dt><b>Ctrl-D</b></dt> 
<dd>jump back one half page.</dd> 
<dt><b>Ctrl-U</b></dt> 
<dd>jump forward one half page.</dd> 
<dt><b>n%</b></dt> 
<dd>move to the file that is n percent from the top of the list (for example 25%).</dd> 
<dt><b>0 or ^</b></dt> 
<dd>move cursor to the first column. See 'lsview' option description.</dd> 
<dt><b>$</b></dt> 
<dd>move cursor to the last column. See 'lsview' option description.</dd> 
<dt><b>Space</b></dt> 
<dd>switch file lists.</dd> 
<dt><b>gt</b></dt> 
<dd>switch to the next tab (wrapping around).</dd> 
<dt><b>{n}gt</b></dt> 
<dd>switch to the tab number {n} (wrapping around).</dd> 
<dt><b>gT</b></dt> 
<dd>switch to the previous tab (wrapping around).</dd> 
<dt><b>{n}gT</b></dt> 
<dd>switch to {n}-th previous tab.</dd>
</dl> <h2>Movement with Count</h2>
<dl> 
<dt>Most movement commands also accept a count, 12j would move down 12 files.</dt> 
 
<dt><b>[count]%</b></dt> 
<dd>move to percent of the file list.</dd> 
<dt><b>[count]j</b></dt> 
<dd>move down [count] files.</dd> 
<dt><b>[count]k</b></dt> 
<dd>move up [count] files.</dd> 
<dt><b>[count]G or [count]gg</b></dt> 
<dd>move to list position [count].</dd> 
<dt><b>[count]h</b></dt> 
<dd>go up [count] directories.</dd>
</dl> <h2>Scrolling panes</h2>
<dl> 
<dt><b>zt</b></dt> 
<dd>redraw pane with file in top of list.</dd> 
<dt><b>zz</b></dt> 
<dd>redraw pane with file in center of list.</dd> 
<dt><b>zb</b></dt> 
<dd>redraw pane with file in bottom of list.</dd> 
<dt><b>Ctrl-E</b></dt> 
<dd>scroll pane one line down or column right (in transposed ls-like view).</dd> 
<dt><b>Ctrl-Y</b></dt> 
<dd>scroll pane one line up or column left (in transposed ls-like view).</dd>
</dl> <h2>Pane manipulation</h2>
<p>Second character can be entered with or without Control key.</p>
<dl> 
<dt><b>Ctrl-W H</b></dt> 
<dd>move the pane to the far left.</dd> 
<dt><b>Ctrl-W J</b></dt> 
<dd>move the pane to the very bottom.</dd> 
<dt><b>Ctrl-W K</b></dt> 
<dd>move the pane to the very top.</dd> 
<dt><b>Ctrl-W L</b></dt> 
<dd>move the pane to the far right.  </dd> 
<dt><b>Ctrl-W h</b></dt> 
<dd>switch to the left pane.</dd> 
<dt><b>Ctrl-W j</b></dt> 
<dd>switch to the pane below.</dd> 
<dt><b>Ctrl-W k</b></dt> 
<dd>switch to the pane above.</dd> 
<dt><b>Ctrl-W l</b></dt> 
<dd>switch to the right pane.  </dd> 
<dt><b>Ctrl-W b</b></dt> 
<dd>switch to bottom-right window.</dd> 
<dt><b>Ctrl-W t</b></dt> 
<dd>switch to top-left window.  </dd> 
<dt><b>Ctrl-W p</b></dt> 
<dd>switch to previous window.</dd> 
<dt><b>Ctrl-W w</b></dt> 
<dd>switch to other pane.  </dd> 
<dt><b>Ctrl-W o</b></dt> 
<dd>leave only one pane.</dd> 
<dt><b>Ctrl-W s</b></dt> 
<dd>split window horizontally.</dd> 
<dt><b>Ctrl-W v</b></dt> 
<dd>split window vertically.  </dd> 
<dt><b>Ctrl-W x</b></dt> 
<dd>exchange panes.</dd> 
<dt><b>Ctrl-W z</b></dt> 
<dd>quit preview pane or view modes.  </dd> 
<dt><b>Ctrl-W -</b></dt> 
<dd>decrease size of the view by count.</dd> 
<dt><b>Ctrl-W +</b></dt> 
<dd>increase size of the view by count.</dd> 
<dt><b>Ctrl-W &lt;</b></dt> 
<dd>decrease size of the view by count.</dd> 
<dt><b>Ctrl-W &gt;</b></dt> 
<dd>increase size of the view by count.  </dd> 
<dt><b>Ctrl-W |</b></dt> 
<dd>set current view size to count.</dd> 
<dt><b>Ctrl-W _</b></dt> 
<dd>set current view size to count.</dd> 
<dt><b>Ctrl-W =</b></dt> 
<dd>make size of two views equal.</dd>
</dl>
<p>For Ctrl-W +, Ctrl-W -, Ctrl-W &lt;, Ctrl-W &gt;, Ctrl-W | and Ctrl-W _ commands count can be given before and/or after Ctrl-W. The resulting count is a multiplication of those two. So &quot;2 Ctrl-W 2 -&quot; decreases window size by 4 lines or columns.</p>
<p>Ctrl-W | and Ctrl-W _ maximise current view by default.</p> <h2>Marks</h2>
<dl> 
<dt>Marks are set the same way as they are in vi.</dt> 

</dl>
<p>You can use these characters for marks [a-z][A-Z][0-9].</p>
<dl> 
<dt><b>m[a-z][A-Z][0-9]</b></dt> 
<dd>set a mark for the file at the current cursor position.</dd> 
<dt><b>'[a-z][A-Z][0-9]</b></dt> 
<dd>navigate to the file set for the mark.  </dd>
</dl>
<p>There are also several special marks that can't be set manually:</p> <ul> <li>' (single quote) - previously visited directory of the view, thus hitting '' allows switching between two last locations</li> <li>&lt; - the first file of the last visually selected block</li> <li>&gt; - the last file of the last visually selected block</li>
</ul> <h2>Searching</h2>
<dl> 
<dt><b>/regular expression pattern</b></dt> 
<dd>search for files matching regular expression in forward direction and advance cursor to next match.</dd> 
<dt><b>/</b></dt> 
<dd>perform forward search with top item of search pattern history.</dd> 
<dt><b>?regular expression pattern</b></dt> 
<dd>search for files matching regular expression in backward direction and advance cursor to previous match.</dd> 
<dt><b>?</b></dt> 
<dd>perform backward search with top item of search pattern history.</dd> 
<dt>Trailing slash for directories is taken into account, so /\/ searches for directories and symbolic links to directories. At the moment // works too, but this can change in the future, so consider escaping the slash if not typing pattern by hand.</dt> 
 
<dt>Matches are automatically selected if 'hlsearch' is set. Enabling 'incsearch' makes search interactive. 'ignorecase' and 'smartcase' options affect case sensitivity of search queries as well as local filter and other things detailed in the description of 'caseoptions'.</dt> 
 
<dt><b>[count]n</b></dt> 
<dd>go to the next file matching last search pattern. Takes last search direction into account.</dd> 
<dt><b>[count]N</b></dt> 
<dd>go to the previous file matching last search pattern. Takes last search direction into account.</dd> 
<dt>If 'hlsearch' option is set, hitting n/N to perform a search and go to a matching item can reset existing selection in normal mode. It happens when there are no prior search results (i.e., no files with highlighting of the matched part), otherwise the selection is left as is. Resetting search matches in any way (like running :nohlsearch or pressing Escape) will force the search next time n/N is pressed and cause matching files to be selected.</dt> 

</dl>
<p>See also &quot;Regular expressions&quot; section.</p>

<dl> 
<dt><b>[count]f[character]</b></dt> 
<dd>search forward for file with [character] as first character in name. Search wraps around the end of the list.</dd> 
<dt><b>[count]F[character]</b></dt> 
<dd>search backward for file with [character] as first character in name. Search wraps around the end of the list.</dd> 
<dt><b>[count];</b></dt> 
<dd>find the next match of f or F.</dd> 
<dt><b>[count],</b></dt> 
<dd>find the previous match of f or F.</dd>
</dl>
<p>Note: f, F, ; and , wrap around list beginning and end when they are used alone and they don't wrap when they are used as selectors.</p> <h2>File Filters</h2>
<p>There are three basic file filters:</p> <ul> <li>dot files filter (does not affect &quot;.&quot; and &quot;..&quot; special directories, whose appearance is controlled by the 'dotdirs' option), see 'dotfiles' option;</li> <li>permanent filter;</li> <li>local filter (see description of the &quot;=&quot; normal mode command).</li>
</ul> <p>Permanent filter essentially allows defining a group of files names which are not desirable to be seen by default, like temporary or backup files, which might be created alongside normal ones. Just like you don't usually need to see hidden dot files (files starting with a dot). Local filter on the other hand is for temporary immediate filtering of file list at hand, to get rid of uninterested files in the view or to make it possible to use % range in a :command.</p>
<p>For the purposes of more deterministic editing permanent filter is split into two parts:</p> <ul> <li>one edited explicitly via :filter command;</li> <li>another one which is edited implicitly via zf shortcut.</li>
</ul> <p>Files are tested against both parts and a match counts if at least one of the parts matched.</p>

<dl> 
<dt>Each file list has its own copy of each filter.</dt> 
 
<dt>Filtered files are not checked in / search or :commands.</dt> 
 
<dt>Files and directories are filtered separately. This is done by appending a slash to a directory name before testing whether it matches the filter. Examples:</dt> 

</dl>
<pre>  &quot; filter directories which names end with '.files'
  :filter /^.*\.files\/$/
  &quot; filter files which names end with '.d'
  :filter {*.d}
  &quot; filter files and directories which names end with '.o'
  :filter /^.*\.o\/?$/
</pre>
<p>See also &quot;Regular expressions&quot; and &quot;Patterns&quot; sections.</p>
<p>The basic Vim folding key bindings are used for managing filters.</p>

<dl> 
<dt><b>za</b></dt> 
<dd>toggle visibility of dot files.</dd> 
<dt><b>zo</b></dt> 
<dd>show dot files.</dd> 
<dt><b>zm</b></dt> 
<dd>hide dot files.</dd> 
<dt><b>zf</b></dt> 
<dd>add selected files to permanent filter.</dd> 
<dt><b>zO</b></dt> 
<dd>reset permanent filter.</dd> 
<dt><b>zR</b></dt> 
<dd>save and reset all filters.</dd> 
<dt><b>zr</b></dt> 
<dd>clear local filter.</dd> 
<dt><b>zM</b></dt> 
<dd>restore all filters (undoes last zR).</dd> 
<dt><b>zd</b></dt> 
<dd>exclude selection or current file from a custom view. Does nothing for regular view. For tree view excluding directory excludes that sub-tree. For compare views zd hides group of adjacent identical files, count can be specified as 1 to exclude just single file or selected items instead. Files excluded this way are not counted as filtered out and can't be returned unless view is reloaded.</dd> 
<dt><b>=regular expression</b></dt> 
<dd>only keep files matching the regular expression. This is called a local filter. Whether view is updated as regular expression is changed depends on the value of the 'incsearch' option. This kind of filter is automatically reset when directory is changed.</dd>
</dl> <h2>Tree-related Keys</h2>
<p>While some of the keys make sense outside of tree-view, they are most useful in trees.</p>
<dl> 
<dt><b>[z</b></dt> 
<dd>go to first sibling of current entry.</dd> 
<dt><b>]z</b></dt> 
<dd>go to last sibling of current entry.</dd> 
<dt><b>zj</b></dt> 
<dd>go to next directory sibling of current entry or do nothing.</dd> 
<dt><b>zk</b></dt> 
<dd>go to previous directory sibling of current entry or do nothing.</dd> 
<dt><b>zx</b></dt> 
<dd>toggle fold under the cursor or parent entry of the current file if cursor is not on a directory.</dd>
</dl> <h2>Other Normal Mode Keys</h2>
<dl> 
<dt><b>[count]:</b></dt> 
<dd>enter command line mode. [count] generates range.</dd> 
<dt><b>q:</b></dt> 
<dd>open external editor to prompt for command-line command. See &quot;Command line editing&quot; section for details.</dd> 
<dt><b>q/</b></dt> 
<dd>open external editor to prompt for search pattern to be searched in forward direction. See &quot;Command line editing&quot; section for details.</dd> 
<dt><b>q?</b></dt> 
<dd>open external editor to prompt for search pattern to be searched in backward direction. See &quot;Command line editing&quot; section for details.</dd> 
<dt><b>q=</b></dt> 
<dd>open external editor to prompt for filter pattern. See &quot;Command line editing&quot; section for details. Unlike other q{x} commands this one doesn't work in Visual mode.</dd> 
<dt><b>[count]!! and [count]!&lt;selector&gt;</b></dt> 
<dd>enter command line mode with entered ! command. [count] modifies range.</dd> 
<dt><b>Ctrl-O</b></dt> 
<dd>go backwards through directory history of current view. Nonexistent directories are automatically skipped.</dd> 
<dt><b>Ctrl-I</b></dt> 
<dd>if 'cpoptions' contains &quot;t&quot; flag, &lt;tab&gt; and &lt;c-i&gt; switch active pane just like &lt;space&gt; does, otherwise it goes forward through directory history of current view. Nonexistent directories are automatically skipped.</dd> 
<dt><b>Ctrl-G</b></dt> 
<dd>show a dialog with detailed information about current file. See &quot;Menus and dialogs&quot; section for controls.</dd> 
<dt><b>Shift-Tab</b></dt> 
<dd>enter view mode (works only after activating view pane with :view command).</dd> 
<dt><b>ga</b></dt> 
<dd>calculate directory size. Uses cached directory sizes when possible for better performance. As a special case calculating size of &quot;..&quot; entry results in calculation of size of current directory.</dd> 
<dt><b>gA</b></dt> 
<dd>like ga, but force update. Ignores old values of directory sizes.</dd>
</dl>
<p>If file under cursor is selected, each selected item is processed, otherwise only current file is updated.</p>
<dl> 
<dt><b>gf</b></dt> 
<dd>find link destination (like l with 'followlinks' off, but also finds directories). On Windows additionally follows .lnk-files.</dd> 
<dt><b>gF</b></dt> 
<dd>Same as gf, but resolves final path of the chain of symbolic links.</dd> 
<dt><b>gr</b></dt> 
<dd>only for MS-Windows <br/> same as l key, but tries to run program with administrative privileges.</dd> 
<dt><b>av</b></dt> 
<dd>go into visual mode for updating current selection, any existing selection is preserved.</dd> 
<dt><b>gv</b></dt> 
<dd>go into visual mode restoring last selection.</dd> 
<dt><b>[reg]gs</b></dt> 
<dd>if register is present, then all files listed in that register that are visible in current view are selected. <p>When no register is specified, restore the last selection saved for this view (similar to what gv does for visual mode selection). When you leave a directory, its saved selection is remembered for that path and visiting the directory again restores it. Selection is remembered for up to 10 distinct file-system locations.</p> </dd> 
<dt><b>gu&lt;selector&gt;</b></dt> 
<dd>make names of selected files lowercase.</dd> 
<dt><b>[count]guu and [count]gugu</b></dt> 
<dd>make names of [count] files starting from the current one lowercase. Without [count] only current file is affected.</dd> 
<dt><b>gU&lt;selector&gt;</b></dt> 
<dd>make names of selected files uppercase.</dd> 
<dt><b>[count]gUU and [count]gUgU</b></dt> 
<dd>make names of [count] files starting from the current one uppercase. Without [count] only current file is affected.</dd> 
<dt><b>e</b></dt> 
<dd>explore file in the current pane.</dd> 
<dt><b>i</b></dt> 
<dd>handle file (even if it's an executable and 'runexec' option is set).</dd> 
<dt><b>cw</b></dt> 
<dd>change word is used to rename a file or files. If multiple files are selected, behaves as :rename command run without arguments.</dd> 
<dt><b>cW</b></dt> 
<dd>change WORD is used to change only name of file (without extension).</dd> 
<dt><b>cl</b></dt> 
<dd>change link target. If multiple files are selected, an editor is spawn to edit paths.</dd> 
<dt><b>co</b></dt> 
<dd>only for *nix <br/> change file owner.</dd> 
<dt><b>cg</b></dt> 
<dd>only for *nix <br/> change file group.</dd> 
<dt><b>[count]cp</b></dt> 
<dd>change file attributes (permission on *nix and properties on Windows). If [count] is specified, it's treated as numerical argument for non-recursive `chmod` command (of the form [0-7]{3,4}). See &quot;Menus and dialogs&quot; section for controls.</dd> 
<dt><b>[count]C</b></dt> 
<dd>clone file(s) [count] times.</dd> 
<dt><b>[reg][count]dd</b></dt> 
<dd>move files to trash directory if 'trash' option is set, otherwise delete them permanently. See &quot;Trash directory&quot; section below. <p>When &quot;s&quot; is present in 'cpoptions', operates on selected files or, in the absence of selection, the current one. When the flag isn't set, always operates on the current file only.</p> </dd> 
<dt><b>[reg]d[count]&lt;selector&gt;</b></dt> 
<dd>like dd, but accepts motions/selectors.</dd> 
<dt><b>[count]DD or D[count]&lt;selector&gt;</b></dt> 
<dd>like dd and d&lt;selector&gt;, but always omits trash directory (even when 'trash' option is set). Affected by &quot;s&quot; flag in 'cpoptions'.</dd> 
<dt><b>[reg][count]Y or [reg][count]yy</b></dt> 
<dd>yank files. <p>When &quot;s&quot; is present in 'cpoptions', operates on selected files or, in the absence of selection, the current one. When the flag isn't set, always operates on the current file only.</p> </dd> 
<dt><b>[reg]y[count]&lt;selector&gt;</b></dt> 
<dd>yank files specified by motion/selector.</dd> 
<dt><b>[reg]p</b></dt> 
<dd>copy yanked files to the current directory or move the files to the current directory if they were deleted with dd or :d[elete] or if the files were yanked from trash directory. See &quot;Trash directory&quot; and &quot;File copying&quot; sections below.</dd> 
<dt><b>[reg]P</b></dt> 
<dd>move the last yanked files. The advantage of using P instead of d followed by p is that P moves files only once. This isn't important in case you're moving files in the same file system where your home directory is, but using P to move files on some other file system (or file systems, in case you want to move files from fs1 to fs2 and your home is on fs3) can save your time.</dd> 
<dt><b>[reg]al</b></dt> 
<dd>put symbolic links with absolute paths.</dd> 
<dt><b>[reg]rl</b></dt> 
<dd>put symbolic links with relative paths.</dd> 
<dt><b>t</b></dt> 
<dd>select or unselect (tag) the current file.</dd> 
<dt><b>u</b></dt> 
<dd>undo last change.</dd> 
<dt><b>Ctrl-R</b></dt> 
<dd>redo last change.</dd> 
<dt><b>dp</b></dt> 
<dd>in compare view of &quot;ofboth grouppaths&quot; kind makes corresponding entries of the other pane equal to the current one. If at least one file is selected, the command processes selection, otherwise current file. <br/> The semantics is as follows: <br/> - nothing is done for identical entries <br/> - if file is missing in current view, its pair gets removed <br/> - if file is missing or differs in other view, it's replaced <br/> - file pairs are defined by matching relative paths <br/> File removal obeys 'trash' option. When the option is enabled, the operation can be undone/redone (although results won't be visible automatically). <br/> Unlike in Vim, this operation is performed on a single line rather than a set of adjacent changes.</dd> 
<dt><b>do</b></dt> 
<dd>same as dp, but applies changes in the opposite direction.</dd> 
<dt><b>v or V</b></dt> 
<dd>enter visual mode, clears current selection.</dd> 
<dt><b>[count]Ctrl-A</b></dt> 
<dd>increment first number in file name by [count] (1 by default).</dd> 
<dt><b>[count]Ctrl-X</b></dt> 
<dd>decrement first number in file name by [count] (1 by default).</dd> 
<dt><b>ZQ</b></dt> 
<dd>same as :quit!.</dd> 
<dt><b>ZZ</b></dt> 
<dd>same as :quit.</dd> 
<dt><b>.</b></dt> 
<dd>repeat last command-line command (not normal mode command) of this run (does nothing right after startup or :restart command). The command doesn't depend on command-line history and can be used with completely disabled history.</dd> 
<dt><b>(</b></dt> 
<dd>go to previous group. Groups are defined by primary sorting key. For name and iname members of each group have same first letter, for all other sorting keys vifm uses size, uid, ...</dd> 
<dt><b>)</b></dt> 
<dd>go to next group. See ( key description above.</dd> 
<dt><b>{</b></dt> 
<dd>speeds up navigation to closest previous entry of the opposite type by moving to the first file backwards when cursor is on a directory and to the first directory backwards when cursor is on a file. This is essentially a special case of ( that is locked on &quot;dirs&quot;.</dd> 
<dt><b>}</b></dt> 
<dd>same as {, but in forward direction.</dd> 
<dt><b>[c</b></dt> 
<dd>go to previous mismatched entry in directory comparison view or do nothing.</dd> 
<dt><b>]c</b></dt> 
<dd>go to next mismatched entry in directory comparison view or do nothing.</dd> 
<dt><b>[d</b></dt> 
<dd>go to previous directory entry or do nothing.</dd> 
<dt><b>]d</b></dt> 
<dd>go to next directory entry or do nothing.</dd> 
<dt><b>[r</b></dt> 
<dd>same as :siblprev.</dd> 
<dt><b>]r</b></dt> 
<dd>same as :siblnext.</dd> 
<dt><b>[R</b></dt> 
<dd>same as :siblprev!.</dd> 
<dt><b>]R</b></dt> 
<dd>same as :siblnext!.</dd> 
<dt><b>[s</b></dt> 
<dd>go to the previous selected entry or do nothing.</dd> 
<dt><b>]s</b></dt> 
<dd>go to the next selected entry or do nothing.</dd> 
<dt><b>[S</b></dt> 
<dd>same as [s, but wraps.</dd> 
<dt><b>]S</b></dt> 
<dd>same as ]s, but wraps.</dd>
</dl> <h2>Using Count</h2>
<dl> 
<dt>You can use count with commands like yy.</dt> 
 
<dt><b>[count]yy</b></dt> 
<dd>yank count files starting from current cursor position downward.</dd> 
<dt>Or you can use count with motions passed to y, d or D.</dt> 
 
<dt><b>d[count]j</b></dt> 
<dd>delete (count + 1) files starting from current cursor position downward.</dd>
</dl> <h2>Registers</h2>
<p>vifm supports multiple registers to temporary store lists of yanked and/or deleted files.</p>
<p>Registers are specified by pressing double quote key followed by a register name before typing a command. Count is specified after a register name. By default commands use unnamed register, which has double quote as its name.</p>
<p>Though all commands accept registers, most commands ignore them (for example, H or Ctrl-U). Other commands fill a register, append new files to it or use it as a source of list of files.</p>
<p>Presently vifm supports &quot;, _, a-z and A-Z characters as register names.</p>
<p>As mentioned above &quot; is unnamed register and has special meaning of the default register. Every time a named register (a-z and A-Z) is used, unnamed register is updated to contain the same list of files.</p>
<p>_ is black hole register. It can be used for writing, but its list is always empty.</p>
<p>Registers with names from a to z and from A to Z are named ones. Lowercase registers are cleared before adding new files, while uppercase ones aren't and should be used to append new files to the existing file list of a corresponding lowercase register (A for a, B for b, ...).</p>
<p>Registers contain each file at most once. Nonexistent files are dropped from them. In particular, registers can be changed on :empty command if they include files under trash directory (see &quot;Trash directory&quot; section below).</p>
<p>Example:</p>
<pre>  &quot;a2yy
</pre><p><br/>
puts names of two files to register a (and to the unnamed register),</p><pre>  &quot;Add
</pre><p><br/>
removes one file and appends its name to register a (and to the unnamed register),</p><pre>  p or &quot;ap or &quot;Ap
</pre><p><br/>
inserts previously yanked and deleted files into current directory.</p><h2>Selectors</h2>
<dl> 
<dt>y, d, D, !, gu and gU commands accept selectors. You can combine them with any of selectors below to quickly remove or yank several files.</dt> 

</dl>
<p>Most of selectors are like vi motions: j, k, gg, G, H, L, M, %, f, F, ;, comma, ', ^, 0 and $. But there are some additional ones.</p>
<dl> 
<dt><b>a</b></dt> 
<dd>all files in current view.</dd> 
<dt><b>s</b></dt> 
<dd>selected files.</dd> 
<dt><b>S</b></dt> 
<dd>all files except selected.</dd>
</dl>
<p>Examples:</p> <ul> <li>dj - delete file under cursor and one below;</li> <li>d2j - delete file under cursor and two below;</li> <li>y6gg - yank all files from cursor position to 6th file in the list.</li>
</ul> <p>When you pass a count to whole command and its selector they are multiplied. So:</p> <ul> <li>2d2j - delete file under cursor and four below;</li> <li>2dj - delete file under cursor and two below;</li> <li>2y6gg - yank all files from cursor position to 12th file in the list.</li>
</ul> <h2>Visual Mode</h2>
<p>Visual mode has two generic operating submodes:</p> <ul> <li>plain selection as it is in Vim;</li> <li>selection editing submode.</li>
</ul> <p>Both submodes select files in the range (let's call it &quot;selection region&quot;) from the cursor position at which visual mode was started to the current cursor position. Either end of the range can be adjusted by switching the active one via `o` or `O` keys and then updating cursor position via regular cursor motion keys. After the initial cursor position is altered in this way it cannot be restored.</p>
<p>Plain Vim-like visual mode starts by clearing any selection. If the mode is then aborted (via `Escape`, `CTRL-C`, `v` or `V`), the original selection is not restored automatically. Contrary to it, selection editing preserves previously selected files and restores them in case the mode is aborted. Accepting selection by performing an operation on the selected items (e.g., by yanking them via `y`) moves the cursor to the top of the current selection region, not to the top-most selected file of the view.</p>
<p>Selection editing submode supports three types of editing (the status bar indicates which one is currently active):</p> <ul> <li>append - amends selection by selecting elements in the selection region;</li> <li>remove - amends selection by deselecting elements in the selection region;</li> <li>invert - amends selection by inverting selection of elements in the selection region.</li>
</ul> <p>No matter how activated, selection editing starts with &quot;append&quot; operation active. The operations can be cycled through (in the order given above) via `CTRL-G` key.</p>
<p>Almost all normal mode keys work in visual mode, but instead of accepting selectors they operate on selected items.</p>
<dl> 
<dt><b>Enter</b></dt> 
<dd>save selection and go back to normal mode not moving cursor.</dd> 
<dt><b>av</b></dt> 
<dd>leave visual mode if in amending mode (restores previous selection), otherwise switch to amending selection mode.</dd> 
<dt><b>gv</b></dt> 
<dd>restore previous visual selection.</dd> 
<dt><b>v, V, Ctrl-C or Escape</b></dt> 
<dd>leave visual mode if not in amending mode, otherwise switch to normal visual selection.</dd> 
<dt><b>Ctrl-G</b></dt> 
<dd>switch type of amending by round robin scheme: append -&gt; remove -&gt; invert.</dd> 
<dt><b>:</b></dt> 
<dd>enter command line mode. Selection is cleared on leaving the mode.</dd> 
<dt><b>o</b></dt> 
<dd>switch active selection bound.</dd> 
<dt><b>O</b></dt> 
<dd>switch active selection bound.</dd> 
<dt><b>gu, u</b></dt> 
<dd>make names of selected files lowercase.</dd> 
<dt><b>gU, U</b></dt> 
<dd>make names of selected files uppercase.</dd> 
<dt><b>cl</b></dt> 
<dd>change target of symbolic link(s).</dd> 
<dt><b>cw</b></dt> 
<dd>same as running :rename command without arguments.</dd>
</dl> <h2>View Mode</h2>
<p>This mode tries to imitate the less program. List of builtin shortcuts can be found below. Shortcuts can be customized using :qmap, :qnoremap and :qunmap command-line commands.</p>
<dl> 
<dt><b>Shift-Tab, Tab, q, Q, ZZ</b></dt> 
<dd>return to normal mode.</dd> 
<dt><b>[count]e, [count]Ctrl-E, [count]j, [count]Ctrl-N, [count]Enter</b></dt> 
<dd>scroll forward one line (or [count] lines).</dd> 
<dt><b>[count]y, [count]Ctrl-Y, [count]k, [count]Ctrl-K, [count]Ctrl-P</b></dt> 
<dd>scroll backward one line (or [count] lines).</dd> 
<dt><b>[count]f, [count]Ctrl-F, [count]Ctrl-V, [count]Space</b></dt> 
<dd>scroll forward one window (or [count] lines).</dd> 
<dt><b>[count]b, [count]Ctrl-B, [count]Alt-V</b></dt> 
<dd>scroll backward one window (or [count] lines).</dd> 
<dt><b>[count]z</b></dt> 
<dd>scroll forward one window (and set window to [count]).</dd> 
<dt><b>[count]w</b></dt> 
<dd>scroll backward one window (and set window to [count]).</dd> 
<dt><b>[count]Alt-Space</b></dt> 
<dd>scroll forward one window, but don't stop at end-of-file.</dd> 
<dt><b>[count]d, [count]Ctrl-D</b></dt> 
<dd>scroll forward one half-window (and set half-window to [count]).</dd> 
<dt><b>[count]u, [count]Ctrl-U</b></dt> 
<dd>scroll backward one half-window (and set half-window to [count]).</dd> 
<dt><b>r, Ctrl-R, Ctrl-L</b></dt> 
<dd>repaint screen.</dd> 
<dt><b>R</b></dt> 
<dd>reload view preserving scroll position.</dd> 
<dt><b>F</b></dt> 
<dd>toggle automatic forwarding. Roughly equivalent to periodic file reload and scrolling to the bottom. The behaviour is similar to `tail -F` or F key in less.</dd> 
<dt><b>a</b></dt> 
<dd>switch to the next viewer. Does nothing for preview constructed via %q macro.</dd> 
<dt><b>A</b></dt> 
<dd>switch to the previous viewer. Does nothing for preview constructed via %q macro.</dd> 
<dt><b>i</b></dt> 
<dd>toggle raw mode (ignoring of defined viewers). Does nothing for preview constructed via %q macro.</dd> 
<dt><b>[count]/pattern</b></dt> 
<dd>search forward for ([count]‐th) matching line.</dd> 
<dt><b>[count]?pattern</b></dt> 
<dd>search backward for ([count]‐th) matching line.</dd> 
<dt><b>[count]n</b></dt> 
<dd>repeat previous search (for [count]‐th occurrence).</dd> 
<dt><b>[count]N</b></dt> 
<dd>repeat previous search in reverse direction (for [count]‐th occurrence).</dd> 
<dt><b>[count]g, [count]&lt;, [count]Alt-&lt;</b></dt> 
<dd>scroll to the first line of the file (or line [count]).</dd> 
<dt><b>[count]G, [count]&gt;, [count]Alt-&gt;</b></dt> 
<dd>scroll to the last line of the file (or line [count]).</dd> 
<dt><b>[count]p, [count]%</b></dt> 
<dd>scroll to the beginning of the file (or N percent into file).</dd> 
<dt><b>v</b></dt> 
<dd>invoke an editor to edit the current file being viewed. The command for editing is taken from the 'vicmd' or 'vixcmd' option value and extended with middle line number prepended by a plus sign and name of the current file.</dd>
</dl>
<p>All &quot;Ctrl-W x&quot; keys work the same was as in Normal mode. Active mode is automatically changed on navigating among windows. When less-like mode activated on file preview is left using one by &quot;Ctrl-W x&quot; keys, its state is stored until another file is displayed using preview (it's possible to leave the mode, hide preview pane, do something else, then get back to the file and show preview pane again with previously stored state in it).</p> <h2>Command line Mode</h2>
<p>These keys are available in all submodes of the command line mode: command, search, prompt and filtering.</p>
<p>Down, Up, Left, Right, Home, End and Delete are extended keys and they are not available if vifm is compiled with --disable-extended-keys option.</p>
<dl> 
<dt><b>Esc, Ctrl-C</b></dt> 
<dd>leave command line mode, cancels input. Cancelled input is saved into appropriate history and can be recalled later.</dd> 
<dt><b>Ctrl-M, Enter</b></dt> 
<dd>execute command and leave command line mode.</dd> 
<dt><b>Ctrl-I, Tab</b></dt> 
<dd>complete command or its argument on editing of a :command, complete file names in file name prompts, move cursor onto the next search match in file search prompt (including in navigation) when 'incsearch' is set.</dd> 
<dt><b>Shift-Tab</b></dt> 
<dd>complete in reverse order or move cursor onto the previous file search match.</dd> 
<dt><b>Ctrl-_</b></dt> 
<dd>stop completion and restore original input.</dd> 
<dt><b>Ctrl-B, Left</b></dt> 
<dd>move cursor to the left.</dd> 
<dt><b>Ctrl-F, Right</b></dt> 
<dd>move cursor to the right.</dd> 
<dt><b>Ctrl-A, Home</b></dt> 
<dd>go to line beginning.</dd> 
<dt><b>Ctrl-E, End</b></dt> 
<dd>go to line end.</dd> 
<dt><b>Alt-B</b></dt> 
<dd>go to the beginning of previous word.</dd> 
<dt><b>Alt-F</b></dt> 
<dd>go to the end of next word.</dd> 
<dt><b>Ctrl-U</b></dt> 
<dd>remove characters from cursor position till the beginning of line.</dd> 
<dt><b>Ctrl-K</b></dt> 
<dd>remove characters from cursor position till the end of line.</dd> 
<dt><b>Ctrl-H, Backspace</b></dt> 
<dd>remove character before the cursor.</dd> 
<dt><b>Ctrl-D, Delete</b></dt> 
<dd>remove character under the cursor.</dd> 
<dt><b>Ctrl-W</b></dt> 
<dd>remove characters from cursor position till the beginning of previous word.</dd> 
<dt><b>Alt-D</b></dt> 
<dd>remove characters from cursor position till the beginning of next word.</dd> 
<dt><b>Ctrl-T</b></dt> 
<dd>swap the order of current and previous character and move cursor forward or, if cursor past the end of line, swap the order of two last characters in the line.</dd> 
<dt><b>Alt-.</b></dt> 
<dd>insert last part of previous command to current cursor position. Each next call will insert last part of older command.</dd> 
<dt><b>Ctrl-G</b></dt> 
<dd>edit command-line content in external editor. See &quot;Command line editing&quot; section for details.</dd> 
<dt><b>Ctrl-N</b></dt> 
<dd>recall more recent command-line from history.</dd> 
<dt><b>Ctrl-P</b></dt> 
<dd>recall older command-line from history.</dd> 
<dt><b>Up</b></dt> 
<dd>recall more recent command-line from history, that begins as the current command-line.</dd> 
<dt><b>Down</b></dt> 
<dd>recall older command-line from history, that begins as the current command-line.</dd> 
<dt><b>Ctrl-]</b></dt> 
<dd>trigger abbreviation expansion.</dd> 
<dt><b>Ctrl-R =</b></dt> 
<dd>insert result of evaluating an expression. Expression is to be entered via nested command-line prompt (where this key does nothing). Expansion of an erroneous expression is empty.</dd>
</dl> <h2>Fast navigation</h2>
<p>In order to streamline navigation through directory tree, you can enter a special form of command-line mode from search or local filter prompt. Once activated, pressing Enter opens currently selected directory and clears the prompt in anticipation of the next component of the path. If entry under the cursor is a file, it is opened and the mode is finished.</p>
<p>This behaviour is embedded in a command-line mode, but doesn't update input histories nor expands abbreviations and redefines some of the mode's mappings for the purpose of faster navigation through the file system rather than command-line editing. When on, prompt gets &quot;nav&quot; prefix.</p>
<p>You can enable this behaviour on search by default via a mapping like:</p>
<pre>    nnoremap / /&lt;c-y&gt;
</pre>
<dl> 
<dt><b>Ctrl-Y</b></dt> 
<dd>enter navigation mode. Works only for search and local filter started from a normal mode and only when 'incsearch' is set ('wrapscan' is also nice to have set for search).</dd> 
<dt><b>Ctrl-Y</b></dt> 
<dd>return to a regular command-line mode.</dd> 
<dt><b>Enter, Right</b></dt> 
<dd>either enter a directory under the cursor without leaving the mode and clear the prompt or leave the mode for files. If 'navoptions' specifies &quot;open:all&quot; a file under the cursor is opened after leaving the mode.</dd> 
<dt><b>Ctrl-O, Left</b></dt> 
<dd>go to parent directory.</dd> 
<dt><b>Ctrl-J</b></dt> 
<dd>leave the mode without undoing cursor position or filter state.</dd> 
<dt><b>Ctrl-N, Down</b></dt> 
<dd>move view cursor down.</dd> 
<dt><b>Ctrl-P, Up</b></dt> 
<dd>move view cursor up.</dd> 
<dt><b>Page Down</b></dt> 
<dd>scroll view down.</dd> 
<dt><b>Page Up</b></dt> 
<dd>scroll view up.</dd> 
<dt><b>Home</b></dt> 
<dd>move view cursor to the first item.</dd> 
<dt><b>End</b></dt> 
<dd>move view cursor to the last item.</dd>
</dl> <h2>Pasting special values</h2>
<p>The shortcuts listed below insert specified values into current cursor position. Last key of every shortcut references value that it inserts: <br/> - c - [c]urrent file <br/> - d - [d]irectory path <br/> - e - [e]xtension of a file name <br/> - r - [r]oot part of a file name <br/> - t - [t]ail part of directory path</p>
<p> <br/> - a - [a]utomatic filter <br/> - m - [m]anual filter <br/> - = - local filter, which is bound to &quot;=&quot; in normal mode</p>
<p>Values related to filelist in current pane are available through Ctrl-X prefix, while values from the other pane have doubled Ctrl-X key as their prefix (doubled Ctrl-X is presumably easier to type than uppercase letters; it's still easy to remap the keys to correspond to names of similar macros).</p>
<dl> 
<dt><b>Ctrl-X c</b></dt> 
<dd>name of the current file of the active pane.</dd> 
<dt><b>Ctrl-X d</b></dt> 
<dd>path to the current directory of the active pane.</dd> 
<dt><b>Ctrl-X e</b></dt> 
<dd>extension of the current file of the active pane.</dd> 
<dt><b>Ctrl-X r</b></dt> 
<dd>name root of current file of the active pane.</dd> 
<dt><b>Ctrl-X t</b></dt> 
<dd>the last component of path to the current directory of the active pane.</dd> 
<dt><b>Ctrl-X Ctrl-X c</b></dt> 
<dd>name of the current file of the inactive pane.</dd> 
<dt><b>Ctrl-X Ctrl-X d</b></dt> 
<dd>path to the current directory of the inactive pane.</dd> 
<dt><b>Ctrl-X Ctrl-X e</b></dt> 
<dd>extension of the current file of the inactive pane.</dd> 
<dt><b>Ctrl-X Ctrl-X r</b></dt> 
<dd>name root of current file of the inactive pane.</dd> 
<dt><b>Ctrl-X Ctrl-X t</b></dt> 
<dd>the last component of path to the current directory of the inactive pane.  </dd> 
<dt><b>Ctrl-X a</b></dt> 
<dd>value of implicit permanent filter (old name &quot;automatic&quot;) of the active pane.</dd> 
<dt><b>Ctrl-X m</b></dt> 
<dd>value of explicit permanent filter (old name &quot;manual&quot;) of the active pane.</dd> 
<dt><b>Ctrl-X =</b></dt> 
<dd>value of local filter of the active pane.  </dd> 
<dt><b>Ctrl-X /</b></dt> 
<dd>last pattern from search history.</dd>
</dl> <h2>Command line editing</h2>
<p>vifm provides a facility to edit several kinds of data, that is usually edited in command-line mode, in external editor (using command specified by 'vicmd' or 'vixcmd' option). This has at least two advantages over built-in command-line mode: <br/> - one can use full power of Vim to edit text; <br/> - finding and reusing history entries becomes possible.</p>
<p>The facility is supported by four input submodes of the command-line: <br/> - command; <br/> - forward search; <br/> - backward search; <br/> - file rename (see description of cw and cW normal mode keys).</p>
<p>Editing command-line using external editor is activated by the Ctrl-G shortcut. It's also possible to do almost the same from Normal and Visual modes using q:, q/ and q? commands.</p>
<p>Temporary file created for the purpose of editing the line has the following structure:</p> <dl> 
<dt>1.</dt> 
<dd>First line, which is either empty or contains text already entered in command-line.</dd> 
<dt>2.</dt> 
<dd>2nd and all other lines with history items starting with the most recent one. Altering this lines in any way won't change history items stored by vifm.</dd>
</dl> <p>After editing application is finished the first line of the file is taken as the result of operation, when the application returns zero exit code. If the application returns an error (see :cquit command in Vim), all the edits made to the file are ignored, but the initial value of the first line is saved in appropriate history.</p> <h2>More Mode</h2>
<p>This is the mode that appears when status bar content is so big that it doesn't fit on the screen. One can identify the mode by &quot;-- More --&quot; message at the bottom.</p>
<p>The following keys are handled in this mode:</p>

<dl> 
<dt><b>Enter, Ctrl-J, j or Down</b></dt> 
<dd>scroll one line down.</dd> 
<dt><b>Backspace, k or Up</b></dt> 
<dd>scroll one line up.  </dd> 
<dt><b>d</b></dt> 
<dd>scroll one page (half of a screen) down.</dd> 
<dt><b>u</b></dt> 
<dd>scroll one page (half of a screen) up.  </dd> 
<dt><b>Space, f or PageDown</b></dt> 
<dd>scroll down a screen.</dd> 
<dt><b>b or PageUp</b></dt> 
<dd>scroll up a screen.  </dd> 
<dt><b>G</b></dt> 
<dd>scroll to the bottom.</dd> 
<dt><b>g</b></dt> 
<dd>scroll to the top.  </dd> 
<dt><b>q, Escape or Ctrl-C</b></dt> 
<dd>quit the mode.</dd> 
<dt><b>:</b></dt> 
<dd>switch to command-line mode.</dd>
</dl> <h2>Commands</h2>
<p>Commands are executed with :command_name&lt;Enter&gt;</p>
<p>Commented out lines should start with the double quote symbol (&quot;), which may be preceded by whitespace characters intermixed with colons. Inline comments can be added at the end of the line after double quote symbol, only last line of a multi-line command can contain such comment. Not all commands support inline comments as it's not always possible to identify one unambiguously:</p> <ul> <li>the syntax conflicts with names of registers</li> <li>the syntax conflicts with quoting arguments to commands</li> <li>mapping/abbreviation commands can expand to arbitrary sequences which can look like a comment without being one</li>
</ul> <p>Most of the commands have two forms: complete and the short one. Example:</p>
<pre>  :noh[lsearch]
</pre><p>This means the complete command is nohlsearch, and the short one is noh.</p><p>Parsing of the text after the colon is based on quoting and escaping rules. These rules determine how Vifm splits the entered text into arguments. Note: some commands, such as :echo, interpret their arguments as expressions, which use their own syntax (see &quot;Expression syntax&quot;).</p>
<p>Supported mechanisms:</p>
<p> <br/> - single quotes '...' <br/> The content is taken literally. <br/> Backslash escaping does not work inside. <br/> However, '' inside single quotes is replaced with ' (same as in Vim). <br/> Everything between the quotes becomes a single argument.</p>
<p> <br/> - double quotes &quot;...&quot; <br/> Also form a single argument. <br/> A backslash inside double quotes escapes the next character (for example, \&quot; becomes a quote, \\ becomes a backslash). <br/> Some C‑style escape sequences are interpreted (\a, \b, \f, \n, \r, \t, \v).</p>
<p> <br/> Example: <br/> :echo &quot;a b c <br/> output: <br/> a b c &quot;x&quot;</p>
<p> <br/> - backslash escaping \ <br/> Outside quotes, it allows including spaces, quotes, or a backslash into an argument. <br/> Works similarly in double quotes and does not work inside single quotes.</p>
<p> <br/> Example (visible behavior): <br/> :command Foo touch a b <br/> defines the Foo command with a single argument: a b</p>
<p> <br/> Calling it: <br/> :Foo <br/> creates a file named: <br/> a b</p>
<p>After processing quotes and backslashes, most commands split the line into arguments by whitespace. Some commands (such as :substitute or :tr) can use custom characters as separators.</p>
<p>Most of command-line commands completely reset selection in the current view. However, there are several exceptions:</p> <ul> <li>`:invert s` most likely leaves some files selected;</li> <li>:view command;</li> <li>:normal command (when it doesn't leave command-line mode);</li> <li>:if and :else commands don't affect selection on successful execution.</li>
</ul> <p>'|' can be used to separate commands, so you can give multiple commands in one line. If you want to use '|' in an argument, precede it with '\'.</p>
<p>These commands see '|' as part of their arguments even when it's escaped:</p>
<p> <br/> :[range]! <br/> :amap <br/> :anoremap <br/> :autocmd <br/> :cabbrev <br/> :cmap <br/> :cnoreabbrev <br/> :cnoremap <br/> :command <br/> :dmap <br/> :dnoremap <br/> :filetype <br/> :fileviewer <br/> :filextype <br/> :keepsel <br/> :map <br/> :mmap <br/> :mnoremap <br/> :nmap <br/> :nnoremap <br/> :noremap <br/> :normal <br/> :qmap <br/> :qnoremap <br/> :vmap <br/> :vnoremap <br/> :wincmd <br/> :windo <br/> :wingo <br/> :winrun</p>
<p>To be able to use another command after one of these, wrap it with the :execute command. An example:</p>
<pre>  if filetype('.') == 'reg' | execute '!!echo regular file' | endif
</pre>
<dl> 
<dt><b>:[count]</b></dt> 
 
<dt><b>:number</b></dt> 
<dd>move to the file number. <br/> :12 would move to the 12th file in the list. <br/> :0 move to the top of the list. <br/> :$ move to the bottom of the list.</dd> 
<dt><b>:[count]command</b></dt> 
<dd>The only builtin :[count]command are :[count]d[elete] and :[count]y[ank].</dd> 
<dt><b>:d3</b></dt> 
<dd>would delete three files starting at the current file position moving down.</dd> 
<dt><b>:3d</b></dt> 
<dd>would delete one file at the third line in the list.</dd> 
<dt><b>:command [args]</b></dt> 
 
<dt><b>:[range]!program</b></dt> 
<dd>execute command via shell. Accepts macros.</dd> 
<dt><b>:[range]!command &amp;</b></dt> 

</dl>
<p>same as above, but the command is run in the background using vifm's means.</p>
<p>Programs that write to stderr create error dialogs showing errors of the command.</p>
<p>Note the space before ampersand symbol, if you omit it, command will be run in the background using job control of your shell.</p>
<p>Accepts macros.</p>
<dl> 
<dt><b> :!!</b></dt> 
 
<dt><b>:[range]!!command</b></dt> 
<dd>same as :!, but pauses before returning.</dd> 
<dt><b>:!!</b></dt> 
<dd>repeat the last command.</dd> 
<dt><b> :alink</b></dt> 
 
<dt><b>:[range]alink[!?]</b></dt> 
<dd>create absolute symbolic links to files in directory of inactive view. With &quot;?&quot; prompts for destination file names in an editor. &quot;!&quot; forces overwrite.</dd> 
<dt><b>:[range]alink[!] path</b></dt> 
<dd>create absolute symbolic links to files in directory specified by the path (absolute or relative to directory of inactive view).</dd> 
<dt><b>:[range]alink[!] name1 name2...</b></dt> 
<dd>create absolute symbolic links of files in directory of other view giving each next link a corresponding name from the argument list.</dd> 
<dt><b>:[range]alink[!?] -skip ...</b></dt> 
<dd>see &quot;-skip parameter&quot; section below.</dd> 
<dt><b> :apropos</b></dt> 
 
<dt><b>:apropos keyword...</b></dt> 
<dd>create a menu of items returned by the apropos command. Selecting an item in the menu opens corresponding man page. By default the command relies on the external &quot;apropos&quot; utility, which can be customized by altering value of the 'aproposprg' option. See &quot;Menus and dialogs&quot; section for controls.</dd> 
<dt><b> :autocmd</b></dt> 
 
<dt><b>:au[tocmd] {event} {pat} {cmd}</b></dt> 
<dd>register autocommand for the {event}, which can be: <br/> - DirEnter - triggered after directory is changed <br/> Event name is case insensitive. <p>{pat} is a comma-separated list of modified globs patterns, which can contain tilde or environment variables. All paths use slash ('/') as directory separator. The pattern can start with a '!', which negates it. Patterns that do not contain slashes are matched against the last item of the path only (e.g. &quot;dir&quot; in &quot;/path/dir&quot;). Literal comma can be entered by doubling it. Two modifications to globs matching are as follows: <br/> - * - never matches a slash (i.e., can signify single directory level) <br/> - ** - matches any character (i.e., can match path of arbitrary depth)</p> <p>{cmd} is a :command or several of them separated with '|'.</p> <p>Examples of patterns: <br/> - conf.d - matches conf.d directory anywhere <br/> - *.d - matches directories ending with &quot;.d&quot; anywhere <br/> - **.git - matches something.git, but not .git anywhere <br/> - **/.git/** - matches /path/.git/objects, but not /path/.git <br/> - **/.git/**/ - matches /path/.git/ only (because of trailing slash) <br/> - /etc/* - matches /etc/conf.d/, /etc/X11, but not /etc/X11/fs <br/> - /etc/**/*.d - matches /etc/conf.d, /etc/X11/conf.d, etc. <br/> - /etc/**/* - matches /etc/ itself and any file below it <br/> - /etc/**/** - matches /etc/ itself and any file below it</p> </dd> 
<dt><b>:au[tocmd] [{event}] [{pat}]</b></dt> 
<dd>list those autocommands that match given event-pattern combination. <br/> {event} and {pat} can be omitted to list all autocommands. To list any autocommands for specific pattern one can use * placeholder in place of {event}.</dd> 
<dt><b>:au[tocmd]! [{event}] [{pat}]</b></dt> 
<dd>remove autocommands that match given event-pattern combination. Syntax is the same as for listing above.</dd> 
<dt><b>:apropos</b></dt> 
<dd>repeat last :apropos command.</dd> 
<dt><b> :bmark</b></dt> 
 
<dt><b>:bmark tag1 [tag2 [tag3...]]</b></dt> 
<dd>bookmark current directory with specified tags.</dd> 
<dt><b>:bmark! path tag1 [tag2 [tag3...]]</b></dt> 
<dd>same as :bmark, but allows bookmarking specific path instead of current directory. This is for use in vifmrc and for bookmarking files. <p>Path can contain macros that expand to single path (%c, %C, %d, %D) or those that can expand to multiple paths, but contain only one (%f, %F, %rx). The latter is done for convenience on using the command interactively. Complex macros that include spaces (e.g. &quot;%c:gs/ /_&quot;) should be escaped.</p> </dd> 
<dt><b> :bmarks</b></dt> 
 
<dt><b>:bmarks</b></dt> 
<dd>display all bookmarks in a menu.</dd> 
<dt><b>:bmarks [tag1 [tag2...]]</b></dt> 
<dd>display menu of bookmarks that include all of the specified tags. See &quot;Menus and dialogs&quot; section for controls.</dd> 
<dt><b> :bmgo</b></dt> 
 
<dt><b>:bmgo [tag1 [tag2...]]</b></dt> 
<dd>when there are more than one match acts exactly like :bmarks, otherwise navigates to single match immediately (and fails if there is no match).</dd> 
<dt><b> :cabbrev</b></dt> 
 
<dt><b>:ca[bbrev]</b></dt> 
<dd>display menu of command-line mode abbreviations. See &quot;Menus and dialogs&quot; section for controls.</dd> 
<dt><b>:ca[bbrev] lhs-prefix</b></dt> 
<dd>display command-line mode abbreviations which left-hand side starts with specified prefix.</dd> 
<dt><b>:ca[bbrev] lhs rhs</b></dt> 
<dd>register new or overwrites existing abbreviation for command-line mode. rhs can contain spaces and any special sequences accepted in rhs of mappings (see &quot;Mappings&quot; section below). Abbreviations are expanded non-recursively.</dd> 
<dt><b> :call</b></dt> 
 
<dt><b>:cal[l] {function}([{expr1}, ...])</b></dt> 
<dd>invoke a {function} discarding its return value. <br/> Unlike in Vim, a call expression followed by trailing characters is not invoked.</dd> 
<dt><b> :chistory</b></dt> 
 
<dt><b>:chi[story]</b></dt> 
<dd>display menu of saved menus. See &quot;Menus and dialogs&quot; section for controls, also see &quot;Menus history&quot; section.</dd> 
<dt><b> :cnoreabbrev</b></dt> 
 
<dt><b>:cnorea[bbrev]</b></dt> 
<dd>display menu of command-line mode abbreviations. See &quot;Menus and dialogs&quot; section for controls.</dd> 
<dt><b>:cnorea[bbrev] lhs-prefix</b></dt> 
<dd>display command-line mode abbreviations which left-hand side starts with specified prefix.</dd> 
<dt><b>:cnorea[bbrev] lhs rhs</b></dt> 
<dd>same as :cabbrev, but mappings in rhs are ignored during expansion.</dd> 
<dt><b> :cd</b></dt> 
 
<dt><b>:cd or :cd ~ or :cd $HOME</b></dt> 
<dd>change to home directory.</dd> 
<dt><b>:cd -</b></dt> 
<dd>go to the last visited directory.</dd> 
<dt><b>:cd ~/dir</b></dt> 
<dd>change directory to ~/dir.</dd> 
<dt><b>:cd /curr/dir /other/dir</b></dt> 
<dd>change directory of the current pane to /curr/dir and directory of the other pane to /other/dir. Relative paths are assumed to be relative to directory of current view. Command won't fail if one of directories is invalid. All forms of the command accept macros.</dd> 
<dt><b>:cd! /dir</b></dt> 
<dd>same as :cd /dir /dir.</dd> 
<dt><b> :cds</b></dt> 
 
<dt><b>:cds[!] pattern string</b></dt> 
<dd>navigate to path obtained by substituting first match in current path. Arguments can include slashes, but starting first argument with a separator will activate below form of the command. Specifying &quot;!&quot; changes directory of both panes.</dd>
</dl>
<p>Available flags:</p> <ul> <li>i - ignore case (the 'ignorecase' and 'smartcase' options are not used)</li> <li>I - don't ignore case (the 'ignorecase' and 'smartcase' options are not used)</li>
</ul> <dl> 
<dt><b>:cds[!]/pattern/string/[flags]</b></dt> 
<dd>same as above, but with :substitute-like syntax. Other punctuation characters can be used as separators.</dd> 
<dt><b> :change</b></dt> 
 
<dt><b>:c[hange]</b></dt> 
<dd>show a dialog to alter properties of files.</dd> 
<dt><b> :chmod</b></dt> 
 
<dt><b>:[range]chmod</b></dt> 
<dd>display file attributes (permission on *nix and properties on Windows) change dialog.</dd> 
<dt><b>:[range]chmod[!] arg...</b></dt> 
<dd>only for *nix <br/> change permissions for files. See `man 1 chmod` for arg format. &quot;!&quot; means set permissions recursively.</dd> 
<dt><b> :chown</b></dt> 
 
<dt><b>:[range]chown</b></dt> 
<dd>only for *nix <br/> same as co key in normal mode.</dd> 
<dt><b>:[range]chown [user][:][group]</b></dt> 
<dd>only for *nix <br/> change owner and/or group of files. Operates on directories recursively.</dd> 
<dt><b> :clone</b></dt> 
 
<dt><b>:[range]clone[!?]</b></dt> 
<dd>clones files in current directory. With &quot;?&quot; vifm will open vi to edit file names. &quot;!&quot; forces overwrite. Macros are expanded.</dd> 
<dt><b>:[range]clone[!] path</b></dt> 
<dd>clones files to directory specified with the path (absolute or relative to current directory). &quot;!&quot; forces overwrite. Macros are expanded.</dd> 
<dt><b>:[range]clone[!] name1 name2...</b></dt> 
<dd>clones files in current directory giving each next clone a corresponding name from the argument list. &quot;!&quot; forces overwrite. Macros are expanded.</dd> 
<dt><b> :colorscheme</b></dt> 
 
<dt><b>:colo[rscheme]?</b></dt> 
<dd>print current color scheme name on the status bar.</dd> 
<dt><b>:colo[rscheme]</b></dt> 
<dd>display a menu with a list of available color schemes. You can choose primary color scheme here. It is used for view if no directory specific colorscheme fits current path. It's also used to set border color (except view titles) and colors in menus and dialogs. See &quot;Menus and dialogs&quot; section for controls.</dd> 
<dt><b>:colo[rscheme] color_scheme_name</b></dt> 
<dd>change primary color scheme to color_scheme_name. In case of errors (e.g. some colors are not supported by terminal) either nothing is changed or color scheme is reset to builtin colors to ensure that TUI is left in a usable state.</dd> 
<dt><b>:colo[rscheme] color_scheme_name directory</b></dt> 
<dd>associate directory with the color scheme. The directory argument can be either absolute or relative path when :colorscheme command is executed from command line, but mandatory should be an absolute path when the command is executed in scripts loaded at startup (until vifm is completely loaded).</dd> 
<dt><b>:colo[rscheme] color_scheme_name color_scheme_name...</b></dt> 
<dd>loads the first color scheme in the order given that exists and is supported by the terminal. If none matches, current one remains unchanged. For example: <pre>  &quot; use a separate color scheme for panes which are inside FUSE mounts
  execute 'colorscheme in-fuse' &amp;fusehome
    </pre> </dd> 
<dt><b> :comclear</b></dt> 
 
<dt><b>:comc[lear]</b></dt> 
<dd>remove all user defined commands.</dd> 
<dt><b> :command</b></dt> 
 
<dt><b>:com[mand]</b></dt> 
<dd>display a menu of user commands. See &quot;Menus and dialogs&quot; section for controls.</dd> 
<dt><b>:com[mand] prefix</b></dt> 
<dd>display user defined commands that start with the prefix.</dd> 
<dt><b>:com[mand] name action[ &amp;]</b></dt> 
<dd>set or redefine a user command. <br/> Use :com[mand]! to overwrite a previously set command of the same name. Builtin commands can't be redefined. <br/> User commands must start with an upper or lower case letter. Command name can't contain special symbols except for a single trailing '?' or '!'. Numbers are allowed provided that they don't cause parsing ambiguity (no command name prefix that precedes a digit can match an existing command unless it has a digit in the same place), for example: <pre>  &quot; good
  :command mp3 command
  &quot; good
  :command mp4 command
  :command mp3! command
  :command mp4? command
  &quot; bad
  :command mp command
  :command mp44 command
  &quot; good
  :command mp4c command
    </pre> <p>User commands are run in a shell by default (see below for syntax of other options). To run a command in the background you must mark it as a background command by adding &quot; &amp;&quot; after the command's action (e.g., `:com rm rm %f &amp;`). <br/> User commands of all kinds have macros expanded in them. See &quot;Command macros&quot; section for more information.</p> </dd> 
<dt><b>:com[mand] name /pattern</b></dt> 
<dd>set search pattern.</dd> 
<dt><b>:com[mand] name =pattern</b></dt> 
<dd>set local filter value.</dd> 
<dt><b>:com[mand] name filter{:filter args}</b></dt> 
<dd>set file name filter (see :filter command description). For example: <pre>  &quot; display only audio files
  :command onlyaudio filter/.+.\(mp3|wav|mp3|flac|ogg|m4a|wma|ape\)$/i
  &quot; display everything except audio files
  :command noaudio filter!/.+.\(mp3|wav|mp3|flac|ogg|m4a|wma|ape\)$/i
    </pre> </dd> 
<dt><b>:com[mand] name :commands</b></dt> 
<dd>set kind of an alias for internal commands (like in a shell). Passes range given to alias to an aliased command, so running :%cp after <br/> :command cp :copy %a <br/> equals <br/> :%copy</dd> 
<dt><b> :compare</b></dt> 
 
<dt><b>:compare [byname | bysize | bycontents |</b></dt> 
<dd><b> listall | listunique | listdups |</b> <br/> <b> ofboth | ofone |</b> <br/> <b> groupids | grouppaths |</b> <br/> <b> skipempty | withicase | withrcase |</b> <br/> <b> showidentical | showdifferent | showuniqueleft | showuniqueright]...</b> <br/> compare files in one or two views according to the arguments. The default is &quot;bycontents listall ofboth grouppaths showidentical showdifferent showuniqueleft showuniqueright&quot;. See &quot;Compare views&quot; section below for details. Diff structure is incompatible with alternative representations, so values of 'lsview' and 'millerview' options are ignored.</dd> 
<dt><b>:compare! (showidentical | showdifferent | showuniqueleft |</b></dt> 
<dd><b> showuniqueright)...</b> this invocation form works only when compare view is active and results in redoing of the previous :compare with toggled state of the passed in options.</dd> 
<dt><b> :copen</b></dt> 
 
<dt><b>:cope[n]</b></dt> 
<dd>reopen the most recently closed navigation menu, if any. See also &quot;Menus history&quot; section.</dd> 
<dt><b> :copy</b></dt> 
 
<dt><b>:[range]co[py][!?][ &amp;]</b></dt> 
<dd>copy files to directory of other view. With &quot;?&quot; prompts for destination file names in an editor. &quot;!&quot; forces overwrite.</dd> 
<dt><b>:[range]co[py][!] path[ &amp;]</b></dt> 
<dd>copy files to directory specified with the path (absolute or relative to directory of other view). &quot;!&quot; forces overwrite.</dd> 
<dt><b>:[range]co[py][!] name1 name2...[ &amp;]</b></dt> 
<dd>copy files to directory of other view giving each next file a corresponding name from the argument list. &quot;!&quot; forces overwrite</dd> 
<dt><b>:[range]co[py][!?] -skip ...[ &amp;]</b></dt> 
<dd>see &quot;-skip parameter&quot; below.</dd>
</dl>
<p>Also see &quot;File copying&quot; section below.</p>
<dl> 
<dt><b> :cquit</b></dt> 
 
<dt><b>:cq[uit][!]</b></dt> 
<dd>same as :quit, but also aborts directory choosing via --choose-dir (empties output file) and returns non-zero exit code.</dd> 
<dt><b> :cunabbrev</b></dt> 
 
<dt><b>:cuna[bbrev] lhs</b></dt> 
<dd>unregister command-line mode abbreviation by its lhs.</dd> 
<dt><b>:cuna[bbrev] rhs</b></dt> 
<dd>unregister command-line mode abbreviation by its rhs, so that abbreviation could be removed even after expansion.</dd> 
<dt><b> :delbmarks</b></dt> 
 
<dt><b>:delbmarks</b></dt> 
<dd>remove bookmarks from current directory.</dd> 
<dt><b>:delbmarks tag1 [tag2 [tag3...]]</b></dt> 
<dd>remove set of bookmarks that include all of the specified tags.</dd> 
<dt><b>:delbmarks!</b></dt> 
<dd>remove all bookmarks.</dd> 
<dt><b>:delbmarks! path1 [path2 [path3...]]</b></dt> 
<dd>remove bookmarks of listed paths.</dd> 
<dt><b> :delcommand</b></dt> 
 
<dt><b>:delc[ommand] user_command</b></dt> 
<dd>remove user defined command named user_command.</dd> 
<dt><b> :delete</b></dt> 
 
<dt><b>:[range]d[elete][!][ &amp;]</b></dt> 
<dd>delete selected file or files. &quot;!&quot; means complete removal (omitting trash).</dd> 
<dt><b>:[range]d[elete][!] [reg] [count][ &amp;]</b></dt> 
<dd>delete selected or [count] files to the reg register. &quot;!&quot; means complete removal (omitting trash).</dd> 
<dt><b> :delmarks</b></dt> 
 
<dt><b>:delm[arks]!</b></dt> 
<dd>delete all marks.</dd> 
<dt><b>:delm[arks] marks ...</b></dt> 
<dd>delete specified marks, each argument is treated as a set of marks.</dd> 
<dt><b> :delsession</b></dt> 
 
<dt><b>:delsession</b></dt> 
<dd>delete specified session if it was stored previously. Deleting current session doesn't detach it.</dd> 
<dt><b> :display</b></dt> 
 
<dt><b>:di[splay]</b></dt> 
<dd>display menu with registers content.</dd> 
<dt><b>:di[splay] list ...</b></dt> 
<dd>display the contents of the numbered and named registers that are mentioned in list (for example &quot;az to display &quot;&quot;, &quot;a and &quot;z content).</dd> 
<dt><b> :dirs</b></dt> 
 
<dt><b>:dirs</b></dt> 
<dd>display directory stack in a menu. See &quot;Menus and dialogs&quot; section for controls.</dd> 
<dt><b> :echo</b></dt> 
 
<dt><b>:ec[ho] [&lt;expr&gt;...]</b></dt> 
<dd>evaluate each argument as an expression and output them separated with a space. See help on :let command for a definition of &lt;expr&gt;.</dd> 
<dt><b> :edit</b></dt> 
 
<dt><b>:[range]e[dit] [file...]</b></dt> 
<dd>open selected or passed file(s) in editor. Macros and environment variables are expanded.</dd> 
<dt><b> :else</b></dt> 
 
<dt><b>:el[se]</b></dt> 
<dd>execute commands until next matching :endif if all other conditions didn't match. See also help on :if and :endif commands.</dd> 
<dt><b> :elseif</b></dt> 
 
<dt><b>:elsei[f] {expr1}</b></dt> 
<dd>execute commands until next matching :elseif, :else or :endif if conditions of previous :if and :elseif branches were evaluated to zero. See also help on :if and :endif commands.</dd> 
<dt><b> :empty</b></dt> 
 
<dt><b>:empty</b></dt> 
<dd>permanently remove files from all existing non-empty trash directories (see &quot;Trash directory&quot; section below). Trash directories which are specified via %r and/or %u also get deleted completely. Also remove all operations from undolist that have no sense after :empty and remove all records about files located inside directories from all registers. Removal is performed as background task with undetermined amount of work and can be checked via :jobs menu.</dd> 
<dt><b> :endif</b></dt> 
 
<dt><b>:en[dif]</b></dt> 
<dd>end conditional block. See also help on :if and :else commands.</dd> 
<dt><b> :execute</b></dt> 
 
<dt><b>:exe[cute] [&lt;expr&gt;...]</b></dt> 
<dd>evaluate each argument as an expression and join results separated by a space to get a single string which is then executed as a command-line command. See help on :let command for a definition of &lt;expr&gt;.</dd> 
<dt><b> :exit</b></dt> 
 
<dt><b>:exi[t][!]</b></dt> 
<dd>same as :quit.</dd> 
<dt><b> :file</b></dt> 
 
<dt><b>:f[ile][ &amp;]</b></dt> 
<dd>display menu of programs set for the file type of the current file. &quot; &amp;&quot; forces running associated program in background. See &quot;Menus and dialogs&quot; section for controls.</dd> 
<dt><b>:f[ile] arg[ &amp;]</b></dt> 
<dd>run associated command that begins with the arg skipping opening menu. &quot; &amp;&quot; forces running associated program in background.</dd> 
<dt><b> :filetype</b></dt> 
 
<dt><b>:filet[ype] pattern-list [{descr}]def_prog[ &amp;],[{descr}]prog2[ &amp;],...</b></dt> 
<dd>associate given program list to each of the patterns. Associated program (command) is used by handlers of l and Enter keys (and also in the :file menu). If you need to insert comma into command just double it (&quot;,,&quot;). Space followed by an ampersand as two last characters of a command means running of the command in the background. Optional description can be given to each command to ease understanding of what command will do in the :file menu. Vifm will try the rest of the programs for an association when the default isn't found. When program entry doesn't contain any of vifm macros, name of current file is appended as if program entry ended with %c macro on *nix and %&quot;c on Windows. On Windows path to executables containing spaces can (and should be for correct work with such paths) be double quoted. See &quot;Patterns&quot; section below for pattern definition and &quot;Selection&quot; section for how selection is handled. See also &quot;Automatic FUSE mounts&quot; section below. Example for zip archives and several actions:  <pre>  filetype *.zip,*.jar,*.war,*.ear
         \ {Mount with fuse-zip}
         \ FUSE_MOUNT|fuse-zip %SOURCE_FILE %DESTINATION_DIR,
         \ {View contents}
         \ zip -sf %c | less,
         \ {Extract here}
         \ tar -xf %c,
    </pre> <p>Note that on OS X when `open` is used to call an app, vifm is unable to check whether that app is actually available. So if automatic skipping of programs that aren't there is desirable, `open` should be replaced with an actual command.</p> </dd> 
<dt><b>:filet[ype] filename</b></dt> 
<dd>list (in menu mode) currently registered patterns that match specified file name. Same as &quot;:filextype filename&quot;.</dd> 
<dt><b> :filextype</b></dt> 
 
<dt><b>:filex[type] pattern-list [{ description }] def_program,program2,...</b></dt> 
<dd>same as :filetype, but this command is ignored if not running in X. In X :filextype is equal to :filetype. See &quot;Patterns&quot; section below for pattern definition and &quot;Selection&quot; section for how selection is handled. See also &quot;Automatic FUSE mounts&quot; section below. <p>For example, consider the following settings (the order might seem strange, but it's for the demonstration purpose):</p>  <pre>  filetype *.html,*.htm
          \ {View in lynx}
          \ lynx
  filextype *.html,*.htm
          \ {Open with dwb}
          \ dwb %f %i &amp;,
  filetype *.html,*.htm
          \ {View in links}
          \ links
  filextype *.html,*.htm
          \ {Open with firefox}
          \ firefox %f &amp;,
          \ {Open with uzbl}
          \ uzbl-browser %f %i &amp;,
    </pre> <p>If you're using vifm inside a terminal emulator that is running in graphical environment (when X is used on *nix; always on Windows), vifm attempts to run application in this order:</p> <p>1. lynx <br/> 2. dwb <br/> 3. links <br/> 4. firefox <br/> 5. uzbl</p> <p>If there is no graphical environment (checked by presence of non-empty $DISPLAY or $WAYLAND_DISPLAY environment variable on *nix; never happens on Windows), the list will look like:</p> <p>1. lynx <br/> 2. links</p> <p>Just as if all :filextype commands were not there.</p> <p>The purpose of such differentiation is to allow comfortable use of vifm with same settings in desktop environment/through remote connection (SSH)/in native console.</p> <p>Note that on OS X $DISPLAY isn't defined unless you define it, so :filextype should be used only if you set $DISPLAY in some way.</p> </dd> 
<dt><b>:filext[ype] filename</b></dt> 
<dd>list (in menu mode) currently registered patterns that match specified file name. Same as &quot;:filetype filename&quot;.</dd> 
<dt><b> :fileviewer</b></dt> 
 
<dt><b>:filev[iewer] pattern-list command1,command2,...</b></dt> 
<dd>register specified list of commands as viewers for each of the patterns. Viewer is a command which output is captured and displayed in one of the panes of vifm after pressing &quot;e&quot; or running :view command. When the command doesn't contain any of vifm macros, name of current file is appended as if command ended with %c macro. Comma escaping and missing commands processing rules as for :filetype apply to this command. See &quot;Patterns&quot; section below for pattern definition. Supports Lua handlers. <p>Example for zip archives:</p> <pre>  fileviewer *.zip,*.jar,*.war,*.ear zip -sf %c, echo &quot;No zip to preview:&quot;
    </pre> </dd> 
<dt><b>:filev[iewer] filename</b></dt> 
<dd>list (in menu mode) currently registered patterns that match specified filename.</dd> 
<dt><b> :filter</b></dt> 
 
<dt><b>:filter[!] {pattern}</b></dt> 
<dd>filter files matching the pattern out of directory listings. '!' controls state of filter inversion after updating filter value (see also 'cpoptions' description). Filter is matched case sensitively on *nix and case insensitively on Windows. See &quot;File Filters&quot; and &quot;Patterns&quot; sections. <p>Example:</p> <pre>  &quot; filter all files ending in .o from the filelist.
  :filter /.o$/
    </pre>  </dd> 
<dt><b>:filter[!] {empty-pattern}</b></dt> 
<dd>same as above, but use last search pattern as pattern value. <p>Example:</p> <pre>  :filter //I
    </pre>  </dd> 
<dt><b>:filter</b></dt> 
<dd>reset filter (set it to an empty string) and show all files.</dd> 
<dt><b>:filter!</b></dt> 
<dd>same as :invert.</dd> 
<dt><b>:filter?</b></dt> 
<dd>show information on local, name and auto filters.</dd> 
<dt><b> :find</b></dt> 
 
<dt><b>:[range]fin[d] pattern</b></dt> 
<dd>display results of find command in the menu. Searches among selected files if any. Accepts macros. By default the command relies on the external &quot;find&quot; utility, which can be customized by altering value of the 'findprg' option.</dd> 
<dt><b>:[range]fin[d] -opt...</b></dt> 
<dd>same as :find above, but user defines all find arguments. Searches among selected files if any.</dd> 
<dt><b>:[range]fin[d] path -opt...</b></dt> 
<dd>same as :find above, but user defines all find arguments. Ignores selection and range.</dd> 
<dt><b>:[range]fin[d]</b></dt> 
<dd>repeat last :find command.</dd> 
<dt><b> :finish</b></dt> 
 
<dt><b>:fini[sh]</b></dt> 
<dd>stop sourcing a script. Can only be used in a vifm script file. This is a quick way to skip the rest of the file.</dd> 
<dt><b> :goto</b></dt> 
 
<dt><b>:go[to]</b></dt> 
<dd>change directory if necessary and put specified path under the cursor. The path should be existing non-root path. Macros and environment variables are expanded.</dd> 
<dt><b> :grep</b></dt> 
 
<dt><b>:[range]gr[ep][!] pattern</b></dt> 
<dd>will show results of grep command in the menu. Add &quot;!&quot; to request inversion of search (look for lines that do not match pattern). Searches among selected files if any and no range given. Ignores binary files by default. By default the command relies on the external &quot;grep&quot; utility, which can be customized by altering value of the 'grepprg' option.</dd> 
<dt><b>:[range]gr[ep][!] -opt...</b></dt> 
<dd>same as :grep above, but user defines all grep arguments, which are not escaped. Searches among selected files if any.</dd> 
<dt><b>:[range]gr[ep][!]</b></dt> 
<dd>repeat last :grep command. &quot;!&quot; of this command inverts &quot;!&quot; in repeated command.</dd> 
<dt><b> :help</b></dt> 
 
<dt><b>:h[elp]</b></dt> 
<dd>show the help file.</dd> 
<dt><b>:h[elp] argument</b></dt> 
<dd>is the same as using ':h argument' in vim. Use vifm-&lt;something&gt; to get help on vifm (tab completion works). This form of the command doesn't work when 'vimhelp' option is off.</dd> 
<dt><b> :hideui</b></dt> 
 
<dt><b>:hideui</b></dt> 
<dd>hide interface to show previous commands' output.</dd> 
<dt><b> :highlight</b></dt> 
 
<dt><b>:hi[ghlight]</b></dt> 
<dd>display information about all highlight groups active at the moment.</dd> 
<dt><b>:hi[ghlight] clear</b></dt> 
<dd>reset all highlighting to builtin defaults and remove all filename-specific rules.</dd> 
<dt><b>:hi[ghlight] clear ( {pat1,pat2,...} | /regexp/ )</b></dt> 
<dd>remove specified rule.</dd> 
<dt><b>:hi[ghlight] ( group-name | column:name | {pat1,pat2,...} | /regexp/ )</b></dt> 
<dd>display information on given highlight group or file name pattern of color scheme used in the active view.</dd> 
<dt><b>:hi[ghlight] ( group-name | column:name | {pat1,pat2,...} | /regexp/[iI] ) cterm=style | ctermfg=color | ctermbg=color | gui=style | guifg=color | guibg=color</b></dt> 
<dd>set style (cterm, gui), foreground (ctermfg, guifg) and/or background (ctermbg, guibg) parameters of highlight group or file name pattern for color scheme used in the active view.</dd>
</dl>
<p>Group names, style values and color names are case insensitive. Note that this doesn't include column names as that would make builtin and custom columns indistinguishable.</p>
<p>Available group-name values: <br/> - Win - color of all windows (views, dialogs, menus) and default color for their content (e.g. regular files in views) <br/> - AuxWin - color of auxiliary areas of windows <br/> - OtherWin - color of inactive pane <br/> - Border - color of vertical parts of the border <br/> - TabLine - tab line color (for 'tabscope' set to &quot;global&quot;) <br/> - TabLineSel - color of the tip of selected tab (regardless of 'tabscope') <br/> - TopLine - top line color of the other pane <br/> - TopLineSel - top line color of the current pane <br/> - CmdLine - the command line/status bar color <br/> - ErrorMsg - color of error messages in the status bar <br/> - StatusLine - color of the line above the status bar <br/> - JobLine - color of job line that appears above the status line <br/> - WildBox - color of the wild menu <br/> - WildMenu - color of the selected wild menu item <br/> - SuggestBox - color of key suggestion box <br/> - CurrLine - line at cursor position in active view <br/> - OtherLine - line at cursor position in inactive view <br/> - OddLine - color of every second entry line in a pane <br/> - LineNr - line number column of views <br/> - Selected - color of selected files <br/> - Directory - color of directories <br/> - Link - color of symbolic links in the views <br/> - BrokenLink - color of broken symbolic links <br/> - HardLink - color of regular files with more than one hard link <br/> - Socket - color of sockets <br/> - Device - color of block and character devices <br/> - Executable - color of executable files <br/> - Fifo - color of fifo pipes <br/> - CmpMismatch - color of mismatched files in side-by-side comparison by path <br/> - CmpUnmatched - comparison file entry that has no pair in the other pane <br/> - CmpBlank - entry placeholder in a compare view, paired with CmpUnmatched <br/> - User1..User20 - 20 colors which can be used via %* 'statusline' macro</p>
<p>Column names match names of columns of |vifm-'viewcolumns'| option, which in turn are based on values of |vifm-'sort'| and custom columns added from Lua. Regardless of the source, columns are specified as &quot;column:{name}&quot;, for example:</p>
<pre>  highlight column:fileext ctermfg=red
</pre>
<p>Available style values (some of them can be combined): <br/> - bold <br/> - underline <br/> - reverse or inverse <br/> - standout <br/> - italic (on unsupported systems becomes reverse) <br/> - combine - add attributes of current group to attributes of the parent in group hierarchy (see below) instead of replacing them <br/> - none</p>
<p>Available colors: <br/> - -1 or default or none - default or transparent <br/> - black and lightblack <br/> - red and lightred <br/> - green and lightgreen <br/> - yellow and lightyellow <br/> - blue and lightblue <br/> - magenta and lightmagenta <br/> - cyan and lightcyan <br/> - white and lightwhite <br/> - 0-255 - corresponding colors from 256-color palette (for ctermfg and ctermbg) <br/> - #rrggbb - direct (&quot;gui&quot;, &quot;true&quot;, 24-bit) color in hex-notation, each of the three components are in the range 0x00 to 0xff (for guifg and guibg)</p>
<p>Light versions of colors are regular colors with bold attribute set automatically in terminals that have less than 16 colors. So order of arguments of :highlight command is important and it's better to put &quot;cterm&quot; in front of others to prevent it from overwriting attributes set by &quot;ctermfg&quot; or &quot;ctermbg&quot; arguments.</p>
<p>For convenience of color scheme authors xterm-like names for 256 color palette is also supported. The mapping is taken from http://vim.wikia.com/wiki/Xterm256_color_names_for_console_Vim <br/> Duplicated entries were altered by adding an underscore followed by numerical suffix.</p>
<p> <br/> 0 Black 86 Aquamarine1 172 Orange3 <br/> 1 Red 87 DarkSlateGray2 173 LightSalmon3_2 <br/> 2 Green 88 DarkRed_2 174 LightPink3 <br/> 3 Yellow 89 DeepPink4_2 175 Pink3 <br/> 4 Blue 90 DarkMagenta 176 Plum3 <br/> 5 Magenta 91 DarkMagenta_2 177 Violet <br/> 6 Cyan 92 DarkViolet 178 Gold3_2 <br/> 7 White 93 Purple 179 LightGoldenrod3 <br/> 8 LightBlack 94 Orange4_2 180 Tan <br/> 9 LightRed 95 LightPink4 181 MistyRose3 <br/> 10 LightGreen 96 Plum4 182 Thistle3 <br/> 11 LightYellow 97 MediumPurple3 183 Plum2 <br/> 12 LightBlue 98 MediumPurple3_2 184 Yellow3_2 <br/> 13 LightMagenta 99 SlateBlue1 185 Khaki3 <br/> 14 LightCyan 100 Yellow4 186 LightGoldenrod2 <br/> 15 LightWhite 101 Wheat4 187 LightYellow3 <br/> 16 Grey0 102 Grey53 188 Grey84 <br/> 17 NavyBlue 103 LightSlateGrey 189 LightSteelBlue1 <br/> 18 DarkBlue 104 MediumPurple 190 Yellow2 <br/> 19 Blue3 105 LightSlateBlue 191 DarkOliveGreen1 <br/> 20 Blue3_2 106 Yellow4_2 192 DarkOliveGreen1_2 <br/> 21 Blue1 107 DarkOliveGreen3 193 DarkSeaGreen1_2 <br/> 22 DarkGreen 108 DarkSeaGreen 194 Honeydew2 <br/> 23 DeepSkyBlue4 109 LightSkyBlue3 195 LightCyan1 <br/> 24 DeepSkyBlue4_2 110 LightSkyBlue3_2 196 Red1 <br/> 25 DeepSkyBlue4_3 111 SkyBlue2 197 DeepPink2 <br/> 26 DodgerBlue3 112 Chartreuse2_2 198 DeepPink1 <br/> 27 DodgerBlue2 113 DarkOliveGreen3_2 199 DeepPink1_2 <br/> 28 Green4 114 PaleGreen3_2 200 Magenta2_2 <br/> 29 SpringGreen4 115 DarkSeaGreen3 201 Magenta1 <br/> 30 Turquoise4 116 DarkSlateGray3 202 OrangeRed1 <br/> 31 DeepSkyBlue3 117 SkyBlue1 203 IndianRed1 <br/> 32 DeepSkyBlue3_2 118 Chartreuse1 204 IndianRed1_2 <br/> 33 DodgerBlue1 119 LightGreen_2 205 HotPink <br/> 34 Green3 120 LightGreen_3 206 HotPink_2 <br/> 35 SpringGreen3 121 PaleGreen1 207 MediumOrchid1_2 <br/> 36 DarkCyan 122 Aquamarine1_2 208 DarkOrange <br/> 37 LightSeaGreen 123 DarkSlateGray1 209 Salmon1 <br/> 38 DeepSkyBlue2 124 Red3 210 LightCoral <br/> 39 DeepSkyBlue1 125 DeepPink4_3 211 PaleVioletRed1 <br/> 40 Green3_2 126 MediumVioletRed 212 Orchid2 <br/> 41 SpringGreen3_2 127 Magenta3 213 Orchid1 <br/> 42 SpringGreen2 128 DarkViolet_2 214 Orange1 <br/> 43 Cyan3 129 Purple_2 215 SandyBrown <br/> 44 DarkTurquoise 130 DarkOrange3 216 LightSalmon1 <br/> 45 Turquoise2 131 IndianRed 217 LightPink1 <br/> 46 Green1 132 HotPink3 218 Pink1 <br/> 47 SpringGreen2_2 133 MediumOrchid3 219 Plum1 <br/> 48 SpringGreen1 134 MediumOrchid 220 Gold1 <br/> 49 MediumSpringGreen 135 MediumPurple2 221 LightGoldenrod2_2 <br/> 50 Cyan2 136 DarkGoldenrod 222 LightGoldenrod2_3 <br/> 51 Cyan1 137 LightSalmon3 223 NavajoWhite1 <br/> 52 DarkRed 138 RosyBrown 224 MistyRose1 <br/> 53 DeepPink4 139 Grey63 225 Thistle1 <br/> 54 Purple4 140 MediumPurple2_2 226 Yellow1 <br/> 55 Purple4_2 141 MediumPurple1 227 LightGoldenrod1 <br/> 56 Purple3 142 Gold3 228 Khaki1 <br/> 57 BlueViolet 143 DarkKhaki 229 Wheat1 <br/> 58 Orange4 144 NavajoWhite3 230 Cornsilk1 <br/> 59 Grey37 145 Grey69 231 Grey100 <br/> 60 MediumPurple4 146 LightSteelBlue3 232 Grey3 <br/> 61 SlateBlue3 147 LightSteelBlue 233 Grey7 <br/> 62 SlateBlue3_2 148 Yellow3 234 Grey11 <br/> 63 RoyalBlue1 149 DarkOliveGreen3_3 235 Grey15 <br/> 64 Chartreuse4 150 DarkSeaGreen3_2 236 Grey19 <br/> 65 DarkSeaGreen4 151 DarkSeaGreen2 237 Grey23 <br/> 66 PaleTurquoise4 152 LightCyan3 238 Grey27 <br/> 67 SteelBlue 153 LightSkyBlue1 239 Grey30 <br/> 68 SteelBlue3 154 GreenYellow 240 Grey35 <br/> 69 CornflowerBlue 155 DarkOliveGreen2 241 Grey39 <br/> 70 Chartreuse3 156 PaleGreen1_2 242 Grey42 <br/> 71 DarkSeaGreen4_2 157 DarkSeaGreen2_2 243 Grey46 <br/> 72 CadetBlue 158 DarkSeaGreen1 244 Grey50 <br/> 73 CadetBlue_2 159 PaleTurquoise1 245 Grey54 <br/> 74 SkyBlue3 160 Red3_2 246 Grey58 <br/> 75 SteelBlue1 161 DeepPink3 247 Grey62 <br/> 76 Chartreuse3_2 162 DeepPink3_2 248 Grey66 <br/> 77 PaleGreen3 163 Magenta3_2 249 Grey70 <br/> 78 SeaGreen3 164 Magenta3_3 250 Grey74 <br/> 79 Aquamarine3 165 Magenta2 251 Grey78 <br/> 80 MediumTurquoise 166 DarkOrange3_2 252 Grey82 <br/> 81 SteelBlue1_2 167 IndianRed_2 253 Grey85 <br/> 82 Chartreuse2 168 HotPink3_2 254 Grey89 <br/> 83 SeaGreen2 169 HotPink2 255 Grey93 <br/> 84 SeaGreen1 170 Orchid <br/> 85 SeaGreen1_2 171 MediumOrchid1</p>
<p>There are two colors (foreground and background) and only one bold attribute. Thus single bold attribute affects both colors when &quot;reverse&quot; attribute is used in vifm run inside terminal emulator. At the same time linux native console can handle boldness of foreground and background colors independently, but for consistency with terminal emulators this is available only implicitly by using light versions of colors. This behaviour might be changed in the future.</p>
<p>Although vifm supports 256 colors in a sense they are supported by UI drawing library, whether you will be able to use all of them highly depends on your terminal. To set up terminal properly, make sure that $TERM in the environment you run vifm is set to name of 256-color terminal (on *nixes it can also be set via X resources), e.g. xterm-256color. One can find list of available terminal names by listing /usr/lib/terminfo/. Number of colors supported by terminal with current settings can be checked via &quot;tput colors&quot; command.</p>
<p>In order to use 24-bit colors one needs a terminal that supports them, corresponding terminfo record (probably ends in &quot;-direct&quot; like in &quot;xterm-direct&quot;) and $TERM pointing to it. When vifm detects direct color support &quot;cterm*&quot; values are ignored for groups which have at least one of &quot;gui*&quot; values set, otherwise they are used after translating via a builtin palette.</p>
<p>Here is the hierarchy of highlight groups, which you need to know for using transparency: <br/> JobLine <br/> SuggestBox <br/> StatusLine <br/> WildBox <br/> WildMenu <br/> User1..User20 <br/> Border <br/> CmdLine <br/> ErrorMsg <br/> Win <br/> OtherWin <br/> AuxWin <br/> OddLine <br/> Column highlights <br/> File name specific highlights <br/> Directory <br/> Link <br/> BrokenLink <br/> HardLink <br/> Socket <br/> Device <br/> Fifo <br/> Executable <br/> CmpMismatch <br/> CmpUnmatched <br/> CmpBlank <br/> Selected <br/> CurrLine <br/> LineNr (in active pane) <br/> OtherLine <br/> LineNr (in inactive pane) <br/> TopLine <br/> TopLineSel <br/> TabLineSel (for pane tabs) <br/> User1..User20 <br/> TabLine <br/> TabLineSel <br/> User1..User20</p>
<p>&quot;none&quot; means default terminal color for highlight groups at the first level of the hierarchy and transparency for all others.</p>
<p>Here file name specific highlights mean those configured via globs ({}) or regular expressions (//). At most one of them is applied per file entry, namely the first that matches file name, hence order of :highlight commands might be important in certain cases.</p>
<dl> 
<dt><b> :history</b></dt> 
 
<dt><b>:his[tory]</b></dt> 
<dd>display a menu with list of visited directories. See &quot;Menus and dialogs&quot; section for controls.</dd> 
<dt><b>:his[tory] x</b></dt> 
<dd>x can be: <br/> d[ir] or . show directory history. <br/> c[md] or : show command line history. <br/> s[earch] or / show search history and search forward on l key. <br/> f[search] or / show search history and search forward on l key. <br/> b[search] or ? show search history and search backward on l key. <br/> i[nput] or @ show prompt history (e.g. on one file renaming). <br/> fi[lter] or = show local filter history (see description of the &quot;=&quot; normal mode command). <br/> e[xprreg] show expression register history (see description of Ctrl+R = in command-line mode). <br/> mc[md] show command-line history of menus. <br/> See &quot;Menus and dialogs&quot; section for controls.</dd> 
<dt><b> :histnext</b></dt> 
 
<dt><b>:histnext</b></dt> 
<dd>same as &lt;c-i&gt;. The main use case for this command is to work around the common pain point of &lt;tab&gt; and &lt;c-i&gt; being the same ASCII character: one could alter the terminal emulator settings to emit, for example, the `F1` keycode when Ctrl-I is pressed, then `:noremap &lt;f1&gt; :histnext&lt;cr&gt;` in vifm, add &quot;t&quot; flag to the 'cpoptions', and thus have both &lt;c-i&gt; and &lt;tab&gt; working as expected.</dd> 
<dt><b> :histprev</b></dt> 
 
<dt><b>:histprev</b></dt> 
<dd>same as &lt;c-o&gt;.</dd> 
<dt><b> :if</b></dt> 
 
<dt><b>:if {expr1}</b></dt> 
<dd>start conditional block. Commands are executed until next matching :elseif, :else or :endif command if {expr1} evaluates to non-zero, otherwise they are ignored. An error during evaluation of {expr1} results in not taking any conditional branches (not even an else-branch). See also help on :else and :endif commands. <p>Example:</p> <pre>  if $TERM == 'screen.linux'
      highlight CurrLine ctermfg=lightwhite ctermbg=lightblack
  elseif $TERM == 'tmux'
      highlight CurrLine cterm=reverse ctermfg=black ctermbg=white
  else
      highlight CurrLine cterm=bold,reverse ctermfg=black ctermbg=white
  endif
    </pre> </dd> 
<dt><b> :invert</b></dt> 
 
<dt><b>:invert [f]</b></dt> 
<dd>invert file name filter.</dd> 
<dt><b>:invert? [f]</b></dt> 
<dd>show current filter state.</dd> 
<dt><b>:invert s</b></dt> 
<dd>invert selection.</dd> 
<dt><b>:invert o</b></dt> 
<dd>invert sorting order of the primary sorting key.</dd> 
<dt><b>:invert? o</b></dt> 
<dd>show sorting order of the primary sorting key.</dd> 
<dt><b> :jobs</b></dt> 
 
<dt><b>:jobs</b></dt> 
<dd>display menu of current backgrounded processes. See &quot;Menus and dialogs&quot; section for controls.</dd> 
<dt><b> :keepsel</b></dt> 
 
<dt><b>:keepsel [command...]</b></dt> 
<dd>preserve selection during some :command by default. Note that this doesn't save and restore selection to preserve it no matter what, but precludes its clearing at the end of a command and thus won't help if selection is cleared explicitly during operation. <p>Example:</p> <pre>  :keepsel view
    </pre> </dd> 
<dt><b> :let</b></dt> 
 
<dt><b>:let $ENV_VAR = &lt;expr&gt;</b></dt> 
<dd>set an environment variable. Warning: setting environment variable to an empty string on Windows removes it.</dd> 
<dt><b>:let $ENV_VAR .= &lt;expr&gt;</b></dt> 
<dd>append value to environment variable.</dd> 
<dt><b>:let &amp;[l:|g:]opt = &lt;expr&gt;</b></dt> 
<dd>assign an option.</dd> 
<dt><b>:let &amp;[l:|g:]opt .= &lt;expr&gt;</b></dt> 
<dd>append value to string option.</dd> 
<dt><b>:let &amp;[l:|g:]opt += &lt;expr&gt;</b></dt> 
<dd>increasing option value, adding sub-values.</dd> 
<dt><b>:let &amp;[l:|g:]opt -= &lt;expr&gt;</b></dt> 
<dd>decreasing option value, removing sub-values.</dd> 
<dt>Where &lt;expr&gt; could be a single-quoted string, double-quoted string, an environment variable, function call or a concatanation of any of them in any order using the '.' operator. Any whitespace is ignored.</dt> 
 
<dt><b> :locate</b></dt> 
 
<dt><b>:locate filename</b></dt> 
<dd>use &quot;locate&quot; command to create a menu of filenames. Selecting a file from the menu will reload the current file list in vifm to show the selected file. By default the command relies on the external &quot;locate&quot; utility (it's assumed that its database is already built), which can be customized by altering value of the 'locateprg' option. See &quot;Menus and dialogs&quot; section for controls.</dd> 
<dt><b>:locate</b></dt> 
<dd>repeat last :locate command.</dd> 
<dt><b> :ls</b></dt> 
 
<dt><b>:ls</b></dt> 
<dd>list windows of an active terminal multiplexer if one is in use. This is achieved by issuing a proper command to the terminal multiplexer, thus the list is not handled by vifm.</dd> 
<dt><b> :lstrash</b></dt> 
 
<dt><b>:lstrash</b></dt> 
<dd>display a menu listing files in a trash. Each element of the list is the original path of a deleted file, thus the list can contain duplicates. See &quot;Menus and dialogs&quot; section for controls.</dd> 
<dt><b> :mark</b></dt> 
 
<dt><b>:[range]ma[rk][?] x [/full/dir/path [filename]]</b></dt> 
<dd>set mark x (a-zA-Z0-9) at /full/dir/path and filename. By default current file in current directory is used. If no filename was given and /full/dir/path is current directory, then the last file of the [range] is used. Question mark stops the command from overwriting an existing mark. Macros and environment variables are expanded.</dd> 
<dt><b> :marks</b></dt> 
 
<dt><b>:marks</b></dt> 
<dd>create a pop-up menu of marks. See &quot;Menus and dialogs&quot; section for controls.</dd> 
<dt><b>:marks list ...</b></dt> 
<dd>display the contents of the marks that are mentioned in list.</dd> 
<dt><b> :media</b></dt> 
 
<dt><b>:media</b></dt> 
<dd>only for *nix <br/> display media management menu. See &quot;Menus and dialogs&quot; section for controls. See also 'mediaprg' option.</dd> 
<dt><b> :messages</b></dt> 
 
<dt><b>:mes[sages]</b></dt> 
<dd>display the history of the status bar messages (up to 50 items).</dd> 
<dt><b> :mkdir</b></dt> 
 
<dt><b>:[line]mkdir[!] dir ...</b></dt> 
<dd>create directories at specified paths. The [line] can be used to pick node in a tree-view. &quot;!&quot; means make parent directories as needed. Macros are expanded.</dd> 
<dt><b> :move</b></dt> 
 
<dt><b>:[range]m[ove][!?][ &amp;]</b></dt> 
<dd>move files to directory of other view. With &quot;?&quot; prompts for destination file names in an editor. &quot;!&quot; forces overwrite.</dd> 
<dt><b>:[range]m[ove][!] path[ &amp;]</b></dt> 
<dd>move files to directory specified with the path (absolute or relative to directory of other view). &quot;!&quot; forces overwrite.</dd> 
<dt><b>:[range]m[ove][!] name1 name2...[ &amp;]</b></dt> 
<dd>move files to directory of other view giving each next file a corresponding name from the argument list. &quot;!&quot; forces overwrite.</dd> 
<dt><b>:[range]m[ove][!?] -skip ...[ &amp;]</b></dt> 
<dd>see &quot;-skip parameter&quot; section below.</dd> 
<dt><b> :nohlsearch</b></dt> 
 
<dt><b>:noh[lsearch]</b></dt> 
<dd>clear selection in current pane.</dd> 
<dt><b> :normal</b></dt> 
 
<dt><b>:norm[al][!] commands</b></dt> 
<dd>execute normal mode commands. If &quot;!&quot; is used, user defined mappings are ignored. Unfinished last command is aborted as if &lt;esc&gt; or &lt;c-c&gt; was typed. A &quot;:&quot; should be completed as well. Commands can't start with a space, so put a count of 1 (one) before it.</dd> 
<dt><b> :only</b></dt> 
 
<dt><b>:on[ly]</b></dt> 
<dd>switch to a one window view.</dd> 
<dt><b> :open</b></dt> 
 
<dt><b>:[range]o[pen]</b></dt> 
<dd>open current file, selection or files in the range as if Enter was pressed.</dd> 
<dt><b> :plugin</b></dt> 
 
<dt><b>:plugin load</b></dt> 
<dd>loads all plugins. To be used in configuration file to manually load plugins at an earlier point. The plugins can be loaded only once, additional calls will do nothing.</dd> 
<dt><b>:plugin blacklist {plugin}</b></dt> 
<dd>adds {plugin} to the list of plugins to be ignored.</dd> 
<dt><b>:plugin whitelist {plugin}</b></dt> 
<dd>adds {plugin} to the list of plugins to be loaded while ignoring all other plugins. This list should normally be empty.</dd> 
<dt><b> :plugins</b></dt> 
 
<dt><b>:plugins</b></dt> 
<dd>open plugins menu. See &quot;Menus and dialogs&quot; section for controls.</dd> 
<dt><b> :popd</b></dt> 
 
<dt><b>:popd</b></dt> 
<dd>remove pane directories from stack.</dd> 
<dt><b> :pushd</b></dt> 
 
<dt><b>:pushd[!] /curr/dir [/other/dir]</b></dt> 
<dd>add pane directories to stack and process arguments like :cd command.</dd> 
<dt><b>:pushd</b></dt> 
<dd>exchange the top two items of the directory stack.</dd> 
<dt><b> :put</b></dt> 
 
<dt><b>:[line]pu[t][!] [reg] [ &amp;]</b></dt> 
<dd>put files from specified register (&quot; by default) into current directory. The [line] can be used to pick node in a tree-view. &quot;!&quot; moves files &quot;!&quot; moves files from their original location instead of copying them. During this operation no confirmation dialogs will be shown, all checks are performed beforehand.</dd> 
<dt><b> :pwd</b></dt> 
 
<dt><b>:pw[d]</b></dt> 
<dd>show the present working directory.</dd> 
<dt><b> :qall</b></dt> 
 
<dt><b>:qa[ll][!]</b></dt> 
<dd>exit vifm (add ! to skip saving changes and checking for active backgrounded commands).</dd> 
<dt><b> :quit</b></dt> 
 
<dt><b>:q[uit][!]</b></dt> 
<dd>if there is more than one tab, close the current one, otherwise exit vifm (add ! to skip saving state and checking for active backgrounded commands).</dd> 
<dt><b> :redraw</b></dt> 
 
<dt><b>:redr[aw]</b></dt> 
<dd>redraw the screen immediately.</dd> 
<dt><b> :regedit</b></dt> 
 
<dt><b>:rege[dit] [{reg}]</b></dt> 
<dd>edit register contents using external editor. If {reg} is omitted, unnamed register will be edited by default. Edited paths are normalized (no extra `.`, `..`, `/`, etc.) and all relative paths are treated as starting in the directory of the current view.</dd> 
<dt><b> :registers</b></dt> 
 
<dt><b>:reg[isters]</b></dt> 
<dd>display menu with registers content.</dd> 
<dt><b>:reg[isters] list ...</b></dt> 
<dd>display the contents of the numbered and named registers that are mentioned in list (for example &quot;az to display &quot;&quot;, &quot;a and &quot;z content).</dd> 
<dt><b> :regular</b></dt> 
 
<dt><b>:regular</b></dt> 
 
<dt>switch to regular view leaving custom view.</dt> 
<dd><b> :rename</b></dd> 
<dt><b>:[range]rename[!]</b></dt> 
<dd>rename files by editing their names in an editor. &quot;!&quot; renames files recursively in subdirectories. See &quot;External Renaming&quot; section.</dd> 
<dt><b>:[range]rename name1 name2...</b></dt> 
<dd>rename each of selected files to a corresponding name.</dd> 
<dt><b> :restart</b></dt> 
 
<dt><b>:restart</b></dt> 
<dd>free a lot of things (histories, commands, etc.), reread vifminfo, vifmrc and session files and run startup commands passed in the argument list, thus losing all unsaved changes (e.g. recent history or keys mapped after starting this instance). Session that wasn't yet stored gets reset. <p>While many things get reset, some basic UI state and current locations are preserved, including tabs.</p> </dd> 
<dt><b>:restart full</b></dt> 
<dd>variation of :restart that makes no attempt to preserve anything.</dd> 
<dt><b> :restore</b></dt> 
 
<dt><b>:[range]restore</b></dt> 
<dd>restore file from trash directory, doesn't work outside one of trash directories. See &quot;Trash directory&quot; section below.</dd> 
<dt><b> :rlink</b></dt> 
 
<dt><b>:[range]rlink[!?]</b></dt> 
<dd>create relative symbolic links to files in directory of other view. With &quot;?&quot; prompts for destination file names in an editor. &quot;!&quot; forces overwrite.</dd> 
<dt><b>:[range]rlink[!] path</b></dt> 
<dd>create relative symbolic links of files in directory specified with the path (absolute or relative to directory of other view). &quot;!&quot; forces overwrite.</dd> 
<dt><b>:[range]rlink[!] name1 name2...</b></dt> 
<dd>create relative symbolic links of files in directory of other view giving each next link a corresponding name from the argument list. &quot;!&quot; forces overwrite.</dd> 
<dt><b>:[range]rlink[!?] -skip ...[ &amp;]</b></dt> 
<dd>see &quot;-skip parameter&quot; section below.</dd> 
<dt><b> :screen</b></dt> 
 
<dt><b>:screen</b></dt> 
<dd>toggle whether to use the terminal multiplexer or not. <br/> A terminal multiplexer uses pseudo terminals to allow multiple windows to be used in the console or in a single xterm. Starting vifm from terminal multiplexer with appropriate support turned on will cause vifm to open a new terminal multiplexer window for each new file edited or program launched from vifm. <br/> This requires screen version 3.9.9 or newer for the screen -X argument or tmux (1.8 version or newer is recommended).</dd> 
<dt><b>:screen!</b></dt> 
<dd>enable integration with terminal multiplexers.</dd> 
<dt><b>:screen?</b></dt> 
<dd>display whether integration with terminal multiplexers is enabled.</dd>
</dl>
<p>Note: the command is called screen for historical reasons (when tmux wasn't yet supported) and might be changed in future releases, or get an alias.</p>
<dl> 
<dt><b> :select</b></dt> 
 
<dt><b>:[range]select</b></dt> 
<dd>select files in the given range (current file if no range is given).</dd> 
<dt><b>:select {pattern}</b></dt> 
<dd>select files that match specified pattern. Possible {pattern} forms are described in &quot;Patterns&quot; section below. Trailing slash for directories is taken into account, so `:select! */ | invert s` selects only files.</dd> 
<dt><b>:select //[iI]</b></dt> 
<dd>same as item above, but reuses last search pattern.</dd> 
<dt><b>:select !{external command}</b></dt> 
<dd>select files from the list supplied by external command. Files are matched by full paths, relative paths are converted to absolute ones beforehand.</dd> 
<dt><b>:[range]select! [{pattern}]</b></dt> 
<dd>same as above, but resets previously selected items before proceeding.</dd> 
<dt><b> :session</b></dt> 
 
<dt><b>:session?</b></dt> 
<dd>print name of the current session.</dd> 
<dt><b>:session</b></dt> 
<dd>detach current session without saving it. Resets v:session.</dd> 
<dt><b>:session name</b></dt> 
<dd>create or load and switch to a session with the specified name. Name can't contain slashes. Session active at the moment is saved before the switch. Session is also automatically saved when quitting the application in usual ways. Sets v:session.</dd> 
<dt><b>:session -</b></dt> 
<dd>switch to a previous session if it still exists (wasn't removed or detached from without saving).</dd> 
<dt><b> :set</b></dt> 
 
<dt><b>:se[t]</b></dt> 
<dd>display all options that differ from their default value.</dd> 
<dt><b>:se[t] all</b></dt> 
<dd>display all options.</dd> 
<dt><b>:se[t] opt1=val1 opt2='val2' opt3=&quot;val3&quot; ...</b></dt> 
<dd>sets given options. For local options both values are set. <br/> You can use following syntax: <br/> - for all options - option, option? and option&amp; <br/> - for boolean options - nooption, invoption and option! <br/> - for integer options - option=x, option+=x and option-=x <br/> - for string options - option=x and option+=x <br/> - for string list options - option=x, option+=x, option-=x and option^=x <br/> - for enumeration options - option=x, option+=x and option-=x <br/> - for set options - option=x, option+=x, option-=x and option^=x <br/> - for charset options - option=x, option+=x, option-=x and option^=x <p>the meaning: <br/> - option - turn option on (for boolean) or print its value (for all others) <br/> - nooption - turn option off <br/> - invoption - invert option state <br/> - option! - invert option state <br/> - option? - print option value <br/> - option&amp; - reset option to its default value <br/> - option=x or option:x - set option to x <br/> - option+=x - add/append x to option <br/> - option-=x - remove (or subtract) x from option <br/> - option^=x - toggle x presence among values of the option</p> <p>Option name can be prepended and appended by any number of whitespace characters.</p> </dd> 
<dt><b> :setglobal</b></dt> 
 
<dt><b>:setg[lobal]</b></dt> 
<dd>display all global options that differ from their default value.</dd> 
<dt><b>:setg[lobal] all</b></dt> 
<dd>display all global options.</dd> 
<dt><b>:setg[lobal] opt1=val1 opt2='val2' opt3=&quot;val3&quot; ...</b></dt> 
<dd>same as :set, but changes/prints only global options or global values of local options. Changes to the latter might be not visible until directory is changed.</dd> 
<dt><b> :setlocal</b></dt> 
 
<dt><b>:setl[ocal]</b></dt> 
<dd>display all local options that differ from their default value.</dd> 
<dt><b>:setl[ocal] all</b></dt> 
<dd>display all local options.</dd> 
<dt><b>:setl[ocal] opt1=val1 opt2='val2' opt3=&quot;val3&quot; ...</b></dt> 
<dd>same as :set, but changes/prints only local values of local options.</dd> 
<dt><b> :shell</b></dt> 
 
<dt><b>:sh[ell][!]</b></dt> 
<dd>start a shell in current directory. &quot;!&quot; suppresses spawning dedicated window of terminal multiplexer for a shell. To make vifm adaptive to environment it uses $SHELL if it's defined, otherwise 'shell' value is used.  </dd> 
<dt><b> :siblnext</b></dt> 
 
<dt><b>:[count]siblnext[!]</b></dt> 
<dd> <p>change directory to [count]th next sibling directory after current path using value of global sort option of current pane. &quot;!&quot; enables wrapping.</p> <p>For example, say, you're at /boot and root listing starts like this:</p> <p> <br/> bin/ <br/> boot/ <br/> dev/ <br/> ...</p> <p>Issuing :siblnext will navigate to /dev.</p>  </dd> 
<dt><b> :siblprev</b></dt> 
 
<dt><b>:[count]siblprev[!]</b></dt> 
<dd>same as :siblnext, but in the opposite direction.</dd> 
<dt><b> :sort</b></dt> 
 
<dt><b>:sor[t]</b></dt> 
<dd>display dialog with different sorting methods, where one can select the primary sorting key. When 'viewcolumns' options is empty and 'lsview' is off, changing primary sorting key will also affect view look (in particular the second column of the view will be changed). See &quot;Menus and dialogs&quot; section for controls.</dd> 
<dt><b> :source</b></dt> 
 
<dt><b>:so[urce] file</b></dt> 
<dd>read command-line commands from the file.</dd> 
<dt><b> :split</b></dt> 
 
<dt><b>:sp[lit]</b></dt> 
<dd>switch to a two window horizontal view.</dd> 
<dt><b>:sp[lit]!</b></dt> 
<dd>toggle horizontal window splitting.</dd> 
<dt><b>:sp[lit] path</b></dt> 
<dd>splits the window horizontally to show both file directories. Also changes other pane to path (absolute or relative to current directory of active pane).</dd> 
<dt><b> :stop</b></dt> 
 
<dt><b>:st[op]</b></dt> 
<dd>suspend vifm (same as pressing Ctrl-Z). Does nothing if this instance isn't running in a shell. The command exists to allow mapping to the action of Ctrl-Z.</dd> 
<dt><b> :substitute</b></dt> 
 
<dt><b>:[range]s[ubstitute]/pattern/string/[flags]</b></dt> 
<dd>for each file in range replace a match of pattern with string.</dd>
</dl>
<p>String can contain \0...\9 to link to capture groups (\0 - all match, \1 - first group, etc.).</p>
<p>Pattern is stored in search history.</p>
<p>Available flags:</p> <ul> <li>i - ignore case (the 'ignorecase' and 'smartcase' options are not used)</li> <li>I - don't ignore case (the 'ignorecase' and 'smartcase' options are not used)</li> <li>g - substitute all matches in each file name (each g toggles this)</li>
</ul> <dl> 
<dt><b>:[range]s[ubstitute]/pattern</b></dt> 
<dd>substitute pattern with an empty string.</dd> 
<dt><b>:[range]s[ubstitute]//string/[flags]</b></dt> 
<dd>use last pattern from search history.</dd> 
<dt><b>:[range]s[ubstitute]</b></dt> 
<dd>repeat previous substitution command.</dd> 
<dt><b> :sync</b></dt> 
 
<dt><b>:sync [relative path]</b></dt> 
<dd>change the other pane to the current pane directory or to some path relative to the current directory. Using macros is allowed.</dd> 
<dt><b>:sync!</b></dt> 
<dd>change the other pane to the current pane directory and synchronize cursor position. If current pane displays custom list of files, position before entering it is used (current one might not make any sense).  </dd> 
<dt><b>:sync! [location | cursorpos | localopts | filters | filelist | tree | all]...</b></dt> 
<dd>change enumerated properties of the other pane to match corresponding properties of the current pane. Arguments have the following meanings:</dd>
</dl> <ul> <li>location - current directory of the pane;</li> <li>cursorpos - cursor position (doesn't make sense without &quot;location&quot;);</li> <li>localopts - all local options;</li> <li>filters - all filters;</li> <li>filelist - list of files for custom view (implies &quot;location&quot;);</li> <li>tree - tree structure for tree view (implies &quot;location&quot;);</li> <li>all - all of the above.</li>
</ul> <dl> 
<dt><b> :tabclose</b></dt> 
 
<dt><b>:tabc[lose]</b></dt> 
<dd>close current tab, unless it's the only one open at current scope.</dd> 
<dt><b> :tabmove</b></dt> 
 
<dt><b>:tabm[ove] [N]</b></dt> 
<dd>without the argument or with `$` as the argument, current tab becomes the last tab. With the argument, current tab is moved after the tab with the specified number. Argument of `0` moves current tab to the first position.</dd> 
<dt><b> :tabname</b></dt> 
 
<dt><b>:tabname [name]</b></dt> 
<dd>set, update or reset (when no argument is provided) name of the current tab.</dd> 
<dt><b> :tabnew</b></dt> 
 
<dt><b>:tabnew [path]</b></dt> 
<dd>create new tab. Accepts optional path for the new tab. Macros and environment variables are expanded.</dd> 
<dt><b> :tabnext</b></dt> 
 
<dt><b>:tabn[ext]</b></dt> 
<dd>switch to the next tab (wrapping around).</dd> 
<dt><b>:tabn[ext] {n}</b></dt> 
<dd>go to the tab number {n}. Tab numeration starts with 1.</dd> 
<dt><b> :tabonly</b></dt> 
 
<dt><b>:tabo[nly]</b></dt> 
<dd>close all tabs but the current one. Closes pane tabs only at the active side.</dd> 
<dt><b> :tabprevious</b></dt> 
 
<dt><b>:tabp[revious]</b></dt> 
<dd>switch to the previous tab (wrapping around).</dd> 
<dt><b>:tabp[revious] {n}</b></dt> 
<dd>go to the {n}-th previous tab. Note that :tabnext handles its argument differently.</dd> 
<dt><b> :touch</b></dt> 
 
<dt><b>:[line]touch file...</b></dt> 
<dd>create files at specified paths. Aborts on errors. Doesn't update time of existing files. The [line] can be used to pick node in a tree-view. Macros are expanded.</dd> 
<dt><b> :tr</b></dt> 
 
<dt><b>:[range]tr/pattern/string/</b></dt> 
<dd>for each file in range transliterate the characters which appear in pattern to the corresponding character in string. When string is shorter than pattern, it's padded with its last character.</dd> 
<dt><b> :trashes</b></dt> 
 
<dt><b>:trashes</b></dt> 
<dd>lists all valid trash directories in a menu. Only non-empty and writable trash directories are shown. This is exactly the list of directories that are cleared when :empty command is executed.</dd> 
<dt><b>:trashes?</b></dt> 
<dd>same as :trashes, but also displays size of each trash directory.</dd> 
<dt><b> :tree</b></dt> 
 
<dt><b>:tree</b></dt> 
<dd>turn pane into tree view with current directory as its root. The tree view is implemented on top of a custom view, but is automatically kept in sync with file system state and considers all the filters. Thus the structure corresponds to what one would see on visiting the directories manually. As a special case for trees built out of custom view file-system tracking isn't performed. <p>To leave tree view go up from its root or use gh at any level of the tree. Any command that changes directory will also do, in particular, `:cd ..`.</p> <p>Tree structure is incompatible with alternative representations, so values of 'lsview' and 'millerview' options are ignored.</p> <p>The &quot;depth&quot; argument specifies nesting level on which loading of subdirectories won't happen (they will be folded). Values start at 1.</p> </dd> 
<dt><b>:tree!</b></dt> 
<dd>toggle current view in and out of tree mode.</dd> 
<dt><b> :undolist</b></dt> 
 
<dt><b>:undol[ist]</b></dt> 
<dd>display list of latest changes. Use &quot;!&quot; to see actual commands. See &quot;Menus and dialogs&quot; section for controls.</dd> 
<dt><b> :unlet</b></dt> 
 
<dt><b>:unl[et][!] {var}...</b></dt> 
<dd>remove one or more environment (`$VAR`) or global (`g:global`) variables. Use &quot;!&quot; to omit displaying warnings about nonexistent variables.</dd> 
<dt><b> :unselect</b></dt> 
 
<dt><b>:[range]unselect</b></dt> 
<dd>unselect files in the given range (current file if no range is given).</dd> 
<dt><b>:unselect {pattern}</b></dt> 
<dd>unselect files that match specified pattern. Possible {pattern} forms are described in &quot;Patterns&quot; section below. Trailing slash for directories is taken into account, so `:unselect */` unselects directories.</dd> 
<dt><b>:unselect !{external command}</b></dt> 
<dd>unselect files from the list supplied by external command. Files are matched by full paths, relative paths are converted to absolute ones beforehand.</dd> 
<dt><b>:unselect //[iI]</b></dt> 
<dd>same as item above, but reuses last search pattern.</dd> 
<dt><b> :version</b></dt> 
 
<dt><b>:ve[rsion]</b></dt> 
<dd>show menu with version information.</dd> 
<dt><b> :vifm</b></dt> 
 
<dt><b>:vifm</b></dt> 
<dd>same as :version.</dd> 
<dt><b> :view</b></dt> 
 
<dt><b>:vie[w]</b></dt> 
<dd>toggle on and off the quick file view (preview of file's contents). See also 'quickview' option.</dd> 
<dt><b>:vie[w]!</b></dt> 
<dd>turn on quick file view if it's off.</dd> 
<dt><b> :volumes</b></dt> 
 
<dt><b>:volumes</b></dt> 
<dd>only for MS-Windows <br/> display menu with volume list. Hitting l (or Enter) key opens appropriate volume in the current pane. See &quot;Menus and dialogs&quot; section for controls.</dd> 
<dt><b> :vsplit</b></dt> 
 
<dt><b>:vs[plit]</b></dt> 
<dd>switch to a two window vertical view.</dd> 
<dt><b>:vs[plit]!</b></dt> 
<dd>toggle window vertical splitting.</dd> 
<dt><b>:vs[plit] path</b></dt> 
<dd>split the window vertically to show both file directories. And changes other pane to path (absolute or relative to current directory of active pane).</dd> 
<dt><b> :wincmd</b></dt> 
 
<dt><b>:[count]winc[md] {arg}</b></dt> 
<dd>same as running Ctrl-W [count] {arg}.</dd> 
<dt><b> :windo</b></dt> 
 
<dt><b>:windo [command...]</b></dt> 
<dd>execute command for each pane (same as :winrun % command).</dd> 
<dt><b> :wingo</b></dt> 
 
<dt><b>:wingo {id} [{substr}]</b></dt> 
<dd>navigate to a view by its id number. The {substr} part is used for completion (can be any number of words, only leading whitespace is removed). The view will become the current one by switching to the corresponding tab and pane. Matching is case sensitive substring search in view title or its full current path (with `~` expanded regardless of any settings).</dd> 
<dt><b>:wingo {substr}</b></dt> 
<dd>this form navigates to a view that is uniquely identified by {substr} or errors. The form will not be used if the first word of {substr} is a valid number that starts with a digit (i.e., no `+` or `-` in front).</dd> 
<dt><b> :winrun</b></dt> 
 
<dt><b>:winrun type [command...]</b></dt> 
<dd>execute command for pane(s), which is determined by type argument: <br/> - ^ - top-left pane <br/> - $ - bottom-right pane <br/> - % - all panes <br/> - . - current pane <br/> - , - other pane</dd> 
<dt><b> :write</b></dt> 
 
<dt><b>:w[rite]</b></dt> 
<dd>write current state to vifminfo and session files (if a session is active).</dd> 
<dt><b> :wq</b></dt> 
 
<dt><b>:wq[!]</b></dt> 
<dd>same as :quit, but ! disables only the check of backgrounded commands, while state of the application is always written. <b> :wqall</b></dd> 
<dt><b>:wqa[ll][!]</b></dt> 
<dd>same as :qall, but ! disables only the check of backgrounded commands, while state of the application is always written.</dd> 
<dt><b> :xall</b></dt> 
 
<dt><b>:xa[ll][!]</b></dt> 
<dd>same as :qall.</dd> 
<dt><b> :xit</b></dt> 
 
<dt><b>:x[it][!]</b></dt> 
<dd>same as :quit.</dd> 
<dt><b> :yank</b></dt> 
 
<dt><b>:[range]y[ank] [reg] [count]</b></dt> 
<dd>will yank files to the reg register.</dd> 
<dt><b> :map lhs rhs</b></dt> 
 
<dt><b>:map lhs rhs</b></dt> 
<dd>map lhs key sequence to rhs in normal and visual modes.</dd> 
<dt><b>:map! lhs rhs</b></dt> 
<dd>map lhs key sequence to rhs in command line mode.  </dd> 
<dt><b> :amap :cmap :dmap :mmap :nmap :qmap :vmap</b></dt> 
 
<dt><b>:amap lhs rhs</b></dt> 
<dd>map lhs to rhs in navigation mode.</dd> 
<dt><b>:cm[ap] lhs rhs</b></dt> 
<dd>map lhs to rhs in command line mode.</dd> 
<dt><b>:dm[ap] lhs rhs</b></dt> 
<dd>map lhs to rhs in dialog modes.</dd> 
<dt><b>:mm[ap] lhs rhs</b></dt> 
<dd>map lhs to rhs in menu mode.</dd> 
<dt><b>:nm[ap] lhs rhs</b></dt> 
<dd>map lhs to rhs in normal mode.</dd> 
<dt><b>:qm[ap] lhs rhs</b></dt> 
<dd>map lhs to rhs in view mode.</dd> 
<dt><b>:vm[ap] lhs rhs</b></dt> 
<dd>map lhs to rhs in visual mode.  </dd> 
<dt><b> :*map</b></dt> 
 
<dt><b>:amap</b></dt> 
<dd>list all maps in navigation mode.</dd> 
<dt><b>:cm[ap]</b></dt> 
<dd>list all maps in command line mode.</dd> 
<dt><b>:dm[ap]</b></dt> 
<dd>list all maps in dialog modes.</dd> 
<dt><b>:mm[ap]</b></dt> 
<dd>list all maps in menu mode.</dd> 
<dt><b>:nm[ap]</b></dt> 
<dd>list all maps in normal mode.</dd> 
<dt><b>:qm[ap]</b></dt> 
<dd>list all maps in view mode.</dd> 
<dt><b>:vm[ap]</b></dt> 
<dd>list all maps in visual mode.</dd> 
<dt><b> :*map beginning</b></dt> 
 
<dt><b>:amap beginning</b></dt> 
<dd>list all maps in navigation mode that start with the beginning.</dd> 
<dt><b>:cm[ap] beginning</b></dt> 
<dd>list all maps in command line mode that start with the beginning.</dd> 
<dt><b>:dm[ap] beginning</b></dt> 
<dd>list all maps in dialog modes that start with the beginning.</dd> 
<dt><b>:mm[ap] beginning</b></dt> 
<dd>list all maps in menu mode that start with the beginning.</dd> 
<dt><b>:nm[ap] beginning</b></dt> 
<dd>list all maps in normal mode that start with the beginning.</dd> 
<dt><b>:qm[ap] beginning</b></dt> 
<dd>list all maps in view mode that start with the beginning.</dd> 
<dt><b>:vm[ap] beginning</b></dt> 
<dd>list all maps in visual mode that start with the beginning.</dd> 
<dt><b> :noremap</b></dt> 
 
<dt><b>:no[remap] lhs rhs</b></dt> 
<dd>map the key sequence lhs to rhs for normal and visual modes, but don't expand user mappings in rhs.</dd> 
<dt><b>:no[remap]! lhs rhs</b></dt> 
<dd>map the key sequence lhs to rhs for command line mode, but don't expand user mappings in rhs.</dd> 
<dt><b> :anoremap :cnoremap :dnoremap :mnoremap :nnoremap :qnoremap :vnoremap</b></dt> 
 
<dt><b>:anoremap lhs rhs</b></dt> 
<dd>map the key sequence lhs to rhs for navigation mode, but don't expand user mappings in rhs.</dd> 
<dt><b>:cno[remap] lhs rhs</b></dt> 
<dd>map the key sequence lhs to rhs for command line mode, but don't expand user mappings in rhs.</dd> 
<dt><b>:dn[oremap] lhs rhs</b></dt> 
<dd>map the key sequence lhs to rhs for dialog modes, but don't expand user mappings in rhs.</dd> 
<dt><b>:mn[oremap] lhs rhs</b></dt> 
<dd>map the key sequence lhs to rhs for menu mode, but don't expand user mappings in rhs.</dd> 
<dt><b>:nn[oremap] lhs rhs</b></dt> 
<dd>map the key sequence lhs to rhs for normal mode, but don't expand user mappings in rhs.</dd> 
<dt><b>:qn[oremap] lhs rhs</b></dt> 
<dd>map the key sequence lhs to rhs for view mode, but don't expand user mappings in rhs.</dd> 
<dt><b>:vn[oremap] lhs rhs</b></dt> 
<dd>map the key sequence lhs to rhs for visual mode, but don't expand user mappings in rhs.</dd> 
<dt><b> :unmap</b></dt> 
 
<dt><b>:unm[ap] lhs</b></dt> 
<dd>remove user mapping of lhs from normal and visual modes.</dd> 
<dt><b>:unm[ap]! lhs</b></dt> 
<dd>remove user mapping of lhs from command line mode.</dd> 
<dt><b> :aunmap :cunmap :dunmap :munmap :nunmap :qunmap :vunmap</b></dt> 
 
<dt><b>:aunmap lhs</b></dt> 
<dd>remove user mapping of lhs from navigation mode.</dd> 
<dt><b>:cu[nmap] lhs</b></dt> 
<dd>remove user mapping of lhs from command line mode.</dd> 
<dt><b>:du[nmap] lhs</b></dt> 
<dd>remove user mapping of lhs from dialog modes.</dd> 
<dt><b>:mu[nmap] lhs</b></dt> 
<dd>remove user mapping of lhs from menu mode.</dd> 
<dt><b>:nun[map] lhs</b></dt> 
<dd>remove user mapping of lhs from normal mode.</dd> 
<dt><b>:qun[map] lhs</b></dt> 
<dd>remove user mapping of lhs from view mode.</dd> 
<dt><b>:vu[nmap] lhs</b></dt> 
<dd>remove user mapping of lhs from visual mode.</dd>
</dl> <h2>Ranges</h2>
<p>A range is a sequence of one or more address elements separated by commas (`,`) or semicolons (`;`). The addresses are processed left-to-right to produce a two-element range where the first element is not numerically larger than the second one: <br/> - a single-element range `X` is equivalent to `X,X` <br/> - a range with more than two elements is reduced to the last two, for example: `X;Y,Z` becomes `Y,Z` (yet `X` is not completely ignored as it can affect evaluation of `Y` and then `Z` through offsets) <br/> - a user is prompted to determine whether a decreasing range should be swapped instead of being rejected</p>
<p>A range will be deemed invalid if: <br/> - its second element is less than the first one <br/> - it references a mark which doesn't point within the current file list</p>
<p>Each address can take several forms described below, but all of them can be followed by an unspecified number of offsets: increments (`+{n}`) or decrements (`-{n}`). When an element starts with an offset, the offset is applied to either the current position or the preceeding address depending on the separator: <br/> - for `,` the current cursor position is used <br/> - for `;` the previous range element is used</p>
<p>Addresses are positive integers in the range from 1 (the first item, which could be ../) to the number of items in the list (inclusive, represents the last item). All values are normalized to fit this range.</p>
<p>The following addresses are supported: <br/> . - position of the cursor <br/> {n} - position {n} <br/> $ - position of the last item <br/> 't - position of the mark `t`</p>
<p>The following shorthand range also exists: <br/> % - all items in the list (equivalent to `1,$`)</p>
<p>Examples:</p>
<pre>  :.gr[ep] ...     grep the file under the cursor.
  :.d[elete]       delete the file under the cursor.
  :%d[elete]       delete all visible files.
  :1,4d[elete]     delete the files at the list positions 1, 2, 3 and 4.
                   Note: parent directory ../ is not handled by operations and can be safely included as part of various ranges.
  :2,4d[elete]     delete the files at the list positions 2, 3 and 4.
  :2d[elete]4      delete the files at the list positions 2, 3, 4 and 5.
  :.,$d[elete]     delete the files from the current position to the end of the filelist.
  :'a+1y[ank]      yank the file below the file marked with 'a.
  :+1,+1y[ank]     yank the file below the cursor.
  :+1;+1y[ank]     yank two files below the cursor.
  :+1;+1;+1y[ank]  skip two files below and yank the next two.
  :-3;+1           move two files up.
</pre>
<p>All commands documented with `[range]` in front of them accept and handle ranges. Those which accept a position use only the last element of the range.</p> <h2>:command parameters</h2>
<p>Some of the command-line commands accept parameters in the form of `-paramname`. Arguments of such commands can be split into two groups: parameters and positional arguments. Items from the two groups cannot be interleaved and parameters always come first. List of parameters is terminated implicitly by the first argument that doesn't start with a dash (&quot;-&quot;) or explicitly via &quot;--&quot; separator (needs to be a separate argument), which is just discarded. These strict rules allow arbitrary positional arguments, such as file names that start with a dash.</p>

<dl> 
<dt><b>-skip parameter</b></dt> 
<dd>This parameter makes :copy, :move, :alink and :rlink automatically skip source files that already exist at the destination rather than refusing to perform the operation.</dd>
</dl> <h2>Command macros</h2>
<p>The command macros may be used in user commands.</p>
<dl> 
<dt><b>%a</b></dt> 
<dd>User arguments. When user arguments contain macros, they are expanded before performing substitution of %a.</dd> 
<dt><b>%c %&quot;c</b></dt> 
<dd>The current file under the cursor.</dd> 
<dt><b>%C %&quot;C</b></dt> 
<dd>The current file under the cursor in the other directory.</dd> 
<dt><b>%f %&quot;f</b></dt> 
<dd>All of the selected files or the current file, but see &quot;Selection&quot; section below.</dd> 
<dt><b>%F %&quot;F</b></dt> 
<dd>Same as %f, %&quot;f, but for the inactive pane.</dd> 
<dt><b>%l %&quot;l</b></dt> 
<dd>List of selected files. Unlike %f from above, this is only for explicit selection (i.e., not via a range) and is empty if no files are selected.</dd> 
<dt><b>%L %&quot;L</b></dt> 
<dd>Same as %l, %&quot;l, but for the inactive pane.</dd> 
<dt><b>%b %&quot;b</b></dt> 
<dd>Same as %f %F.</dd> 
<dt><b>%d %&quot;d</b></dt> 
<dd>Full path to current directory.</dd> 
<dt><b>%D %&quot;D</b></dt> 
<dd>Full path to other file list directory.</dd> 
<dt><b>%rx %&quot;rx</b></dt> 
<dd>Full paths to files in the register {x}. In case of invalid symbol in place of {x}, it's processed with the rest of the line and default register is used.</dd> 
<dt><b>%m</b></dt> 
<dd>Show command output in a menu.</dd> 
<dt><b>%M</b></dt> 
<dd>Same as %m, but l (or Enter) key is handled like for :locate and :find commands.</dd> 
<dt><b>%u</b></dt> 
<dd>Process command output as list of paths and compose custom view out of it.</dd> 
<dt><b>%U</b></dt> 
<dd>Same as %u, but implies less list updates inside vifm, which is absence of sorting at the moment.</dd> 
<dt><b>%Iu</b></dt> 
<dd>Same as %u, but gives up terminal before running external command.</dd> 
<dt><b>%IU</b></dt> 
<dd>Same as %U, but gives up terminal before running external command.</dd> 
<dt><b>%S</b></dt> 
<dd>Show command output in the status bar.</dd> 
<dt><b>%q</b></dt> 
<dd>Redirect command output to quick view, which is activated if disabled.</dd> 
<dt><b>%s</b></dt> 
<dd>Execute command in horizontally split window of active terminal multiplexer (ignored if not running inside one).</dd> 
<dt><b>%v</b></dt> 
<dd>Same as %s, but splits vertically.</dd> 
<dt><b>%n</b></dt> 
<dd>Forbid use of terminal multiplexer to run the command.</dd> 
<dt><b>%N</b></dt> 
<dd>Do not detach viewer from terminal session (keeps `/dev/tty` available) or process group (keeps the command in the set of foreground clients of the terminal). This flag is a workaround for rare commands/terminals which might need a working TTY for :fileviewer command to operate correctly and has no effect otherwise.</dd> 
<dt><b>%i</b></dt> 
<dd>Run in background and suppress error dialogs, but collect errors internally for viewing via :jobs menu. This macro doesn't detach the command from terminal session (`/dev/tty`) on its own, add &quot; &amp;&quot; to leave the command without access to the terminal.</dd> 
<dt><b>%Pl</b></dt> 
<dd>Pipe list of files to standard input of a command.</dd> 
<dt><b>%Pz</b></dt> 
<dd>Same as %Pl, but separates paths by null ('\0') character.</dd> 
<dt><b>%pc</b></dt> 
<dd>Marks the end of the main command and the beginning of the clear command for graphical preview, which is invoked on closing preview of a file.</dd> 
<dt><b>%pd</b></dt> 
<dd>Marks a preview command as one that directly communicates with the terminal. Beware that this is for things like sixel which are self-contained sequences that depend only on current cursor position, using this with anything else is likely to mangle terminal state.</dd> 
<dt><b>%pu</b></dt> 
<dd>Uncached preview. Intended to be used for commands that just send file path somewhere for preview.</dd>
</dl>
<p>The following dimensions and coordinates are in characters:</p>
<dl> 
<dt><b>%px</b></dt> 
<dd>x coordinate of top-left corner of preview area.</dd> 
<dt><b>%py</b></dt> 
<dd>y coordinate of top-left corner of preview area.</dd> 
<dt><b>%pw</b></dt> 
<dd>width of preview area.</dd> 
<dt><b>%ph</b></dt> 
<dd>height of preview area.  </dd>
</dl>
<p>Use %% if you need to put a percent sign in your command.</p>
<p>Note that %i, %Iu, %IU, %m, %M, %n, %q, %s, %S, %u, %U and %v macros are mutually exclusive. Only the last one of them in the command will take effect.</p>
<p>Note that %Pl and %Pz are mutually exclusive. Only the last one of them in the command will take effect.</p>
<p>Note that a previewer containing %pd is considered a pass-through previewer, otherwise a previewer containing both %px and %py is considered to be a graphical previewer, the rest are treated as text previewers.</p>
<p>You can use file name modifiers after %c, %C, %f, %F, %b, %d and %D macros. Supported modifiers are:</p> <ul> <li>:p - full path</li> <li>:u - UNC name of path (e.g. &quot;\\server&quot; in &quot;\\server\share&quot;), Windows only. Expands to current computer name for not UNC paths.</li> <li>:~ - relative to the home directory</li> <li>:. - relative to current directory</li> <li>:h - head of the file name</li> <li>:t - tail of the file name</li> <li>:r - root of the file name (without last extension)</li> <li>:e - extension of the file name (last one)</li> <li>:s?pat?sub? - substitute the first occurrence of pat with sub. You can use any character for '?', but it must not occur in pat or sub.</li> <li>:gs?pat?sub? - like :s, but substitutes all occurrences of pat with sub.</li>
</ul> <p>See ':h filename-modifiers' in Vim's documentation for the detailed description.</p>
<p>Using %x means expand corresponding macro escaping all characters that have special meaning. And %&quot;x means using of double quotes and escape only backslash and double quote characters, which is more useful on Windows systems.</p>
<p>Position and quantity (if there is any) of %m, %M, %S or %s macros in the command is unimportant. All their occurrences are removed from the resulting command.</p>
<p>%c and %f macros are expanded to relative paths, while %C and %F are always expanded to full paths. The same applies to %f and %F implicitly used by %b.</p>
<dl> 
<dt><b>:com move mv %f %D</b></dt> 
<dd>set the :move command to move all of the files selected in the current directory to the other directory.</dd> 
<dt>The %a macro is replaced with any arguments given to an alias command. All arguments are considered optional.</dt> 
<dd>:com lsl !!ls -l %a - set the lsl command to execute ls -l with or without an argument.</dd> 
<dt><b>:lsl&lt;Enter&gt;</b></dt> 
<dd>will list the directory contents of the current directory.</dd> 
<dt><b>:lsl filename&lt;Enter&gt;</b></dt> 
<dd>will list only the given filename.</dd> 
<dt>The macros can also be used in directly executing commands. &quot;:!mv %f %D&quot; would move the current directory selected files to the other directory.</dt> 
 
<dt>Appending &amp; to the end of a command causes it to be executed in the background. Typically you want to run two kinds of external commands in the background:</dt> 

</dl> <ul> <li>GUI applications that doesn't fork thus block vifm (:!sxiv %f &amp;);</li> <li>console tools that do not work with terminal (:!mv %f %D &amp;).</li>
</ul> <dl> 
<dt>You don't want to run terminal commands, which require terminal input or output something in background because they will mess up vifm's TUI. Anyway, if you did run such a command, you can use Ctrl-L key to update vifm's TUI.</dt> 
 
<dt>Rewriting the example command with macros given above with backgrounding:</dt> 

</dl>
<p>%m, %M, %s, %S, %u and %U macros cannot be combined with background mark (&quot; &amp;&quot;) as it doesn't make much sense.</p> <h2>Command backgrounding</h2>
<p>File system operations can take a lot of time to proceed. That's why vifm supports backgrounding them. To run :copy, :move or :delete command in background just append &quot; &amp;&quot; to it.</p>
<p>For each background operation a new thread is created. Job cancellation can be requested in the :jobs menu via dd shortcut.</p>
<p>You can check if a command is still running in the :jobs menu. Backgrounded commands have progress instead of process id at the beginning of the line.</p>
<p>Background operations cannot be undone.</p>
<p>See &quot;File copying&quot; section below.</p> <h2>Cancellation</h2>
<p>Note that cancellation works somewhat different on Windows platform due to different mechanism of break signal propagation. One also might need to use Ctrl-Break shortcut instead of Ctrl-C.</p>
<p>There are two types of operations that can be cancelled:</p> <ul> <li>file system operations;</li> <li>mounting with FUSE (but not unmounting as it can cause loss of data);</li> <li>calls of external applications.</li>
</ul> <p>Note that vifm never terminates applications, it sends SIGINT signal and lets the application quit normally.</p>
<p>When one of a set of operations is cancelled (e.g. copying of 5th file of 10 files), further operations are cancelled too. In this case undo history will contain only actually performed operations.</p>
<p>Cancelled operations are indicated by &quot;(cancelled)&quot; suffix appended to information message on status bar.</p>
<p><b>File system operations</b></p>
<p>Currently the following commands can be cancelled: :alink, :chmod, :chown, :clone, :copy, :delete, :mkdir, :move, :restore, :rlink, :touch. File putting (on p/P key) can be cancelled as well. It's not hard to see that these are mainly long-running operations.</p>
<p>Cancelling commands when they are repeated for undo/redo operations is allowed for convenience, but is not recommended as further undo/redo operations might get blocked by side-effects of partially cancelled group of operations.</p>
<p>These commands can't be cancelled: :empty, :rename, :substitute, :tr.</p>
<p><b>Mounting with FUSE</b></p>
<p>It's not considered to be an error, so only a notification on the status bar is shown.</p>
<p><b>External application calls</b></p>
<p>Each of these operations can be cancelled: :apropos, :find, :grep, :locate.</p> <h2>Selection</h2>
<p>If there is a selection, it's stashed before proceeding further unless file under the cursor is part of that selection. This means that when macros are expanded for :filetype or :filextype programs, `%f` and `%F` become equivalent to `%c` and `%C` respectively if current file is not selected. So you run selection by running one of selected files, otherwise you're running a single file even if there are other selected entries.</p>
<p>When running a selection it must not include broken symbolic links, has to be consistent and set of file handlers must be compatible. Consistency means that selection contains either only directories (including links to them) or only files, but not their mix.</p>
<p>Compatibility is a more sophisticated check, but it's defined in a natural way so that you get what you'd expect. The following properties of selection are taken into account while checking it for compatibility and deciding how to handle it:</p>
 <dl> 
<dt>1.</dt> 
<dd>If there any files for which handler isn't defined, then all files are opened using 'vicmd' or 'vixcmd'.  </dd> 
<dt>2.</dt> 
<dd>If all handlers match the following criteria: <br/> - backgrounded <br/> - include `%c`/`%&quot;c` and/or `%C`/`%&quot;C` <br/> - include neither `%f`/`%&quot;f` nor `%F`/`%&quot;F` <br/> then each file is executed independently of the rest.  </dd> 
<dt>3.</dt> 
<dd>If all handlers are equal, the common handler is executed. This handler might ignore selection and process only file under the cursor.  </dd> 
<dt>4.</dt> 
<dd>Otherwise, an error is reported, because handlers differ and they don't support parallel execution.</dd>
</dl> <h2>Patterns</h2>
<p>:highlight, :filetype, :filextype, :fileviewer commands and 'classify' option support globs, regular expressions and mime types to match file names or their paths. Directory paths get an implicit trailing slash on matching against a pattern, keep that in mind for globs or regular expressions that end with `$`.</p>
<p>There are six possible ways to write a single pattern:</p> <dl> 
<dt>1.</dt> 
<dd>[!]{comma-separated-name-globs}</dd> 
<dt>2.</dt> 
<dd>[!]{{comma-separated-path-globs}}</dd> 
<dt>3.</dt> 
<dd>[!]/name-regular-expression/[iI]</dd> 
<dt>4.</dt> 
<dd>[!]//path-regular-expression//[iI]</dd> 
<dt>5.</dt> 
<dd>[!]&lt;comma-separated-mime-type-globs&gt;</dd> 
<dt>6.</dt> 
<dd>undecorated-pattern</dd>
</dl> <p>First five forms can include leading exclamation mark that negates pattern matching.</p>
<p>The last form implicitly refers to one of the others. :highlight does not accept undecorated form, while :filetype, :filextype, :fileviewer, :select, :unselect and 'classify' treat it as a list of name globs.</p>
<p>Path patterns receive absolute path of the file that includes its name component as well.</p>
<p>To combine several patterns (AND them), make sure you're using one of the first five forms and write patterns one after another, like this:</p>
<pre>  &lt;text/plain&gt;{*.vifm}
</pre><p>Mind that if you make a mistake the whole string will be treated as the sixth form.</p><p>:filetype, :filextype and :fileviewer commands accept comma-separated list of patterns instead of a single pattern, thus effectively handling OR operation on them:</p>
<pre>  &lt;text/plain&gt;{*.vifm},&lt;application/pdf&gt;{*.pdf}
</pre><p>Forms that accept comma-separated lists of patterns also process them as lists of alternatives.</p><p><b>Patterns with regular expressions</b></p>
<p>Regular expression patterns are case insensitive by default, see description of commands, which might override default behaviour.</p>
<p>Flags of regular expressions mean the following: <br/> - &quot;i&quot; makes filter case insensitive; <br/> - &quot;I&quot; makes filter case sensitive. They can be repeated multiple times, but the later one takes precedence (e.g. &quot;iiiI&quot; is equivalent to &quot;I&quot; and &quot;IiIi&quot; is the same as &quot;i&quot;).</p>
<p>There are no implicit `^` or `$`, so make sure to specify them explicitly if the pattern should match the whole name or path.</p>
<p><b>Patterns with globs</b></p>
<p>&quot;Globs&quot; section below provides short overview of globs and some important points that one needs to know about them.</p>
<p><b>Patterns with mime-types</b></p>
<p>Mime type matching is essentially globs matching applied to mime type of a file instead of its name/path. Note: mime types aren't detected on Windows.</p>
<p><b>Examples</b></p>
<p>Associate `evince` to PDF-files only inside `/home/user/downloads/` directory (excluding its subdirectories):</p>
<pre>  :filextype //^/home/user/downloads/[^/]*.pdf$// evince %f
</pre> <h2>Regular expressions</h2>
<p>All regular expressions are modern/extended. See `man 7 regex` for more details on what's supported.</p>
<p>The following special sequences are additionally parsed: <br/> - `\c` forces matching ignoring case of letters <br/> - `\C` forces matching respecting case of letters</p>
<p>`\c` and `\C` have the highest priority in determining whether case is matched or not and exist to override 'ignorecase', 'smartcase' and `i`/`I` flags when necessary.</p>
<p>If multiple sequences are present, the one which appears later takes precedence.</p>
<p>Note that unlike in Vim character classes are affected by settings and sequences that control case sensitivity in regular expressions.</p> <h2>Globs</h2>
<p>Globs are always case insensitive as it makes sense in general case.</p>
<p>`*`, `?`, `[` and `]` are treated as special symbols in the pattern. E.g.</p>
<pre>  :filetype * less %c
</pre><p>matches all files. One can use character classes for escaping, so</p><pre>  :filetype [*] less %c
</pre>
<p>matches only one file name, the one which contains only asterisk symbol.</p>
<p>`*` means any number of any characters (possibly an empty substring), with one exception: asterisk at the pattern beginning doesn't match dot in the first position. E.g.</p>
<pre>  :fileviewer *.zip,*.jar zip -sf %c
</pre><p>associates using of `zip` program to preview all files with `zip` or `jar` extensions as listing of their content, but `.file.zip` won't be matched.</p><p>`?` means any character at this position. E.g.</p>
<pre>  :fileviewer ?.out file %c
</pre><p>calls `file` tool for all files which have exactly one character before their extension (e.g. a.out, b.out).</p><p>Square brackets designate character class, which means that whole character class matches against any of characters listed in it. For example</p>
<pre>  :fileviewer *.[ch] highlight -O xterm256 -s dante --syntax c %c
</pre><p>makes vifm call `highlight` program to colorize source and header files in C language for a 256-color terminal. Equal command would be</p><pre>  :fileviewer *.c,*.h highlight -O xterm256 -s dante --syntax c %c
</pre>
<p>Inside square brackets `^` or `!` can be used for symbol class negation and the `-` symbol to set a range. `^` and `!` should appear right after the opening square bracket. For example</p>
<pre>  :filetype *.[!d]/ inspect_dir
</pre>
<p>associates `inspect_dir` as additional handler for all directories that have one character extension unless it's &quot;d&quot; letter. And</p>
<pre>  :filetype [0-9].jpg sxiv
</pre>
<p>associates `sxiv` picture viewer only for JPEG-files that contain single digit in their name.</p>
<p>If you need to include literal comma, which normally separates multiple globs, double it.</p> <h2>:set options</h2>
<dl> 
<dt><b>Local options</b></dt> 
<dd>These are kind of options that are local to a specific view. So you can set ascending sorting order for left pane and descending order for right pane. <p>In addition to being local to views, each such option also has two values:</p> </dd>
</dl> <ul> <li>local to current directory (value associated with current location);</li> <li>global to current directory (value associated with the pane).</li>
</ul> 
<p>The idea is that current directory can be made a temporary exception to regular configuration of the view, until directory change. Use :setlocal for that. :setglobal changes view value not affecting settings until directory change. :set applies changes immediately to all values.</p>

<dl> 
<dt><b>'aproposprg'</b></dt> 
<dd>type: string <br/> default: &quot;apropos %a&quot; <br/> Specifies format for an external command to be invoked by the :apropos command. The format supports expanding of macros, specific for a particular *prg option, and %% sequence for inserting percent sign literally. This option should include the %a macro to specify placement of arguments passed to the :apropos command. If the macro is not used, it will be implicitly added after a space to the value of this option.</dd> 
<dt><b>'autocd'</b></dt> 
<dd>type: boolean <br/> default: false <br/> When enabled unknown command-line commands are interpreted as implicit invocation of :cd with one argument and no escaping. Tilde is expanded, but not macros or environment variables.</dd> 
<dt><b>'autochpos'</b></dt> 
<dd>type: boolean <br/> default: true <br/> When disabled vifm will set cursor to the first line in the view after :cd and :pushd commands instead of saved cursor position. Disabling this will also make vifm clear information about cursor position in the view history on :cd and :pushd commands (and on startup if 'autochpos' is disabled in the vifmrc). l key in the &quot;:history .&quot; and &quot;:trashes&quot; menus are treated like :cd command. This option also affects marks so that navigating to a mark doesn't restore cursor position. <p>When this option is enabled, more fine grained control over cursor position is available via 'histcursor' option.</p> </dd> 
<dt><b>'columns' 'co'</b></dt> 
<dd>type: integer <br/> default: terminal width on startup <br/> Terminal width in characters.</dd> 
<dt><b>'caseoptions'</b></dt> 
<dd>type: charset <br/> default: &quot;&quot; <br/> This option gives additional control over case sensitivity by allowing overriding default behaviour to either always be case sensitive or always be case insensitive. Possible values form pairs of lower and upper case letters that configure specific aspect of behaviour: <br/> p - always ignore case of paths during completion. <br/> P - always match case of paths during completion. <br/> g - always ignore case of characters for f/F/;/,. <br/> G - always match case of characters for f/F/;/,. <p>At most one item of each pair takes affect, if both or more are present, only the last one matters. When none of pair's elements are present, the behaviour is default (depends on operating system for path completion and on values of 'ignorecase' and 'smartcase' options for file navigation).</p> </dd> 
<dt><b>'cdpath' 'cd'</b></dt> 
<dd>type: string list <br/> default: value of $CDPATH with commas instead of colons <br/> Specifies locations to check on changing directory with relative path that doesn't start with &quot;./&quot; or &quot;../&quot;. When non-empty, current directory is examined after directories listed in the option. <p>This option doesn't affect completion of :cd command.</p> <p>Example:</p> <pre>  set cdpath=~
    </pre> This way &quot;:cd bin&quot; will switch to &quot;~/bin&quot; even if directory named &quot;bin&quot; exists in current directory, while &quot;:cd ./bin&quot; command will ignore value of 'cdpath'.</dd> 
<dt><b>'chaselinks'</b></dt> 
<dd>type: boolean <br/> default: false <br/> When enabled path of view is always resolved to real path (with all symbolic links expanded).</dd> 
<dt><b>'classify'</b></dt> 
<dd>type: string list <br/> default: &quot;:dir:/&quot; <br/> Specifies file name prefixes and suffixes depending on file type or name (mind that directory names have an implicit trailing slash). The format is either of: <br/> - [{prefix}]:{filetype}:[{suffix}] <br/> - [{prefix}]::{pattern}::[{suffix}] <br/> Possible {pattern} forms are described in &quot;Patterns&quot; section above. <p>Priority rules: <br/> - file name patterns have priority over type patterns <br/> - file name patterns are matched in left-to-right order of their appearance in this option</p> <p>Either {prefix} or {suffix} or both can be omitted (which is the default for all unspecified file types), this means empty {prefix} and/or {suffix}. {prefix} and {suffix} should consist of at most eight characters. Elements are separated by commas. Neither prefixes nor suffixes are part of file names, so they don't affect commands which operate on file names in any way. Comma (',') character can be inserted by doubling it. List of file type names can be found in the description of filetype() function.</p> </dd> 
<dt><b>'confirm' 'cf'</b></dt> 
<dd>type: set <br/> default: delete,permdelete <br/> Defines which operations require confirmation: <br/> - delete - moving files to trash (on d or :delete); <br/> - permdelete - permanent deletion of files (on D or :delete! command or on undo/redo operation).</dd> 
<dt><b>'cpoptions' 'cpo'</b></dt> 
<dd>type: charset <br/> default: &quot;fst&quot; <br/> Contains a sequence of single-character flags. Each flag enables behaviour of older versions of vifm. Flags: <br/> - f - when included, running :filter command results in not inverted (matching files are filtered out) and :filter! in inverted (matching files are left) filter, when omitted, meaning of the exclamation mark changes to the opposite; <br/> - s - when included, yy, Y, dd and DD normal mode commands act on selection if there is any, otherwise they operate on the current file; when omitted, those commands always operate on the current file; <br/> - t - when included, &lt;tab&gt; (thus &lt;c-i&gt;) behave as &lt;space&gt; and switches active pane, otherwise &lt;tab&gt; and &lt;c-i&gt; go forward in the view history. It's possible to make both &lt;tab&gt; and &lt;c-i&gt; to work as expected by setting up the terminal to emit a custom sequence when &lt;c-i&gt; is pressed; see :histnext for details.</dd> 
<dt><b>'cvoptions'</b></dt> 
<dd>type: set <br/> default: <br/> Specifies whether entering/leaving custom views triggers events that normally happen on entering/leaving directories: <br/> - autocmds - trigger autocommands on entering/leaving custom views; <br/> - localopts - reset local options on entering/leaving custom views; <br/> - localfilter - reset local filter on entering/leaving custom views.</dd> 
<dt><b>'deleteprg'</b></dt> 
<dd>type: string <br/> default: &quot;&quot; <br/> Specifies program to run on files that are permanently removed. When empty, files are removed as usual, otherwise this command is invoked on each file by appending its name. If the command doesn't remove files, they will remain on the file system.</dd> 
<dt><b>'dirsize'</b></dt> 
<dd>type: enumeration <br/> default: size <br/> Controls how size of directories is displayed in file views. The following values are possible: <br/> - size - size of directory (i.e., size used to store list of files) <br/> - nitems - number of entries in the directory (excluding . and ..) <p>Size obtained via ga/gA overwrites this setting so seeing count of files and occasionally size of directories is possible.</p> </dd> 
<dt><b>'dotdirs'</b></dt> 
<dd>type: set <br/> default: nonrootparent,treeleafsparent <br/> Controls displaying of dot directories. The following values are possible: <br/> - rootparent - show &quot;../&quot; in root directory of file system <br/> - nonrootparent - show &quot;../&quot; in non-root directories of file system <br/> - treeleafsparent - show &quot;../&quot; in empty directories of tree view <p>Note that empty directories always contain &quot;../&quot; entry regardless of value of this option. &quot;../&quot; disappears at the moment at least one file is created.</p> </dd> 
<dt><b>'dotfiles'</b></dt> 
<dd>type: boolean <br/> default: false <br/> Whether dot files are shown in the view. Can be controlled with z* bindings.</dd> 
<dt><b>'fastrun'</b></dt> 
<dd>type: boolean <br/> default: false <br/> With this option turned on you can run partially entered commands with unambiguous beginning using :! (e.g. :!Te instead of :!Terminal or :!Te&lt;tab&gt;).</dd> 
<dt><b>'fillchars' 'fcs'</b></dt> 
<dd>type: string list <br/> default: &quot;&quot; <br/> Sets characters used to fill borders. <p> <br/> item default used for <br/> hborder:c '' middle horizontal border <br/> millersep:c '' separator of miller columns <br/> vborder:c ' ' left, middle and right vertical borders</p> <p>An empty string for millersep or vborder is equivalent to a space.</p> <p>An empty string for hborder omits the horizontal border.</p> <p>Example:</p>  <pre>  set fillchars=vborder:&quot;.&quot;,hborder:&quot;&quot;,millersep:&quot;|&quot;
    </pre> </dd> 
<dt><b>'findprg'</b></dt> 
<dd>type: string <br/> default: &quot;find %s %a&quot; <br/> Specifies format for an external command to be invoked by the :find command. The format supports expansion of macros specific for this particular option and %% sequence for inserting percent sign literally. The macros are: <p> <br/> macro value/meaning <br/> %s literal arguments of :find or <br/> list of paths to search in</p> <p> <br/> %A empty or <br/> literal arguments of :find <br/> %a empty or <br/> literal arguments of :find or <br/> predicate followed by escaped arguments of :find <br/> %p empty or <br/> literal arguments of :find or <br/> escaped arguments (parameters) of :find</p> <p> <br/> %u redirect output to custom view instead of showing a menu <br/> %U redirect output to unsorted custom view instead of showing a menu</p> <p>Predicate in %a is &quot;-name&quot; on *nix and &quot;-iname&quot; on Windows.</p> <p>If both %u and %U are specified, %U is chosen.</p> <p>Some macros can be added implicitly: <br/> - if %s isn't present, it's appended <br/> - if neither of %a, %A and %p is present, %a is appended <br/> - if neither of %s, %a, %A and %p is present, %s and %a are appended in this order</p> <p>The macros slightly change their meaning depending on format of :find's arguments: <br/> - if the first argument points to an existing directory, %s is assigned all arguments while %a, %A and %p are left empty <br/> - otherwise: <br/> - %s is assigned a dot (&quot;.&quot;) meaning current directory or list of selected file names, if any <br/> - %a, %A and %p are assigned literal arguments when first argument starts with a dash (&quot;-&quot;), otherwise %a gets an escaped version of the arguments with a predicate and %p contains escaped version of the arguments</p> <p>Starting with Windows Server 2003 a `where` command is available. One can configure vifm to use it in the following way:</p> <pre>    set findprg=&quot;where /R %s %A&quot;
    </pre> As the syntax of this command is rather limited, one can't use :find command with selection of more than one item because the command ignores all directory paths except for the last one. <p>When using find port on Windows, another option is to setup 'findprg' like this:</p> <pre>    set findprg=&quot;find %s %a&quot;
    </pre> </dd> 
<dt><b>'followlinks'</b></dt> 
<dd>type: boolean <br/> default: true <br/> Follow links on l or Enter. That is navigate to destination file instead of treating the link as if it were target file. Doesn't affects links to directories, which are always entered (use gf key for directories).</dd> 
<dt><b>'fusehome'</b></dt> 
<dd>type: string <br/> default: &quot;($XDG_DATA_HOME/vifm | $VIFM)/fuse/&quot; <br/> Directory to be used as a root dir for FUSE mounts. Value of the option can contain environment variables (in form &quot;$envname&quot;), which will be expanded (prepend it with a slash to prevent expansion). The value should expand to an absolute path. <p>If you change this option, vifm won't remount anything. It affects future mounts only. See &quot;Automatic FUSE mounts&quot; section below for more information.</p> </dd> 
<dt><b>'gdefault' 'gd'</b></dt> 
<dd>type: boolean <br/> default: false <br/> When on, 'g' flag is on for :substitute by default.</dd> 
<dt><b>'grepprg'</b></dt> 
<dd>type: string <br/> default: &quot;grep -n -H -I -r %i %a %s&quot; <br/> Specifies format for an external command to be invoked by the :grep command. The format supports expanding of macros, specific for a particular *prg option, and %% sequence for inserting percent sign literally. This option should include the %i macro to specify placement of &quot;-v&quot; string when inversion of results is requested, %a or %A macro to specify placement of arguments passed to the :grep command and the %s macro to specify placement of list of files to search in. If some of the macros are not used, they will be implicitly added after a space to the value of the 'grepprg' option in the following order: %i, %a, %s. Note that when neither %a nor %A are specified, it's %a which is added implicitly. <p>Optional %u or %U macro could be used (if both specified %U is chosen) to force redirection to custom or unsorted custom view respectively.</p> <p>See 'findprg' option for description of difference between %a and %A.</p> <p>Example of setup to use ack (http://beyondgrep.com/) instead of grep:</p> <pre>  set grepprg='ack -H -r %i %a %s'
    </pre> or The Silver Searcher (https://github.com/ggreer/the_silver_searcher): <pre>  set grepprg='ag --line-numbers %i %a %s'
    </pre>  </dd> 
<dt><b>'histcursor'</b></dt> 
<dd>type: set <br/> default: startup,dirmark,direnter <br/> Defines situations when cursor should be moved according to directory history: <br/> - startup - on loading file lists during startup <br/> - dirmark - after navigating to a mark that doesn't specify file <br/> - direnter - on opening directory from a file list <p>This option has no effect when 'autochpos' is disabled.</p> <p>Note that the list is not exhaustive and there are other situations when cursor is positioned automatically.</p> </dd> 
<dt><b>'history' 'hi'</b></dt> 
<dd>type: integer <br/> default: 15 <br/> Maximum number of stored items in all histories.</dd> 
<dt><b>vifm-'hloptions'</b></dt> 
<dd>type: string list <br/> default: &quot;filehi:onerow&quot; <br/> Configures behaviour of highlighting. <p> <br/> item default <br/> filehi:str onerow</p> <p>The &quot;filehi&quot; item specifies which columns of the view get colored according to file type and its name: <br/> - path - highlight columns that display file path, name, root or extension <br/> - onerow - same as &quot;path&quot; and also highlight all columns of the current line <br/> - allrows - highlight all columns of each row</p> </dd> 
<dt><b>'hlsearch' 'hls'</b></dt> 
<dd>type: boolean <br/> default: true <br/> Automatically select files that are search matches.</dd> 
<dt><b>'iec'</b></dt> 
<dd>type: boolean <br/> default: false <br/> Use KiB, MiB, ... suffixes instead of K, M, ... when printing size in human-friendly format.</dd> 
<dt><b>'ignorecase' 'ic'</b></dt> 
<dd>type: boolean <br/> default: false <br/> Ignore case in search patterns (:substitute, / and ? commands), local filter (but not the rest of filters) and other things detailed in the description of 'caseoptions'.</dd> 
<dt><b>'incsearch' 'is'</b></dt> 
<dd>type: boolean <br/> default: false <br/> When this option is set, search and view update for local filter is be performed starting from initial cursor position each time search pattern is changed.</dd> 
<dt><b>'iooptions'</b></dt> 
<dd>type: set <br/> default: datasync <br/> Controls details of file operations. The following values are available: <br/> - datasync - periodically synchronize writes on copying files when 'syscalls' is set. (This makes copying last as long as it takes to actually write data to the medium, which is slower than you might expect; however, this also prevents system hanging due to filling memory with file-system cache.) <br/> - fastfilecloning - perform fast file cloning (copy-on-write), when available (available on Linux and btrfs file system).</dd> 
<dt><b>'laststatus' 'ls'</b></dt> 
<dd>type: boolean <br/> default: true <br/> Controls if status bar is visible.</dd> 
<dt><b>'lines'</b></dt> 
<dd>type: integer <br/> default: terminal height on startup <br/> Terminal height in lines.</dd> 
<dt><b>'locateprg'</b></dt> 
<dd>type: string <br/> default: &quot;locate %a&quot; <br/> Specifies format for an external command to be invoked by the :locate command. The format supports expanding of macros, specific for a particular *prg option, and %% sequence for inserting percent sign literally. This option should include the %a macro to specify placement of arguments passed to the :locate command. If the macro is not used, it will be implicitly added after a space to the value of this option. <p>Optional %u or %U macro could be used (if both specified %U is chosen) to force redirection to custom or unsorted custom view respectively.</p> </dd> 
<dt><b>'mediaprg'</b></dt> 
<dd>type: string <br/> default: path to bundled script that supports udevil, udisks and udisks2 <br/> (using udisks2 requires python with dbus module installed) <br/> OS X: path points to a python script that uses diskutil <br/> {only for *nix} <br/> Specifies command to be used to manage media devices. Used by :media command. <p>The command can be passed the following parameters: <br/> - list -- list media <br/> - mount {device} -- mount a device <br/> - unmount {path} -- unmount given mount point</p> <p>The output of `list` subcommand is parsed in search of lines that start with one of the following prefixes: <br/> - device= - specifies device path (e.g., &quot;/dev/sde&quot;) <br/> - label= - specifies optional device label (e.g., &quot;Memory card&quot;) <br/> - info= - specifies arbitrary text to display next to device (by <br/> default &quot;[label]&quot; is used, if label is provided) <br/> - mount-point= - specifies a mount point (can be absent or appear more than once)</p> <p>All other lines are ignored. Each `device=` starts a new section describing a device which should include two other possible prefixes.</p> <p>`list` subcommand is assumed to always succeed, while exit code of `mount` and `unmount` is taken into account to determine whether operation was performed successfully.</p> </dd> 
<dt><b>'lsoptions'</b></dt> 
<dd>type: string list <br/> default: &quot;&quot; <br/> scope: local <p>Configures ls-like view.</p> <p> <br/> item used for <br/> columncount fixed number of columns to display or 0 <br/> transposed filling view grid by columns rather than by lines</p>  </dd> 
<dt><b>'lsview'</b></dt> 
<dd>type: boolean <br/> default: false <br/> scope: local <br/> When this option is set, directory view will be displayed in multiple columns with file names similar to output of `ls -x` command. See &quot;ls-like view&quot; section below for format description. This option has no effect if 'millerview' is on.</dd> 
<dt><b>'milleroptions'</b></dt> 
<dd>type: string list <br/> default: &quot;lsize:1,csize:1,rsize:1,rpreview:dirs&quot; <br/> scope: local <p>Configures miller view.</p> <p> <br/> item default used for <br/> lsize:num 0 left column <br/> csize:num 1 center column (can't be disabled) <br/> rsize:num 0 right column <br/> rpreview:str dirs right column</p> <p>*size specifies ratios of columns. Each ratio is in the range from 0 to 100 and values are adjusted to fit the limits. Zero disables a column, but central (main) column can't be disabled.</p> <p>rpreview specifies what file-system objects should be previewed in the right column and takes three values: dirs (only directories), files (only files) or all. Neither value enables preview of parent directory (&quot;..&quot;).</p> <p>Example of two-column mode which is useful in combination with :view command:</p> <pre>  set milleroptions=lsize:1,csize:2
    </pre>  </dd> 
<dt><b>'millerview'</b></dt> 
<dd>type: boolean <br/> default: false <br/> scope: local <br/> When this option is set, directory view will be displayed in multiple cascading columns. Ignores 'lsview'.</dd> 
<dt><b>'mintimeoutlen'</b></dt> 
<dd>type: integer <br/> default: 150 <br/> The fracture of 'timeoutlen' in milliseconds that is waited between subsequent input polls, which affects various asynchronous operations (detecting changes made by external applications, monitoring background jobs, redrawing UI). There are no strict guarantees, however the higher this value is, the less is CPU load in idle mode.</dd> 
<dt><b>'mouse'</b></dt> 
<dd>type: charset <br/> default: &quot;&quot; <p>Contains a sequence of single-character flags: <br/> - a - all supported modes (a shorthand for all the rest and future additions) <br/> - c - command-line mode (includes navigation mode) <br/> - m - menu mode <br/> - n - normal mode <br/> - q - view mode <br/> - v - visual mode</p> </dd> 
<dt><b>'navoptions'</b></dt> 
<dd>type: string list <br/> default: &quot;open:dirs&quot; <p>Configures behaviour of navigation mode.</p> <p> <br/> item default <br/> open:str dirs</p> <p>The &quot;open&quot; item specifies what file-system objects should be opened on Enter and can take two values: dirs (only directories) or all.</p> </dd> 
<dt><b>'number' 'nu'</b></dt> 
<dd>type: boolean <br/> default: false <br/> scope: local <br/> Print line number in front of each file name when 'lsview' option is turned off. Use 'numberwidth' to control width of line number. Also see 'relativenumber'.</dd> 
<dt><b>'numberwidth' 'nuw'</b></dt> 
<dd>type: integer <br/> default: 4 <br/> scope: local <br/> Minimal number of characters for line number field.</dd> 
<dt><b>'previewoptions'</b></dt> 
<dd>type: string list <br/> default: &quot;graphicsdelay:50000&quot; <p>Tweaks how previewing is done (in quick view, miller view's column and view mode).</p> <p> <br/> item default meaning <br/> graphicsdelay:num 0 delay before drawing graphics (microseconds) <br/> hardgraphicsclear unset redraw screen to get rid of graphics <br/> maxtreedepth:num 0 max number of levels in preview tree <br/> toptreestats unset show file counts before the tree</p> <p>graphicsdelay is needed if terminal requires some timeout before it can draw graphics (otherwise it gets lost).</p> <p>hardgraphicsclear seems to be necessary to get rid of sixel graphics in some terminals, where it otherwise lingers. This can cause flicker on the screen due to erasure followed by redrawing.</p> <p>0 for maxtreedepth means &quot;unlimited&quot;, 1 will only show selected directory, 2 adds its children, and so forth.</p> <p>Default value is used when item is missing from the option.</p> </dd> 
<dt><b>'previewprg'</b></dt> 
<dd>type: string <br/> default: &quot;&quot; <br/> scope: local <p>External command to be used instead of preview programs configured via :fileviewer command.</p> <p>Example:</p>  <pre>  &quot; always show git log in preview of files inside some repository
  au DirEnter '~/git-repo/**/*' setl previewprg='git log --color -- %c 2&gt;&amp;1'
    </pre> </dd> 
<dt><b>'quickview'</b></dt> 
<dd>type: boolean <br/> default: false <br/> Whether quick view (:view) is currently active or not.</dd> 
<dt><b>'relativenumber' 'rnu'</b></dt> 
<dd>type: boolean <br/> default: false <br/> scope: local <br/> Print relative line number in front of each file name when 'lsview' option is turned off. Use 'numberwidth' to control width of line number. Various combinations of 'number' and 'relativenumber' lead to such results: <p> <br/> nonumber number</p> <p> <br/> norelativenumber | first | 1 first <br/> | second | 2 second <br/> | third | 3 third</p> <p> <br/> relativenumber | 1 first | 1 first <br/> | 0 second |2 second <br/> | 1 third | 1 third</p>  </dd> 
<dt><b>'rulerformat' 'ruf'</b></dt> 
<dd>type: string <br/> default: &quot;%l/%S &quot; <br/> Determines the content of the ruler. Its minimal width is 13 characters and it's right aligned. Following macros are supported: <br/> %= - separation point between left and right aligned halves of the line <br/> %l - file number <br/> %L - total number of files in view (including filtered out ones) <br/> %x - number of files excluded by filters <br/> %0- - old name for %x macro <br/> %P - percentage through file list (All, Top, xx% or Bot), always 3 in length <br/> %S - number of displayed files <br/> %= - separation point between left and right align items <br/> %% - literal percent sign <br/> %[ - designates beginning of an optional block <br/> %] - designates end of an optional block <p>Percent sign can be followed by optional minimum field width. Add '-' before minimum field width if you want field to be right aligned.</p> <p>Optional blocks are ignored unless at least one macro inside of them is expanded to a non-empty value.</p> <p>Example:</p>  <pre>  set rulerformat='%2l-%S%[ +%x%]'
    </pre> </dd> 
<dt><b>'runexec'</b></dt> 
<dd>type: boolean <br/> default: false <br/> Run executable file on Enter, l or Right Arrow key. Behaviour of the last two depends on the value of the 'lsview' option.</dd> 
<dt><b>'scrollbind' 'scb'</b></dt> 
<dd>type: boolean <br/> default: false <br/> When this option is set, vifm will try to keep difference of scrolling positions of two windows constant.</dd> 
<dt><b>'scrolloff' 'so'</b></dt> 
<dd>type: integer <br/> default: 0 <br/> Minimal number of screen lines to keep above and below the cursor. If you want cursor line to always be in the middle of the view (except at the beginning or end of the file list), set this option to some large value (e.g. 999).</dd> 
<dt><b>'sessionoptions' 'ssop'</b></dt> 
<dd>sessionoptions ssop <br/> type: set <br/> default: tui,state,tabs,savedirs,dhistory <br/> An equivalent of 'vifminfo' for sessions, uses the same values. When both options include the same value, data from session file has higher priority (data from vifminfo isn't necessarily completely discarded, instead it's merged with the state of a session the same way state of multiple instances is merged on exit).</dd> 
<dt><b>'shell' 'sh'</b></dt> 
<dd>type: string <br/> default: $SHELL or &quot;/bin/sh&quot; or &quot;cmd&quot; (on MS-Windows) <br/> Full path to the shell to use to run external commands. On *nix a shell argument can be supplied.</dd> 
<dt><b>'shellcmdflag' 'shcf'</b></dt> 
<dd>type: string <br/> default: &quot;-c&quot; or &quot;/C&quot; (for cmd.exe on MS-Windows) <br/> Command-line option used to pass a command to 'shell'. It's used in contexts where command comes from the user. <p>Note that using this option to force interactive mode of the shell is most likely a BAD IDEA. In general interactive host and interactive child shell can't share the same terminal session. You can't even run such a shell in background. Consider writing a wrapper for your shell that preloads aliases and commands without making the shell interactive and ending up using it in a way it was not meant to be used.</p> <p>Note that this option is ignored when 'shell' is set to PowerShell due to the internal use of `-encodedCommand`.</p> </dd> 
<dt><b>'shortmess' 'shm'</b></dt> 
<dd>type: charset <br/> default: &quot;p&quot; <br/> Contains a sequence of single-character flags. Each flag enables shortening of some message displayed by vifm in the TUI. Flags: <br/> - L - display only last directory in tab line instead of full path. <br/> - M - shorten titles in windows of terminal multiplexers created by vifm down to file name instead of using full path. <br/> - T - truncate status bar messages in the middle if they are too long to fit on the command line. &quot;...&quot; will appear in the middle. <br/> - p - use tilde shortening in view titles.  </dd> 
<dt><b>'showtabline' 'stal'</b></dt> 
<dd>type: enumeration <br/> default: multiple <br/> Specifies when tab line should be displayed. Possible values: <br/> - never - never display tab line <br/> - multiple - show tab line only when there are at least two tabs <br/> - always - display tab line always <p>Alternatively 0, 1 and 2 Vim-like values are also accepted and correspond to &quot;never&quot;, &quot;multiple&quot; and &quot;always&quot; respectively.</p> </dd> 
<dt><b>'sizefmt'</b></dt> 
<dd>type: string list <br/> default: &quot;units:iec&quot; <br/> Configures the way size is formatted in human-friendly way. <p> <br/> item value meaning <br/> units: iec Use 1024 byte units (K or KiB, etc.). <br/> See 'iec' option. <br/> si Use 1000 byte units (KB, etc.). <br/> precision: i &gt; 0 How many fraction digits to consider. <br/> {not set} Precision of 1 for integer part &lt; 10, <br/> 0 otherwise (provides old behaviour). <br/> space {present} Insert space before unit symbols. <br/> This is the default. <br/> nospace {present} Do not insert space before unit symbols.</p> <p>Numbers are rounded from zero. Trailing zeros are dropped.</p> <p>Example:</p> <pre>  set sizefmt=units:iec,precision:2,nospace
    </pre>  </dd> 
<dt><b>'slowfs'</b></dt> 
<dd>type: string list <br/> default: &quot;&quot; <br/> only for *nix <br/> A list of mounter fs name beginnings (first column in /etc/mtab or /proc/mounts) or paths prefixes for fs/directories that work too slow for you. This option can be used to stop vifm from making some requests to particular kinds of file systems that can slow down file browsing. Currently this means don't check if directory has changed, skip check if target of symbolic links exists, assume that link target located on slow fs to be a directory (allows entering directories and navigating to files via gf). If you set the option to &quot;*&quot;, it means all the systems are considered slow (useful for cygwin, where all the checks might render vifm very slow if there are network mounts). <p>Example for autofs root /mnt/autofs:</p> <pre>  set slowfs+=/mnt/autofs
    </pre> </dd> 
<dt><b>'smartcase' 'scs'</b></dt> 
<dd>type: boolean <br/> default: false <br/> Overrides the ignorecase option if a pattern contains at least one upper case character. Only used when 'ignorecase' option is enabled.</dd> 
<dt><b>'sort'</b></dt> 
<dd>type: string list <br/> default: +name on *nix and +iname on Windows <br/> scope: local <br/> Sets list of sorting keys (first item is primary key, second is secondary key, etc.): <br/> [+-]ext - extension of files and directories <br/> [+-]fileext - extension of files only <br/> [+-]name - name (including extension) <br/> [+-]iname - name (including extension, ignores case) <br/> [+-]type - file type (dir/reg/exe/link/char/block/sock/fifo) <br/> [+-]dir - directory grouping (directory &lt; file) <br/> [+-]gid - group id (*nix only) <br/> [+-]gname - group name (*nix only) <br/> [+-]mode - file type derived from its mode (*nix only) <br/> [+-]perms - permissions string (*nix only) <br/> [+-]uid - owner id (*nix only) <br/> [+-]uname - owner name (*nix only) <br/> [+-]nlinks - number of hard links (*nix only) <br/> [+-]inode - inode number (*nix only) <br/> [+-]size - size <br/> [+-]nitems - number of items in a directory (zero for files) <br/> [+-]groups - groups extracted via regexps from 'sortgroups' <br/> [+-]target - symbolic link target (empty for other file types) <br/> [+-]atime - time accessed (e.g., read, executed) <br/> [+-]ctime - time changed (changes in metadata, like mode) <br/> [+-]mtime - time modified (when file contents is changed) <p>Note: look for st_atime, st_ctime and st_mtime in &quot;man 2 stat&quot; for more information on time keys.</p> <p>'+' means ascending sort for this key, and '-' means descending sort.</p> <p>&quot;dir&quot; key is somewhat similar in this regard but it's added implicitly: when &quot;dir&quot; is not specified, sorting behaves as if it was the first key in the list. That's why if one wants sorting algorithm to mix directories and files, &quot;dir&quot; should be appended to sorting option, for example like this:</p> <pre>  set sort+=dir
    </pre> or <pre>  set sort=-size,dir
    </pre> <p>Value of the option is checked to include dir key and default sorting key (name on *nix, iname on Windows). Here is what happens if one of them is missing:</p> </dd>
</dl> <ul> <li>type key is added at the beginning;</li> <li>default key is added at the end;</li>
</ul> 
<p>all other keys are left untouched (at most they are moved).</p><p>This option also changes view columns according to primary sorting key set, unless 'viewcolumns' option is not empty.</p> <dl> 
<dt><b>'sortnumbers'</b></dt> 
<dd>type: boolean <br/> default: false <br/> scope: local <br/> Natural sort of (version) numbers within text.</dd> 
<dt><b>'sortgroups'</b></dt> 
<dd>type: string <br/> default: &quot;&quot; <br/> scope: local <br/> Sets comma-separated list of regular expressions for group type of sorting. Double the comma to insert it literally. <p>The regular expressions are used to extract substrings of file names to serve as keys for sorting. It is essentially a way to ignore uninteresting parts of file names during sorting by name.</p> <p>Each expression should contain at least one group or its value will be considered to be always empty. Also, only the first match of regular expression is processed.</p> <p>The first group divides list of files into sub-groups, each of which is then sorted by substrings extracted using second regular expression and so on recursively.</p> <p>Example:</p> <pre>  set sortgroups=-(todo|done).*
    </pre> this would group files with &quot;-done&quot; in their names and files with &quot;-todo&quot; separately. On ascending sorting, group containing &quot;-done&quot; would appear before the other one.</dd> 
<dt><b>'sortorder'</b></dt> 
<dd>type: enumeration <br/> default: ascending <br/> Sets sort order for primary key: ascending, descending.</dd> 
<dt><b>'statusline' 'stl'</b></dt> 
<dd>type: string <br/> default: &quot;&quot; <br/> Determines the content of the status line (the line right above command-line). Empty string means use same format like in previous versions. Following macros are supported:</dd>
</dl> <ul> <li>%N - line break (increases height of the status line accordingly), ignores %[ %] blocks</li> <li>%t - file name (considering value of the 'classify' option)</li> <li>%T - symbolic link target (empty for other filetypes)</li> <li>%f - file name relative to current directory (considers 'classify')</li> <li>%A - file attributes (permissions on *nix or properties on Windows)</li> <li>%o - file permissions in octal form on *nix (nothing on Windows)</li> <li>%u - user name or uid (if it cannot be resolved)</li> <li>%g - group name or gid (if it cannot be resolved)</li> <li>%s - file size in human readable format</li> <li>%E - size of selected files in human readable format, same as %s when no files are selected, except that it will never show size of ../ in visual mode, since it cannot be selected</li> <li>%d - file modification date (uses 'timefmt' option)</li> <li>%D - path of the other pane for single-pane layout</li> <li>%a - amount of free space available on current FS</li> <li>%c - size of current FS</li> <li>%z - short tips/tricks/hints that chosen randomly after one minute period</li> <li>%{&lt;expr&gt;} - evaluate arbitrary vifm expression '&lt;expr&gt;', e.g. '&amp;sort' or `expand('%d')`; a raw `}` can be inserted as `\}` (mind that the slash doesn't need to be doubled to be inserted literally)</li> <li>%* - resets or applies one of User1..User20 highlight groups; reset happens when width field is 0 or not specified, one of the groups gets picked when width field is in the range from 1 to 20</li> <li>all 'rulerformat' macros</li>
</ul> 
<p>Percent sign can be followed by optional minimum field width. Add '-' before minimum field width if you want field to be right aligned.</p><p>On Windows file properties include the following flags (upper case means flag is on): <br/> A - archive <br/> H - hidden <br/> I - content isn't indexed <br/> R - readonly <br/> S - system <br/> C - compressed <br/> D - directory <br/> E - encrypted <br/> P - reparse point (e.g. symbolic link) <br/> Z - sparse file</p> 
<p>Example without colors:</p>
<pre>  set statusline=&quot;  %t%= %A %10u:%-7g %15s %20d %{&amp;sort} &quot;
</pre>
<p>Example with colors:</p>

<pre> highlight User1 ctermbg=yellow
 highlight User2 ctermbg=blue ctermfg=white cterm=bold
 set statusline=&quot;%1* %-26t %2* %= %1* %A %2* %7u:%-7g %1* %-5s %2* %d &quot;
</pre> 
<dl> 
<dt><b>'suggestoptions'</b></dt> 
<dd>type: string list <br/> default: <br/> Controls when, for what and how suggestions are displayed. The following values are available: <br/> - normal - in normal mode; <br/> - visual - in visual mode; <br/> - view - in view mode; <br/> - otherpane - use other pane to display suggestions, when available; <br/> - delay[:num] - display suggestions after a small delay (to do not annoy if you just want to type a fast shortcut consisting of multiple keys), num specifies the delay in ms (500 by default), 'timeoutlen' at most; <br/> - keys - include shortcuts (commands and selectors); <br/> - foldsubkeys - fold multiple keys with common prefix; <br/> - marks - include marks; <br/> - registers[:num] - include registers, at most num files (5 by default).</dd> 
<dt><b>'syncregs'</b></dt> 
<dd>type: string <br/> default: &quot;&quot; <br/> Specifies identifier of group of instances that share registers among each other. When several instances of vifm have this option set to identical value, they automatically synchronize contents of their registers on operations which use them.</dd> 
<dt><b>'syscalls'</b></dt> 
<dd>type: boolean <br/> default: false <br/> When disabled, vifm will rely on external applications to perform file-system operations, otherwise system calls are used instead (much faster and supports progress tracking). The option should eventually be removed. Mostly *nix-like systems are affected.</dd> 
<dt><b>'tablabel'</b></dt> 
<dd>type: string <br/> default: &quot;&quot; <br/> When non-empty and 'tabline' isn't set, determines format of the main part of a single tab's label. <p>When empty, tab label is set to either tab name for named tabs or to view title (usually current path) for unnamed tabs.</p> <p>The following macros can appear in the format (see below for what a flag is):</p> </dd>
</dl> <ul> <li>%C - flag of a current tab</li> <li>%N - number of the tab</li> <li>%T - flag of a tree mode</li> <li>%c - description of a custom view</li> <li>%n - name of the tab</li> <li>%p - path of the view (handles filename modifiers)</li> <li>%t - title of the view (affected by 'shortmess' flags)</li> <li>%% - literal percent sign</li> <li>%[ - designates beginning of an optional block</li> <li>%] - designates end of an optional block</li> <li>%*, %0* - resets highlighting</li> <li>%1*-%20* - applies one of User1..User20 highlight groups</li>
</ul> 
<p>In global tabs the view in bullets above refers to currently active view of that tab.</p><p>Flag macros are a special kind of macros that always expand to an empty value and are meant to be used inside optional blocks to control their visibility.</p>
<p>Optional blocks are ignored unless at least one macro inside of them is expanded to a non-empty value or is a set flag macro.</p>

<pre>  &quot; %[(%n)%]        -- optional name of the tab
  &quot; %[              -- optional description of the view
  &quot;   %[%T{tree}%]  -- mark of tree mode
  &quot;   %[{%c}%]      -- description of custom view
  &quot;   @             -- just an extra separator before the path
  ' %]
  &quot; %p:t            -- tail part of view's location
  set tablabel=%[(%n)%]%[%[%T{tree}%]%[{%c}%]@%]%p:t
</pre> <dl> 
<dt><b>'tabline' 'tal'</b></dt> 
<dd>type: string <br/> default: &quot;&quot; <br/> When non-empty, determines format of the tab line. Note that mouse clicks won't be handled when this option is non-empty. <p>The following macros can appear in the format:</p> </dd>
</dl> <ul> <li>%*, %0* - resets highlighting</li> <li>%1*-%20* - applies one of User1..User20 highlight groups</li>
</ul> <dl> 
<dt><b>'tabprefix'</b></dt> 
<dd>type: string <br/> default: &quot;[%N:&quot; <br/> Determines prefix of a tab's label. Formatting is done as for 'tablabel' option.</dd> 
<dt><b>'tabscope'</b></dt> 
<dd>type: enumeration <br/> default: global <br/> Picks style of tabs, which defines what a single tab contains. Possible values: <br/> - global - tab describes complete UI of two views and how they are arranged <br/> - pane - tab is located &quot;inside&quot; a pane and manages it and quick view</dd> 
<dt><b>'tabstop' 'ts'</b></dt> 
<dd>type: integer <br/> default: value from curses library <br/> Number of spaces that a Tab in the file counts for.</dd> 
<dt><b>'tabsuffix'</b></dt> 
<dd>type: string <br/> default: &quot;]&quot; <br/> Determines suffix of a tab's label. Formatting is done as for 'tablabel' option.</dd> 
<dt><b>'timefmt'</b></dt> 
<dd>type: string <br/> default: &quot;%m/%d %H:%M&quot; <br/> Format of time in file list. See &quot;man 1 date&quot; or &quot;man 3 strftime&quot; for details.</dd> 
<dt><b>'timeoutlen' 'tm'</b></dt> 
<dd>type: integer <br/> default: 1000 <br/> The time in milliseconds that is waited for a mapped key in case of already typed key sequence is ambiguous.</dd> 
<dt><b>'title'</b></dt> 
<dd>type: boolean <br/> default: true when title can be restored, false otherwise <br/> When enabled, title of the terminal or terminal multiplexer's window is updated according to current location. Because not all terminals support setting title, this works only if `$TERM` value matches one of the following conditions: <br/> - equals &quot;xterm&quot; or starts with &quot;xterm-&quot; <br/> - equals &quot;rxvt&quot; or starts with &quot;rxvt-&quot; <br/> - equals &quot;screen&quot; or starts with &quot;screen-&quot; <br/> - equals &quot;aterm&quot; <br/> - equals &quot;Eterm&quot;</dd> 
<dt><b>'trash'</b></dt> 
<dd>type: boolean <br/> default: true <br/> Use trash directory. See &quot;Trash directory&quot; section below.</dd> 
<dt><b>'trashdir'</b></dt> 
<dd>type: string <br/> default: <br/> on *nix: <br/> &quot;%r/.vifm-Trash-%u,$XDG_DATA_HOME/vifm/Trash,%r/.vifm-Trash&quot; <br/> or <br/> &quot;%r/.vifm-Trash-%u,$VIFM/Trash,%r/.vifm-Trash&quot; <br/> on Windows: <br/> &quot;%r/.vifm-Trash,$XDG_DATA_HOME/vifm/Trash&quot; <br/> or <br/> &quot;%r/.vifm-Trash,$VIFM/vifm/Trash&quot; <br/> List of trash directory path specifications, separated with commas. Each list item either defines an absolute path to trash directory or a path relative to a mount point root when list element starts with &quot;%r/&quot;. Value of the option can contain environment variables (of form &quot;$envname&quot;), which will be expanded (prepend $ with a slash to prevent expansion). Environment variables are expanded when the option is set. <p>On *nix, if element ends with &quot;%u&quot;, the mark is replaced with real user ID and permissions are set so that only that owner is able to use it. <br/> <b>Note</b> that even this setup is not completely secure when combined with &quot;%r/&quot; and it's overall safer to keep files in home directory, but that implies cost of copying files between partitions.</p> <p>When new file gets cut (deleted) vifm traverses each element of the option in the order of their appearance and uses first trash directory that it was able to create or that is already writable.</p> <p>Default value tries to use trash directory per mount point and falls back to trash common trash directory on failure.</p> <p>Will attempt to create the directory if it does not exist. See &quot;Trash directory&quot; section below.</p> </dd> 
<dt><b>'tuioptions' 'to'</b></dt> 
<dd>type: charset <br/> default: &quot;psv&quot; <br/> Each flag configures some aspect of TUI appearance. The flags are: <br/> p - when included: <br/> * file list inside a pane gets additional single character padding on left and right sides; <br/> * quick view and view mode get single character padding. <br/> s - when included, left and right borders (side borders, hence &quot;s&quot; character) are visible. <br/> u - use Unicode characters in the TUI (Unicode ellipsis instead of &quot;...&quot;). <br/> v - vary width of vertical middle border to equalize view sizes. <p>Each pane title contains the path of the listed directory. If too large, the path is truncated on the left for the active pane and on the right for the other pane. This can be modified with:</p> <p>l - truncation is always on the left. <br/> r - truncation is always on the right.</p> </dd> 
<dt><b>'uioptions'</b></dt> 
<dd>type: set <br/> default: <br/> Tweaks UI behaviour. The following values are available: <br/> - iodetails - show I/O progress details dialog automatically instead of displaying progress on statusbar until user presses &quot;i&quot; to see the dialog.</dd> 
<dt><b>'undolevels' 'ul'</b></dt> 
<dd>type: integer <br/> default: 100 <br/> Maximum number of changes that can be undone. Note that here single file operation is used as a unit, not operation, i.e. deletion of 101 files will exceed default limit.</dd> 
<dt><b>'vicmd'</b></dt> 
<dd>type: string <br/> default: &quot;vim&quot; <br/> Command used to edit files in various contexts. Ampersand sign at the end (regardless whether it's preceded by space or not) means backgrounding of command. <p>Background flag is ignored in certain context where vifm waits for the editor to finish. Such contexts include any command that spawns editor to change list of file names or a command, with :rename being one example. `-f` is also appended to prevent forking in such cases, so the command needs to handle the flag.</p> <p>Additionally `+{num}` and `+'call cursor()'` arguments are used to position cursor when location is known.</p> </dd> 
<dt><b>'viewcolumns'</b></dt> 
<dd>type: string <br/> default: &quot;&quot; <br/> scope: local <br/> Format string containing list of columns in the view. When this option is empty, view columns to show are chosen automatically using sorting keys (see 'sort') as a base. Value of this option is ignored if 'lsview' is set. See &quot;Column view&quot; section below for format description. <p>An example of setting the options for both panes (note :windo command):</p> <pre>  windo set viewcolumns=-{name}..,6{size},11{perms}
    </pre> </dd> 
<dt><b>'vixcmd'</b></dt> 
<dd>type: string <br/> default: value of 'vicmd' <br/> Same as 'vicmd', but takes precedence over it when running inside a graphical environment.</dd> 
<dt><b>'vifminfo'</b></dt> 
<dd>type: set <br/> default: bookmarks,bmarks <br/> Controls what will be saved in the $VIFM/vifminfo file. <p> <br/> bmarks - named bookmarks (see :bmark command) <br/> bookmarks - marks, except for special ones like '&lt; and '&gt; <br/> cs - primary color scheme <br/> dirstack - directory stack (overwrites previous stack, unless stack of <br/> current instance is empty) <br/> registers - registers content <br/> savedirs - last visited directory <br/> state - file name and dot filters and terminal multiplexers integration <br/> state <br/> tabs - global or pane tabs <br/> tui - state of the user interface (sorting, number of windows, quick <br/> view state, active view)</p> <p> <br/> chistory - command line history <br/> dhistory - directory history <br/> ehistory - expression register history (see description of Ctrl+R = <br/> in command-line mode) <br/> fhistory - history of local filter (see description of the &quot;=&quot; normal mode <br/> command) <br/> mchistory - command line history of menus <br/> phistory - prompt history <br/> shistory - search history (/ and ? commands)</p> <p> <br/> commands - user defined commands (see :command description) (obsolete) <br/> filetypes - associated programs and viewers (obsolete) <br/> options - all options that can be set with the :set command (obsolete)</p> </dd> 
<dt><b>'vimhelp'</b></dt> 
<dd>type: boolean <br/> default: false <br/> Use vim help format.</dd> 
<dt><b>'wildinc'</b></dt> 
<dd>type: string <br/> default: &quot;&quot; <br/> A comma-separated list of globs which defines what should be completed incrementally. Currently, it can only be :commands which are matched with the colon in front of their name. For such commands completion is always active and is displayed even if there is only one completion item. Examples: <pre>  &quot; for all :commands
  set wildinc=:*
  &quot; only for these two
  set wildinc=:wingo,:bmgo
    </pre> See &quot;Patterns&quot; and &quot;Globs&quot; sections for more information on syntax.</dd> 
<dt><b>'wildmenu' 'wmnu'</b></dt> 
<dd>type: boolean <br/> default: false <br/> Controls whether possible matches of completion will be shown above the command line.</dd> 
<dt><b>'wildstyle'</b></dt> 
<dd>type: enumeration <br/> default: bar <br/> Picks presentation style of wild menu. Possible values: <br/> - bar - one-line with left-to-right cursor <br/> - popup - multi-line with top-to-bottom cursor</dd> 
<dt><b>'wordchars'</b></dt> 
<dd>type: string list <br/> default: &quot;1-8,14-31,33-255&quot; (that is all non-whitespace characters) <br/> Specifies which characters in command-line mode should be considered as part of a word. Value of the option is comma-separated list of ranges. If both endpoints of a range match, single endpoint is enough (e.g. &quot;a&quot; = &quot;a-a&quot;). Both endpoints are inclusive. There are two accepted forms: character representing itself or number encoding character according to ASCII table. In case of ambiguous characters (dash, comma, digit) use numeric form. Accepted characters are in the range from 0 to 255. Any Unicode character with code greater than 255 is considered to be part of a word. <p>The option affects Alt-D, Alt-B and Alt-F, but not Ctrl-W. This is intentionally to allow two use cases:</p> <p> <br/> - Moving by WORDS and deletion by words. <br/> - Moving by words and deletion by WORDS.</p> <p>To get the latter use the following mapping:</p> <pre>  cnoremap &lt;c-w&gt; &lt;a-b&gt;&lt;a-d&gt;
    </pre> Also used for abbreviations.</dd> 
<dt><b>'wrap'</b></dt> 
<dd>type: boolean <br/> default: true <br/> Controls whether to wrap text in quick view.</dd> 
<dt><b>'wrapscan' 'ws'</b></dt> 
<dd>type: boolean <br/> default: true <br/> Searches wrap around end of the list.</dd>
</dl> <h2>Mappings</h2>
<p>A user mapping like `nnoremap lhs rhs` defines a substitution of the left-hand-side (LHS) with the right-hand-side (RHS) in the input stream. A regular mapping (without &quot;nore&quot; in :command's name) expands recognized sequences in the RHS, while &quot;*noremap&quot; mapping always interprets RHS as if no user mappings were defined and each key has its builtin meaning. In most cases you want to use noremap variant and if your RHS includes LHS, only noremap variant will work because recursion in a mapping is not allowed.</p>
<p>In order to define a mapping determine in which mode you want to activate it and use an appropriate &quot;*noremap&quot; :command (e.g., :nnoremap for a normal mode mapping). RHS doesn't have to limit itself to the mode in which the mapping was started and can span multiple modes.</p>
<p><b>Map arguments</b></p>
<p>LHS of mappings can be preceded by arguments which take the form of special sequences:</p>
<dl> 
<dt><b>&lt;silent&gt;</b></dt> 
<dd>Postpone UI updates until RHS is completely processed.</dd> 
<dt><b>&lt;wait&gt;</b></dt> 
<dd>In case of builtin mapping causing conflict for a user-defined mapping (e.g., `t` builtin to a partially typed `ta` user-defined mapping), ignore the builtin mapping and wait for input indefinitely as opposed to default behaviour of triggering the builtin mapping after a delay defined by 'timeoutlen'. Example:  <pre>  nnoremap &lt;wait&gt; tw :set wrap!&lt;cr&gt;
  nnoremap &lt;wait&gt; tn :set number!&lt;cr&gt;
  nnoremap &lt;wait&gt; tr :set relativenumber!&lt;cr&gt;
    </pre> </dd>
</dl>
<p><b>Special sequences</b></p>
<p>Since it's not easy to enter special characters there are several special sequences that can be used in place of them. They are:</p>
<dl> 
<dt><b>&lt;cr&gt;</b></dt> 
<dd>Enter key.</dd> 
<dt><b>&lt;esc&gt;</b></dt> 
<dd>Escape key.</dd> 
<dt><b>&lt;space&gt;</b></dt> 
<dd>Space key.</dd> 
<dt><b>&lt;lt&gt;</b></dt> 
<dd>Less-than character (&lt;).</dd> 
<dt><b>&lt;nop&gt;</b></dt> 
<dd>provides a way to disable a mapping (by mapping it to &lt;nop&gt;).</dd> 
<dt><b>&lt;bs&gt;</b></dt> 
<dd>Backspace key (see key conflict description below).</dd> 
<dt><b>&lt;tab&gt; &lt;s-tab&gt;</b></dt> 
<dd>Tabulation and Shift+Tabulation keys.</dd> 
<dt><b>&lt;home&gt; &lt;end&gt;</b></dt> 
<dd>Home/End.</dd> 
<dt><b>&lt;left&gt; &lt;right&gt; &lt;up&gt; &lt;down&gt;</b></dt> 
<dd>Arrow keys.</dd> 
<dt><b>&lt;pageup&gt; &lt;pagedown&gt;</b></dt> 
<dd>PageUp/PageDown.</dd> 
<dt><b>&lt;del&gt; &lt;delete&gt;</b></dt> 
<dd>Delete key. &lt;del&gt; and &lt;delete&gt; mean different codes, but &lt;delete&gt; is more common.</dd> 
<dt><b>&lt;insert&gt;</b></dt> 
<dd>Insert key.</dd> 
<dt><b>&lt;s-home&gt; &lt;s-end&gt;</b></dt> 

</dl><p><br/>
<b>&lt;s-left&gt; &lt;s-right&gt; &lt;s-up&gt; &lt;s-down&gt;</b>
<br/>
<b>&lt;s-pageup&gt; &lt;s-pagedown&gt;</b>
<br/>
<b>&lt;s-delete&gt; &lt;s-insert&gt;</b></p><p>Shift + one of the keys from above, if terminal and its terminfo supports it.</p>
<dl> 
<dt><b>&lt;c-a&gt;,&lt;c-b&gt;,...,&lt;c-z&gt;,&lt;c-[&gt;,&lt;c-&gt;,&lt;c-]&gt;,&lt;c-^&gt;,&lt;c-_&gt;</b></dt> 
<dd>Control + some key (see key conflict description below).</dd> 
<dt><b>&lt;c-@&gt;</b><i></i><b> {only for *nix}</b></dt> 
<dd>Control + Space.</dd> 
<dt><b>&lt;a-a&gt;,&lt;a-b&gt;,...,&lt;a-z&gt;</b></dt> 

</dl><p><br/>
<b>&lt;m-a&gt;,&lt;m-b&gt;,...,&lt;m-z&gt;</b>
<br/>
<b>&lt;a-0&gt;,&lt;a-1&gt;,...,&lt;a-9&gt;</b><i></i><b> {only for *nix}</b>
<br/>
<b>&lt;m-0&gt;,&lt;m-1&gt;,...,&lt;m-9&gt;</b><i></i><b> {only for *nix}</b></p><p>Alt + some key.</p>
<dl> 
<dt><b>&lt;a-s-a&gt;,&lt;a-s-b&gt;,...,&lt;a-s-z&gt;</b><i></i><b> {only for *nix}</b></dt> 

</dl><p><br/>
<b>&lt;s-a-a&gt;,&lt;s-a-b&gt;,...,&lt;s-a-z&gt;</b><i></i><b> {only for *nix}</b>
<br/>
<b>&lt;m-s-a&gt;,&lt;m-s-b&gt;,...,&lt;m-s-z&gt;</b><i></i><b> {only for *nix}</b>
<br/>
<b>&lt;s-m-a&gt;,&lt;s-m-b&gt;,...,&lt;s-m-z&gt;</b><i></i><b> {only for *nix}</b></p><p>Alt + Shift + some key.</p>
<dl> 
<dt><b>&lt;a-c-a&gt;,&lt;a-c-b&gt;,...,&lt;a-c-z&gt;</b><i></i><b> {only for *nix}</b></dt> 

</dl><p><br/>
<b>&lt;m-c-a&gt;,&lt;m-c-b&gt;,...,&lt;m-c-z&gt;</b><i></i><b> {only for *nix}</b></p><p>Alt + Ctrl + some key.</p>
<dl> 
<dt><b>&lt;f0&gt; - &lt;f63&gt;</b></dt> 
<dd>functional keys. These also correspond to keys like &lt;c-f1&gt; and can be used in their place.</dd> 
<dt><b>&lt;c-f1&gt; - &lt;c-f12&gt;</b></dt> 
<dd>functional keys with Control key pressed.</dd> 
<dt><b>&lt;a-f1&gt; - &lt;a-f12&gt;, &lt;m-f1&gt; - &lt;m-f12&gt;</b></dt> 
<dd>functional keys with Alt key pressed.</dd> 
<dt><b>&lt;s-f1&gt; - &lt;s-f12&gt;</b></dt> 
<dd>functional keys with Shift key pressed.</dd>
</dl>
<p>Note that whether and how functional keys work might depend on the terminal and corresponding terminfo record.</p>
<p>Note that due to the way terminals process their input, several keyboard keys might be mapped to single key code, for example:</p> <ul> <li>&lt;cr&gt; and &lt;c-m&gt;;</li> <li>&lt;tab&gt; and &lt;c-i&gt;;</li> <li>&lt;c-h&gt; and &lt;bs&gt; and &lt;del&gt;;</li> <li>etc.</li>
</ul> <p>Most of the time they are defined consistently and don't cause surprises, but &lt;c-h&gt; and &lt;bs&gt; are treated differently in different environments (although they match each other all the time), that's why they correspond to different keys in vifm. As a consequence, if you map &lt;c-h&gt; or &lt;bs&gt; be sure to repeat the mapping with the other one so that it works in all environments. Alternatively, provide your mapping in one form and add one of the following:</p>

<pre>  &quot; if mappings with &lt;c-h&gt; in the LHS work
  map &lt;c-h&gt; &lt;bs&gt;
  &quot; if mappings with &lt;bs&gt; in the LHS work
  map &lt;bs&gt; &lt;c-h&gt;
</pre>
<p>Also sometimes neither of them might work and it's &lt;del&gt; key which corresponds to your backspace (don't mind the name).</p>
<p><b>Whitespace</b></p>
<p>vifm removes whitespace characters at the beginning and end of commands. That's why you may want to use &lt;space&gt; at the end of rhs in mappings. For example:</p>

<pre>  cmap &lt;f1&gt; man&lt;space&gt;
</pre>
<p>will put &quot;man &quot; in line when you hit the &lt;f1&gt; key in the command line mode.</p> <h2>Expression syntax</h2>
<p>Supported expressions is a subset of what VimL provides.</p>
<p>Expression syntax summary, from least to most significant:</p>
<p>expr1 expr2 <br/> expr2 || expr2 .. logical OR</p>
<p>expr2 expr3 <br/> expr3 &amp;&amp; expr3 .. logical AND</p>
<p>expr3 expr4 <br/> expr4 == expr4 equal <br/> expr4 != expr4 not equal <br/> expr4 &gt; expr4 greater than <br/> expr4 &gt;= expr4 greater than or equal <br/> expr4 &lt; expr4 smaller than <br/> expr4 &lt;= expr4 smaller than or equal</p>
<p>expr4 expr5 <br/> expr5 + expr5 .. number addition <br/> expr5 - expr5 .. number subtraction</p>
<p>expr5 expr6 <br/> expr6 . expr6 .. string concatenation</p>
<p>expr6 expr7 <br/> - expr6 unary minus <br/> + expr6 unary plus <br/> ! expr6 logical NOT</p>
<p>expr7 number number constant <br/> &quot;string&quot; string constant, \ is special <br/> 'string' string constant, ' is doubled <br/> &amp;option option value <br/> $VAR environment variable <br/> g:var global variable <br/> v:var builtin variable (read-only) <br/> function(expr1, ...) function call <br/> (expr1) nested expression</p>
<p>&quot;..&quot; indicates that the operations in this level can be concatenated.</p>
<p>expr1 <br/> ----- <br/> expr2 || expr2</p>
<p>Arguments are converted to numbers before evaluation.</p>
<p>Result is non-zero if at least one of arguments is non-zero.</p>
<p>It's right associative and with short-circuiting, so sub-expressions are evaluated from left to right until result of whole expression is determined (i.e., until first non-zero) or end of the expression.</p>
<p>expr2 <br/> ----- <br/> expr3 &amp;&amp; expr3</p>
<p>Arguments are converted to numbers before evaluation.</p>
<p>Result is non-zero only if both arguments are non-zero.</p>
<p>It's right associative and with short-circuiting, so sub-expressions are evaluated from left to right until result of whole expression is determined (i.e., until first zero) or end of the expression.</p>
<p>expr3 <br/> ----- <br/> expr4 {cmp} expr4</p>
<p>Compare two expr4 expressions, resulting in a 0 if it evaluates to false or 1 if it evaluates to true.</p>
<p>equal == <br/> not equal != <br/> greater than &gt; <br/> greater than or equal &gt;= <br/> smaller than &lt; <br/> smaller than or equal &lt;=</p>
<p>Examples:</p>

<pre>  'a' ==  'a'         == 1
  'a' &gt;   'b'         == 1
  'a' ==  'b'         == 0
  '2' &gt;   'b'         == 0
   2  &gt;   'b'         == 1
   2  &gt;   '1b'        == 1
   2  &gt;   '9b'        == 0
  -1  == -'1'         == 1
   0  ==  '--1'       == 1
</pre>
<p>expr4 <br/> ----- <br/> expr5 + expr5 .. number addition expr5 - expr5 .. number subtraction</p>
<p>Examples:</p>

<pre>  1 + 3 - 3          == 1
  1 + '2'            == 3
</pre>
<p>expr5 <br/> ----- <br/> expr6 . expr6 .. string concatenation</p>
<p>Examples:</p>

<pre>  'a' . 'b'           == 'ab'
  'aaa' . '' . 'c'    == 'aaac'
</pre>
<p>expr6 <br/> -----</p>
<p>- expr6 unary minus <br/> + expr6 unary plus <br/> ! expr6 logical NOT</p>
<p>For '-' the sign of the number is changed. <br/> For '+' the number is unchanged. <br/> For '!' non-zero becomes zero, zero becomes one.</p>
<p>A String will be converted to a Number first.</p>
<p>These operations can be repeated and mixed. Examples:</p>

<pre>   --9                == 9
  ---9                == -9
   -+9                == 9
   !-9                == 0
   !''                == 1
  !'x'                == 0
   !!9                == 1
</pre>
<p>expr7 <br/> -----</p>
<p>number number constant <br/> -----</p>
<p>Decimal number. Examples:</p>

<pre>  0                   == 0
  0000                == 0
  01                  == 1
  123                 == 123
  10000               == 10000
</pre>
<p>string <br/> ------ <br/> &quot;string&quot; string constant</p>
<p>Note that double quotes are used.</p>
<p>A string constant accepts these special characters: <br/> \b backspace &lt;bs&gt; <br/> \e escape &lt;esc&gt; <br/> \n newline <br/> \r return &lt;cr&gt; <br/> \t tab &lt;tab&gt; <br/> \\ backslash <br/> \&quot; double quote</p>
<p>Examples:</p>

<pre>  &quot;\&quot;Hello,\tWorld!\&quot;&quot;
  &quot;Hi,\nthere!&quot;
</pre>
<p>literal-string <br/> -------------- <br/> 'string' string constant</p>
<p>Note that single quotes are used.</p>
<p>This string is taken as it is. No backslashes are removed or have a special meaning. The only exception is that two quotes stand for one quote.</p>
<p>Examples:</p>

<pre>  'All\slashes\are\saved.'
  'This string contains doubled single quotes ''here'''
</pre>
<p>option <br/> ------ <br/> &amp;option option value (local one is preferred, if exists) &amp;g:option global option value &amp;l:option local option value</p>
<p>Examples:</p>

<pre>  echo 'Terminal size: '.&amp;columns.'x'.&amp;lines
  if &amp;columns &gt; 100
</pre>
<p>Any valid option name can be used here (note that &quot;all&quot; in &quot;:set all&quot; is a pseudo option). See &quot;:set options&quot; section above.</p>
<p>environment variable <br/> -------------------- <br/> $VAR environment variable</p>
<p>The String value of any environment variable. When it is not defined, the result is an empty string.</p>
<p>Examples:</p>

<pre>  'This is my $PATH env: ' . $PATH
  'vifmrc at ' . $MYVIFMRC . ' is used.'
</pre>
<p>global variable <br/> --------------- <br/> g:var global variable</p>
<p>A typed storage of data for use in scripting. Can be created/removed dynamically (via :let and :unlet) and used in expressions.</p>
<p>builtin variable <br/> ---------------- <br/> v:var builtin variable</p>
<p>Information exposed by vifm for use in scripting. Such variables are predefined and read-only, but not necessarily constant.</p>
<p><b>v:count</b> <br/> count passed to : command, 0 by default. Can be used in mappings to passthe count to a different command. <br/> <b>v:count1</b> <br/> same as v:count, but 1 by default. <br/> <b>v:jobcount</b> <br/> number of active jobs (as can be seen in the :jobs menu). <br/> <b>v:session</b> <br/> name of the current session or empty string. <br/> <b>v:servername</b> <br/> See below. <br/> <b>v:version</b> <br/> version of the application as an integer. Version `x.y.z` becomes number `x*100*100 + y*100 + z`, examples: <br/> - v0.14 (that is v0.14.0) is 1400 (leading zeroes omitted) <br/> - v1.0.2 is 10002 <br/> Release candidates aren't real releases, they report the number of a corresponding release.</p>
<p>function call <br/> ------------- <br/> function(expr1, ...) function call</p>
<p>See &quot;Functions&quot; section below.</p>
<p>Examples:</p>

<pre>  &quot;'&quot; . filetype('.') . &quot;'&quot;
  filetype('.') == 'reg'
</pre>
<p>expression nesting <br/> ------------------ <br/> (expr1) nested expression</p>
<p>Groups any other expression of arbitrary complexity enforcing order in which operators are applied.</p>
 <h2>Functions</h2>
<p>USAGE RESULT DESCRIPTION</p>
<p>chooseopt({opt}) String Queries choose parameters passed on startup. <br/> escape({string}, {chars}) <br/> String Returns {string} after escaping {chars} in it. <br/> executable({expr}) Integer Checks whether {expr} command available. <br/> expand({expr}) String Expands special keywords in {expr}. <br/> extcached({cache}, {path}, {extcmd}) <br/> String Caches output of {extcmd} per {cache} and <br/> {path} combination. <br/> filereadable({path}) Integer Checks whether {expr} points to a <br/> non-directory that can be read. <br/> filetype({file} [, {resolve}]) <br/> String Returns file type from position/path. <br/> fnameescape({expr}) String Escapes {expr} for use in a :command. <br/> getpanetype() String Returns type of current pane. <br/> has({property}) Integer Checks whether instance has {property}. <br/> input({prompt} [, {initial} [, {completion}]]) <br/> String Prompts user for an input on command-line. <br/> layoutis({type}) Integer Checks whether layout is of type {type}. <br/> paneisat({loc}) Integer Checks whether current pane is at {loc}. <br/> selected() Integer Returns number of currently selected files. <br/> system({command}) String Executes shell command and returns its output. <br/> tabpagenr([{arg}]) Integer Returns number of current or last tab. <br/> term({command}) String Like system(), but for interactive commands.</p>
<p><b>chooseopt({opt})</b></p>
<p>Retrieves values of options related to file choosing. {opt} can be one of: <br/> files returns argument of --choose-files or empty string <br/> dir returns argument of --choose-dir or empty string <br/> cmd returns argument of --on-choose or empty string <br/> delimiter returns argument of --delimiter or the default one (\n)</p>
<p><b>escape({string},</b><i>{chars})</i></p>
<p>Escapes all occurrences of {chars} in the {string} by prepending slash (``) to them. Note that the slash itself is not escaped unless it appears in {chars}.</p>
<p><b>executable({expr})</b></p>
<p>If {expr} is absolute or relative path, checks whether path destination exists and refers to an executable, otherwise checks whether command named {expr} is present in directories listed in $PATH. Checks for various executable extensions on Windows. Returns boolean value describing result of the check.</p>
<p>Example:</p>

<pre>  &quot; use custom default viewer script if it's available and installed
  &quot; in predefined system directory, otherwise try to find it elsewhere
  if executable('/usr/local/bin/defviewer')
      fileview * /usr/local/bin/defviewer %c
  else
      if executable('defviewer')
          fileview * defviewer %c
      endif
  endif
</pre>
<p><b>expand({expr})</b></p>
<p>Expands environment variables and macros in {expr} (in this order). Returns a string. See &quot;Command macros&quot; section above.</p>
<p>Examples:</p>

<pre>  &quot; percent sign
  :echo expand('%%')
  &quot; the last part of directory name of the other pane
  :echo expand('%D:t')
  &quot; $PATH environment variable (same as `:echo $PATH`)
  :echo expand('$PATH')
  &quot; full path to the current file with backslashes
  :echo expand('%c:p:gs!/!\!')
</pre>
<p><b>extcached({cache}, {path}, {extcmd})</b></p>
<p>Caches value of {extcmd} external command automatically updating it as necessary based on monitoring change date of a {path}. The cache is invalidated when file or its meta-data is updated. A single path can have multiple caches associated with it.</p>
<p>{path} value is normalized, but symbolic links in it aren't resolved.</p>
<p>Example:</p>

<pre>  &quot; display number and size of blocks actually used by a file or directory
  set statusline+=&quot; Uses: %{ extcached('uses',
                                     \ expand('%c'),
                                     \ expand('stat --format=%%bx%%B %c')) }&quot;
</pre>
<p><b>filereadable({path})</b></p>
<p>Checks whether {path} exists and refers to a non-directory entry and its permissions allow reading. Returns boolean value describing result of the check.</p>
<p><b>filetype({file} [, {resolve}])</b></p>
<p>Checks type of a view's entry or of a file specified by its path.</p>
<p>Parameter {file} can be of the following forms: <br/> - '.' to get type of file under the cursor in the active pane <br/> - numerical value base 1 to get type of file on specified line number (only if there are no characters other than &quot;+-0123456789&quot;) <br/> - a path (prepend &quot;./&quot; to force interpretation of a number or '.' as a path)</p>
<p>Optional parameter {resolve} is treated as a boolean and specifies whether symbolic links should be resolved.</p>
<p>The result is a string, which represents file type and is one of the list: <br/> exe executables <br/> reg regular files <br/> link symbolic links <br/> broken broken symbolic links (appears only when resolving) <br/> dir directories <br/> char character devices <br/> block block devices <br/> fifo pipes <br/> sock *nix domain sockets <br/> ? unknown file type (should not normally happen) or <br/> non-file (pseudo-entries in compare view)</p>
<p>The result can also be an empty string in case of invalid argument.</p>
<p><b>fnameescape({expr})</b></p>
<p>Escapes parameter to make it suitable for use as an argument of a :command. List of escaped characters includes %, which is doubled.</p>
<p>Usage example:</p>

<pre>  &quot; navigate to most recently modified file in current directory
  execute 'goto' fnameescape(system('ls -t | head -1'))
</pre>
<p><b>getpanetype()</b></p>
<p>Retrieves string describing type of current pane. Possible return values: <br/> regular regular file listing of some directory <br/> custom custom file list (%u) <br/> very-custom very custom file list (%U) <br/> tree tree view <br/> compare compare view</p>
<p><b>has({property})</b></p>
<p>Allows examining internal parameters from scripts to e.g. figure out environment in which application is running. Returns 1 if property is true/present, otherwise 0 is returned. Currently the following properties are supported (anything else will yield 0): <br/> unix runs in *nix-like environment (including Cygwin) <br/> win runs on Windows <br/> #* whether particular Lua handler exists</p>
<p>Usage example:</p>

<pre>  &quot; skip user/group on Windows
  if !has('win')
      let $RIGHTS = '%10u:%-7g '
  endif
  execute 'set' 'statusline=&quot;  %t%= %A '.$RIGHTS.'%15E %20d  &quot;'
</pre>
<p><b>input({prompt} [, {initial} [, {completion}]])</b></p>
<p>Creates a command-line prompt to obtain user's input. Initial value can be supplied as an optional second parameter, otherwise empty string is used.</p>
<p>Optional third parameter specifies kind of completion, which can be one of: <br/> dir paths to directories <br/> file paths to files and directories <br/> &quot;&quot; (empty string, default) no completion</p>
<p>Note that behaviour differs from Vim where executing a mapping like</p>
<pre>  nnoremap j :echo input('text: ')&lt;cr&gt;input
</pre><p>leaves you in a prompt mode with &quot;input&quot; typed in. Vifm will wait for leaving the prompt and then continue executing the mapping.</p><p>Usage example:</p>

<pre>  nnoremap ,m : let $DIR_NAME = input('mkdir: ', '', 'dir')
             \| if $DIR_NAME != ''
             \|     execute 'mkdir' fnameescape($DIR_NAME)
             \| endif&lt;cr&gt;
</pre>
<p><b>layoutis({type})</b></p>
<p>Checks whether current interface layout is {type} or not, where {type} can be: <br/> only single-pane mode <br/> split double-pane mode (either vertical or horizontal split) <br/> vsplit vertical split (left and right panes) <br/> hsplit horizontal split (top and bottom panes)</p>
<p>Usage example:</p>

<pre>  &quot; automatically split vertically before enabling preview
  :nnoremap w :if layoutis('only') | vsplit | endif | view!&lt;cr&gt;
</pre>
<p><b>paneisat({loc})</b></p>
<p>Checks whether position of active pane in current layout matches one of the following locations: <br/> top pane reaches top border <br/> bottom pane reaches bottom border <br/> left pane reaches left border <br/> right pane reaches right border</p>
<p><b>selected()</b></p>
<p>Retrieves number of files selected in the active pane.</p>
<p><b>system({command})</b></p>
<p>Runs the command in shell and returns its output (joined standard output and standard error streams). All trailing newline characters are stripped to allow easy appending to command output. Ctrl-C should interrupt the command.</p>
<p>Use this function to consume output of external commands that don't require user interaction and term() for interactive commands that make use of terminal and are capable of handling stream redirection.</p>
<p>Usage example:</p>

<pre>  &quot; command to enter .git/ directory of git-repository (when ran inside one)
  command! cdgit :execute 'cd' fnameescape(system('git rev-parse --git-dir'))
</pre>
<p><b>tabpagenr([{arg}])</b></p>
<p>When called without arguments returns number of current tab page base one.</p>
<p>When called with &quot;$&quot; as an argument returns number of the last tab page base one, which is the same as number of tabs.</p>
<p><b>term({command})</b></p>
<p>Same as system() function, but user interface is shutdown during the execution of the command, which makes sure that external interactive applications won't affect the way terminal is used by vifm.</p>
<p>Usage example:</p>

<pre>  &quot; command to change directory by picking it via fzf
  command! fzfcd :execute 'cd'
                        \ fnameescape(term('find -type d | fzf 2&gt; /dev/tty'))
</pre> <h2>Menus and dialogs</h2>
<p>When navigating to some path from a menu there is a difference in the end location depending on whether the path has a trailing slash. Files normally don't have trailing slashes so &quot;file/&quot; won't work. In case of directories there are two options: navigate to a directory or inside of it. To allow both use cases, the first action is taken for &quot;dir&quot; and the second one for &quot;dir/&quot;.</p>
<p><b>Menu commands</b></p>
<p><b>:range</b> navigate to a menu line.</p>
<dl> 
<dt><b> :chistory</b></dt> 
 
<dt><b>:chi[story]</b></dt> 
<dd>display menu of saved menus. See &quot;Menus and dialogs&quot; section for controls, also see &quot;Menus history&quot; section.</dd> 
<dt><b> :colder</b></dt> 
 
<dt><b>:col[der]</b></dt> 
<dd>load an older navigation menu if there is one. See also &quot;Menus history&quot; section.</dd> 
<dt><b> :cnewer</b></dt> 
 
<dt><b>:cnew[er]</b></dt> 
<dd>load a newer navigation menu if there is one. See also &quot;Menus history&quot; section.</dd> 
<dt><b> :find</b></dt> 
 
<dt><b>:fin[d]</b></dt> 
<dd>the behaviour matches that of non-menu :find except that no range is accepted. If active view contained selection before entering menu mode, the command takes it into account.</dd> 
<dt><b> :grep</b></dt> 
 
<dt><b>:gr[ep]</b></dt> 
<dd>the behaviour matches that of non-menu :grep except that no range is accepted. If active view contained selection before entering menu mode, the command takes it into account.</dd>
</dl>
<p><b>:exi[t][!]</b> <br/> <b>:q[uit][!]</b> <br/> <b>:x[it][!]</b></p>
<p>leave the menu mode.</p>
<dl> 
<dt><b>:noh[lsearch]</b></dt> 
<dd>reset search match highlighting.</dd> 
<dt><b>:w[rite] {path}</b></dt> 
<dd>write all menu lines into the file specified by {path}.</dd>
</dl>
<p><b>Common keys of all menus and dialogs</b></p>

<dl> 
<dt><b>j, Ctrl-N</b></dt> 
<dd>move the cursor down.</dd> 
<dt><b>k, Ctrl-P</b></dt> 
<dd>move the cursor up.</dd> 
<dt><b>Enter</b></dt> 
<dd>select and usually close menu/dialog.</dd> 
<dt><b>Ctrl-L</b></dt> 
<dd>redraw menu/dialog.</dd>
</dl>
<p><b>Escape, Ctrl-C</b> <br/> <b>ZZ, ZQ</b> <br/> <b>q</b></p>
<p>close menu/dialog.</p>

<dl> 
<dt><b>Common keys of all menus</b></dt> 

</dl>
<p><b>Ctrl-B, Ctrl-F</b> <br/> <b>Ctrl-D, Ctrl-U</b> <br/> <b>Ctrl-E, Ctrl-Y</b> <br/> <b>/, ?</b> <br/> <b>n, N</b> <br/> <b>[count]G, [count]gg</b> <br/> <b>H, M, L</b> <br/> <b>zb, zt, zz</b></p>
<p>these keys have the same meaning as in normal mode.</p>

<dl> 
<dt><b>[count]zh</b></dt> 
<dd>scroll menu items [count] characters (1 by default) to the right.</dd> 
<dt><b>[count]zl</b></dt> 
<dd>scroll menu items [count] characters (1 by default) to the left.</dd> 
<dt><b>zH</b></dt> 
<dd>scroll menu items half the screen width to the right.</dd> 
<dt><b>zL</b></dt> 
<dd>scroll menu items half the screen width to the left.</dd> 
<dt><b>:</b></dt> 
<dd>enter command line mode for menus.</dd> 
<dt><b>b</b></dt> 
<dd>interpret content of the menu as a list of paths and use it to create custom view in place of the previously active pane. See &quot;Custom views&quot; section below.</dd> 
<dt><b>B</b></dt> 
<dd>same as above, but create an unsorted view.</dd> 
<dt><b>v</b></dt> 
<dd>load menu content into quickfix list of an editor (Vim compatible by assumption) or, if the list doesn't have separators after file names (colons), open each line as a file name.  </dd>
</dl>
<p><b>Navigation menus</b></p>
<p>This applies to the following menus: <br/> - :bmarks, :bmgo <br/> - :find <br/> - :grep <br/> - :locate <br/> - user menu with navigation (%M macro)</p>

<dl> 
<dt><b>gf</b></dt> 
<dd>navigate previously active view to currently selected item. Leaves menu mode except for :grep menu. Pressing Enter or l has the same effect.</dd> 
<dt><b>e</b></dt> 
<dd>open selected path in an editor, stays in menu mode.</dd> 
<dt><b>c</b></dt> 
<dd>leave menu preserving file selection and insert file name after :! in command-line mode. Does nothing in :bmarks and :bmgo.</dd>
</dl>
<p>Note that each of these menus can have additional keys, see below.</p>
<p><b>History menus (:history *)</b> <br/> <b>==========================</b></p>

<dl> 
<dt><b>Command-line history menu</b></dt> 
 
<dt><b>Enter, l</b></dt> 
<dd>execute the item as a command-line command, search query or local filter.</dd> 
<dt><b>c</b></dt> 
<dd>leave the menu preserving file selection and insert the item into the command-line of appropriate kind.  </dd>
</dl>
<p><b>Directory history menu</b></p>
<dl> 
<dt><b>Enter, l</b></dt> 
<dd>navigate into the selected directory.  </dd> 
<dt><b>Menu commands history menu</b></dt> 
 
<dt><b>Enter, l</b></dt> 
<dd>execute command without leaving the menu.</dd> 
<dt><b>c</b></dt> 
<dd>insert menu item into command-line for editing.  </dd>
</dl>
<p><b>Other menus</b> <br/> <b>===========</b></p>
<p><b>Apropos (:apropos) menu</b></p>
<dl> 
<dt><b>Enter, l</b></dt> 
<dd>run man on a given topic. Menu won't be closed automatically to allow viewing several pages one by one.  </dd>
</dl>
<p><b>Bookmarks (:bmarks, :bmgo) menu</b></p>
<dl> 
<dt><b>Enter, l</b></dt> 
<dd>navigate to the selected bookmark.</dd> 
<dt><b>dd</b></dt> 
<dd>remove bookmark under the cursor.</dd>
</dl>
<p>See above for &quot;gf&quot; and &quot;e&quot; keys.</p>
<p><b>Command-line mode abbreviations (:cabbrev) menu</b></p>
<dl> 
<dt><b>dd</b></dt> 
<dd>remove abbreviation under the cursor.  </dd>
</dl>
<p><b>Color scheme (:colorscheme) menu</b></p>
<dl> 
<dt><b>Enter, l</b></dt> 
<dd>apply selected colorscheme as if &quot;:colorscheme &lt;name&gt;&quot; was executed on the command-line.  </dd>
</dl>
<p><b>Commands (:command) menu</b></p>
<dl> 
<dt><b>Enter, l</b></dt> 
<dd>execute the command with empty arguments (%a macro).</dd> 
<dt><b>dd</b></dt> 
<dd>remove command under the cursor.</dd> 
<dt><b>c</b></dt> 
<dd>leave menu preserving file selection and insert right-hand side of selected command into the command-line.  </dd>
</dl>
<p><b>Directory stack (:dirs) menu</b></p>
<dl> 
<dt><b>Enter, l</b></dt> 
<dd>rotate the stack to put selected directory pair at the top.  </dd>
</dl>
<p><b>File (:file) menu</b></p>
<p>Commands from vifmrc or typed on the command-line are displayed above an empty line if it's present. All commands below the empty line come from .desktop files.</p>
<p>Commands detected as available have &quot;[present]&quot; to the left of them.</p>

<dl> 
<dt><b>Enter, l</b></dt> 
<dd>run selected command (regardless whether it was detected to be present or not).</dd> 
<dt><b>c</b></dt> 
<dd>leave menu preserving file selection and insert command after :! in the command-line mode.  </dd>
</dl>
<p><b>Grep (:grep) menu</b></p>
<dl> 
<dt><b>Enter, l</b></dt> 
<dd>open file in an editor set by 'vicmd' at given line number. Menu won't be closed automatically to allow viewing more than one result.  </dd>
</dl>
<p>See above for &quot;gf&quot;, &quot;e&quot; and &quot;c&quot; keys.</p>
<p><b>Jobs (:jobs) menu</b></p>
<dl> 
<dt><b>dd</b></dt> 
<dd>request cancellation of job under the cursor. The job won't be removed from the list, but marked as being cancelled (if cancellation was successfully requested). A message will pop up if the job has already stopped. Note that on Windows cancelling external programs like this might not work, because their parent shell doesn't have any windows.</dd> 
<dt><b>e</b></dt> 
<dd>display errors of selected job if any were collected. They are displayed in a new menu, but you can return to jobs menu by pressing h.</dd> 
<dt><b>r</b></dt> 
<dd>reload the list of jobs.  </dd>
</dl>
<p><b>Marks (:marks) menu</b></p>
<dl> 
<dt><b>Enter, l</b></dt> 
<dd>navigate to selected mark.</dd> 
<dt><b>dd</b></dt> 
<dd>remove mark under the cursor.  </dd>
</dl>
<p><b>Media (:media) menu</b></p>
<dl> 
<dt><b>Enter, l</b></dt> 
<dd>behaviour is different for different kinds of lines: <br/> - mount an unmounted device <br/> - navigate to the first mount point of a mounted device <br/> - navigate to a mount point <br/> - do nothing for &quot;not mounted&quot; or an empty line</dd> 
<dt><b>r</b></dt> 
<dd>reload the list.</dd> 
<dt><b>m</b></dt> 
<dd>mount/unmount device (cursor should be positioned on lines under device information).</dd> 
<dt><b>[</b></dt> 
<dd>put cursor on the previous device.</dd> 
<dt><b>]</b></dt> 
<dd>put cursor on the next device.  </dd>
</dl>
<p><b>Menus history (:chistory) menu</b></p>
<dl> 
<dt><b>Enter, l</b></dt> 
<dd>load selected menu.  </dd>
</dl>
<p><b>Plugins (:plugins) menu</b></p>
<dl> 
<dt><b>e</b></dt> 
<dd>display log messages of selected plugin if any were collected. They are displayed in a new menu, but you can return to plugins menu by pressing h.</dd> 
<dt><b>gf</b></dt> 
<dd>navigate previously active view to the location of selected plugin. Leaves the menu mode.  </dd>
</dl>
<p><b>Trash (:lstrash) menu</b></p>
<dl> 
<dt><b>r</b></dt> 
<dd>restore a file from the trash to its original location.</dd> 
<dt><b>dd</b></dt> 
<dd>delete file under the cursor.  </dd>
</dl>
<p><b>Trashes (:trashes) menu</b></p>
<dl> 
<dt><b>Enter, l</b></dt> 
<dd>navigate into current trash directory.</dd> 
<dt><b>dd</b></dt> 
<dd>start emptying selected trash in background.  </dd>
</dl>
<p><b>Undolist (:undolist) menu</b></p>
<dl> 
<dt><b>r</b></dt> 
<dd>reset undo position to group under the cursor.  </dd>
</dl>
<p><b>User menu without navigation (%m macro)</b></p>
<dl> 
<dt><b>c</b></dt> 
<dd>leave menu preserving file selection and insert whole line after :! in command-line mode.  </dd>
</dl>
<p><b>Volumes (:volumes) menu</b> <br/> only for MS-Windows</p>
<dl> 
<dt><b>Enter, l</b></dt> 
<dd>navigate into the root of the selected drive.  </dd>
</dl>
<p><b>Dialog-specific operations</b> <br/> <b>==========================</b></p>
<p><b>Attributes (permissions or properties) dialog</b></p>
<dl> 
<dt><b>h, Space</b></dt> 
<dd>check/uncheck.</dd> 
<dt><b>q</b></dt> 
<dd>close the dialog.</dd> 
<dt><b>r</b></dt> 
<dd>(*nix only) (un)set all read bits.</dd> 
<dt><b>w</b></dt> 
<dd>(*nix only) (un)set all write bits.</dd> 
<dt><b>x</b></dt> 
<dd>(*nix only) (un)set all execute bits.</dd> 
<dt><b>s</b></dt> 
<dd>(*nix only) (un)set all special (SetUID, SetGID, Sticky) bits.</dd> 
<dt><b>e</b></dt> 
<dd>(*nix only) (un)set recursion (for directories only).  </dd>
</dl>
<p>Possible item states:</p>
<ul> <li>* - checked flag.</li> <li>X - selected files have inconsistent value of this flag.</li> <li>d (*nix only) - (only for execute flags) means u-x+X, g-x+X or o-x+X argument for the chmod program. If you're not on OS X and want to remove execute permission bit from all files, but preserve it for directories, set all execute flags to 'd' and check 'Set Recursively' flag.</li>
</ul>
<p><b>Fileinfo (Ctrl-G) dialog</b></p>
<dl> 
<dt><b>Enter, q</b></dt> 
<dd>close the dialog.  </dd>
</dl>
<p><b>Sort (:sort) dialog</b></p>
<dl> 
<dt><b>h, Space</b></dt> 
<dd>switch ascending/descending order.</dd> 
<dt><b>q</b></dt> 
<dd>close the dialog.  </dd>
</dl>
<p>There is also a shortcut per sorting key (drawn on the dialog).</p>
 <h2>Menus history</h2>
<p>Menus are often used to present results of operations (like finding or grepping files). Once closed they can be recreated by repeating a command, but it might be inconvenient (require changing directory, finding the command and possibly finding position in a menu) and time consuming to re-run the operation. To make referring to older menus possible, vifm stores up to 25 last such menus and provides means for recalling them using familiar set of Vim commands.</p>
<p>As already hinted above, this doesn't apply to every menu because things like :version or :commands rely solely on internal data and don't need to be saved. Only menus that are derived from external sources and support navigation (like via gf) are remembered.</p>
<p><b>Navigating through history</b></p>
<p>Re-opening the last viewed menu of relevant type is done by running :copen command. Once opened :colder can be used to view older menus and :cnewer to view newer ones.</p>
<p>Closing a menu after moving through the history remembers the position such that running :copen again will open the last viewed menu and allow one to continue exploring history in both directions.</p>
<p>The history always contains menus sorted from oldest to newest. After opening more than 25 menus the oldest one is likely to be forgotten. It's not guaranteed to happen because after viewing an older menu new entry replaces all more recent ones. As an example, assume the history looks like this:</p>

<pre> 1. :find 1
 2. :find 2
 ...
23. :find 23 (current element)
24. :find 24
25. :find 25
</pre>
<p>Running `:find 11` results in:</p>

<pre> 1. :find 1
 2. :find 2
 ...
23. :find 23
24. :find 26 (current element)
25. None
</pre>
<p>For convenience, :colder and :cnewer can be used any time you're in a menu, not just after :copen. :cnewer will work only if current menu can't be saved and you've moved back in menus history before. Behaviour of :colder is like this: <br/> - if current menu can be stashed, behave as :quit, :copen, :colder sequence (current menu is stashed the same way as described above) <br/> - if current menu can't be stashed, behave as :quit, :copen sequence</p>
<p><b>Viewing history</b></p>
<p>In order to avoid enumerating menus looking for the matching one, :chistory command can be used to get an overview of saved menus, maybe search for one and then open it. The command is also available in menu mode.</p>
<p><b>Related topics</b></p>
<p>Commands: :chistory, :copen Menu commands: :chistory, :colder, :cnewer</p> <h2>Custom views</h2>
<p><b>Definition</b></p>
<p>Normally, file views present a list of files from a single directory, but sometimes it's useful to populate them with files from unrelated locations. This is what custom views are mainly for.</p>
<p><b>Presentation</b></p>
<p>Custom views are still related to the directory they were in before custom list was loaded. Path to that directory (original directory) can be seen in the title of a custom view.</p>
<p>Files in the same directory have to be named differently but custom views are free from this constraint, hence seeing file names alone might be rather confusing. In order to give an idea where files come from paths relative to the original directory of the view are used, when that's not possible full paths are shown.</p>
<p>Custom views normally don't contain any inexistent files.</p>
<p><b>Navigation/exiting</b></p>
<p>Navigation in custom views somewhat differs compared to regular views.</p>
<p>gf - acts similar to gf on symbolic links and navigates to the file at its real <br/> location.</p>
<p>h - goes to the closest parent node in the tree view or terminates the custom <br/> view returning to the original directory.</p>
<p>gh - terminates the custom view returning to the original directory.</p>
<p>Going to the parent directory in other ways (whether by opening &quot;..&quot; entry or executing `:cd ..`) also causes termination and return to the original location.</p>
<p>All other ways of changing location (e.g., marks, bookmarks, :cd, :sync) also cause termination of the custom view.</p>
<p><b>History</b></p>
<p>Custom list exists only while it's visible, once left one can't return to it, so there is no traces of it in any history.</p>
<p><b>Filters</b></p>
<p>Only local filter affects contents of the view. This is intentional. Presumably, if one loads a particular list, precisely that list should be displayed (except for inexistent paths, which are ignored).</p>
<p><b>Search</b></p>
<p>Although directory names are visible in listing, they are not searchable. Only file names are taken into account (might be changed in the future, searching whole lines seems quite reasonable).</p>
<p><b>Sorting</b></p>
<p>Contrary to search sorting by name works on whole visible part of file path.</p>
<p><b>Highlight</b></p>
<p>Whole file name is highlighted as one entity, even if there are directory elements.</p>
<p><b>Updates</b></p>
<p>Reloads can occur, though they are not automatic due to files being scattered among different places. On a reload inexistent files are removed and meta-data of all other files is updated.</p>
<p>Once custom view forgets about the file, it won't add it back even if it's created again. So not seeing file previously affected by an operation which was later undone is normal.</p>
<p><b>Operations</b></p>
<p>All operations that add files are forbidden for custom views. For example, moving/copying/putting files into a custom view doesn't work, because that's not a real file system location.</p>
<p>On the other hand, operations that use files of a custom view as a source (e.g., yanking, copying, moving file from a custom view, deletion) and operations that modify names are all allowed.</p> <h2>Compare views</h2>
<p><b>Kinds</b></p>
<p>:compare can produce four different results depending on arguments: <br/> - single compare view (&quot;ofone&quot; and either &quot;listall&quot; or &quot;listdups&quot;); <br/> - single custom view (&quot;ofone&quot; and &quot;listunique&quot;); <br/> - two compare views (&quot;ofboth&quot; and either &quot;listall&quot; or &quot;listdups&quot;); <br/> - two custom views (&quot;ofboth&quot; and &quot;listunique&quot;).</p>
<p>The first two display files of a single file system tree. Here duplicates are files that have at least one copy in the same tree. The other two kinds of operation compare two trees, in which duplicates are files that are found in both trees.</p>
<p>Lists of unique files are presented in custom views because there is no file grouping to preserve as all file ids are guaranteed to be distinct. See &quot;Custom views&quot; section.</p>
<p><b>Creation</b></p>
<p>Arguments passed to :compare form seven categories each with its own prefix and is responsible for particular property of the operation.</p>
<p>Which files to compare: <br/> - ofboth - compares files of two panes against each other; <br/> - ofone - compares files of the same directory.</p>
<p>How files are compared: <br/> - byname - by their name only; <br/> - bysize - only by their size; <br/> - bycontents - by data they contain (combination of size and hash of small chunk of contents is used as first approximation, so don't worry too much about large files; non-regular files like pipes are assumed to be empty).</p>
<p>Which files to display: <br/> - listall - all files; <br/> - listunique - unique files only; <br/> - listdups - only duplicated files.</p>
<p>How results are grouped (has no effect if &quot;ofone&quot; specified): <br/> - groupids - files considered identical are always adjacent in output; <br/> - grouppaths - file system ordering is preferred (this also enables displaying identically named files as mismatches).</p>
<p>Which files to omit: <br/> - skipempty - ignore empty files.</p>
<p>Comparison tweaks: <br/> - withicase - ignore case when comparing file names/paths; <br/> - withrcase - respect case when comparing file names/paths.</p>
<p>Which results to show (has no effect for single pane comparison): <br/> - showidentical - control visibility of identical files; <br/> - showdifferent - control visibility of changed files; <br/> - showuniqueleft - control visibility of unique top/left files; <br/> - showuniqueright - control visibility of unique bottom/right files.</p>
<p>Each argument can appear multiple times, the rightmost one of the group defines the behaviour. All arguments alter default behaviour instead of substituting it.</p>
<p>When neither &quot;withicase&quot; nor &quot;withrcase&quot; is specified, case depends on the running operating system and the file system on which the files are located.</p>
<p><b>Exiting</b></p>
<p>Comparing two views results in them entering a special state implemented on top of custom views. Both views leave this state when either of them stops being custom. Custom views terminate on changing to a different location or as a result of a command like :regular, going into the parent directory (like with h key or `:cd ..` command) returns to a regular state without changing the location. See &quot;Custom views&quot; section for more details.</p>
<p><b>Examples</b></p>
<p>The defaults correspond to probably the most common use case of comparing files in two trees with grouping by paths, so the following are equivalent:</p>

<pre>  :compare
  :compare bycontents grouppaths
  :compare bycontents listall ofboth grouppaths
  :compare showidentical showdifferent showuniqueleft showuniqueright
</pre>
<p>Another use case is to find duplicates in the current sub-tree:</p>

<pre>  :compare listdups ofone
</pre>
<p>The following command lists files that are unique to each pane:</p>

<pre>  :compare listunique
</pre>
<p><b>Look</b></p>
<p>The view can't switch to ls-like view as it's unable to display diff-like data.</p>
<p>Comparison views have second column displaying id of the file, files with the same id are considered to be equal. The view columns configuration is predefined.</p>
<p>The status bar displays only the initial result of the comparison and can be out of date.</p>
<p><b>Behaviour</b></p>
<p>When two views are being compared against one another the following changes to the regular behaviour apply: <br/> - views are scrolled synchronously (as if 'scrollbind' was set); <br/> - views' cursors are synchronized; <br/> - local filtering is disabled (its results wouldn't be meaningful); <br/> - zd excludes groups of adjacent identical files, 1zd gives usual behaviour; <br/> - sorting is permanently disabled (ordering is fixed); <br/> - removed files hide their counter pairs; <br/> - exiting one of the views terminates the other immediately; <br/> - renaming files isn't blocked, but isn't taken into account and might require regeneration of comparison; <br/> - entries which indicate absence of equivalent file have empty names and can be matched as such; <br/> - when unique files of both views are listed, custom views can be empty, this absence of unique files is stated clearly.</p>
<p>One compare view has similar properties (those that are applicable for single pane).</p>
<p>Files are gathered in this way: <br/> - recursively starting at current location of the view; <br/> - dot files are excluded if view hides them at the moment of comparison, file name filters are obeyed as well so you end up comparing what you see; <br/> - directories are not taken into account; <br/> - symbolic links to directories are ignored.</p> <h2>Startup</h2>
<p>On startup vifm determines several variables that are used during execution. They are determined in the order they appear below.</p>
<p>On *nix systems $HOME is normally present and used as is. On Windows systems vifm tries to find correct home directory in the following order: <br/> - $HOME variable; <br/> - $USERPROFILE variable (on Windows only); <br/> - a combination of $HOMEDRIVE and $HOMEPATH variables (on Windows only).</p>
<p>vifm tries to find correct configuration directory by checking the following places: <br/> - $VIFM variable; <br/> - parent directory of the executable file (on Windows only); <br/> - $HOME/.vifm directory; <br/> - $APPDATA/Vifm directory (on Windows only); <br/> - $XDG_CONFIG_HOME/vifm directory; <br/> - $HOME/.config/vifm directory.</p>
<p>vifm tries to find correct configuration file by checking the following places: <br/> - $MYVIFMRC variable; <br/> - vifmrc in parent directory of the executable file (on Windows only); <br/> - $VIFM/vifmrc file.</p> <h2>Configure</h2>
<p>See &quot;Startup&quot; section above for the explanations on $VIFM and $MYVIFMRC.</p>
<p>The vifmrc file contains commands that will be executed on vifm startup. There are two such files: global and local. Global one is at {prefix}/etc/vifm/vifmrc, see $MYVIFMRC variable description for the search algorithm used to find local vifmrc. Global vifmrc is loaded before the local one, so that the later one can redefine anything configured globally.</p>
<p>Use vifmrc to set settings, mappings, filetypes etc. To use multi line commands precede each next line with a slash (whitespace before slash is ignored, but all spaces at the end of the lines are saved). For example:</p>

<pre>  set
      \smartcase
</pre>
<p>equals &quot;setsmartcase&quot;. When</p>

<pre>  set&lt;space here&gt;
      \ smartcase
</pre>
<p>equals &quot;set smartcase&quot;.</p>
<p>The $VIFM/vifminfo file contains generic state of the application. You can control what is stored in vifminfo by setting 'vifminfo' option. Vifm always writes this file on exit unless 'vifminfo' option is empty. Marks, bookmarks, commands, histories, filetypes, fileviewers and registers in the file are merged with vifm configuration (which has bigger priority).</p>
<p>Generally, runtime configuration has bigger priority during merging, but there are some exceptions:</p> <ul> <li>directory stack stored in the file is not overwritten unless something is changed in vifm instance that performs merge;</li> <li>each mark or bookmark is marked with a timestamp, so that newer value is not overwritten by older one, thus no matter from where it comes, the newer one wins;</li> <li>all histories are marked with timestamps on storing, this means that last instance to quit puts its elements on top of the list;</li> <li>tabs are merged only if both current instance and stored state contain exactly one tab of any kind.</li>
</ul> <p>The $VIFM/scripts directory can contain shell scripts. vifm modifies its PATH environment variable to let user run those scripts without specifying full path. All subdirectories of the $VIFM/scripts will be added to PATH too. Script in a subdirectory overlaps script with the same name in all its parent directories.</p>
<p>The $VIFM/colors/ and {prefix}/etc/vifm/colors/ directories contain color schemes. Available color schemes are searched in that order, so on name conflict the one in $VIFM/colors/ wins.</p>
<p>Each color scheme should have &quot;.vifm&quot; extension. This wasn't the case before and for this reason the following rules apply during lookup:</p> <ul> <li>if there is no file with .vifm extension, all regular files are listed;</li> <li>otherwise only files with .vifm extension are listed (with the extension being truncated).</li>
</ul> <h2>Sessions</h2>
<p>Sessions provide a way to have multiple persistent runtime configurations. Think of them as second-level vifminfo files in addition to the first-level one used by all sessions. In other words, they aren't a replacement for vifminfo file that exists without sessions, but an addition to it. One can empty 'vifminfo' option and rely solely on sessions, but in practice one might want to share some state among instances in different sessions or have an &quot;out-of-sessions&quot; state for tasks that don't deserve a session of their own.</p>
<p>This leads to a two-level structure where data in session files has higher priority than data in vifminfo files (where this makes sense) following the same rules that merging of vifminfo file obeys. In addition to that, history items from session files are never ordered before history items from vifminfo file.</p>
<p><b>Format</b></p>
<p>Sessions have the format of vifminfo files, they do not consist of sequence of command-line commands and are not meant to be sourced via :source command.</p>
<p><b>Storage and naming</b></p>
<p>`$VIFM/sessions/` directory serves as a storage for sessions. Consequently names should be valid filenames. The structure of the storage is flat meaning that there are no subdirectories, that's why names of sessions can't contain slashes.</p>
<p><b>Usage model</b></p>
<p>Contrary to Vim, vifm automates basic management of sessions. You can start, switch, stop or delete a session using builtin means.</p>
<p>Current session is saved at the same time vifminfo is saved (on normal exits or explicitly on :write command) and right before switching to another session. To avoid saving in those cases use :session command to detach (without saving) from a session before proceeding.</p>
<p><b>Related topics</b></p>
<p>Commands: :session, :delsession <br/> Options: 'sessionoptions' <br/> Variables: v:session</p> <h2>Automatic FUSE mounts</h2>
<p>vifm has a builtin support of automated FUSE file system mounts. It is implemented using file associations mechanism. To enable automated mounts, one needs to use a specially formatted program line in filetype or filextype commands. These use special macros, which differ from macros in commands unrelated to FUSE. Currently three formats are supported:</p>
<p>1) FUSE_MOUNT This format should be used in case when all information needed for mounting all files of a particular type is the same. E.g. mounting of tar files don't require any file specific options.</p>
<p>Format line: <br/> FUSE_MOUNT|mounter %SOURCE_FILE %DESTINATION_DIR [%FOREGROUND]</p>
<p>Example filetype command:</p>

<pre>  :filetype FUSE_MOUNT|fuse-zip %SOURCE_FILE %DESTINATION_DIR
</pre>
<p>2) FUSE_MOUNT2 This format allows one to use specially formatted files to perform mounting and is useful for mounting remotes, for example remote file systems over ftp or ssh.</p>
<p>Format line: <br/> FUSE_MOUNT2|mounter %PARAM %DESTINATION_DIR [%FOREGROUND]</p>
<p>Example filetype command:</p>

<pre>  :filetype *.ssh FUSE_MOUNT2|sshfs %PARAM %DESTINATION_DIR
</pre>
<p>Example file content:</p>

<pre>  root@127.0.0.1:/
</pre>
<p>3) FUSE_MOUNT3</p>
<p>This format is equivalent to FUSE_MOUNT, but omits unmounting. It is useful for cases, when unmounting isn't needed, like when using AVFS.</p>
<p>Example :filetype command:</p>

<pre>  :filetype *.tar,*.tar.bz2,*.tbz2,*.tgz,*.tar.gz,*.tar.xz,*.txz,*.deb
       \ {Mount with avfs}
       \ FUSE_MOUNT3|mount-avfs %DESTINATION_DIR %SOURCE_FILE
</pre>
<p>Example `mount-avfs` helper script:</p>

<pre>  #!/bin/sh
  dest=$1
  file=$2
  rmdir &quot;$dest&quot;
  ln -s &quot;$HOME/.avfs$file#/&quot; &quot;$dest&quot;
</pre>
<p>All % macros are expanded by vifm at runtime and have the following meaning: <br/> - %SOURCE_FILE is replaced by full path to selected file; <br/> - %DESTINATION_DIR is replaced by full path to mount directory, which is created by vifm basing on the value of 'fusehome' option; <br/> - %PARAM value is filled from the first line of file (whole line), though in the future it can be changed to whole file content; <br/> - %FOREGROUND means that you want to run mount command as a regular command (required to be able to provide input for communication with mounter in interactive way).</p>
<p>%FOREGROUND is an optional macro. Other macros are not mandatory, but mount commands likely won't work without them.</p>
<p>%CLEAR is obsolete name of %FOREGROUND, which is still supported, but might be removed in future. Its use is discouraged.</p>
<p>Unlike macros elsewhere, these are recognized only if they appear at the end of a command or are followed by a space. There is no way to escape % either. These are historical limitations, which might be addressed in the future.</p>
<p>The mounted FUSE file systems will be automatically unmounted in two cases:</p> <ul> <li>when vifm quits (with ZZ, :q, etc. or when killed by signal);</li> <li>when you explicitly leave mount point going up to its parent directory (with h, Enter on &quot;../&quot; or &quot;:cd ..&quot;) and other pane is not in the same directory or its child directories.</li>
</ul> <h2>View look</h2>
<p>vifm supports displaying of file list view in two different ways:</p> <ul> <li>in a table mode, when multiple columns can be set using 'viewcolumns' option (see &quot;Column view&quot; section below for details);</li> <li>in a multicolumn list manner which looks almost like `ls -x` command output (see &quot;ls-like view&quot; section below for details).</li>
</ul> <p>The look is local for each view and can be chosen by changing value of the 'lsview' boolean option.</p>
<p>Depending on view look some of keys change their meaning to allow more natural cursor moving. This concerns mainly h, j, k, l and other similar navigation keys.</p>
<p>Also some of options can be ignored if they don't affect view displaying in selected look. For example value of 'viewcolumns' when 'lsview' is set.</p> <h2>ls-like view</h2>
<p>When this view look is enabled by setting 'lsview' option on, vifm will display files in multiple columns. Number of columns depends on the length of the longest file name present in current directory of the view. Whole file list is automatically reflowed on directory change, terminal or view resize.</p>
<p>View looks close to output of `ls -x` command, so files are listed left to right in rows.</p>
<p>In this mode file manipulation commands (e.g. d) don't work line-wise like they do in Vim, since such operations would be uncommon for file manipulation tasks. Thus, for example, dd will remove only current file.</p>
<p>By default the view is filled by lines, 'lsoptions' can be used to get filling by columns.</p>
<p>Note that tree-view and compare view inhibit ls-like view.</p> <h2>Column view</h2>
<p>View columns are described by a comma-separated list of column descriptions, each of which has the following format <br/> [ '-' | '*' ] [ fw ( [ '.' tw ] | '%' ) ] '{' type | literal '}' '.'{0,3} <br/> where fw stands for full width, tw stands for text width, bar is logical or, square brackets denote optional parts and curly braces define range of repetitions for a symbol that precedes them.</p>
<p>So it basically consists of four parts: <br/> 1. Optional alignment specifier <br/> 2. Optional width specifier <br/> 3. Mandatory column name <br/> 4. Optional cropping specifier</p>
<p><b>Alignment specifier</b></p>
<p>It's an optional minus or asterisk sign as the first symbol of the string.</p>
<p>Specifies type of text alignment within a column. Three types are supported:</p>
<ul> <li>left align  <pre>  set viewcolumns=-{name}
    </pre> </li> <li>right align (default)  <pre>  set viewcolumns={name}
    </pre> </li> <li>middle align <p>It's like left alignment, but when the text is bigger than the column, it is cut in the middle (so the start and the end of the field are always visible).</p>  <pre>  set viewcolumns=^{name}
    </pre> </li> <li>dynamic align <p>It's like left alignment, but when the text is bigger than the column, the alignment is made at the right (so the part of the field is always visible).</p>  <pre>  set viewcolumns=*{name}
    </pre> </li>
</ul>
<p><b>Width specifier</b></p>
<p>It's a number followed by a percent sign, two numbers (second one should be less than or equal to the first one) separated with a dot or a single number.</p>
<p>Specifies column width and its units. There are three size types:</p>
<ul> <li>absolute size - column width is specified in characters  <pre>  set viewcolumns=-100{name},20.15{ext}
    </pre> <p>results in two columns with lengths of 100 and 20 and a reserved space of five characters on the left of second column.</p> </li> <li>relative (percent) size - column width is specified in percents of view width  <pre>  set viewcolumns=-80%{name},15%{ext},5%{mtime}
    </pre> <p>results in three columns with lengths of 80/100, 15/100 and 5/100 of view width.</p> </li> <li>auto size (default) - column width is automatically determined  <pre>  set viewcolumns=-{name},{ext},{mtime}
    </pre> <p>results in three columns with length of one third of view width. There is no size adjustment to content, since it will slow down rendering.</p> </li>
</ul>
<p>Columns of different sizing types can be freely mixed in one view. Though sometimes some of columns can be seen partly or be completely invisible if there is not enough space to display them.</p>
<p><b>Column contents</b></p>
<p>This is usually a sorting key surrounded with curly braces, e.g.</p>

<pre>  {name},{ext},{mtime}
</pre>
<p>{name} and {iname} types are the same and are both present for consistency with 'sort' option.</p>
<p>The following column types don't have corresponding sorting keys:</p> <ul> <li>{root} - display name without extension (as a complement for {ext})</li> <li>{fileroot} - display name without extension for anything except for directories and symbolic links to directories (as a complement for {fileext})</li>
</ul> <p>Empty curly braces ({}) are replaced with the default secondary column for primary sort key. So after the next command view will be displayed almost as if 'viewcolumns' was empty, but adding ellipsis for long file names:</p>

<pre>  set viewcolumns=-{name}..,6{}.
</pre>
<p>The last kind of column value is a string literal. The literal is used as a column value for every row. The syntax is &quot;{#literal}&quot;, examples:</p>

<pre>  &quot; double-character pseudo-padding on both sides
  set viewcolumns='2{#},*{name}..,{},2{#}'
  &quot; pseudo-border between columns
  set viewcolumns='*{name}..,{#|},6{}'
  &quot; pseudo-border with padding between columns
  set viewcolumns='*{name}..,{# | },6{}'
</pre>
<p>This can be used to draw column separators. Mind that for convenience literals have different defaults: truncation and automatically determined absolute size, which is what you usually want for them. Make sure to quote or escape spaces, vertical bars and other special symbols when using them as part of literals.</p>
<p><b>Cropping specifier</b></p>
<p>It's from one to three dots after closing curly brace in column format.</p>
<p>Specifies type of text truncation if it doesn't fit in the column. Currently three types are supported:</p> <ul> <li>truncation - text is truncated  <pre>  set viewcolumns=-{name}.
    </pre> <p>results in truncation of names that are too long too fit in the view.</p> </li> <li>adding of ellipsis - ellipsis on the left or right are added when needed  <pre>  set viewcolumns=-{name}..
    </pre> <p>results in that ellipsis are added at the end of too long file names.</p> </li> <li>none (default) - text can pass column boundaries  <pre>  set viewcolumns=-{name}...,{ext}
    </pre> <p>results in that long file names can partially be written on the ext column.</p> </li>
</ul> <h2>Color schemes</h2>
<p>The color schemes in vifm can be applied in two different ways:</p> <ul> <li>as the primary color scheme;</li> <li>as local to a pane color scheme.</li>
</ul> <p>Both types are set using :colorscheme command, but of different forms:</p> <ul> <li>:colorscheme color_scheme_name - for the primary color scheme;</li> <li>:colorscheme color_scheme_name directory - for local color schemes.</li>
</ul> <p>Look of different parts of the TUI (Text User Interface) is determined in this way:</p> <ul> <li>Border, TabLine, TabLineSel, TopLineSel, TopLine, CmdLine, ErrorMsg, StatusLine, JobLine, SuggestBox, WildBox and WildMenu are always determined by the primary color scheme;</li> <li>CurrLine, Selected, Directory, Link, BrokenLink, Socket, Device, Executable, Fifo, CmpMismatch, CmpUnmatched, CmpBlank, Win, AuxWin and OtherWin are determined by primary color scheme and a set of local color schemes, which can be empty.</li>
</ul> <p>There might be a set of local color schemes because they are structured hierarchically according to file system structure. For example, having the following piece of file system:</p>
<pre>  ~
  `-- bin
     |
     `-- my
</pre><p>Two color schemes:</p><pre>  # ~/.config/vifm/colors/for_bin.vifm
  highlight Win cterm=none ctermfg=white ctermbg=red
  highlight CurrLine cterm=none ctermfg=red ctermbg=black
  # ~/.config/vifm/colors/for_bin_my.vifm
  highlight CurrLine cterm=none ctermfg=green ctermbg=black
</pre><p>And these three commands in the vifmrc file:</p><pre>  colorscheme Default
  colorscheme for_bin ~/bin
  colorscheme for_bin_my ~/bin/my
</pre><p>File list will look in the following way for each level:</p><ul> <li>~/ - Default color scheme <br/> black background <br/> cursor with blue background</li> <li>~/bin/ - mix of Default and for_bin color schemes <br/> red background <br/> cursor with black background and red foreground</li> <li>~/bin/my/ - mix of Default, for_bin and for_bin_my color schemes <br/> red background <br/> cursor with black background and green foreground</li>
</ul> <h2>Trash directory</h2>
<p>vifm has support of trash directory, which is used as temporary storage for deleted files or files that were cut. Using trash is controlled by the 'trash' option, and exact path to the trash can be set with 'trashdir' option. Trash directory in vifm differs from the system-wide one by default, because of possible incompatibilities of storing deleted files among different file managers. But one can set 'trashdir' to &quot;~/.local/share/Trash&quot; to use a &quot;standard&quot; trash directory.</p>
<p>There are two scenarios of using trash in vifm:</p> <dl> 
<dt>1.</dt> 
<dd>As a place for storing files that were cut by &quot;d&quot; and may be inserted to some other place in file system.</dd> 
<dt>2.</dt> 
<dd>As a storage of files, that are deleted but not purged yet.</dd>
</dl> <p>The first scenario uses deletion (&quot;d&quot;) operations to put files to trash and put (&quot;p&quot;) operations to restore files from trash directory. Note that such operations move files to and from trash directory, which can be long term operations in case of different partitions or remote drives mounted locally.</p>
<p>The second scenario uses deletion (&quot;d&quot;) operations for moving files to trash directory and :empty command-line command to purge all previously deleted files.</p>
<p>Deletion and put operations depend on registers, which can point to files in trash directory. Normally, there are no nonexistent files in registers, but vifm doesn't keep track of modifications under trash directory, so one shouldn't expect value of registers to be absolutely correct if trash directory was modified not by operation that are meant for it. But this won't lead to any issues with operations, since they ignore nonexistent files.</p> <h2>Name conflicts</h2>
<p>When copying, moving, or creating symbolic links, Vifm can encounter a name conflict: a file with the same name already exists in the target directory. In such cases Vifm shows a dialog asking how to resolve the conflict.</p>
<p>Available actions:</p>
<p> <br/> - overwrite <br/> Replace the existing file with the incoming one.</p>
<p> <br/> - overwrite all <br/> Apply the overwrite action to all further conflicts during the same operation without asking again.</p>
<p> <br/> - skip <br/> Do not copy or move the file that caused the conflict.</p>
<p> <br/> - skip all <br/> Skip all further conflicting files without prompting.</p>
<p> <br/> - rename <br/> Enter a new name for the incoming file. <br/> Pressing Enter without typing a new name keeps the old name and causes the dialog to appear again.</p>
<p> <br/> - merge <br/> For directories: copy only missing files from the source directory into the existing one.</p>
<p> <br/> - merge all <br/> Apply the merge action to all further directory conflicts.</p>
<p> <br/> - append <br/> If the destination file is shorter, append the missing tail bytes from the source file. <br/> Example: if the source is 1000 bytes and the destination is 300 bytes in size, the last 700 bytes of the source are appended. This action is intended for resuming interrupted copy operations.</p>
<p>Notes:</p>
<p> <br/> - The conflict dialog appears for :put, p, P, al and rl commands. <br/> - Conflict resolution choices apply only to the current operation.</p> <h2>File copying</h2>
<p>For enabling copy-on-write of BTRFS on Linux, set &quot;fastfilecloning&quot; flag of 'iooptions' option.</p>
<p>File copying within an XFS file system uses reflinks by default. Any file copied from another file system will be copied without reflinks even if it has a matching list of XFS extents. Reflinks are not guaranteed when using external programs. This behaviour was observed on Linux and doesn't necessarily hold for other environments.</p> <h2>Client-Server</h2>
<p>vifm supports remote execution of command-line mode commands, remote changing of directories and expression evaluation. This is possible using --remote and --remote-expr command-line arguments.</p>
<p>To execute a command remotely combine --remote argument with -c &lt;command&gt; or +&lt;command&gt;. For example:</p>

<pre>  vifm --remote -c 'cd /'
  vifm --remote '+cd /'
</pre>
<p>To change directory not using command-line mode commands one can specify paths right after --remote argument, like this:</p>

<pre>  vifm --remote /
  vifm --remote ~
  vifm --remote /usr/bin /tmp
</pre>
<p>Evaluating expression remotely might be useful to query information about an instance, for example its location:</p>

<pre>  vifm --remote-expr 'expand(&quot;%d&quot;)'
</pre>
<p>If there are several running instances, the target can be specified with --server-name option (otherwise, the first one lexicographically is used):</p>

<pre>  vifm --server-name work --remote ~/work/project
</pre>
<p>List of names of running instances can be obtained via --server-list option. Name of the current one is available via v:servername.</p>

<dl> 
<dt><b>v:servername</b></dt> 
<dd>server name of the running vifm instance. Empty if client-server feature is disabled.</dd>
</dl> <h2>External Renaming</h2>
<p>When an editor is run to edit list of file names, contents of the temporary file has the following format:</p> <dl> 
<dt>1.</dt> 
<dd>Order of lines correspond to the order of files in a view.</dd> 
<dt>2.</dt> 
<dd>Lines that start with a &quot;#&quot; are comments and are ignored.</dd> 
<dt>3.</dt> 
<dd>Single backslash at the beginning of a line is ignored, so that a file starting with a backslash will appear like &quot;\#name&quot;.</dd>
</dl> <p>If an operation was rejected due to issues with file names, next time you'll see the following in this order:</p> <dl> 
<dt>1.</dt> 
<dd>Last error (in comments).</dd> 
<dt>2.</dt> 
<dd>Original file names (in comments).</dd> 
<dt>3.</dt> 
<dd>Failed list of new names.</dd>
</dl> <p>Mind that Vim plugin will extract list of original names and show them in a vertical split.</p>
<p>You can cancel renaming by removing all non-comments from the buffer. This also erases information about previous edits.</p> <h2>Using mouse</h2>
<p>Note: &lt;ScrollWheelDown&gt; is not available on 32-bit *nix systems, because ncurses doesn't support it there (limitation of implementation).</p>
<p>Note: these are not available in mappings at the moment.</p>
<p><b>Normal Mode</b></p>
<p> <br/> event position change action <br/> cursor window <br/> &lt;LeftMouse&gt; yes yes &lt;cr&gt; if cursor wasn't move <br/> &lt;LeftRelease&gt; no yes <br/> &lt;MiddleMouse&gt; no yes &lt;c-e&gt; <br/> &lt;MiddleRelease&gt; no yes <br/> &lt;RightMouse&gt; yes yes :file <br/> &lt;RightRelease&gt; no yes <br/> &lt;ScrollWheelUp&gt; no yes &lt;c-y&gt; or :tabprevious <br/> &lt;ScrollWheelDown&gt; no yes &lt;c-e&gt; or :tabnext</p>
<p>Clicking on or scrolling over an inactive pane (including its title), makes it active and does nothing else. Tabs are scrolled when mouse hovers over them.</p>
<p>Clicking on the left miller column goes to parent directory and clicking the right one opens current entry.</p>
<p><b>Visual Mode</b></p>
<p> <br/> event position selection action <br/> cursor <br/> &lt;LeftMouse&gt; yes update &lt;cr&gt; if cursor wasn't move <br/> &lt;LeftRelease&gt; no <br/> &lt;MiddleMouse&gt; no update &lt;c-e&gt; <br/> &lt;MiddleRelease&gt; no <br/> &lt;RightMouse&gt; no <br/> &lt;RightRelease&gt; no <br/> &lt;ScrollWheelUp&gt; no update &lt;c-y&gt; <br/> &lt;ScrollWheelDown&gt; no update &lt;c-e&gt;</p>
<p><b>Command-line Mode</b></p>
<p> <br/> event position action <br/> cursor <br/> &lt;LeftMouse&gt; yes <br/> &lt;LeftRelease&gt; no <br/> &lt;MiddleMouse&gt; no &lt;c-n&gt; <br/> &lt;MiddleRelease&gt; no <br/> &lt;RightMouse&gt; no <br/> &lt;RightRelease&gt; no <br/> &lt;ScrollWheelUp&gt; no &lt;c-p&gt; <br/> &lt;ScrollWheelDown&gt; no &lt;c-n&gt;</p>
<p><b>Menu Mode</b></p>
<p> <br/> event position action <br/> cursor <br/> &lt;LeftMouse&gt; yes &lt;cr&gt; if cursor wasn't moved <br/> &lt;LeftRelease&gt; no <br/> &lt;MiddleMouse&gt; no &lt;c-e&gt; <br/> &lt;MiddleRelease&gt; no <br/> &lt;RightMouse&gt; no <br/> &lt;RightRelease&gt; no <br/> &lt;ScrollWheelUp&gt; no &lt;c-y&gt; <br/> &lt;ScrollWheelDown&gt; no &lt;c-e&gt;</p>
<p><b>view Mode</b></p>
<p> <br/> event action</p>
<p> <br/> &lt;ScrollWheelUp&gt; k <br/> &lt;ScrollWheelDown&gt; j</p>
<p>Clicking on or scrolling over an inactive pane (including its title), detaches view mode if it wasn't activated for exploring a file.</p>
 <h2>Plugin</h2>
<p>Plugin for using vifm in vim as a file selector.</p>
<p>Commands:</p>
<p> <br/> :EditVifm select a file or files to open in the current buffer. <br/> :Vifm alias for :EditVifm. <br/> :SplitVifm split buffer and select a file or files to open. <br/> :VsplitVifm vertically split buffer and select a file or files to open. <br/> :DiffVifm select a file or files to compare to the current file with <br/> :vert diffsplit. <br/> :TabVifm select a file or files to open in tabs.</p>
<p>Each command accepts up to two arguments: left pane directory and right pane directory. After arguments are checked, vifm process is spawned in a special &quot;file-picker&quot; mode. To pick files just open them either by pressing l, i or Enter keys, or by running :edit command. If no files are selected, file under the cursor is opened, otherwise whole selection is passed to the plugin and opened in vim.</p>
<p>The plugin have only two settings. It's a string variable named g:vifm_term to let user specify command to run GUI terminal. By default it's equal to 'xterm -e'. And another string variable named g:vifm_exec, which equals &quot;vifm&quot; by default and specifies path to vifm's executable. To pass arguments to vifm use g:vifm_exec_args, which is empty by default.</p>
<p>To use the plugin copy the vifm.vim file to either the system wide vim/plugin directory or into ~/.vim/plugin.</p>
<p>If you would prefer not to use the plugin and it is in the system wide plugin directory add</p>
<p>let loaded_vifm=1</p>
<p>to your ~/.vimrc file.</p> <h2>Index of menus</h2>
<p>Mappings: <br/> :amap, :anoremap mappings in navigation mode <br/> :cmap, :cnoremap mappings in command-line mode <br/> :dmap, :dnoremap mappings in dialog mode <br/> :mmap, :mnoremap mappings in menu mode <br/> :nmap, :nnoremap mappings in normal mode <br/> :qmap, :qnoremap mappings in view mode <br/> :vmap, :vnoremap mappings in visual mode</p>
<p>Expansions of command-line mode: <br/> :cabbrev, :cnoreabbrev command-line abbreviations <br/> :command user commands</p>
<p>Program associations: <br/> :file programs set for the file type <br/> :filetype program associations for a file <br/> :fileviewer viewer associations for a file <br/> :filextype graphical program associations for a file</p>
<p>External commands: <br/> :apropos results of running 'aproposprg' <br/> :find results of running 'findprg' <br/> :grep results of running 'grepprg' <br/> :locate results of running 'locateprg'</p>
<p>Marks and bookmarks: <br/> :bmarks bookmarks (tag-like marks) <br/> :marks marks</p>
<p>History-like: <br/> :chistory history of navigation menus <br/> :dirs directory stack <br/> :history histories of views and prompts <br/> :undolist undo/redo history</p>
<p>Trash directories and their contents: <br/> :lstrash files in trash directories <br/> :trashes usable non-empty trash directories</p>
<p>Drives and volumes: <br/> :media media management <br/> :volumes volume list</p>
<p>Other internal state: <br/> :colorscheme color schemes <br/> :display, :registers contents of registers <br/> :jobs current jobs and background processes <br/> :plugins plugins <br/> :version, :vifm version and runtime information</p>
<p>Macros that create menus: <br/> %m captured output of a command <br/> %M same as %m, but with navigation to files</p> <h2>Reserved</h2>
<p>The following command names are reserved and shouldn't be used for user commands.</p>
<p> <br/> g[lobal] <br/> v[global]</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>VIFM</b></dt> 
<dd>Points to main configuration directory (usually ~/.config/vifm/).</dd> 
<dt><b>MYVIFMRC</b></dt> 
<dd>Points to main configuration file (usually ~/.config/vifm/vifmrc).</dd>
</dl>
<p>These environment variables are valid inside vifm and also can be used to configure it by setting some of them before running vifm.</p>
<p>When $MYVIFMRC isn't set, it's made as $VIFM/vifmrc (exception for Windows: vifmrc in the same directory as vifm.exe has higher priority than $VIFM/vifmrc).</p>
<p>See &quot;Startup&quot; section above for more details.</p>
<dl> 
<dt><b>VIFM_FUSE_FILE</b></dt> 
<dd>On execution of external commands this variable is set to the full path of file used to initiate FUSE mount of the closest mount point from current pane's directory up. It's not set when outside FUSE mount point. When vifm is used inside terminal multiplexer, it tries to set this variable as well (it doesn't work this way on its own).</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>vifm-convert-dircolors</b>(1), <b>vifm-pause</b>(1)</p>
<p>Website: https://vifm.info/ <br/> Q&amp;A: https://q2a.vifm.info/ <br/> Wiki: https://wiki.vifm.info/</p> <h2>AUTHOR</h2>
<p>Vifm was originally created by ksteen &lt;ksteen@users.sourceforge.net&gt; <br/> It is currently developed by xaizek &lt;xaizek@posteo.net&gt;</p>
