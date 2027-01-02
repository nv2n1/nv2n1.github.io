---
title: "recoll(1)"
name: "recoll"
section: "1"
letter: "r"
url: "/docs/linux/man/1-recoll/"
description: "recoll – user interface for the Recoll full text search system"
---

<p>recoll – user interface for the Recoll full text search system</p> <h2>SYNOPSIS</h2>
<p>recoll [ -h ] [ -c &lt;configdir&gt; ] [ -L &lt;lang&gt; ] [ -w ] [ -W ] [ -o | -l | -f | -a ] [ -q &lt;query&gt; ]</p><p>recoll -t [ -h ] [ -c &lt;configdir&gt; ] [ -o | -l | -f | -a ] [ -q &lt;query&gt; ]</p><p>recoll [ -c &lt;configdir&gt; ] &lt;url&gt;</p><h2>DESCRIPTION</h2>
<p>In the first form, the <b>recoll</b> command will start the index query graphical user interface. On the first run, this will create the user configuration which can be customized before starting the index creation.</p>
<p>In the second form (with a <b>-t</b> option), <b>recoll</b> will behave like the <b>recollq</b> command. It will not start a GUI, but will run the query and output the results to the terminal (standard output). This will also be the case if <b>recoll</b> is called as <b>recollq</b> through a link. Additional options understood by the <b>recollq</b> command may be specified in this case. These can control the output format and the maximum number of results to be printed. Please refer to the command help obtained through the <b>-t -h</b> options, or to the <b>recollq</b> manual page for a full description. <b>-t</b> must be set separately, it can't be concatenated with other single-letter options.</p>
<p>The <b>-c</b> option specifies the configuration directory name, overriding the default or $RECOLL_CONFDIR.</p>
<p>With the <b>-w</b> option, the GUI starts minimized, which can be useful for starting it automatically with the desktop. <b>-W</b> is similar, but will only show a system tray icon. It can only be used if the system tray option is set in the preferences.</p>
<p>The <b>-q</b> option can be used to specify an initial query on the command line. This query will be interpreted by default as a query language string. If <b>-a</b> is specified, the query string will be interpreted as an <i>all words</i> simple search query. If <b>-o</b> is specified, the query string will be interpreted as an <i>any word</i> simple search query. If <b>-f</b> is specified, the query string will be interpreted as a <i>file name</i> simple search query. If <b>-l</b> is specified (or, by default, without any option), the query string will be interpreted as a <i>query language</i> simple search query.</p>
<p>In the third form, the <b>recoll</b> command can be used to start a native viewer for a document indexed by Recoll. It will understand a final URL fragment (separated by a '#' character) to indicate an <i>ipath</i> , the specifier for the part of the Recoll document access path which is internal to a container such as a mbox folder or a zip archive, and will, if needed, create a temporary file to let a normal system utility display the document. This form is mostly used for opening embedded documents from an external desktop search interface.</p> <h2>SEE ALSO</h2>
<p>recollindex(1) recollq(1) recoll.conf(5)</p>
