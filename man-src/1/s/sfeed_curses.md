---
title: "sfeed_curses(1)"
name: "sfeed_curses"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sfeed_curses/"
description: "sfeed_curses – curses UI for viewing feed data"
---

<p><code>sfeed_curses</code> – curses UI for viewing feed data</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>sfeed_curses</code></td> <td>[<var>file ...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>sfeed_curses</code> formats feed data (TSV) from sfeed(1) from stdin or for each <var>file</var> into a curses UI. If one or more <var>file</var> arguments are specified then the basename of the <var>file</var> is used as the feed name in the output such as the feeds sidebar. The <var>file</var> arguments are processed and shown in the specified argument order in the feeds sidebar. If no <var>file</var> arguments are specified then the data is read from stdin and the feed name is &quot;stdin&quot; and no sidebar is visible by default in this case.</p>
<p>Items with a timestamp from the last day compared to the system time at the time of loading the feed are marked as new and bold. This value might be overridden through environment variables. There is also an alternative mode available to mark items as read by matching it against a list of URLs from a plain-text file. Items with an enclosure are marked with a @ symbol.</p>
<p><code>sfeed_curses</code> aligns the output. Make sure the environment variable <code>LC_CTYPE</code> is set to a UTF-8 locale, so it can determine the proper column-width per rune, using <a href="/docs/linux/man/3-mbtowc/">mbtowc</a>(3) and <a href="/docs/linux/man/3-wcwidth/">wcwidth</a>(3).</p> <h2>KEYBINDS</h2>
<dl> 
<dt>k, ARROW UP</dt> 
<dd>Go one row up.</dd> 
<dt>j, ARROW DOWN</dt> 
<dd>Go one row down.</dd> 
<dt>K</dt> 
<dd>Go to the previous bold row.</dd> 
<dt>J</dt> 
<dd>Go to the next bold row.</dd> 
<dt>h, ARROW LEFT</dt> 
<dd>Focus feeds pane.</dd> 
<dt>l, ARROW RIGHT</dt> 
<dd>Focus items pane.</dd> 
<dt>TAB</dt> 
<dd>Cycle focused pane (between feeds and items).</dd> 
<dt>g</dt> 
<dd>Go to the first row.</dd> 
<dt>G</dt> 
<dd>Go to the last row.</dd> 
<dt>PAGE UP, CTRL-B</dt> 
<dd>Scroll one page up.</dd> 
<dt>PAGE DOWN, CTRL-F, SPACE</dt> 
<dd>Scroll one page down.</dd> 
<dt>/</dt> 
<dd>Prompt for a new search and search forward (case-insensitive).</dd> 
<dt>?</dt> 
<dd>Prompt for a new search and search backward (case-insensitive).</dd> 
<dt>n</dt> 
<dd>Search forward with the previously set search term.</dd> 
<dt>N</dt> 
<dd>Search backward with the previously set search term.</dd> 
<dt>[</dt> 
<dd>Go to the previous feed in the feeds pane and open it.</dd> 
<dt>]</dt> 
<dd>Go to the next feed in the feeds pane and open it.</dd> 
<dt>CTRL-L</dt> 
<dd>Redraw screen.</dd> 
<dt>R</dt> 
<dd>Reload all feed files which were specified as arguments on startup. If <code>SFEED_URL_FILE</code> is set, it will reload the URLs from this file also.</dd> 
<dt>m</dt> 
<dd>Toggle mouse-mode. It supports xterm X10 and extended SGR encoding.</dd> 
<dt>s</dt> 
<dd>Toggle between monocle layout and the previous non-monocle layout.</dd> 
<dt>&lt;</dt> 
<dd>Use a fixed sidebar size for the current layout and decrease the fixed width or height by 1 column.</dd> 
<dt>&gt;</dt> 
<dd>Use a fixed sidebar size for the current layout and increase the fixed width or height by 1 column.</dd> 
<dt>=</dt> 
<dd>Reset the sidebar size to automatically adjust for the current layout. With the vertical layout the width is the longest feed name with the item counts right-aligned. With the horizontal layout the height is half of the window height (minus the status bar) or otherwise the total amount of visible feeds, whichever fits the best.</dd> 
<dt>t</dt> 
<dd>Toggle showing only feeds with new items in the sidebar.</dd> 
<dt>a, e, @</dt> 
<dd>Plumb URL of the enclosure. The URL is passed as a parameter to the program specified in <code>SFEED_PLUMBER</code>.</dd> 
<dt>o, ENTER, RETURN</dt> 
<dd>Feeds pane: load feed and its items. In the monocle layout it will also switch to the items pane after loading the feed items. Items pane: plumb current item URL, the URL is passed as a parameter to the program specified in <code>SFEED_PLUMBER</code>.</dd> 
<dt>c, p, |</dt> 
<dd>Pipe the whole TAB-Separated Value line to a program. This program can be specified with <code>SFEED_PIPER</code>.</dd> 
<dt>y</dt> 
<dd>Pipe the TAB-Separated Value field for yanking the URL to a program. This program can be specified with <code>SFEED_YANKER</code>.</dd> 
<dt>E</dt> 
<dd>Pipe the TAB-Separated Value field for yanking the enclosure to a program. This program can be specified with <code>SFEED_YANKER</code>.</dd> 
<dt>r</dt> 
<dd>Mark item as read. This will only work when <code>SFEED_URL_FILE</code> is set.</dd> 
<dt>u</dt> 
<dd>Mark item as unread. This will only work when <code>SFEED_URL_FILE</code> is set.</dd> 
<dt>f</dt> 
<dd>Mark all items of the currently loaded feed as read. This will only work when <code>SFEED_URL_FILE</code> is set.</dd> 
<dt>F</dt> 
<dd>Mark all items of the currently loaded feed as unread. This will only work when <code>SFEED_URL_FILE</code> is set.</dd> 
<dt>1</dt> 
<dd>Set the current layout to a vertical mode. Showing a feeds sidebar to the left and the feed items to the right.</dd> 
<dt>2</dt> 
<dd>Set the current layout to a horizontal mode. Showing a feeds sidebar on the top and the feed items on the bottom.</dd> 
<dt>3</dt> 
<dd>Set the current layout to a monocle mode. Showing either a feeds or a feed items pane.</dd> 
<dt>q, EOF</dt> 
<dd>Quit</dd>
</dl> <h2>MOUSE ACTIONS</h2>
<p>When mouse-mode is enabled the below actions are available.</p>
<dl> 
<dt>LEFT-CLICK</dt> 
<dd>Feeds pane: select and load the feed and its items. In the monocle layout it will also switch to the items pane after loading the feed items. Items pane: select item, when already selected then plumb it.</dd> 
<dt>RIGHT-CLICK</dt> 
<dd>Feeds pane: select feed, but do not load it. Items pane: pipe the item.</dd> 
<dt>SCROLL UP</dt> 
<dd>Scroll one page up.</dd> 
<dt>SCROLL DOWN</dt> 
<dd>Scroll one page down.</dd> 
<dt>FORWARD</dt> 
<dd>Switch to the items pane.</dd> 
<dt>BACKWARD</dt> 
<dd>Switch to the feeds pane.</dd>
</dl> <h2>SIGNALS</h2>
<dl> 
<dt>SIGHUP</dt> 
<dd>Reload all feed files which were specified as arguments on startup. If <code>SFEED_URL_FILE</code> is set, it will reload the URLs from this file also. Cancels the line editor and handles the signal if received during a search.</dd> 
<dt>SIGINT</dt> 
<dd>Interrupt: quit. When searching, it only cancels the line editor and doesn't quit.</dd> 
<dt>SIGTERM</dt> 
<dd>Quit</dd> 
<dt>SIGWINCH</dt> 
<dd>Resize the pane dimensions relative to the terminal size. When searching, it handles the signal after closing the line editor.</dd>
</dl>
<p>Signals are handled in the following order: SIGCHLD, SIGTERM, SIGINT, SIGHUP, SIGWINCH.</p> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><code>SFEED_AUTOCMD</code></dt> 
<dd>Read and process a sequence of keys as input commands from this environment variable first, afterwards it reads from the tty as usual. This can be useful to automate certain actions at the start.</dd> 
<dt><code>SFEED_NEW_AGE</code></dt> 
<dd>Overwrite the maximum age in seconds to mark feeds as new. By default this is 86400, which equals one day.</dd> 
<dt><code>SFEED_PIPER</code></dt> 
<dd>A program where the whole TAB-Separated Value line is piped to. By default this is &quot;sfeed_content&quot;.</dd> 
<dt><code>SFEED_PIPER_INTERACTIVE</code></dt> 
<dd>Handle the program interactively in the same terminal or not. By default this is set to &quot;1&quot;.</dd> 
<dt><code>SFEED_PLUMBER</code></dt> 
<dd>A program that receives the link URL or enclosure URL as a parameter. By default this is &quot;xdg-open&quot;.</dd> 
<dt><code>SFEED_PLUMBER_INTERACTIVE</code></dt> 
<dd>Handle the program interactively in the same terminal or not. This option can be useful to open a text-mode browser in the same terminal. By default this is set to &quot;0&quot;.</dd> 
<dt><code>SFEED_YANKER</code></dt> 
<dd>A program where the URL or enclosure field is piped to, to copy it to a clipboard. By default this is &quot;xclip -r&quot;.</dd> 
<dt><code>SFEED_YANKER_INTERACTIVE</code></dt> 
<dd>Handle the program interactively in the same terminal or not. By default this is set to &quot;0&quot;.</dd> 
<dt><code>SFEED_URL_FILE</code></dt> 
<dd>If this variable is set then a different mode is used to mark items as read, instead of checking the timestamp, which is the default. The value specified is a plain-text file containing a list of read URLs, one URL per line. This URL is matched on the link field if it is set, otherwise it is matched on the id field.</dd> 
<dt><code>SFEED_MARK_READ</code></dt> 
<dd>A program to mark items as read if <code>SFEED_URL_FILE</code> is also set, if unset the default program used is &quot;sfeed_markread read&quot;. The marked items are piped to the program line by line. If the feed item has a link then this line is the link field, otherwise it is the id field. The program is expected to merge items in a safe/transactional manner. The program should return the exit status 0 on success or non-zero on failure.</dd> 
<dt><code>SFEED_MARK_UNREAD</code></dt> 
<dd>A program to mark items as unread if <code>SFEED_URL_FILE</code> is also set, if unset the default program used is &quot;sfeed_markread unread&quot;. The unmarked items are piped to the program line by line. If the feed item has a link then this line is the link field, otherwise it is the id field. The program is expected to merge items in a safe/transactional manner. The program should return the exit status 0 on success or non-zero on failure.</dd> 
<dt><code>SFEED_LAZYLOAD</code></dt> 
<dd>Lazyload items when reading the feed data from files. This can reduce memory usage but increases latency when seeking items, especially on slower disk drives. It can also cause a race-condition issue if the feed data on disk is changed while having the UI open and offsets for the lines are different. A workaround for the race-condition issue is by sending the SIGHUP signal to <code>sfeed_curses</code> after the data was updated. This makes <code>sfeed_curses</code> reload the latest feed data and update the correct line offsets. By default this is set to &quot;0&quot;.</dd> 
<dt><code>SFEED_FEED_PATH</code></dt> 
<dd>This variable is set by <code>sfeed_curses</code> when a feed is loaded. If the data was read from stdin this variable is unset. It can be used by the plumb or pipe program for scripting purposes.</dd>
</dl> <h2>INTERACTIVE AND NON-INTERACTIVE PROGRAMS</h2>
<p><code>sfeed_curses</code> can pipe content, plumb and yank interactively or in a non-interactive manner. In interactive mode <code>sfeed_curses</code> waits until the process exits. Stdout and stderr of the program are written as output. It stores and restores the terminal attributes before and after executing the program. The signals SIGHUP and SIGWINCH will be handled after <code>sfeed_curses</code> has waited on the program. SIGINT is ignored while waiting on the program.</p>
<p>In non-interactive mode <code>sfeed_curses</code> doesn't wait until the process exits. Stdout and stderr of the program are not written as output. When plumbing an URL then stdin is closed also.</p> <h2>EXIT STATUS</h2>
<p>The <code>sfeed_curses</code> utility exits 0 on success, and &gt;0 if an error occurs. The exit status is 130 on SIGINT and 143 on SIGTERM.</p> <h2>EXAMPLES</h2>
<p>Example:</p> <pre>sfeed_curses ~/.sfeed/feeds/*</pre> <p>Another example which shows some of the features <code>sfeed_curses</code> has:</p> <pre>export SFEED_AUTOCMD=&quot;2tgo&quot;
export SFEED_URL_FILE=&quot;$HOME/.sfeed/urls&quot;
[ -f &quot;$SFEED_URL_FILE&quot; ] || touch &quot;$SFEED_URL_FILE&quot;
sfeed_curses ~/.sfeed/feeds/*</pre> <p>Which does the following:</p>
<ol> <li>Set commands to execute automatically on startup: <p>Set the current layout to a horizontal mode ('2' keybind). Showing a feeds sidebar on the top and the feed items on the bottom.</p> <p>Toggle showing only feeds with new items in the sidebar ('t' keybind).</p> <p>Go to the first row in the current panel ('g' keybind).</p> <p>Load the currently selected feed ('o' keybind).</p> </li> <li>Set a file to use for managing read and unread items. This is a plain-text file containing a list of read URLs, one URL per line.</li> <li>Check if this file for managing the read and unread items exists. If it doesn't exist yet then create an empty file.</li> <li>Start <code>sfeed_curses</code> and read the specified feed files.</li>
</ol> <h2>SEE ALSO</h2>
<p>sfeed(1), sfeed_content(1), sfeed_markread(1), sfeed_plain(1), <a href="/docs/linux/man/1-xclip/">xclip</a>(1), sfeed(5)</p> <h2>AUTHORS</h2>
<p>Hiltjo Posthuma &lt;<a href="mailto:hiltjo@codemadness.org">hiltjo@codemadness.org</a>&gt;</p>
