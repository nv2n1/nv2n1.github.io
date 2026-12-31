---

title: "prerex(1)"
name: "prerex"
section: "1"
letter: "p"
url: "/docs/linux/man/1-prerex/"
description: "prerex – interactive editor of prerequisite-chart descriptions"
---

<p>prerex – interactive editor of prerequisite-chart descriptions</p> <h2>SYNOPSIS</h2>
<pre><code>prerex [ options ] [ basefile[.tex] [ chartfile[.tex] ] ]</code></pre><h2>DESCRIPTION</h2>
<p><b>prerex</b> is an interactive program for editing prerequisite-chart descriptions in the <b><a href="/docs/linux/man/5-prerex/">prerex</a></b>(5) format. The user does not normally have to be familiar with details of the format. The editor supports add, remove, cut-and-paste, and edit operations on diagram elements, and vertical or horizontal shifts of a list of specified elements, all the elements in a rectangular region, or the entire diagram. The edited diagram may be saved, re-processed, and viewed in a PDF viewer, without exiting the editor. Alternatively, <b><a href="/docs/linux/man/1-vprerex/">vprerex</a></b>(1) will open a <b><a href="/docs/linux/man/1-prerex/">prerex</a></b>(1) window and display the corresponding PDF file alongside.</p> <h2>TERMINOLOGY</h2>
<p>A prerequisite chart consists of several <i>course boxes,</i> linked by <i>arrows.</i> Courses are either <i>half</i> or <i>full,</i> and may be <i>required</i> or <i>optional</i> (or neither). Each course box contains a course <i>code</i> (upper left corner), a course <i>title</i> (lower half), and <i>timetable</i> information (upper right corner). An arrow is either a <i>prerequisite</i> (solid), a <i>corequisite</i> (dotted), or <i>recommended</i> (dashed). When a conventional arrow would be inappropriate, a <i>mini</i> course just above a target box may be used. A line of text may have been placed anywhere in the chart.</p>
<p>In some implementations of the <b><a href="/docs/linux/man/5-prerex/">prerex</a></b>(5) format, (some) arrows may be curved and by default have non-zero curvature. The curvature of individual arrows may be edited using the <b><a href="/docs/linux/man/1-prerex/">prerex</a></b>(1) editor. Negative curvatures are supported. To modify the default curvature (or set it to zero), see <b>prerex.sty</b>(7).</p> <h2>COORDINATE SYSTEM</h2>
<p>A conventional two-dimensional coordinate system is used to specify the locations of diagram elements; the origin (where <i>x = 0</i> and <i>y = 0</i>) is at the lower-left corner of the diagram. For convenience, a coordinate grid is normally displayed in the background while a diagram is being edited.</p>
<p>The coordinates of a <i>box,</i> <i>mini,</i> or <i>text-line</i> are those of its centre point. An <i>arrow</i> is described by the coordinates of the centre points of its source and target boxes/minis/text-lines.</p>
<p>The notation <i>x0,y0</i><b>:</b><i>x1,y1</i> denotes all the nodes (course boxes, minis, texts) in the rectangle whose northwest and southeast corners are at coordinates <i>x0,y0 </i>and<i> x1,y1.</i></p> <h2>USAGE</h2>
<p>If <b>prerex</b> is invoked on one existing file, a back-up copy is made of it, the <i>x,y</i> coordinate grid is turned on, the file is processed by using a system call to <b><a href="/docs/linux/man/1-pdflatex/">pdflatex</a></b>(1), and then the user gets a command summary and an interactive prompt of the form</p>
<dl> 
 
<dd><i>file.tex&gt;</i></dd>
</dl>
<p>If no file argument is given on the command line, the user is prompted to supply a file name. In either case, if the file name provided does not have a <i>.tex</i> extension, <i>.tex</i> is appended to it.</p>
<p>If the <i>file.tex</i> file named does <i>not</i> already exist, a new &quot;empty&quot; chart file with that name is created, and then it is processed as above.</p>
<p>If a <i>second</i> filename is provided, the first filename is treated as the base file of a LaTeX document and the second as an included file that contains the <i>chart</i> environment to be edited. This allows more than one document to share an included chart file and allows more than one chart to be included in a single document.</p>
<p>The user may enter commands at the interactive command prompt as follows:</p>
<dl> 
<dt><b>box</b><i> x,y</i></dt> 
<dd>edit a course box at <i>x,y,</i> if necessary, creating a new course box there</dd> 
<dt><b>mini</b><i> x,y</i></dt> 
<dd>edit a mini at <i>x,y,</i> if necessary, creating a new mini there</dd> 
<dt><b>text</b><i> x,y</i></dt> 
<dd>edit a text-line at <i>x,y,</i> if necessary, creating a new text-line there</dd> 
<dt><b>arrow</b><i> x0,y0,x1,y1</i></dt> 
<dd>edit an arrow from <i>x0,y0</i> to <i>x1,y1,</i> if necessary, creating a new such arrow</dd> 
<dt><b>cut</b><i> xi,yi ... </i></dt> 
<dd>(temporarily) remove the box, mini, or text at <i>xi,yi</i> (including arrows into/out of the box/mini/text)</dd> 
<dt><b>paste [</b><i>x,y</i><b>]</b></dt> 
<dd>re-insert most recently cut but not yet pasted box, mini, or text at <i>x,y</i> (including arrows into/out of the box/mini/text), or at the original coordinates if <i> x,y</i> omitted</dd> 
<dt><b>xchange</b><i> x0,y0 x1,y1</i></dt> 
<dd>exchange the box, mini or text at <i>x0,y0</i> with that at <i>x1,y1.</i> This is implemented as a sequence of two cuts followed by two pastes to the same points.</dd> 
<dt><b>delete [ </b><i>x,y</i><b> | </b><i>x0,y0,x1,y1</i><b> | </b><i>x0,y0</i><b>:</b><i>x1,y1</i><b> ] </b><i>...</i></dt> 
<dd>remove the specified boxes, minis, texts, or arrows (including automatically all arrows into/out of each box/mini/text)</dd> 
<dt><b>undo</b></dt> 
<dd>undo the most recent editing command (not already undone)</dd> 
<dt><b>shift [-]</b><i>s</i><b> [ </b><i>x,y</i><b> | </b><i>x0,y0</i><b>:</b><i>x1,y1</i><b> ] </b><i>...</i></dt> 
<dd>move specified diagram elements <i>x</i> units right [left]; if no elements are specified, the whole diagram is shifted</dd> 
<dt><b>raise [-]</b><i>r</i><b> [ </b><i>x,y</i><b> | </b><i>x0,y0</i><b>:</b><i>x1,y1</i><b> ] </b><i>...</i></dt> 
<dd>move specified diagram elements <i>y</i> units up [down]; if no elements are specified, the whole diagram is raised</dd> 
<dt><b>write, !</b></dt> 
<dd>save to the current <i>chartfile.tex</i> and process the chart by calling <b><a href="/docs/linux/man/1-pdflatex/">pdflatex</a></b>(1) on the base file.</dd> 
<dt><b>quit, exit, x, ^D</b></dt> 
<dd>turn off the coordinate grid, restore write-access, save to the current <i>chartfile.tex,</i> process the base file and exit.</dd> 
<dt><b>!</b><i>cmd</i></dt> 
<dd>restore write access to <i>chartfile.tex,</i> execute shell command <i>cmd,</i> re-load and re-process the base file (in case the command changed anything), and remove write-access.</dd> 
<dt><b>Backup</b></dt> 
<dd>copy the current <i>chartfile.tex</i> to the back-up file <i>.chartfile.tex;</i> equivalent to <b>!cp</b><i> chartfile.tex .chartfile.tex</i></dd> 
<dt><b>Restore</b></dt> 
<dd>delete the current <i>chartfile.tex</i> and editing buffer, and replace them using the current back-up in <i>.chartfile.tex.</i></dd> 
<dt><b>grid</b> [y/n]</dt> 
<dd>turn on/off coordinate-grid background</dd> 
<dt><b>help, ?</b></dt> 
<dd>print a command summary</dd>
</dl>
<p>After most editing commands, the editing buffer is automatically saved to <i>chartfile.tex</i> and the basefile is processed; the <b>cut</b> and <b>paste</b> commands are exceptions: saving and processing take place only when all outstanding cuts have been pasted. Saving and processing can be <i>forced</i> by using the <b>write</b> (or <b>!</b>) command, or <i>suppressed</i> for all commands (except <b>write</b> and <b>!</b>) by appending a &quot;;&quot; to the command immediately prior to entering it. To exit the editor <i>without</i> saving to the current <i>chartfile.tex</i>, use <b>quit;</b> (.i.e., <b>quit</b> followed by a semi-colon) or a similar combination. Starting in Version 3.8, <b>^C</b> and other interrupts result in the editing buffer being saved to <i>chartfile.tex</i> before the editor is exited.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b></dt> 
<dd>output program name and version number, and quit</dd> 
<dt><b>-h</b></dt> 
<dd>output usage summary and quit</dd>
</dl> <h2>NOTES</h2>
<p>The main difference between <b>mini</b> and <b>text</b> is in the maximum lengths for the text displayed; the latter allows a full line of text, not merely a course code. Also a text-line does not have an associated URI (when the grid is off). The text &quot;line&quot; may actually be displayed as a paragraph by using a LaTeX \parbox.</p>
<p>To save the current state of <i>chartfile.tex,</i> use <b>Backup</b> or a comparable shell command. A history list of interpreted commands is maintained and is accessible using the up-arrow key.</p>
<p>If processing of the chart fails, <b>prerex</b> will attempt to display the LaTeX error message from the log file. The chart file can be fixed using a conventional text editor or LaTeX-oriented editor. LaTeX processing should fail only if there is an initial problem or if ill-formed LaTeX markup has been inserted into a text field.</p>
<p>Any (non-empty) prefix of a command suffices; for example, <b>q</b>, <b>qu</b>, or <b>qui</b> may be used instead of <b>quit</b>. Some of the commands will begin a dialogue with the user in order to fill in or modify properties; the prompts should be self-explanatory.</p>
<p>Since version 5.5, <b>prerex</b> no longer automatically calls a PDF viewer (because it may be embedded in an instance of <b><a href="/docs/linux/man/1-vprerex/">vprerex</a></b>(1) which already provides a PDF display). If <b>prerex</b> is being used by itself, a PDF viewer may be invoked using the <b>!</b><i>cmd</i> shell-escape mechanism. Also, <b>prerex</b> no longer interacts with the user until a PDF file is available; this is for use with <b><a href="/docs/linux/man/1-vprerex/">vprerex</a></b>(1). For example, if the .tex file is initially read-only, <b>prerex</b> aborts.</p> <h2>FILES</h2>
<p>A LaTeX style file <b>prerex.sty</b>(7) that implements the macro calls defined by the <b><a href="/docs/linux/man/5-prerex/">prerex</a></b>(5) format must be available to <b>[pdf]latex</b>(1) to process the chart file. Before any editing is allowed, <i>chartfile.tex</i> is copied to <i>.chartfile.tex</i> as a backup.</p> <h2>ENVIRONMENT</h2>
<p>The most convenient viewing program to use with <b>prerex</b> is one like <b><a href="/docs/linux/man/1-gv/">gv</a></b>(1), <b>gsview</b>(1), <b>kghostview(1),</b> <b>kpdf</b>(1) or <b><a href="/docs/linux/man/1-okular/">okular</a></b>(1) that may be configured to &quot;watch&quot; the pdf file and re-load the display automatically when the file changes. <b><a href="/docs/linux/man/1-evince/">evince</a></b>(1) has a Reload button and <b><a href="/docs/linux/man/1-xpdf/">xpdf</a></b>(1) supports re-loading using the keystroke &quot;R&quot;, but re-loading is much less convenient with <b><a href="/docs/linux/man/1-acroread/">acroread</a></b>(1) and <b>gpdf</b>(1), which may have to be re-started.</p>
<p>Recent versions of some PDF viewers show the URIs of hyperlinks in a tooltip or in the status bar; this mechanism is used by some implementations of <b>prerex.sty</b>(7) to allow display of the coordinates of a box, mini, text-line, or arrow when the mouse hovers over it (while the coordinate grid is on and the relevant chart file is presumably being edited).</p>
<p>The <b>prerex</b> package at <b>http://www.ctan.org/tex-archive/graphics/prerex/</b> has source code for <b><a href="/docs/linux/man/1-vprerex/">vprerex</a></b>(1), a GUI front-end for <b>prerex</b> which is prerex-enabled.</p> <h2>BUGS</h2>
<p><b>prerex</b> analyzes chart files without using TeX; thus, macro calls are <i>not</i> expanded, and anything in the chart file before or after the (first) <b>\begin{chart} ... \end{chart}</b> environment is ignored (but preserved) by the editor. Lines that begin with &quot;%&quot; within the chart environment are preserved but other comments within the chart environment are <i>not</i> preserved and may interfere with command parsing.</p>
<p>From version 5.6, <b>prerex</b> no longer supports the latex -&gt; dvips -&gt; ps2pdf toolchain as an option.</p> <h2>AUTHOR</h2>
<p>R. D. Tennent (rdt@cs.queensu.ca)</p> <h2>DEPENDENCIES</h2>
<p><b>prerex</b> uses the <b><a href="/docs/linux/man/3-editline/">editline</a></b>(3) library if available and the GNU <b><a href="/docs/linux/man/3-readline/">readline</a></b>(3) and <b><a href="/docs/linux/man/3-history/">history</a></b>(3) libraries otherwise.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-acroread/">acroread</a></b>(1), <b><a href="/docs/linux/man/1-evince/">evince</a></b>(1), <b>gpdf</b>(1), <b>gsview</b>(1), <b><a href="/docs/linux/man/1-gv/">gv</a></b>(1), <b>kghostview</b>(1), <b>kpdf</b>(1), <b><a href="/docs/linux/man/1-okular/">okular</a></b>(1), <b><a href="/docs/linux/man/1-pdflatex/">pdflatex</a></b>(1), <b><a href="/docs/linux/man/5-prerex/">prerex</a></b>(5), <b>prerex.sty</b>(7), <b>previewer</b>(1), <b><a href="/docs/linux/man/1-vprerex/">vprerex</a></b>(1), <b><a href="/docs/linux/man/1-xpdf/">xpdf</a></b>(1).</p>
