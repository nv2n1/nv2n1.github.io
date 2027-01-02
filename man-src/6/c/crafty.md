---
title: "crafty(6)"
name: "crafty"
section: "6"
letter: "c"
url: "/docs/linux/man/6-crafty/"
description: "crafty – chess engine"
---

<p>crafty – chess engine</p>

<p><b></b></p> <h2>SYNOPSIS</h2>
<pre><code>crafty [bookpath=&lt;directory&gt;] [logpath=&lt;directory&gt;]
[tbpath=&lt;directory-list&gt;]
</code></pre><h2>DESCRIPTION</h2>
<p><b>Crafty</b> is a chess &quot;engine&quot;. That is, the program concerns itself with playing chess and not with providing a graphic user interface. Thus <b>Crafty</b> is commonly invoked indirectly via <b>XBoard</b>, and current versions of these programs generally work very well together. Some noteworthy features of <b>Crafty</b> are:</p>
<ul> <li>Source code, provided, is unusually deserving of study. The author has sought to provide a starting point for others writing chess-playing programs, leading to clean and portable code. Another objective has been to maintain a state-of-the-art chess engine, with the result that some parts of the source code may be challenging to understand.</li> <li>Flexible and powerful command-line interface. About the only thing that can <i>not</i> be done within the CLI is changing various paths determining where <b>Crafty</b> reads and writes various files. This manual page focuses on explaining these paths.</li> <li>Easy graphic user interface via <b>xboard</b>(6).</li> <li>Informative log files. Writes &quot;game.nnn&quot; file storing current game in PGN format, and also writes &quot;log.nnn&quot; file recording what the engine was &quot;thinking&quot;.</li> <li>Intelligent opening play. <b>Crafty</b> learns from experience, and makes appropriate modifications to its opening book. The &quot;book&quot; command allows generation of an opening book (from PGN data), and customization of how it is used. The learning facilities synthesize several different approaches, and allow various ways for the user to customize and follow what is being learned. Additional commands allow easy creation of files to customize how <b>Crafty</b> plays the opening against humans and against other computer programs.</li> <li>Uses endgame tablebases. Precompiled tablebases in the appropriate format are freely downloadable from ftp://ftp.cis.uab.edu/hyatt/TB.</li> <li>Polished and powerful facilities for Internet play (for which the program continues to be extensively used). Note that the licencing forbids concealing Crafty under another name, or unauthorized entry of it in a tournament in which other computer programs have been invited to compete.</li> <li>Annotation. Generates either PGN or HTML files, in a manner made very flexible by choosing appropriate aptions to the &quot;annotate | annotateh&quot; command.</li>
</ul> <h2>OPTIONS</h2>
<p>In the command line arguments, &lt;<i>directory-spec</i>&gt; is a path to a directory, whereas &lt;<i>directory-list</i>&gt; is a non-empty sequence of paths to directories. For portability, several different characters are taken as path separators: the colon (:), the semicolon (;), and the comma (,).</p>

<p>There are actually four of these: <b>bookpath</b> is where Crafty seeks its opening books and writes learned knowledge; <b>logpath</b> is where Crafty normally writes a pair of files &quot;game.nnn&quot; and &quot;log.nnn&quot; for each game it plays; <b>rcpath</b> is where Crafty looks for a run control file to be read only; and <b>tbpath</b> is where Crafty looks for endgame tablebase files to be read only.</p>

<p>The four path specifications have a number of things in common: each has a default value set when <b>Crafty</b> is compiled, which can then be modified by the appropriate environment variable, and can then again be modified by an invocation argument, but can <i>not</i> be modified after the engine has been initialized (thus, in particular, it is not possible to modify the paths by editing a run control file). Possibly the best procedure is to avoid the invocation options, experiment with the environment variables, and then perhaps recompile the program with different defaults. Note that if the program is compiled &quot;out of the box&quot; then all four values default to &quot;./&quot; (the directory in which <b>Crafty</b> has been launched).</p>

<p>Crafty can be invoked with other arguments (such as &quot;xboard&quot; to indicate that Crafty is being invoked through <b>xboard</b>(6)) which would not usually be used directly. <br/>
</p>

 <h2>COMMANDS</h2>
<p><b>Crafty</b>'s extensive command-line interface is defined in &quot;option.c&quot;, discussed in &quot;crafty.doc&quot;, and briefly described by the command &quot;help&quot;.</p> <h2>FILES</h2> <h3>Run control</h3>
<p>Crafty tries to read a run control file <b>rcpath</b>/.craftyrc. (On a non-Unix system, &quot;.craftyrc&quot; changes to &quot;crafty.rc&quot;.) Such a file should contain a sequence of valid Crafty commands, terminated by the command &quot;exit&quot; to restore standard input to the keyboard. See <b>craftyrc</b>(5) for a skeletal example.</p> <h3>Logging</h3>
<p>When a game is played, Crafty normally writes &quot;<b>logpath</b>/game.&lt;nnn&gt;&quot; and &quot;<b>logpath</b>/log.&lt;nnn&gt;&quot;. Details of what is written are modifiable by the `log' command. Because $CRAFTY_LOG_DIR defaults to &quot;./&quot; (the directory in which Crafty is launched), trouble can occur if the program is launched in a directory to which it is unable to write. Note that the &quot;log.&lt;nnn&gt;&quot; file normally contains all output that would be visible if <b>Crafty</b> were run from the command line but is usually hidden when it is run from a GUI.</p> <h3>Opening books</h3>
<p>Crafty is designed to maintain its chess opening knowledge in a file &quot;book.bin&quot;, and to modify this file as it learns from its mistakes. Refer to the documentation for the &quot;book&quot; command for information on generating and customizing usage of &quot;book.bin&quot;.</p>
<p>Further, files &quot;books.bin&quot; and &quot;bookc.bin&quot; allow easy customization of Crafty's opening play (against humans and computer, respectively). See the documentation for the &quot;books&quot; command.</p>
<p>Finally, there are several files &quot;*.lrn&quot; for synopses of what Crafty has been learning. See the documentation for the &quot;learn&quot; command.</p> <h3>Endgame tablebases</h3>
<p>When normally configured, Crafty reads late endgame knowledge from &quot;*.emd&quot; files, which are distance-to-mate tablebases. See the documentation for the &quot;egtb&quot; command. <br/>
</p>

 <h2>ENVIRONMENT VARIABLES</h2> <h3>CRAFTY_BOOK_PATH</h3>
<p>If <b>$CRAFTY_BOOK_PATH</b> is set, it overrides the compiled value of <b>bookpath</b>, the path to directory containing &quot;book.bin&quot; and friends. Unless learning has been disabled, Crafty will be writing in this directory. <br/>
</p>

 <h3>CRAFTY_LOG_PATH</h3>
<p>If <b>$CRAFTY_LOG_PATH</b> is set, it overrides the compiled value of <b>logpath</b>, the path to directory for writing, but not reading, the log files.</p> <h3>CRAFTY_RC_PATH</h3>
<p>If <b>$CRAFTY_RC_PATH</b> is set, it overrides the compiled value of <b>rcpath</b>, the path to directory for reading, but not writing, a run control file (&quot;.craftyrc&quot; or &quot;crafty.rc&quot;).</p> <h3>CRAFTY_TB_PATH</h3>
<p>If <b>$CRAFTY_TB_PATH</b> is set, it overrides the compiled value of <b>tbpath</b>, the sequence of paths to directories for reading, but not writing, endgame tablebase files. <br/>
</p>

 <h2>SEE ALSO</h2>
<p><b>craftyrc</b>(5), <b>xboard</b>(6), /usr/share/doc/crafty</p> <h2>HISTORY</h2>
<p><b>Crafty</b> is the son of <b>Cray Blitz</b>, also written by Bob Hyatt. The subsequent history of <b>Crafty</b> is detailed in the source file &quot;main.c&quot;. Opening books appeared in version 1.9. log files in 1.11, endgame tablebases in 8.24, run control files in 9.22, and environment variables in 16.5.</p> <h2>BUGS</h2>
<p>In the interests of portability, <b>Crafty</b> deals with files in a simple manner, at the cost of robustness. Very long or incorrect paths may result in a &quot;segmentation fault&quot; when a file writing operation fails.</p>
<p>This manual page itself will probably always be flagrantly incomplete in that many essential, powerful, and interesting aspects of <b>Crafty</b> are not even mentioned.</p>

 <h2>AUTHOR</h2>
<p>Robert Hyatt (hyatt@cis.uab.edu).</p>
