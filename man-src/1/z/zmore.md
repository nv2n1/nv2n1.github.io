---

title: "zmore(1)"
name: "zmore"
section: "1"
letter: "z"
url: "/docs/linux/man/1-zmore/"
description: "zmore – file perusal filter for crt viewing of compressed text"
---

<p>zmore – file perusal filter for crt viewing of compressed text</p> <h2>SYNOPSIS</h2>
<pre><code>zmore [ name ... ]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>zmore</i> command is a filter which allows examination of compressed or plain text files one screenful at a time on a soft-copy terminal. The <b>zmore</b> command works on files compressed with <b>compress</b>, <b>pack</b> or <b>gzip</b>, and also on uncompressed files. If a file does not exist, <b>zmore</b> looks for a file of the same name with the addition of a .gz, .z or .Z suffix.</p>
<p>The <b>zmore</b> command normally pauses after each screenful, printing --More-- at the bottom of the screen. If the user then types a carriage return, one more line is displayed. If the user hits a space, another screenful is displayed. Other possibilities are enumerated later.</p>
<p>The <b>zmore</b> command looks in the file <i>/etc/termcap</i> to determine terminal characteristics, and to determine the default window size. On a terminal capable of displaying 24 lines, the default window size is 22 lines. To use a pager other than the default <b>more</b>, set environment variable PAGER to the name of the desired program, such as <b>less</b>.</p>
<p>Other sequences which may be typed when <b>zmore</b> pauses, and their effects, are as follows (<i>i</i> is an optional integer argument, defaulting to 1) :</p>
<dl> 
<dt><i>i</i>&lt;space&gt;</dt> 
<dd>display <i>i</i> more lines, (or another screenful if no argument is given)</dd> 
<dt>^D</dt> 
<dd>display 11 more lines (a ``scroll''). If <i>i</i> is given, then the scroll size is set to <i>i</i>.</dd> 
<dt>d</dt> 
<dd>same as ^D (control-D)</dd> 
<dt><i>i</i>z</dt> 
<dd>same as typing a space except that <i>i</i>, if present, becomes the new window size.</dd> 
<dt><i>i</i>s</dt> 
<dd>skip <i>i</i> lines and print a screenful of lines</dd> 
<dt><i>i</i>f</dt> 
<dd>skip <i>i</i> screenfuls and print a screenful of lines</dd> 
<dt>q or Q</dt> 
<dd>Quit.</dd> 
<dt>=</dt> 
<dd>Display the current line number.</dd> 
<dt><i>i</i>/expr</dt> 
<dd>search for the <i>i</i>-th occurrence of the regular expression <i>expr.</i> The user's erase and kill characters may be used to edit the regular expression. Erasing back past the first column cancels the search command.</dd> 
<dt><i>i</i>n</dt> 
<dd>search for the <i>i</i>-th occurrence of the last regular expression entered.</dd> 
<dt>!command</dt> 
<dd>invoke a shell with <i>command</i>. The character `!' in &quot;command&quot; is replaced with the previous shell command. The sequence &quot;\!&quot; is replaced by &quot;!&quot;.</dd> 
<dt>:q or :Q</dt> 
<dd>Quit (same as q or Q).</dd> 
<dt>.</dt> 
<dd>(dot) repeat the previous command.</dd>
</dl>
<p>The commands take effect immediately, i.e., it is not necessary to type a carriage return. Up to the time when the command character itself is given, the user may hit the line kill character to cancel the numerical argument being formed. In addition, the user may hit the erase character to redisplay the --More-- message.</p>
<p>At any time when output is being sent to the terminal, the user can hit the quit key (normally control-\). The <i>zmore</i> command will stop sending output, and will display the usual --More-- prompt. The user may then enter one of the above commands in the normal manner. Unfortunately, some output is lost when this is done, due to the fact that any characters waiting in the terminal's output queue are flushed when the quit signal occurs.</p>
<p>The terminal is set to <i>noecho</i> mode by this program so that the output can be continuous. What you type will thus not show on your terminal, except for the / and ! commands.</p>
<p>If the standard output is not a teletype, then <b>zmore</b> acts just like <b>zcat</b>, except that a header is printed before each file if there is more than one file.</p> <h2>FILES</h2>
<dl> 
<dt>/etc/termcap</dt> 
<dd>Terminal data base</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-more/">more</a></b>(1), <b><a href="/docs/linux/man/1-gzip/">gzip</a></b>(1), <b><a href="/docs/linux/man/1-zdiff/">zdiff</a></b>(1), <b><a href="/docs/linux/man/1-zgrep/">zgrep</a></b>(1), <b><a href="/docs/linux/man/1-znew/">znew</a></b>(1), <b><a href="/docs/linux/man/1-zforce/">zforce</a></b>(1), <b><a href="/docs/linux/man/1-gzexe/">gzexe</a></b>(1)</p>
