---

title: "setterm(1)"
name: "setterm"
section: "1"
letter: "s"
url: "/docs/linux/man/1-setterm/"
description: "setterm – set terminal attributes"
---

<p>setterm – set terminal attributes</p> <h2>SYNOPSIS</h2>
<pre><code>setterm [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>setterm</b> writes to standard output a character string that will invoke the specified terminal capabilities. Where possible, <i>terminfo</i> is consulted to find the string to use. Some options (marked &quot;virtual consoles only&quot; below) do not correspond to a <b><a href="/docs/linux/man/5-terminfo/">terminfo</a></b>(5) capability. In these cases, if the terminal type is &quot;con&quot; or &quot;linux&quot;, the string that invokes the specified capability on the PC Minix virtual console is output. Options that are not implemented by the terminal are ignored.</p> <h2>OPTIONS</h2>
<p>For boolean options (<b>on</b> or <b>off</b>), the default is <b>on</b>.</p>
<p>Below, an <i>8-color</i> can be <b>black</b>, <b>red</b>, <b>green</b>, <b>yellow</b>, <b>blue</b>, <b>magenta</b>, <b>cyan</b>, or <b>white</b>.</p>
<p>A <i>16-color</i> can be an <i>8-color</i>, or <b>grey</b>, or <b>bright</b> followed by <b>red</b>, <b>green</b>, <b>yellow</b>, <b>blue</b>, <b>magenta</b>, <b>cyan</b>, or <b>white</b>.</p>
<p>The various color options may be set independently, at least on virtual consoles, though the results of setting multiple modes (for example, <b>--underline</b> and <b>--half-bright</b>) are hardware-dependent.</p>
<p>The optional arguments are recommended with '=' (equals sign) and not space between the option and the argument. For example --option=argument. <b>setterm</b> can interpret the next non-option argument as an optional argument too.</p>
<p><b>--appcursorkeys</b> <b>on</b>|<b>off</b></p>
<p>Sets Cursor Key Application Mode on or off. When on, ESC O A, ESC O B, etc. will be sent for the cursor keys instead of ESC [ A, ESC [ B, etc. See the <i>vi and Cursor-Keys</i> section of the <i>Text-Terminal-HOWTO</i> for how this can cause problems for <b>vi</b> users. Virtual consoles only.</p>
<p><b>--append</b> <i>console_number</i></p>
<p>Like <b>--dump</b>, but appends to the snapshot file instead of overwriting it. Only works if no <b>--dump</b> options are given.</p>
<p><b>--background</b> <i>8-color</i>|<b>default</b></p>
<p>Sets the background text color.</p>
<p><b>--blank</b>[<b>=0</b>-<b>60</b>|<b>force</b>|<b>poke</b>]</p>
<p>Sets the interval of inactivity, in minutes, after which the screen will be automatically blanked (using APM if available). Without an argument, it gets the blank status (returns which vt was blanked, or zero for an unblanked vt). Virtual consoles only.</p><p>The <b>force</b> argument keeps the screen blank even if a key is pressed.</p>
<p>The <b>poke</b> argument unblanks the screen.</p> <p><b>--bfreq</b>[<b>=</b><i>number</i>]</p>
<p>Sets the bell frequency in Hertz. Without an argument, it defaults to <b>0</b>. Virtual consoles only.</p>
<p><b>--blength</b>[<b>=0</b>-<b>2000</b>]</p>
<p>Sets the bell duration in milliseconds. Without an argument, it defaults to <b>0</b>. Virtual consoles only.</p>
<p><b>--blink</b> <b>on</b>|<b>off</b></p>
<p>Turns blink mode on or off. Except on a virtual console, <b>--blink off</b> turns off all attributes (bold, half-brightness, blink, reverse).</p>
<p><b>--bold</b> <b>on</b>|<b>off</b></p>
<p>Turns bold (extra bright) mode on or off. Except on a virtual console, <b>--bold off</b> turns off all attributes (bold, half-brightness, blink, reverse).</p>
<p><b>--clear</b>[<b>=all</b>|<b>rest</b>]</p>
<p>Without an argument or with the argument <b>all</b>, the entire screen is cleared and the cursor is set to the home position, just like <b><a href="/docs/linux/man/1-clear/">clear</a></b>(1) does. With the argument <b>rest</b>, the screen is cleared from the current cursor position to the end.</p>
<p><b>--clrtabs</b>[<b>=</b><i>tab1 tab2 tab3</i> ...]</p>
<p>Clears tab stops from the given horizontal cursor positions, in the range <b>1</b>-<b>160</b>. Without arguments, it clears all tab stops. Virtual consoles only.</p>
<p><b>--cursor</b> <b>on</b>|<b>off</b></p>
<p>Turns the terminal’s cursor on or off.</p>
<p><b>--default</b></p>
<p>Sets the terminal’s rendering options to the default values.</p>
<p><b>--dump</b>[<b>=</b><i>console_number</i>]</p>
<p>Writes a snapshot of the virtual console with the given number to the file specified with the <b>--file</b> option, overwriting its contents; the default is <i>screen.dump</i>. Without an argument, it dumps the current virtual console. This overrides <b>--append</b>.</p>
<p><b>--file</b> <i>filename</i></p>
<p>Sets the snapshot file name for any <b>--dump</b> or <b>--append</b> options on the same command line. If this option is not present, the default is <i>screen.dump</i> in the current directory. A path name that exceeds the system maximum will be truncated, see <b>PATH_MAX</b> from <i>linux/limits.h</i> for the value.</p>
<p><b>--foreground</b> <i>8-color</i>|<b>default</b></p>
<p>Sets the foreground text color.</p>
<p><b>--half-bright</b> <b>on</b>|<b>off</b></p>
<p>Turns dim (half-brightness) mode on or off. Except on a virtual console, <b>--half-bright off</b> turns off all attributes (bold, half-brightness, blink, reverse).</p>
<p><b>--hbcolor</b> <i>16-color</i></p>
<p>Sets the color for half-bright characters.</p>
<p><b>--initialize</b></p>
<p>Displays the terminal initialization string, which typically sets the terminal’s rendering options, and other attributes to the default values.</p>
<p><b>--inversescreen</b> <b>on</b>|<b>off</b></p>
<p>Swaps foreground and background colors for the whole screen.</p>
<p><b>--linewrap</b> <b>on</b>|<b>off</b></p>
<p>Makes the terminal continue on a new line when a line is full.</p>
<p><b>--msg</b> <b>on</b>|<b>off</b></p>
<p>Enables or disables the sending of kernel <b>printk</b>() messages to the console. Virtual consoles only.</p>
<p><b>--msglevel</b> <b>0</b>-<b>8</b></p>
<p>Sets the console logging level for kernel <b>printk</b>(9) messages. All messages strictly more important than this will be printed, so a logging level of <b>0</b> has the same effect as <b>--msg on</b> and a logging level of <b>8</b> will print all kernel messages. <b>klogd</b>(8) may be a more convenient interface to the logging of kernel messages.</p><p>Virtual consoles only.</p> <p><b>--powerdown</b>[<b>=0</b>-<b>60</b>]</p>
<p>Sets the VESA powerdown interval in minutes. Without an argument, it defaults to <b>0</b> (disable powerdown). If the console is blanked or the monitor is in suspend mode, then the monitor will go into vsync suspend mode or powerdown mode respectively after this period of time has elapsed.</p>
<p><b>--powersave</b> <i>mode</i></p>
<p>Valid values for <i>mode</i> are:</p><p><b>vsync</b>|<b>on</b></p>
<p>Puts the monitor into VESA vsync suspend mode.</p>
<p><b>hsync</b></p>
<p>Puts the monitor into VESA hsync suspend mode.</p>
<p><b>powerdown</b></p>
<p>Puts the monitor into VESA powerdown mode.</p>
<p><b>off</b></p>
<p>Turns the monitor’s powersaving features off.</p> <p><b>--regtabs</b>[<b>=1</b>-<b>160</b>]</p>
<p>Clears all tab stops, then sets a regular tab stop pattern, with one tab every specified number of positions. Without an argument, it defaults to <b>8</b>. Virtual consoles only.</p>
<p><b>--repeat</b> <b>on</b>|<b>off</b></p>
<p>Turns keyboard repeat on or off. Virtual consoles only.</p>
<p><b>--reset</b></p>
<p>Displays the terminal reset string, which typically resets the terminal to its power-on state.</p>
<p><b>--resize</b></p>
<p>Reset terminal size by assessing maximum row and column. This is useful when actual geometry and kernel terminal driver are not in sync. Most notable use case is with serial consoles, that do not use <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) but just byte streams and breaks.</p>
<p><b>--reverse</b> <b>on</b>|<b>off</b></p>
<p>Turns reverse video mode on or off. Except on a virtual console, <b>--reverse off</b> turns off all attributes (bold, half-brightness, blink, reverse).</p>
<p><b>--store</b></p>
<p>Stores the terminal’s current rendering options (foreground and background colors) as the values to be used at reset-to-default. Virtual consoles only.</p>
<p><b>--tabs</b>[<b>=</b><i>tab1 tab2 tab3</i> ...]</p>
<p>Sets tab stops at the given horizontal cursor positions, in the range <b>1</b>-<b>160</b>. Without arguments, it shows the current tab stop settings.</p>
<p><b>--term</b> <i>terminal_name</i></p>
<p>Overrides the <b>TERM</b> environment variable.</p>
<p><b>--ulcolor</b> <i>16-color</i></p>
<p>Sets the color for underlined characters. Virtual consoles only.</p>
<p><b>--underline</b> <b>on</b>|<b>off</b></p>
<p>Turns underline mode on or off.</p>
<p><b>--help</b></p>
<p>Display help text and exit.</p>
<p><b>--version</b></p>
<p>Display version and exit.</p> <h2>WARNING</h2>
<p>Use of <b>setterm</b> in combination with stdout redirection can have unexpected results, as some options operate on stdin. To prevent problems, always redirect both stdin and stdout to the same device.</p> <h2>COMPATIBILITY</h2>
<p>Since version 2.25 <b>setterm</b> has support for long options with two hyphens, for example <b>--help</b>, beside the historical long options with a single hyphen, for example <b>-help</b>. In scripts it is better to use the backward-compatible single hyphen rather than the double hyphen. Currently there are no plans nor good reasons to discontinue single-hyphen compatibility.</p> <h2>BUGS</h2>
<p>Differences between the Minix and Linux versions are not documented.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-stty/">stty</a></b>(1), <b><a href="/docs/linux/man/1-tput/">tput</a></b>(1), <b><a href="/docs/linux/man/4-tty/">tty</a></b>(4), <b><a href="/docs/linux/man/5-terminfo/">terminfo</a></b>(5)</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>setterm</b> command is part of the util-linux package which can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>
