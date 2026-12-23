---

title: "dvi2tty(1)"
name: "dvi2tty"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dvi2tty/"
description: "dvi2tty – preview a TeX DVI file on an ordinary ASCII terminal"
---

<p>dvi2tty – preview a TeX DVI file on an ordinary ASCII terminal</p> <h2>SYNOPSIS</h2>
<pre><code>dvi2tty [ options ] dvifile</code></pre><h2>DESCRIPTION</h2>
<p><i>dvi2tty</i> converts a TeX DVI file to a format that is appropriate for terminals and line printers. The program is intended to be used for preliminary proofreading of TeX-ed documents. By default the output is directed to the terminal, possibly through a pager (depending on how the program was installed), but it can be directed to a file or a pipe.</p>
<p>The output leaves much to be desired, but is still useful if you want to avoid walking to the laser printer (or whatever) for each iteration of your document. <br/> Since <i>dvi2tty</i> produces output for terminals and line printers the representation of documents is naturally quite primitive. In principle font changes are totally ignored, but <i>dvi2tty</i> recognizes a few mathematical and special symbols that can be displayed on an ordinary ASCII terminal, such as the '+' and '-' symbol.</p>
<p>If the width of the output text requires more columns than fits in one line (cf. the -w option) it is broken into several lines by <i>dvi2tty</i> although they will be printed as one line on regular TeX output devices (e.g., laser printers). To show that a broken line is really just one logical line an asterisk (``*'') in the last position means that the logical line is continued on the next physical line output by <i>dvi2tty.</i> Such a continuation line is started with a space and an asterisk in the first two columns.</p>
<p>Options may be specified in the environment variable DVI2TTY. Any option on the command line, conflicting with one in the environment, will override the one from the environment.</p>
<p><b>Options:</b></p>
<dl> 
<dt><b>-o file</b></dt> 
<dd>Write output to file ``file''.</dd> 
<dt><b>-p list</b></dt> 
<dd>Print the pages chosen by list. Numbers refer to TeX page numbers (known as \count0). An example of format for list is ``1,3:6,8'' to choose pages 1, 3 through 6 and 8. Negative numbers can be used exactly as in TeX, e.g., -1 comes before -4 as in ``-p-1:-4,17''.</dd> 
<dt><b>-P list</b></dt> 
<dd>Like -p except that page numbers refer to the sequential ordering of the pages in the dvi-file. Negative numbers don't make a lot of sense here...</dd> 
<dt><b>-w n</b></dt> 
<dd>Specify terminal width <i>n.</i> Valid range 16–132. Default is 80. If your terminal has the ability to display in 132 columns it might be a good idea to use -w132 and toggle the terminal into this mode as output will probably look somewhat better.</dd> 
<dt><b>-v</b></dt> 
<dd>Specify height of lines. Default value 450000. Allows one to adjust linespacing.</dd> 
<dt><b>-q</b></dt> 
<dd>Don't pipe the output through a pager. This may be the default on some systems (depending on the whims of the person installing the program).</dd> 
<dt><b>-e n</b></dt> 
<dd>This option can be used to influence the spacing between words. With a negative value the number of spaces between words becomes less, with a positive value it becomes more. -e-11 seems to worked well.</dd> 
<dt><b>-f</b></dt> 
<dd>Pipe through a pager, $PAGER if defined, or whatever the installer of the program compiled in (often ``more''). This may be the default, but it is still okay to redirect output with ``&gt;'', the pager will not be used if output is not going to a terminal.</dd> 
<dt><b>-F</b></dt> 
<dd>Specify the pager program to be used. This overrides the $PAGER environment variable and the default pager.</dd> 
<dt><b>-Fprog</b></dt> 
<dd>Use ``prog'' as program to pipe output into. Can be used to choose an alternate pager (e.g., ``-Fless'').</dd> 
<dt><b>-t</b></dt> 
<dd>\tt fonts were used (instead of cm) to produce the dvi file.</dd> 
<dt><b>-a</b></dt> 
<dd>Dvi2tty normally tries to output accented characters. With the -a option, accented characters are output without the accent sign.</dd> 
<dt><b>-l</b></dt> 
<dd>Mark page breaks with the two-character sequence ``^L''. The default is to mark them with a form-feed character.</dd> 
<dt><b>-c</b></dt> 
<dd>Do not attempt to translate any characters (like the Scandinavian/latin1 mode) except when running in tt-font.</dd> 
<dt><b>-u</b></dt> 
<dd>Toggle option to process certain latin1 characters. Use this if your output devices supports latin1 characters. Note this may interfere with -s. Best not to use -u and -s together.</dd> 
<dt><b>-s</b></dt> 
<dd>Toggle option to process the special Scandinavian characters that on most (?) terminals in Scandinavia are mapped to ``{|}[\]''. Note this may interfere with -u. Best not to use -u and -s together.</dd> 
<dt><b>-J</b></dt> 
<dd>Auto detect NTT JTeX, ASCII pTeX, and upTeX dvi format.</dd> 
<dt><b>-N</b></dt> 
<dd>Display NTT JTeX dvi.</dd> 
<dt><b>-A</b></dt> 
<dd>Display ASCII pTeX dvi.</dd> 
<dt><b>-U</b></dt> 
<dd>Display upTeX dvi.</dd> 
<dt><b>-Eenc</b></dt> 
<dd>Set output Japanese encoding. The enc argument 'e', 's', 'j', and 'u' denotes EUC-JP, Shift_JIS, ISO-2022-JP, and UTF-8, respectively.</dd> 
<dt><b>-bdelim</b></dt> 
<dd>Print the name of fonts when switching to it (and ending it). The delim argument is used to delimit the fontname.</dd> 
<dt><b>-h</b></dt> 
<dd>Show a help massage and exit successfully.</dd>
</dl> <h2>FILES</h2>
<p>/bin/moreprobably the default pager.</p> <h2>ENVIRONMENT</h2>
<p>PAGERthe pager to use. <br/> DVI2TTYcan be set to hold command-line options.</p> <h2>SEE ALSO</h2>
<p>TeX, dvi2ps</p> <h2>AUTHOR</h2>
<p>Original Pascal version: Svante Lindahl, Royal Institute of Technology, Stockholm <br/> Improved C version: Marcel Mol, MESA Consulting <br/> Now maintained at https://github.com/t-tk/dvi2tty/releases.</p> <h2>BUGS</h2>
<p>Blanks between words get lost quite easily. This is less likely if you are using a wider output than the default 80.</p>
<p>Only one file may be specified on the command line.</p>
