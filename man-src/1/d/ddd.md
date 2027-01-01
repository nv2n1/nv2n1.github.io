---

title: "ddd(1)"
name: "ddd"
section: "1"
letter: "d"
url: "/docs/linux/man/1-ddd/"
description: "ddd – The Data Display Debugger"
---

<p>ddd – The Data Display Debugger</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>ddd</b></dt> 
<dd>[<b>--help</b>] [<b>--gdb</b>] [<b>--dbx</b>] [<b>--ladebug</b>] [<b>--wdb</b>] [<b>--xdb</b>] [<b>--jdb</b>] [<b>--pydb</b>] [<b>--perl</b>] [<b>--debugger</b> <i>name</i>] [<b>--</b>[<b>r</b>]<b>host</b> [[<b></b><i>username</i><b>@</b>]<i>hostname</i>]] [<b>--trace</b>] [<b>--version</b>] [<b>--configuration</b>] [<b></b><i>options...</i>] [<b></b><i>prog</i>[<b></b><i>core</i>|<i>procID</i>]]</dd> 
<dt>but usually just</dt> 
 
<dt><b>ddd</b></dt> 
<dd><i>program</i></dd>
</dl><h2>DESCRIPTION</h2>
<p>DDD is a graphical front-end for GDB and other command-line debuggers. Using DDD, you can see what is going on “inside” another program while it executes—or what another program was doing at the moment it crashed.</p>
<p>DDD can do four main kinds of things (plus other things in support of these) to help you catch bugs in the act:</p>
<ul> <li>Start your program, specifying anything that might affect its behavior.</li> <li>Make your program stop on specified conditions.</li> <li>Examine what has happened, when your program has stopped.</li> <li>Change things in your program, so you can experiment with correcting the effects of one bug and go on to learn about another.</li>
</ul>
<p>“Classical” UNIX debuggers such as the GNU debugger (GDB) provide a command-line interface and a multitude of commands for these and other debugging purposes. DDD is a comfortable <i>graphical user interface</i> around an inferior GDB, DBX, Ladebug, XDB, JDB, Python debugger, or Perl debugger.</p>
<p>DDD is invoked with the shell command <b>ddd</b>. You can open a program to be debugged using `<b>File→Open Program</b>' (the `<b>Open Program</b>' item in the `<b>File</b>' menu. You can get online help at any time using the `<b>Help</b>' menu; for the first steps, try `<b>Help→What Now?</b>'. Quit DDD using `<b>File→Exit</b>'.</p>
<p>More information on DDD is contained in the DDD Manual. You can read the text-only version in DDD (via `<b>Help→DDD Reference</b>') or in Emacs (as Info file). Full-fledged HTML, PostScript, and PDF versions are available online via the DDD WWW page,</p>
<p> <br/> <b>http://www.gnu.org/software/ddd/</b></p>
 <h2>OPTIONS</h2>
<p>These are the most important options used when starting DDD. All options may be abbreviated, as long as they are unambiguous; single dashes may also be used. DDD also understands the usual X options such as `<b>-display</b>' or `<b>-geometry</b>'; see <b>X(1)</b> for details.</p>
<p>All arguments and options not handled by DDD are passed to the inferior debugger. To pass an option to the inferior debugger that conflicts with an X option, or with a DDD option listed here, use the `<b>--debugger</b>' option, below.</p>
<dl> 
<dt><b>--configuration</b></dt> 
<dd>Show the DDD configuration settings and exit.</dd> 
<dt><b>--dbx</b></dt> 
<dd>Run the DBX debugger as inferior debugger.</dd> 
<dt><b>--debugger <i>name</i></b></dt> 
<dd>Invoke the inferior debugger <i>name</i>. This is useful if you have several debugger versions around, or if the inferior debugger cannot be invoked as `<b>gdb</b>', `<b>dbx</b>', `<b>xdb</b>', `<b>jdb</b>', `<b>pydb</b>', or `<b>perl</b>' respectively. <br/> This option can also be used to pass options to the inferior debugger that would otherwise conflict with DDD options. For instance, to pass the option `<b>-d </b><i>directory</i>' to XDB, use: <p> <br/> <b>ddd --debugger &quot;xdb -d </b><i>directory</i><b>&quot;</b></p> <p>If you use the `<b>--debugger</b>' option, be sure that the type of inferior debugger is specified as well. That is, use one of the options `<b>--gdb</b>', `<b>--dbx</b>', `<b>--xdb</b>', `<b>--jdb</b>' `<b>--pydb</b>', or `<b>--perl</b>' (unless the default setting works fine).</p> </dd> 
<dt><b>--gdb</b></dt> 
<dd>Run the GDB debugger as inferior debugger.</dd> 
<dt><b>--help</b></dt> 
<dd>Give a list of frequently used options. Show options of the inferior debugger as well.</dd> 
<dt><b>--host [<i>username</i><b>@</b>]<i>hostname</i></b></dt> 
<dd>Invoke the inferior debugger directly on the remote host <i>hostname</i>. If <i>username</i> is given and the `<b>--login</b>' option is not used, use <i>username</i> as remote user name.</dd> 
<dt><b>--jdb</b></dt> 
<dd>Run JDB as inferior debugger.</dd> 
<dt><b>--ladebug</b></dt> 
<dd>Run Ladebug as inferior debugger.</dd> 
<dt><b>--perl</b></dt> 
<dd>Run Perl as inferior debugger.</dd> 
<dt><b>--pydb</b></dt> 
<dd>Run PYDB as inferior debugger.</dd> 
<dt><b>--rhost [<i>username</i><b>@</b>]<i>hostname</i></b></dt> 
<dd>Run the inferior debugger interactively on the remote host <i>hostname</i>. If <i>username</i> is given and the `<b>--login</b>' option is not used, use <i>username</i> as remote user name.</dd> 
<dt><b>--trace</b></dt> 
<dd>Show the interaction between DDD and the inferior debugger on standard error. This is useful for debugging DDD. If `<b>--trace</b>' is not specified, this information is written into `<b>$HOME/.ddd/log</b>', such that you can also do a post-mortem debugging.</dd> 
<dt><b>--version</b></dt> 
<dd>Show the DDD version and exit.</dd> 
<dt><b>--wdb</b></dt> 
<dd>Run the WDB debugger as inferior debugger.</dd> 
<dt><b>--xdb</b></dt> 
<dd>Run XDB as inferior debugger.</dd>
</dl>
<p>A full list of options, including important options of the inferior debugger, can be found in the DDD manual.</p> <h2>SEE ALSO</h2>
<p><b>X</b>(1), <b><a href="/docs/linux/man/1-gdb/">gdb</a></b>(1), <b>dbx</b>(1), <b>wdb</b>(1), <b>xdb</b>(1), <b><a href="/docs/linux/man/1-perldebug/">perldebug</a></b>(1)</p>
<p>`<b>ddd</b>' entry in <b>info</b>.</p>
<p>`<b>gdb</b>' entry in <b>info</b>.</p>
<p><i>Debugging with DDD: User's Guide and Reference Manual, by Andreas Zeller.</i></p>
<p><i>Using GDB: A Guide to the GNU Source-Level Debugger, by Richard M. Stallman and Roland H. Pesch.</i></p>
<p><i>Java Language Debugging, at <b>http://java.sun.com/</b> (and its mirrors) in</i> <b>/products/jdk/1.1/debugging/</b></p>
<p><i>The Python Language, at <b>http://www.python.org/</b> and its mirrors.</i></p>
<p><i>DDD—A Free Graphical Front-End for UNIX Debuggers, by Andreas Zeller and Dorothea Luetkehaus, Computer Science Report</i> 95-07, Technische Universitaet Braunschweig, 1995.</p>
<p><i>DDD – ein Debugger mit graphischer Datendarstellung, by Dorothea Luetkehaus, Diploma Thesis, Technische</i> Universitaet Braunschweig, 1994.</p>
<p>The DDD <i>FTP site,</i></p>
<p> <br/> <b>ftp://ftp.gnu.org/gnu/ddd</b></p>

<p>The DDD <i>WWW page,</i></p>
<p> <br/> <b>http://www.gnu.org/software/ddd/</b></p>

<p>The DDD <i>Mailing List,</i></p>
<p> <br/> <b>ddd@gnu.org</b></p>
<p>For more information on this list, send a mail to</p>
<p> <br/> <b>ddd-request@gnu.org</b> .</p>
 <h2>COPYRIGHT</h2>
<p>This manual page is Copyright © 2001 Universitaet Passau, Germany and © 2001-2004 Free Software Foundation, Inc.</p>
<p>Permission is granted to make and distribute verbatim copies of this manual page provided the copyright notice and this permission notice are preserved on all copies.</p>
<p>Permission is granted to copy and distribute modified versions of this manual page under the conditions for verbatim copying, provided that the entire resulting derived work is distributed under the terms of a permission notice identical to this one.</p>
<p>Permission is granted to copy and distribute translations of this manual page into another language, under the above conditions for modified versions, except that this permission notice may be included in translations approved by the Free Software Foundation instead of in the original English.</p>
