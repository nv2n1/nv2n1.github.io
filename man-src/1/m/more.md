---

title: "more(1)"
name: "more"
section: "1"
letter: "m"
url: "/docs/linux/man/1-more/"
description: "more – display the contents of a file in a terminal"
---

<p>more – display the contents of a file in a terminal</p> <h2>SYNOPSIS</h2>
<pre><code>more [options] file ...</code></pre><h2>DESCRIPTION</h2>
<p><b>more</b> is a filter for paging through text one screenful at a time. This version is especially primitive. Users should realize that <b><a href="/docs/linux/man/1-less/">less</a></b>(1) provides <b><a href="/docs/linux/man/1-more/">more</a></b>(1) emulation plus extensive enhancements.</p> <h2>OPTIONS</h2>
<p>Options are also taken from the environment variable <b>MORE</b> (make sure to precede them with a dash (<b>-</b>)) but command-line options will override those.</p>
<p><b>-d</b>, <b>--silent</b></p>
<p>Prompt with &quot;[Press space to continue, 'q' to quit.]&quot;, and display &quot;[Press 'h' for instructions.]&quot; instead of ringing the bell when an illegal key is pressed.</p>
<p><b>-l</b>, <b>--logical</b></p>
<p>Do not pause after any line containing a <b>^L</b> (form feed).</p>
<p><b>-e</b>, <b>--exit-on-eof</b></p>
<p>Exit on End-Of-File, enabled by default if POSIXLY_CORRECT environment variable is not set or if not executed on terminal.</p>
<p><b>-f</b>, <b>--no-pause</b></p>
<p>Count logical lines, rather than screen lines (i.e., long lines are not folded).</p>
<p><b>-p</b>, <b>--print-over</b></p>
<p>Do not scroll. Instead, clear the whole screen and then display the text. Notice that this option is switched on automatically if the executable is named <b>page</b>.</p>
<p><b>-c</b>, <b>--clean-print</b></p>
<p>Do not scroll. Instead, paint each screen from the top, clearing the remainder of each line as it is displayed.</p>
<p><b>-s</b>, <b>--squeeze</b></p>
<p>Squeeze multiple blank lines into one.</p>
<p><b>-u</b>, <b>--plain</b></p>
<p>Suppress underlining. This option is silently ignored as backwards compatibility.</p>
<p><b>-n</b>, <b>--lines</b> <i>number</i></p>
<p>Specify the <i>number</i> of lines per screenful. The <i>number</i> argument is a positive decimal integer. The <b>--lines</b> option shall override any values obtained from any other source, such as number of lines reported by terminal.</p>
<p><b>-</b><i>number</i></p>
<p>A numeric option means the same as <b>--lines</b> option argument.</p>
<p><b>+</b><i>number</i></p>
<p>Start displaying each file at line <i>number</i>.</p>
<p><b>+</b>/<i>string</i></p>
<p>The <i>string</i> to be searched in each file before starting to display it.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display help text and exit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Display version and exit.</p> <h2>COMMANDS</h2>
<p>Interactive commands for <b>more</b> are based on <b><a href="/docs/linux/man/1-vi/">vi</a></b>(1). Some commands may be preceded by a decimal number, called k in the descriptions below. In the following descriptions, <b>^X</b> means <b>control-X</b>.</p>
<p><b>h</b> or <b>?</b></p>
<p>Help; display a summary of these commands. If you forget all other commands, remember this one.</p>
<p><b>SPACE</b></p>
<p>Display next k lines of text. Defaults to current screen size.</p>
<p><b>z</b></p>
<p>Display next k lines of text. Defaults to current screen size. Argument becomes new default.</p>
<p><b>RETURN</b></p>
<p>Display next k lines of text. Defaults to 1. Argument becomes new default.</p>
<p><b>d</b> or <b>^D</b></p>
<p>Scroll k lines. Default is current scroll size, initially 11. Argument becomes new default.</p>
<p><b>q</b> or <b>Q</b> or <b>INTERRUPT</b></p>
<p>Exit.</p>
<p><b>s</b></p>
<p>Skip forward k lines of text. Defaults to 1.</p>
<p><b>f</b></p>
<p>Skip forward k screenfuls of text. Defaults to 1.</p>
<p><b>b</b> or <b>^B</b></p>
<p>Skip backwards k screenfuls of text. Defaults to 1. Only works with files, not pipes.</p>
<p><b>'</b></p>
<p>Go to the place where the last search started.</p>
<p><b>=</b></p>
<p>Display current line number.</p>
<p><b>/pattern</b></p>
<p>Search for kth occurrence of regular expression. Defaults to 1.</p>
<p><b>n</b></p>
<p>Search for kth occurrence of last regular expression. Defaults to 1.</p>
<p><b>!command</b> or <b>:!command</b></p>
<p>Execute <i>command</i> in a subshell.</p>
<p><b>v</b></p>
<p>Start up an editor at current line. The editor is taken from the environment variable <b>VISUAL</b> if defined, or <b>EDITOR</b> if <b>VISUAL</b> is not defined, or defaults to <b><a href="/docs/linux/man/1-vi/">vi</a></b>(1) if neither <b>VISUAL</b> nor <b>EDITOR</b> is defined.</p>
<p><b>^L</b></p>
<p>Redraw screen.</p>
<p><b>:n</b></p>
<p>Go to kth next file. Defaults to 1.</p>
<p><b>:p</b></p>
<p>Go to kth previous file. Defaults to 1.</p>
<p><b>:f</b></p>
<p>Display current file name and line number.</p>
<p><b>.</b></p>
<p>Repeat previous command.</p> <h2>SECURITY</h2>
<p>When either MORESECURE or PAGERSECURE is set, <b>more</b> will run in &quot;secure&quot; mode and effectively disable the following commands:</p>
<p><b>!command</b> or <b>:!command</b></p>
<p>Execute <i>command</i> in a subshell.</p>
<p><b>v</b></p>
<p>Start up an editor.</p> <h2>ENVIRONMENT</h2>
<p>The <b>more</b> command respects the following environment variables, if they exist:</p>
<p><b>MORE</b></p>
<p>This variable may be set with favored options to <b>more</b>.</p>
<p><b>SHELL</b></p>
<p>Current shell in use (normally set by the shell at login time).</p>
<p><b>TERM</b></p>
<p>The terminal type used by <b>more</b> to get the terminal characteristics necessary to manipulate the screen.</p>
<p><b>VISUAL</b></p>
<p>The editor the user prefers. Invoked when command key <i>v</i> is pressed.</p>
<p><b>EDITOR</b></p>
<p>The editor of choice when <b>VISUAL</b> is not specified.</p>
<p><b>POSIXLY_CORRECT</b></p>
<p>Disable exit-on-eof (see option <b>-e</b> for more details).</p>
<p><b>MORESECURE</b></p>
<p>Run <b>more</b> in &quot;secure&quot; mode. See SECURITY for details.</p>
<p><b>PAGERSECURE</b></p>
<p>Equivalent to MORESECURE.</p>
<p><b>MORE_SHELL_LINES</b></p>
<p>Specify the <i>number</i> of lines the shell prompt occupies on the terminal screen. If this value is set, the <i>number</i> of lines for the shell prompt is subtracted from the number of lines used to print a page on the screen. The value must be greater than zero and less than the current number of lines per screen; otherwise it is silently ignored. This is useful in situations where the printed page has to remain on the screen after exiting <b><a href="/docs/linux/man/1-more/">more</a></b>(1) without scrolling up too much as the shell prints a new prompt.</p> <h2>HISTORY</h2>
<p>The <b>more</b> command appeared in 3.0BSD. This man page documents <b>more</b> version 5.19 (Berkeley 6/29/88), which is currently in use in the Linux community. Documentation was produced using several other versions of the man page, and extensive inspection of the source code.</p> <h2>AUTHORS</h2>
<p>Eric Shienbrood, UC Berkeley.</p>
<p>Modified by Geoff Peck, UCB to add underlining, single spacing.</p>
<p>Modified by John Foderaro, UCB to add -c and MORE environment variable.</p>
<p>Modified by Christian Goeschel Ndjomouo to add MORESECURE, PAGERSECURE and MORE_SHELL_LINES environment variables, and a SECURITY section</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-less/">less</a></b>(1), <b><a href="/docs/linux/man/1-vi/">vi</a></b>(1)</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>more</b> command is part of the util-linux package which can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>
