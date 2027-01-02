---
title: "dicod(8)"
name: "dicod"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dicod/"
description: "dicod – GNU dictionary server"
---

<p>dicod – GNU dictionary server</p> <h2>SYNOPSIS</h2>
<p>dicod [-ETVfist] [-D SYMBOL[=VALUE]] [-I DIR] [-L DIR] [-x LEVEL-SPEC] [--config=FILE] [--config-help] [--debug=LEVEL-SPEC] [--define=SYMBOL[=VALUE]] [--foreground] [--include-dir=DIR] [--inetd] [--lib-dir=DIR] [--lint] [--no-preprocessor] [--no-transcript] [--preprocessor=PROG] [--single-process] [--source-info] [--stderr] [--syslog] [--trace-grammar] [--trace-lex] [--transcript]</p><p>dicod [OPTIONS] -r|--runtest MODULE [ARG...] [-- ARG...]</p><p>dicod -h</p><p>dicod --help</p><p>dicod --usage</p><p>dicod --version</p><h2>NOTE</h2>
<p>This manpage is a short description of GNU <b>dicod</b>. For a detailed discussion, including examples and usage recommendations, refer to the <b>GNU Dico Manual</b> available in texinfo format. If the <b>info</b> reader and <b>GNU Dico</b> documentation are properly installed on your system, the command</p>

<p><b>info dico</b></p>
<p>should give you access to the complete manual.</p>
<p>You can also view the manual using the info mode in <b><a href="/docs/linux/man/1-emacs/">emacs</a></b>(1), or find it in various formats online at</p>

<p><b>http://www.gnu.org.ua/software/dico/manual</b></p>
<p>If any discrepancies occur between this manpage and the <b>GNU Dico Manual</b>, the later shall be considered the authoritative source.</p> <h2>DESCRIPTION</h2>
<p><b>Dicod</b> is a dictionary server daemon. It implements the <b>DICT</b> protocol defined in <b>RFC 2229</b>.</p>
<p><b>Dicod</b> is a part of <b>GNU Dico</b>, a package that provides, apart from the server itself, a set of loadable modules and a command line client program <b>dico</b>(1).</p>
<p>Upon startup, the server reads its configuration file <b>/etc/dicod.conf</b>, loads and initializes the dictionary modules defined there and starts serving requests.</p>
<p>When started in <i>daemon mode</i> (which is the default), <b>dicod</b> listens for incoming connections on sockets requested in its configuration. When an incoming connection arrives, the server spawns a copy of itself dedicated for serving that particular connection. Unless configured otherwise, in this mode <b>dicod</b> detaches itself from the controlling terminal and operates in background.</p>
<p>In <b>inetd mode</b> the server listens on <b>DICT</b> requests on its standard input stream and sends replies to its standard output stream. As the name indicates, this mode is intended for use with <b><a href="/docs/linux/man/8-inetd/">inetd</a></b>(8) or a similar daemon.</p> <h2>OPTIONS</h2> <h3>Program Mode</h3>
<dl> 
<dt><b>-E</b></dt> 
<dd>Preprocess configuration file and exit. See the section <b>PREPROCESSOR</b> below.</dd> 
<dt><b>-i</b>, <b>--inetd</b></dt> 
<dd>Run in <i>inetd mode</i>.</dd> 
<dt><b>-t</b>, <b>--lint</b></dt> 
<dd>Check configuration file syntax and exit.</dd> 
<dt><b>-r</b>, <b>--runtest</b></dt> 
<dd>Run unit tests for module. The arguments that follow this option are collected into two arrays: arguments up to the <b>--</b> marker (or end of line, if it is not present) form the vector that is passed to the module's <b>dico_run_test</b> function. If the <b>--</b> marker is present, arguments that follow it are collected into a separate argument vector starting from slot 1, its 0th element is set to point to the module name and the resulting vector is passed to the <b>dico_init</b> function of the module. <p>When running unit tests, configuration file is ignored. The diagnostic messages are printed to the standard error output.</p> </dd>
</dl> <h3>Modifiers</h3>
<dl> 
<dt><b>--config=</b><i>FILE</i></dt> 
<dd>Read configuration from <i>FILE</i>, instead of <b>/etc/dicod.conf</b>.</dd> 
<dt><b>-f</b>, <b>--foreground</b></dt> 
<dd>Operate in foreground.</dd> 
<dt><b>-s</b>, <b>--single-process</b></dt> 
<dd>In <i>daemon mode</i>, process connections in the main process, without starting subprocesses for each connection. This means that the daemon is able to serve only one client at a time. This option is intended for debugging purposes only. Never use it in production environment.</dd> 
<dt><b>--stderr</b></dt> 
<dd>Output diagnostic to stderr. Useful only together with <b>--foreground</b>.</dd> 
<dt><b>--syslog</b></dt> 
<dd>After successful startup, output any diagnostic to syslog. This is the default.</dd>
</dl> <h3>Debugging</h3>
<dl> 
<dt><b>-T</b>, <b>--transcript</b></dt> 
<dd>Enable session transcripts. This instructs <b>dicod</b> to log all commands it receives and all responses it sends during the session. Transcript is logged via the default logging channel. If syslog is enabled, the <b>debug</b> priority is used.</dd> 
<dt><b>--no-transcript</b></dt> 
<dd>Disable session transcript.</dd> 
<dt><b>--source-info</b></dt> 
<dd>Include source line information in the debugging output.</dd> 
<dt><b>--trace-grammar</b></dt> 
<dd>Trace configuration file parser.</dd> 
<dt><b>--trace-lex</b></dt> 
<dd>Trace configuration file lexer.</dd> 
<dt><b>-x</b>, <b>--debug=</b><i>NUMBER</i></dt> 
<dd>Set debug verbosity level. The argument is an integer ranging from <b>0</b> (no debugging, default) to <b>100</b> (maximum debugging information).</dd>
</dl> <h3>Preprocessor Control</h3>
<dl> 
<dt><b>-D</b>, <b>--define=</b><i>SYMBOL</i>[<b>=</b><i>VALUE</i>]</dt> 
<dd>Define preprocessor symbol <i>SYMBOL</i>. Optional <i>VALUE</i> supplies the new symbol value. This option is passed to the preprocessor verbatim.</dd> 
<dt><b>-I</b>, <b>--include-dir=</b><i>DIR</i></dt> 
<dd>Add the directory <i>DIR</i> to the list of directories to be searched for preprocessor include files.</dd> 
<dt><b>--no-preprocessor</b></dt> 
<dd>Do not use external preprocessor.</dd> 
<dt><b>--preprocessor=</b><i>PROG</i></dt> 
<dd>Use <i>PROG</i> as a preprocessor for configuration file.</dd>
</dl> <h3>Additional information options</h3>
<dl> 
<dt><b>--config-help</b></dt> 
<dd>Show a summary of configuration file syntax and available statements.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print program version.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print a short summary of command line options.</dd> 
<dt><b>--usage</b></dt> 
<dd>Display a short usage message.</dd>
</dl> <h2>PREPROCESSOR</h2>
<p>Prior to parsing, <b>dicod</b> configuration file is preprocessed using <b><a href="/docs/linux/man/1-m4/">m4</a></b>(1). It is invoked with `-s' flag, instructing it to include line synchronization information in its output. This information is then used by the parser to display meaningful diagnostic.</p>
<p>The include path is set initially to the following two directories:</p>
<p><b>/usr/share/dico/2.12/include</b> <br/> <b>/usr/share/dico/include</b></p>
<p>It can be further modified using the <b>-I</b> (<b>--include-directory</b>) command line option.</p>
<p>If the file <b>pp-setup</b> is found in the include path, it is sourced before the configuration file. This can be used to provide macros and constants for the configuration.</p>
<p>The default <b>pp-setup</b> file changes the quote characters to <b>[</b> and <b>]</b>, and renames all <b>m4</b> built-in macros so they start with the prefix <b>m4_</b>. The latterr has the effect similar to that of <b>GNU m4 --prefix-builtin</b> option, but has an advantage that it works with other <b>m4</b> implementations as well.</p>
<p>Additional definitions can also be provided from the command line using the <b>-D</b> (<b>--define</b>) option.</p>
<p>To view preprocessed configuration, use the <b>-E</b> option. It prints the preprocessed text on the standard output.</p>
<p>To disable preprocessing, use the <b>--no-preprocessor</b> option.</p> <h2>SEE ALSO</h2>
<p><b>dicod.conf</b>(5), <b>dico</b>(1), <b>RFC 2229</b>.</p>
<p>Complete <b>GNU Dico</b> manual: run <b>info dico</b> or use <b><a href="/docs/linux/man/1-emacs/">emacs</a></b>(1) info mode to read it.</p>
<p>Online copies of <b>GNU Dico</b> documentation in various formats can be found at:</p>
<p> <br/> <b>http://www.gnu.org.ua/software/dico/manual</b></p> <h2>AUTHORS</h2>
<p>Sergey Poznyakoff</p> <h2>BUG REPORTS</h2>
<p>Report bugs to &lt;bug-dico@gnu.org.ua&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2008-2018 Sergey Poznyakoff <br/> License GPLv3+: GNU GPL version 3 or later &lt;http://gnu.org/licenses/gpl.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
