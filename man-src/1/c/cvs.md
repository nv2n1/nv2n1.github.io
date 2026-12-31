---

title: "cvs(1)"
name: "cvs"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cvs/"
description: "cvs – Concurrent Versions System"
---

<p>cvs – Concurrent Versions System</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>cvs</b> [ <i>cvs_options</i> ]</dt> 
<dd><i>cvs_command</i> [ <i>command_options</i> ] [ <i>command_args</i> ]</dd>
</dl><h2>NOTE</h2>
<p>This manual page is a summary of parts of the <b>cvs</b> documentation and automatically generated from an appendix of the CVS manual (the <i>Cederqvist</i>), which is also the target of all cross-references found in this manual page; please refer to the full CVS manual for more in-depth documentation of the Concurrent Versions System.</p>
<p>If you're reading this manual page as part of the MirBSD online (HTML) manual pages archive, follow the cvs(GNU) link to the CVS manual (the <i>Cederqvist</i>), and the cvsclient(GNU) link to the client/server protocol description, if needed.</p>
<p>If you installed <b>cvs</b> via the Debian or MirPorts Framework package management systems, <br/>
</p>
<p><b>/usr/mpkg/share/doc/cvs/cvs.pdf</b> (MirPorts Framework) or
<br/>
<b>/usr/share/doc/cvs/cvs.pdf</b> (Debian), respectively,</p><p>are versions of the Cederqvist rendered as full-size books, for printing and reading on screen.</p><p>If you have a Texinfo reader such as <b>info</b> installed (part of the base system on MirBSD; part of the <i>info</i> package on Debian), you can read the Cederqvist by entering: <br/>
</p>
<p><b>info</b> <i>cvs</i></p>
<p>Quick introduction to <b>info</b> so you aren't immediately lost:</p> <dl> 
<dt><i>arrow keys</i></dt> 
<dd>to move on the page</dd> 
<dt><i>Tab</i></dt> 
<dd>to move to the next hyperlink</dd> 
<dt><i>Return</i></dt> 
<dd>to activate the hyperlink under the cursor</dd> 
<dt><b>l</b><i> (lowercase ell)</i></dt> 
<dd>to go to the previously visited page</dd> 
<dt><i>Page Up/</i><b>b, </b><i>Page Down/Space</i></dt> 
<dd>to move by screen pages, including advancing to the previous (or next, respectively) section at the first (last) screen page</dd> 
<dt><b>p, n</b></dt> 
<dd>to go to the previous (next) page on the current navigation hierarchy level</dd> 
<dt><b>t</b></dt> 
<dd>to go to the &quot;Top&quot; page, i.e. the start of the document</dd> 
<dt><b>/</b><i>&lt;search-term&gt;Return</i></dt> 
<dd>to start a search from the current cursor position and jump to the first result</dd> 
<dt><b>/</b><i>Return</i></dt> 
<dd>to jump to the next result in an ongoing search</dd> 
<dt><b>q</b></dt> 
<dd>to exit the <b>info</b> viewer</dd>
</dl> <p>Other ways to read further documentation are described in the <i>SEE ALSO</i> section of this manual page.</p> <h2>CVS commands</h2> <h3>Guide to CVS commands</h3>
<p>This appendix describes the overall structure of <b>cvs</b> commands, and describes some commands in detail (others are described elsewhere; for a quick reference to <b>cvs</b> commands, see cvs(GNU) node 'Invoking CVS', and for an alphabetical list of all <b>cvs</b> commands, see cvs(GNU) node 'CVS command list').</p>
 <h2>Structure</h2> <h3>Overall structure of CVS commands</h3>
<p>The overall format of all <b>cvs</b> commands is:</p>

<dl> 
 
<dd>cvs [ cvs_options ] cvs_command [ command_options ] [ command_args ]</dd> 
 
 
 
<dd><b>cvs</b></dd> 
 
<dd>The name of the <b>cvs</b> program.  </dd> 
 
<dd><b>cvs_options</b></dd> 
 
<dd>Some options that affect all sub-commands of <b>cvs</b>. These are described below.  </dd> 
 
<dd><b>cvs_command</b></dd> 
 
<dd>One of several different sub-commands. Some of the commands have aliases that can be used instead; those aliases are noted in the reference manual for that command. There are only two situations where you may omit <b>cvs_command</b>: <b>cvs -H</b> elicits a list of available commands, and <b>cvs -v</b> displays version information on <b>cvs</b> itself.  </dd> 
 
<dd><b>command_options</b></dd> 
 
<dd>Options that are specific for the command.  </dd> 
 
<dd><b>command_args</b></dd> 
 
<dd>Arguments to the commands. <p>There is unfortunately some confusion between <b>cvs_options</b> and <b>command_options</b>. When given as a <b>cvs_option</b>, some options only affect some of the commands. When given as a <b>command_option</b> it may have a different meaning, and be accepted by more commands. In other words, do not take the above categorization too seriously. Look at the documentation instead.</p>  </dd>
</dl> <h2>Exit status</h2> <h3>CVS's exit status</h3>
<p><b>cvs</b> can indicate to the calling environment whether it succeeded or failed by setting its <i>exit status</i>. The exact way of testing the exit status will vary from one operating system to another. For example in a unix shell script the <b>$?</b> variable will be 0 if the last command returned a successful exit status, or greater than 0 if the exit status indicated failure.</p>
<p>If <b>cvs</b> is successful, it returns a successful status; if there is an error, it prints an error message and returns a failure status. The one exception to this is the <b>cvs diff</b> command. It will return a successful status if it found no differences, or a failure status if there were differences or if there was an error. Because this behavior provides no good way to detect errors, in the future it is possible that <b>cvs diff</b> will be changed to behave like the other <b>cvs</b> commands.</p>
 <h2>~/.cvsrc</h2> <h3>Default options and the ~/.cvsrc file</h3>
<p>There are some <b>command_options</b> that are used so often that you might have set up an alias or some other means to make sure you always specify that option. One example (the one that drove the implementation of the <b>.cvsrc</b> support, actually) is that many people find the default output of the <b>diff</b> command to be very hard to read, and that either context diffs or unidiffs are much easier to understand.</p>
<p>The <b>~/.cvsrc</b> file is a way that you can add default options to <b>cvs_commands</b> within cvs, instead of relying on aliases or other shell scripts.</p>
<p>The format of the <b>~/.cvsrc</b> file is simple. The file is searched for a line that begins with the same name as the <b>cvs_command</b> being executed. If a match is found, then the remainder of the line is split up (at whitespace characters) into separate options and added to the command arguments <i>before</i> any options from the command line.</p>
<p>If a command has two names (e.g., <b>checkout</b> and <b>co</b>), the official name, not necessarily the one used on the command line, will be used to match against the file. So if this is the contents of the user's <b>~/.cvsrc</b> file:</p>

<dl> 
 
<dd>log -N</dd> 
 
<dd>diff -uN</dd> 
 
<dd>rdiff -u</dd> 
 
<dd>update -Pd</dd> 
 
<dd>checkout -P</dd> 
 
<dd>release -d</dd> 
 
<dd>the command <b>cvs checkout foo</b> would have the <b>-P</b> option added to the arguments, as well as <b>cvs co foo</b>. <p>With the example file above, the output from <b>cvs</b> <b>diff foobar</b> will be in unidiff format. <b>cvs diff</b> <b>-c foobar</b> will provide context diffs, as usual. Getting &quot;old&quot; format diffs would be slightly more complicated, because <b>diff</b> doesn't have an option to specify use of the &quot;old&quot; format, so you would need <b>cvs -f diff foobar</b>.</p> <p>In place of the command name you can use <b>cvs</b> to specify global options (see cvs(GNU) node 'Global options'). For example the following line in <b>.cvsrc</b></p>   </dd> 
 
<dd>cvs -z6</dd> 
 
<dd>causes <b>cvs</b> to use compression level 6.  </dd>
</dl> <h2>Global options</h2>
<p>The available <b>cvs_options</b> (that are given to the left of <b>cvs_command</b>) are:</p>

<dl> 
 
<dd><b>--allow-root=</b><i>rootdir</i><b></b></dd> 
 
<dd>May be invoked multiple times to specify one legal <b>cvsroot</b> directory with each invocation. Also causes CVS to preparse the configuration file for each specified root, which can be useful when configuring write proxies, See cvs(GNU) node 'Password authentication server' &amp; cvs(GNU) node 'Write proxies'.  </dd> 
 
<dd><b>-a</b></dd> 
 
<dd>Authenticate all communication between the client and the server. Only has an effect on the <b>cvs</b> client. As of this writing, this is only implemented when using a GSSAPI connection (see cvs(GNU) node 'GSSAPI authenticated'). Authentication prevents certain sorts of attacks involving hijacking the active <b>tcp</b> connection. Enabling authentication does not enable encryption.  </dd> 
 
<dd><b>-b </b><i>bindir</i><b></b></dd> 
 
<dd>In <b>cvs</b> 1.9.18 and older, this specified that <b>rcs</b> programs are in the <i>bindir</i> directory. Current versions of <b>cvs</b> do not run <b>rcs</b> programs; for compatibility this option is accepted, but it does nothing.  </dd> 
 
<dd><b>-T </b><i>tempdir</i><b></b></dd> 
 
<dd>Use <i>tempdir</i> as the directory where temporary files are located. <p>The <b>cvs</b> client and server store temporary files in a temporary directory. The path to this temporary directory is set via, in order of precedence:</p>  </dd>
</dl>
<ul> <li>The argument to the global <b>-T</b> option.  </li> <li>The value set for <b>TmpDir</b> in the config file (server only - see cvs(GNU) node 'config').  </li> <li>The contents of the <b>$TMPDIR</b> environment variable (<b>%TMPDIR%</b> on Windows - see cvs(GNU) node 'Environment variables').  </li> <li>/tmp  <p>Temporary directories should always be specified as an absolute pathname. When running a CVS client, <b>-T</b> affects only the local process; specifying <b>-T</b> for the client has no effect on the server and vice versa.</p>  </li>
</ul>
<dl> 
 
<dd><b>-d </b><i>cvs_root_directory</i><b></b></dd> 
 
<dd>Use <i>cvs_root_directory</i> as the root directory pathname of the repository. Overrides the setting of the <b>$CVSROOT</b> environment variable. See cvs(GNU) node 'Repository'.  </dd> 
 
<dd><b>-e </b><i>editor</i><b></b></dd> 
 
<dd>Use <i>editor</i> to enter revision log information. Overrides the setting of the <b>$CVSEDITOR</b> and <b>$EDITOR</b> environment variables. For more information, see cvs(GNU) node 'Committing your changes'.  </dd> 
 
<dd><b>-f</b></dd> 
 
<dd>Do not read the <b>~/.cvsrc</b> file. This option is most often used because of the non-orthogonality of the <b>cvs</b> option set. For example, the <b>cvs log</b> option <b>-N</b> (turn off display of tag names) does not have a corresponding option to turn the display on. So if you have <b>-N</b> in the <b>~/.cvsrc</b> entry for <b>log</b>, you may need to use <b>-f</b> to show the tag names.  </dd> 
 
<dd><b>-g</b></dd> 
 
<dd>Forges group-writable permissions on files in the working copy. This option is typically used when you have multiple users sharing a single checked out source tree, allowing them to operate their shells with a less dangerous umask at the expense of <b>cvs</b> security. To use this feature, create a directory to hold the checked-out source tree, set it to a private group, and set up the directory such that files created under it inherit the gid of the directory. On BSD systems, this occurs automatically. On SYSV systems and GNU/Linux, the sgid bit must be set on the directory for this. The users who are to share the checked out tree must be placed in that group which owns the directory. <p>Note that the sharing of a single checked-out source tree is very different from giving several users access to a common <b>cvs</b> repository. Access to a common <b>cvs</b> repository already maintains shared group-write permissions and does not require this option.</p> <p>Due to the security implications, setting this option globally in your <b>.cvsrc</b> file is strongly discouraged; if you must, ensure all source checkouts are &quot;firewalled&quot; within a private group or a private mode 0700 directory.</p> <p>This option is a MidnightBSD extension merged into Debian and MirBSD <b>cvs</b>.</p>  </dd> 
 
<dd><b>-H</b></dd> 
 
 
 
<dd><b>--help</b></dd> 
 
<dd>Display usage information about the specified <b>cvs_command</b> (but do not actually execute the command). If you don't specify a command name, <b>cvs -H</b> displays overall help for <b>cvs</b>, including a list of other help options.  </dd> 
 
<dd><b>-R</b></dd> 
 
<dd>Turns on read-only repository mode. This allows one to check out from a read-only repository, such as within an anoncvs server, or from a <b>cd-rom</b> repository. <p>Same effect as if the <b>CVSREADONLYFS</b> environment variable is set. Using <b>-R</b> can also considerably speed up checkouts over NFS.</p>  </dd> 
 
<dd><b>-n</b></dd> 
 
<dd>Do not change any files. Attempt to execute the <b>cvs_command</b>, but only to issue reports; do not remove, update, or merge any existing files, or create any new files. <p>Note that <b>cvs</b> will not necessarily produce exactly the same output as without <b>-n</b>. In some cases the output will be the same, but in other cases <b>cvs</b> will skip some of the processing that would have been required to produce the exact same output.</p>  </dd> 
 
<dd><b>-Q</b></dd> 
 
<dd>Cause the command to be really quiet; the command will only generate output for serious problems.  </dd> 
 
<dd><b>-q</b></dd> 
 
<dd>Cause the command to be somewhat quiet; informational messages, such as reports of recursion through subdirectories, are suppressed.  </dd> 
 
<dd><b>-r</b></dd> 
 
<dd>Make new working files read-only. Same effect as if the <b>$CVSREAD</b> environment variable is set (see cvs(GNU) node 'Environment variables'). The default is to make working files writable, unless watches are on (see cvs(GNU) node 'Watches').  </dd> 
 
<dd><b>-s </b><i>variable</i><b>=</b><i>value</i><b></b></dd> 
 
<dd>Set a user variable (see cvs(GNU) node 'Variables').  </dd> 
 
<dd><b>-t</b></dd> 
 
<dd>Trace program execution; display messages showing the steps of <b>cvs</b> activity. Particularly useful with <b>-n</b> to explore the potential impact of an unfamiliar command.  </dd> 
 
<dd><b>-v</b></dd> 
 
 
 
<dd><b>--version</b></dd> 
 
<dd>Display version and copyright information for <b>cvs</b>.  </dd> 
 
<dd><b>-w</b></dd> 
 
<dd>Make new working files read-write. Overrides the setting of the <b>$CVSREAD</b> environment variable. Files are created read-write by default, unless <b>$CVSREAD</b> is set or <b>-r</b> is given.  </dd> 
 
<dd><b>-x</b></dd> 
 
<dd>Encrypt all communication between the client and the server. Only has an effect on the <b>cvs</b> client. As of this writing, this is only implemented when using a GSSAPI connection (see cvs(GNU) node 'GSSAPI authenticated') or a Kerberos connection (see cvs(GNU) node 'Kerberos authenticated'). Enabling encryption implies that message traffic is also authenticated. Encryption support is not available by default; it must be enabled using a special configure option, <b>--enable-encryption</b>, when you build <b>cvs</b>.  </dd> 
 
<dd><b>-z </b><i>level</i><b></b></dd> 
 
<dd>Request compression <i>level</i> for network traffic. <b>cvs</b> interprets <i>level</i> identically to the <b>gzip</b> program. Valid levels are 1 (high speed, low compression) to 9 (low speed, high compression), or 0 to disable compression (the default). Data sent to the server will be compressed at the requested level and the client will request the server use the same compression level for data returned. The server will use the closest level allowed by the server administrator to compress returned data. This option only has an effect when passed to the <b>cvs</b> client.  </dd>
</dl> <h2>Common options</h2> <h3>Common command options</h3>
<p>This section describes the <b>command_options</b> that are available across several <b>cvs</b> commands. These options are always given to the right of <b>cvs_command</b>. Not all commands support all of these options; each option is only supported for commands where it makes sense. However, when a command has one of these options you can almost always count on the same behavior of the option as in other commands. (Other command options, which are listed with the individual commands, may have different behavior from one <b>cvs</b> command to the other).</p>
<p><i>Note: the </i><b>history</b><i> command is an exception; it supports</i> <i>many options that conflict even with these standard options.</i></p>

<dl> 
 
<dd><b>-D </b><i>date_spec</i><b></b></dd> 
 
<dd>Use the most recent revision no later than <i>date_spec</i>. <i>date_spec</i> is a single argument, a date description specifying a date in the past. <p>The specification is <i>sticky</i> when you use it to make a private copy of a source file; that is, when you get a working file using <b>-D</b>, <b>cvs</b> records the date you specified, so that further updates in the same directory will use the same date (for more information on sticky tags/dates, see cvs(GNU) node 'Sticky tags').</p> <p><b>-D</b> is available with the <b>annotate</b>, <b>checkout</b>, <b>diff</b>, <b>export</b>, <b>history</b>, <b>ls</b>, <b>rdiff</b>, <b>rls</b>, <b>rtag</b>, <b>tag</b>, and <b>update</b> commands. (The <b>history</b> command uses this option in a slightly different way; see cvs(GNU) node 'history options').</p> <p>For a complete description of the date formats accepted by <b>cvs</b>, see cvs(GNU) node 'Date input formats'.</p> <p>Remember to quote the argument to the <b>-D</b> flag so that your shell doesn't interpret spaces as argument separators. A command using the <b>-D</b> flag can look like this:</p>   </dd> 
 
<dd>$ cvs diff -D &quot;1 hour ago&quot; cvs.texinfo</dd> 
 
 
 
<dd><b>-f</b></dd> 
 
<dd>When you specify a particular date or tag to <b>cvs</b> commands, they normally ignore files that do not contain the tag (or did not exist prior to the date) that you specified. Use the <b>-f</b> option if you want files retrieved even when there is no match for the tag or date. (The most recent revision of the file will be used). <p>Note that even with <b>-f</b>, a tag that you specify must exist (that is, in some file, not necessary in every file). This is so that <b>cvs</b> will continue to give an error if you mistype a tag name.</p> <p><b>-f</b> is available with these commands: <b>annotate</b>, <b>checkout</b>, <b>export</b>, <b>rdiff</b>, <b>rtag</b>, and <b>update</b>.</p> <p><i>WARNING: The </i><b>commit</b><i> and </i><b>remove</b><i></i> <i>commands also have a</i> <i></i><b>-f</b><i> option, but it has a different behavior for</i> <i>those commands. See cvs(GNU) node 'commit options', and</i> <i>cvs(GNU) node 'Removing files'.</i></p>  </dd> 
 
<dd><b>-k </b><i>kflag</i><b></b></dd> 
 
<dd>Override the default processing of RCS keywords other than <b>-kb</b>. See cvs(GNU) node 'Keyword substitution', for the meaning of <i>kflag</i>. Used with the <b>checkout</b> and <b>update</b> commands, your <i>kflag</i> specification is <i>sticky</i>; that is, when you use this option with a <b>checkout</b> or <b>update</b> command, <b>cvs</b> associates your selected <i>kflag</i> with any files it operates on, and continues to use that <i>kflag</i> with future commands on the same files until you specify otherwise. <p>The <b>-k</b> option is available with the <b>add</b>, <b>checkout</b>, <b>diff</b>, <b>export</b>, <b>import</b>, <b>rdiff</b>, and <b>update</b> commands.</p> <p><i>WARNING: Prior to CVS version 1.12.2, the </i><b>-k</b><i> flag</i> <i>overrode the </i><b>-kb</b><i> indication for a binary file. This could</i> <i>sometimes corrupt binary files. See cvs(GNU) node 'Merging and keywords', for</i> <i>more.</i></p>  </dd> 
 
<dd><b>-l</b></dd> 
 
<dd>Local; run only in current working directory, rather than recursing through subdirectories. <p>Available with the following commands: <b>annotate</b>, <b>checkout</b>, <b>commit</b>, <b>diff</b>, <b>edit</b>, <b>editors</b>, <b>export</b>, <b>log</b>, <b>rdiff</b>, <b>remove</b>, <b>rtag</b>, <b>status</b>, <b>tag</b>, <b>unedit</b>, <b>update</b>, <b>watch</b>, and <b>watchers</b>.</p>  </dd> 
 
<dd><b>-m </b><i>message</i><b></b></dd> 
 
<dd>Use <i>message</i> as log information, instead of invoking an editor. <p>Available with the following commands: <b>add</b>, <b>commit</b> and <b>import</b>.</p>  </dd> 
 
<dd><b>-n</b></dd> 
 
<dd>Do not run any tag program. (A program can be specified to run in the modules database (see cvs(GNU) node 'modules'); this option bypasses it). <p><i>Note: this is not the same as the </i><b>cvs -n</b><i></i> <i>program option, which you can specify to the left of a cvs command!</i></p> <p>Available with the <b>checkout</b>, <b>commit</b>, <b>export</b>, and <b>rtag</b> commands.</p>  </dd> 
 
<dd><b>-P</b></dd> 
 
<dd>Prune empty directories. See cvs(GNU) node 'Removing directories'.  </dd> 
 
<dd><b>-p</b></dd> 
 
<dd>Pipe the files retrieved from the repository to standard output, rather than writing them in the current directory. Available with the <b>checkout</b> and <b>update</b> commands.  </dd> 
 
<dd><b>-R</b></dd> 
 
<dd>Process directories recursively. This is the default for all <b>cvs</b> commands, with the exception of <b>ls</b> &amp; <b>rls</b>. <p>Available with the following commands: <b>annotate</b>, <b>checkout</b>, <b>commit</b>, <b>diff</b>, <b>edit</b>, <b>editors</b>, <b>export</b>, <b>ls</b>, <b>rdiff</b>, <b>remove</b>, <b>rls</b>, <b>rtag</b>, <b>status</b>, <b>tag</b>, <b>unedit</b>, <b>update</b>, <b>watch</b>, and <b>watchers</b>.</p>  </dd> 
 
<dd><b>-r </b><i>tag</i><b></b></dd> 
 
 
 
<dd><b>-r </b><i>tag</i><b>[:</b><i>date</i><b>]</b></dd> 
 
<dd>Use the revision specified by the <i>tag</i> argument (and the <i>date</i> argument for the commands which accept it) instead of the default <i>head</i> revision. As well as arbitrary tags defined with the <b>tag</b> or <b>rtag</b> command, two special tags are always available: <b>HEAD</b> refers to the most recent version available in the repository (also known as the tip of the <b>MAIN</b> branch, also known as trunk; the name of a branch refers to its tip; this version of <b>cvs</b> introduces <b>.bhead</b>, but only for the <b>diff</b> command, for the same), and <b>BASE</b> refers to the revision you last checked out into the current working directory. <p>The tag specification is sticky when you use this with <b>checkout</b> or <b>update</b> to make your own copy of a file: <b>cvs</b> remembers the tag and continues to use it on future update commands, until you specify otherwise (for more information on sticky tags/dates, see cvs(GNU) node 'Sticky tags').</p> <p>The tag can be either a symbolic or numeric tag, as described in cvs(GNU) node 'Tags', or the name of a branch, as described in cvs(GNU) node 'Branching and merging'. When <i>tag</i> is the name of a branch, some commands accept the optional <i>date</i> argument to specify the revision as of the given date on the branch. When a command expects a specific revision, the name of a branch is interpreted as the most recent revision on that branch.</p> <p>As a Debian and MirBSD <b>cvs</b> extension, specifying <b>BASE</b> as the <i>date</i> portion of the argument yields the <i>base revision</i> of the branch specified by the <i>tag</i> portion of the argument, i.e. the revision on the parent branch the <i>tag</i> branch split off, or, where both branches were the same. This option has not received very much testing, beware!</p> <p>Specifying the <b>-q</b> global option along with the <b>-r</b> command option is often useful, to suppress the warning messages when the <b>rcs</b> file does not contain the specified tag.</p> <p><i>Note: this is not the same as the overall </i><b>cvs -r</b><i> option,</i> <i>which you can specify to the left of a </i><b>cvs</b><i> command!</i></p> <p><b>-r </b><i>tag</i><b></b> is available with the <b>commit</b> and <b>history</b> commands.</p> <p><b>-r </b><i>tag</i><b>[:</b><i>date</i><b>]</b> is available with the <b>annotate</b>, <b>checkout</b>, <b>diff</b>, <b>export</b>, <b>rdiff</b>, <b>rtag</b>, and <b>update</b> commands.</p>  </dd> 
 
<dd><b>-W</b></dd> 
 
<dd>Specify file names that should be filtered. You can use this option repeatedly. The spec can be a file name pattern of the same type that you can specify in the <b>.cvswrappers</b> file. Available with the following commands: <b>import</b>, and <b>update</b>.   </dd>
</dl> <h2>admin</h2> <h3>Administration front-end for RCS</h3>
<ul> <li>Requires: repository, working directory.</li> <li>Changes: repository.</li> <li>Synonym: rcs <p>This is the <b>cvs</b> interface to assorted administrative facilities. Some of them have questionable usefulness for <b>cvs</b> but exist for historical purposes. Some of the questionable options are likely to disappear in the future. This command <i>does</i> work recursively, so extreme care should be used.</p> <p>On unix, if there is a group named <b>cvsadmin</b>, only members of that group can run <b>cvs admin</b> commands, except for those specified using the <b>UserAdminOptions</b> configuration option in the <b>CVSROOT/config</b> file. Options specified using <b>UserAdminOptions</b> can be run by any user. See cvs(GNU) node 'config' for more on <b>UserAdminOptions</b>.</p> <p>The <b>cvsadmin</b> group should exist on the server, or any system running the non-client/server <b>cvs</b>. To disallow <b>cvs admin</b> for all users, create a group with no users in it. On NT, the <b>cvsadmin</b> feature does not exist and all users can run <b>cvs admin</b>.</p>  </li>
</ul> <h2>admin options</h2>
<p>Some of these options have questionable usefulness for <b>cvs</b> but exist for historical purposes. Some even make it impossible to use <b>cvs</b> until you undo the effect!</p>

<dl> 
 
<dd><b>-A</b><i>oldfile</i><b></b></dd> 
 
<dd>Might not work together with <b>cvs</b>. Append the access list of <i>oldfile</i> to the access list of the <b>rcs</b> file.  </dd> 
 
<dd><b>-a</b><i>logins</i><b></b></dd> 
 
<dd>Might not work together with <b>cvs</b>. Append the login names appearing in the comma-separated list <i>logins</i> to the access list of the <b>rcs</b> file.  </dd> 
 
<dd><b>-b[</b><i>rev</i><b>]</b></dd> 
 
<dd>Set the default branch to <i>rev</i>. In <b>cvs</b>, you normally do not manipulate default branches; sticky tags (see cvs(GNU) node 'Sticky tags') are a better way to decide which branch you want to work on. There is one reason to run <b>cvs admin -b</b>: to revert to the vendor's version when using vendor branches (see cvs(GNU) node 'Reverting local changes'). There can be no space between <b>-b</b> and its argument.  </dd> 
 
<dd><b>-c</b><i>string</i><b></b></dd> 
 
<dd>Sets the comment leader to <i>string</i>. The comment leader is not used by current versions of <b>cvs</b> or <b>rcs</b> 5.7. Therefore, you can almost surely not worry about it. See cvs(GNU) node 'Keyword substitution'.  </dd> 
 
<dd><b>-e[</b><i>logins</i><b>]</b></dd> 
 
<dd>Might not work together with <b>cvs</b>. Erase the login names appearing in the comma-separated list <i>logins</i> from the access list of the RCS file. If <i>logins</i> is omitted, erase the entire access list. There can be no space between <b>-e</b> and its argument.  </dd> 
 
<dd><b>-I</b></dd> 
 
<dd>Run interactively, even if the standard input is not a terminal. This option does not work with the client/server <b>cvs</b> and is likely to disappear in a future release of <b>cvs</b>.  </dd> 
 
<dd><b>-i</b></dd> 
 
<dd>Useless with <b>cvs</b>. This creates and initialises a new <b>rcs</b> file, without depositing a revision. With <b>cvs</b>, add files with the <b>cvs add</b> command (see cvs(GNU) node 'Adding files').  </dd> 
 
<dd><b>-k</b><i>subst</i><b></b></dd> 
 
<dd>Set the default keyword substitution to <i>subst</i>. See cvs(GNU) node 'Keyword substitution'. Giving an explicit <b>-k</b> option to <b>cvs update</b>, <b>cvs export</b>, or <b>cvs</b> <b>checkout</b> overrides this default.  </dd> 
 
<dd><b>-l[</b><i>rev</i><b>]</b></dd> 
 
<dd>Lock the revision with number <i>rev</i>. If a branch is given, lock the latest revision on that branch. If <i>rev</i> is omitted, lock the latest revision on the default branch. There can be no space between <b>-l</b> and its argument. <p>This can be used in conjunction with the <b>rcslock.pl</b> script in the <b>contrib</b> directory of the <b>cvs</b> source distribution to provide reserved checkouts (where only one user can be editing a given file at a time). See the comments in that file for details (and see the <b>README</b> file in that directory for disclaimers about the unsupported nature of contrib). According to comments in that file, locking must set to strict (which is the default).</p>  </dd> 
 
<dd><b>-L</b></dd> 
 
<dd>Set locking to strict. Strict locking means that the owner of an RCS file is not exempt from locking for checkin. For use with <b>cvs</b>, strict locking must be set; see the discussion under the <b>-l</b> option above.  </dd> 
 
<dd><b>-m</b><i>rev</i><b>:</b><i>msg</i><b></b></dd> 
 
<dd>Replace the log message of revision <i>rev</i> with <i>msg</i>.  </dd> 
 
<dd><b>-N</b><i>name</i><b>[:[</b><i>rev</i><b>]]</b></dd> 
 
<dd>Act like <b>-n</b>, except override any previous assignment of <i>name</i>. For use with magic branches, see cvs(GNU) node 'Magic branch numbers'.  </dd> 
 
<dd><b>-n</b><i>name</i><b>[:[</b><i>rev</i><b>]]</b></dd> 
 
<dd>Associate the symbolic name <i>name</i> with the branch or revision <i>rev</i>. It is normally better to use <b>cvs tag</b> or <b>cvs rtag</b> instead. Delete the symbolic name if both <b>:</b> and <i>rev</i> are omitted; otherwise, print an error message if <i>name</i> is already associated with another number. If <i>rev</i> is symbolic, it is expanded before association. A <i>rev</i> consisting of a branch number followed by a <b>.</b> stands for the current latest revision in the branch. A <b>:</b> with an empty <i>rev</i> stands for the current latest revision on the default branch, normally the trunk. For example, <b>cvs admin -n</b><i>name</i><b>:</b> associates <i>name</i> with the current latest revision of all the RCS files; this contrasts with <b>cvs admin -n</b><i>name</i><b>:$</b> which associates <i>name</i> with the revision numbers extracted from keyword strings in the corresponding working files.  </dd> 
 
<dd><b>-o</b><i>range</i><b></b></dd> 
 
<dd>Deletes (<i>outdates</i>) the revisions given by <i>range</i>. <p>Note that this command can be quite dangerous unless you know <i>exactly</i> what you are doing (for example see the warnings below about how the <i>rev1</i>:<i>rev2</i> syntax is confusing).</p> <p>If you are short on disc this option might help you. But think twice before using it—there is no way short of restoring the latest backup to undo this command! If you delete different revisions than you planned, either due to carelessness or (heaven forbid) a <b>cvs</b> bug, there is no opportunity to correct the error before the revisions are deleted. It probably would be a good idea to experiment on a copy of the repository first.</p> <p>Specify <i>range</i> in one of the following ways:</p>  </dd> 
 
<dd><b></b><i>rev1</i><b>::</b><i>rev2</i><b></b></dd> 
 
<dd>Collapse all revisions between rev1 and rev2, so that <b>cvs</b> only stores the differences associated with going from rev1 to rev2, not intermediate steps. For example, after <b>-o 1.3::1.5</b> one can retrieve revision 1.3, revision 1.5, or the differences to get from 1.3 to 1.5, but not the revision 1.4, or the differences between 1.3 and 1.4. Other examples: <b>-o 1.3::1.4</b> and <b>-o 1.3::1.3</b> have no effect, because there are no intermediate revisions to remove.  </dd> 
 
<dd><b>::</b><i>rev</i><b></b></dd> 
 
<dd>Collapse revisions between the beginning of the branch containing <i>rev</i> and <i>rev</i> itself. The branchpoint and <i>rev</i> are left intact. For example, <b>-o ::1.3.2.6</b> deletes revision 1.3.2.1, revision 1.3.2.5, and everything in between, but leaves 1.3 and 1.3.2.6 intact.  </dd> 
 
<dd><b></b><i>rev</i><b>::</b></dd> 
 
<dd>Collapse revisions between <i>rev</i> and the end of the branch containing <i>rev</i>. Revision <i>rev</i> is left intact but the head revision is deleted.  </dd> 
 
<dd><b></b><i>rev</i><b></b></dd> 
 
<dd>Delete the revision <i>rev</i>. For example, <b>-o</b> <b>1.3</b> is equivalent to <b>-o 1.2::1.4</b>.  </dd> 
 
<dd><b></b><i>rev1</i><b>:</b><i>rev2</i><b></b></dd> 
 
<dd>Delete the revisions from <i>rev1</i> to <i>rev2</i>, inclusive, on the same branch. One will not be able to retrieve <i>rev1</i> or <i>rev2</i> or any of the revisions in between. For example, the command <b>cvs admin -oR_1_01:R_1_02 .</b> is rarely useful. It means to delete revisions up to, and including, the tag R_1_02. But beware! If there are files that have not changed between R_1_02 and R_1_03 the file will have <i>the same</i> numerical revision number assigned to the tags R_1_02 and R_1_03. So not only will it be impossible to retrieve R_1_02; R_1_03 will also have to be restored from the tapes! In most cases you want to specify <i>rev1</i>::<i>rev2</i> instead.  </dd> 
 
<dd><b>:</b><i>rev</i><b></b></dd> 
 
<dd>Delete revisions from the beginning of the branch containing <i>rev</i> up to and including <i>rev</i>.  </dd> 
 
<dd><b></b><i>rev</i><b>:</b></dd> 
 
<dd>Delete revisions from revision <i>rev</i>, including <i>rev</i> itself, to the end of the branch containing <i>rev</i>. <p>None of the revisions to be deleted may have branches or locks.</p> <p>If any of the revisions to be deleted have symbolic names, and one specifies one of the <b>::</b> syntaxes, then <b>cvs</b> will give an error and not delete any revisions. If you really want to delete both the symbolic names and the revisions, first delete the symbolic names with <b>cvs tag -d</b>, then run <b>cvs admin -o</b>. If one specifies the non-<b>::</b> syntaxes, then <b>cvs</b> will delete the revisions but leave the symbolic names pointing to nonexistent revisions. This behavior is preserved for compatibility with previous versions of <b>cvs</b>, but because it isn't very useful, in the future it may change to be like the <b>::</b> case.</p> <p>Due to the way <b>cvs</b> handles branches <i>rev</i> cannot be specified symbolically if it is a branch. See cvs(GNU) node 'Magic branch numbers', for an explanation.</p> <p>Make sure that no-one has checked out a copy of the revision you outdate. Strange things will happen if he starts to edit it and tries to check it back in. For this reason, this option is not a good way to take back a bogus commit; commit a new revision undoing the bogus change instead (see cvs(GNU) node 'Merging two revisions').</p>  </dd> 
 
<dd><b>-q</b></dd> 
 
<dd>Run quietly; do not print diagnostics.  </dd> 
 
<dd><b>-s</b><i>state</i><b>[:</b><i>rev</i><b>]</b></dd> 
 
<dd>Useful with <b>cvs</b>. Set the state attribute of the revision <i>rev</i> to <i>state</i>. If <i>rev</i> is a branch number, assume the latest revision on that branch. If <i>rev</i> is omitted, assume the latest revision on the default branch. Any identifier is acceptable for <i>state</i>. A useful set of states is <b>Exp</b> (for experimental), <b>Stab</b> (for stable), and <b>Rel</b> (for released). By default, the state of a new revision is set to <b>Exp</b> when it is created. The state is visible in the output from <i>cvs log</i> (see cvs(GNU) node 'log'), and in the <b>$</b><b>Log$</b> and <b>$</b><b>State$</b> keywords (see cvs(GNU) node 'Keyword substitution'). Note that <b>cvs</b> uses the <b>dead</b> state for its own purposes (see cvs(GNU) node 'Attic'); to take a file to or from the <b>dead</b> state use commands like <b>cvs remove</b> and <b>cvs add</b> (see cvs(GNU) node 'Adding and removing'), not <b>cvs admin -s</b>.  </dd> 
 
<dd><b>-t[</b><i>file</i><b>]</b></dd> 
 
<dd>Useful with <b>cvs</b>. Write descriptive text from the contents of the named <i>file</i> into the RCS file, deleting the existing text. The <i>file</i> pathname may not begin with <b>-</b>. The descriptive text can be seen in the output from <b>cvs log</b> (see cvs(GNU) node 'log'). There can be no space between <b>-t</b> and its argument. <p>If <i>file</i> is omitted, obtain the text from standard input, terminated by end-of-file or by a line containing <b>.</b> by itself. Prompt for the text if interaction is possible; see <b>-I</b>.</p>  </dd> 
 
<dd><b>-t-</b><i>string</i><b></b></dd> 
 
<dd>Similar to <b>-t</b><i>file</i><b></b>. Write descriptive text from the <i>string</i> into the <b>rcs</b> file, deleting the existing text. There can be no space between <b>-t</b> and its argument.  </dd> 
 
<dd><b>-U</b></dd> 
 
<dd>Set locking to non-strict. Non-strict locking means that the owner of a file need not lock a revision for checkin. For use with <b>cvs</b>, strict locking must be set; see the discussion under the <b>-l</b> option above.  </dd> 
 
<dd><b>-u[</b><i>rev</i><b>]</b></dd> 
 
<dd>See the option <b>-l</b> above, for a discussion of using this option with <b>cvs</b>. Unlock the revision with number <i>rev</i>. If a branch is given, unlock the latest revision on that branch. If <i>rev</i> is omitted, remove the latest lock held by the caller. Normally, only the locker of a revision may unlock it; somebody else unlocking a revision breaks the lock. This causes the original locker to be sent a <b>commit</b> notification (see cvs(GNU) node 'Getting Notified'). There can be no space between <b>-u</b> and its argument.  </dd> 
 
<dd><b>-V</b><i>n</i><b></b></dd> 
 
<dd>In previous versions of <b>cvs</b>, this option meant to write an <b>rcs</b> file which would be acceptable to <b>rcs</b> version <i>n</i>, but it is now obsolete and specifying it will produce an error.  </dd> 
 
<dd><b>-x</b><i>suffixes</i><b></b></dd> 
 
<dd>In previous versions of <b>cvs</b>, this was documented as a way of specifying the names of the <b>rcs</b> files. However, <b>cvs</b> has always required that the <b>rcs</b> files used by <b>cvs</b> end in <b>,v</b>, so this option has never done anything useful.   </dd>
</dl> <h2>annotate</h2> <h3>What revision modified each line of a file?</h3>
<ul> <li>Synopsis: annotate [options] files... <p>rannotate [options] files...</p> </li> <li>Requires: repository.</li> <li>Changes: nothing. <p>For each file in <i>files</i>, print the head revision of the trunk, together with information on the last modification for each line. If backwards annotation is requested, show the first modification after the specified revision. (Backwards annotation currently appears to be broken.)</p>  </li>
</ul> <h2>annotate options</h2>
<p>These standard options are supported by <b>annotate</b> (see cvs(GNU) node 'Common options', for a complete description of them):</p>

<dl> 
 
<dd><b>-b</b></dd> 
 
<dd>Backwards, show when a line was removed. Currently appears to be broken.  </dd> 
 
<dd><b>-l</b></dd> 
 
<dd>Local directory only, no recursion.  </dd> 
 
<dd><b>-R</b></dd> 
 
<dd>Process directories recursively.  </dd> 
 
<dd><b>-f</b></dd> 
 
<dd>Use head revision if tag/date not found.  </dd> 
 
<dd><b>-F</b></dd> 
 
<dd>Annotate binary files.  </dd> 
 
<dd><b>-r </b><i>tag</i><b>[:</b><i>date</i><b>]</b></dd> 
 
<dd>Annotate file as of specified revision/tag or, when <i>date</i> is specified and <i>tag</i> is a branch tag, the version from the branch <i>tag</i> as it existed on <i>date</i>. See cvs(GNU) node 'Common options'.  </dd> 
 
<dd><b>-D </b><i>date</i><b></b></dd> 
 
<dd>Annotate file as of specified date.  </dd>
</dl> <h2>annotate example</h2>
<p>For example:</p>

<dl> 
 
<dd>$ cvs annotate ssfile</dd> 
 
<dd>Annotations for ssfile</dd> 
 
<dd>***************</dd> 
 
<dd>1.1 (mary 27-Mar-96): ssfile line 1</dd> 
 
<dd>1.2 (joe 28-Mar-96): ssfile line 2</dd> 
 
<dd>The file <b>ssfile</b> currently contains two lines. The <b>ssfile line 1</b> line was checked in by <b>mary</b> on March 27. Then, on March 28, <b>joe</b> added a line <b>ssfile line 2</b>, without modifying the <b>ssfile line 1</b> line. This report doesn't tell you anything about lines which have been deleted or replaced; you need to use <b>cvs diff</b> for that (see cvs(GNU) node 'diff'). <p>The options to <b>cvs annotate</b> are listed in cvs(GNU) node 'Invoking CVS', and can be used to select the files and revisions to annotate. The options are described in more detail there and in cvs(GNU) node 'Common options'.</p>  </dd>
</dl> <h2>checkout</h2> <h3>Check out sources for editing</h3>
<ul> <li>Synopsis: checkout [options] modules...</li> <li>Requires: repository.</li> <li>Changes: working directory.</li> <li>Synonyms: co, get <p>Create or update a working directory containing copies of the source files specified by <i>modules</i>. You must execute <b>checkout</b> before using most of the other <b>cvs</b> commands, since most of them operate on your working directory.</p> <p>The <i>modules</i> are either symbolic names for some collection of source directories and files, or paths to directories or files in the repository. The symbolic names are defined in the <b>modules</b> file. See cvs(GNU) node 'modules'.</p> <p>Depending on the modules you specify, <b>checkout</b> may recursively create directories and populate them with the appropriate source files. You can then edit these source files at any time (regardless of whether other software developers are editing their own copies of the sources); update them to include new changes applied by others to the source repository; or commit your work as a permanent change to the source repository.</p> <p>Note that <b>checkout</b> is used to create directories. The top-level directory created is always added to the directory where <b>checkout</b> is invoked, and usually has the same name as the specified module. In the case of a module alias, the created sub-directory may have a different name, but you can be sure that it will be a sub-directory, and that <b>checkout</b> will show the relative path leading to each file as it is extracted into your private work area (unless you specify the <b>-Q</b> global option).</p> <p>The files created by <b>checkout</b> are created read-write, unless the <b>-r</b> option to <b>cvs</b> (see cvs(GNU) node 'Global options') is specified, the <b>CVSREAD</b> environment variable is specified (see cvs(GNU) node 'Environment variables'), or a watch is in effect for that file (see cvs(GNU) node 'Watches').</p> <p>Note that running <b>checkout</b> on a directory that was already built by a prior <b>checkout</b> is also permitted. This is similar to specifying the <b>-d</b> option to the <b>update</b> command in the sense that new directories that have been created in the repository will appear in your work area. However, <b>checkout</b> takes a module name whereas <b>update</b> takes a directory name. Also to use <b>checkout</b> this way it must be run from the top level directory (where you originally ran <b>checkout</b> from), so before you run <b>checkout</b> to update an existing directory, don't forget to change your directory to the top level directory.</p> <p>For the output produced by the <b>checkout</b> command see cvs(GNU) node 'update output'.</p>  </li>
</ul> <h2>checkout options</h2>
<p>These standard options are supported by <b>checkout</b> (see cvs(GNU) node 'Common options', for a complete description of them):</p>

<dl> 
 
<dd><b>-D </b><i>date</i><b></b></dd> 
 
<dd>Use the most recent revision no later than <i>date</i>. This option is sticky, and implies <b>-P</b>. See cvs(GNU) node 'Sticky tags', for more information on sticky tags/dates.  </dd> 
 
<dd><b>-f</b></dd> 
 
<dd>Only useful with the <b>-D</b> or <b>-r</b> flags. If no matching revision is found, retrieve the most recent revision (instead of ignoring the file).  </dd> 
 
<dd><b>-k </b><i>kflag</i><b></b></dd> 
 
<dd>Process keywords according to <i>kflag</i>. See cvs(GNU) node 'Keyword substitution'. This option is sticky; future updates of this file in this working directory will use the same <i>kflag</i>. The <b>status</b> command can be viewed to see the sticky options. See cvs(GNU) node 'Invoking CVS', for more information on the <b>status</b> command.  </dd> 
 
<dd><b>-l</b></dd> 
 
<dd>Local; run only in current working directory.  </dd> 
 
<dd><b>-n</b></dd> 
 
<dd>Do not run any checkout program (as specified with the <b>-o</b> option in the modules file; see cvs(GNU) node 'modules').  </dd> 
 
<dd><b>-P</b></dd> 
 
<dd>Prune empty directories. See cvs(GNU) node 'Moving directories'.  </dd> 
 
<dd><b>-p</b></dd> 
 
<dd>Pipe files to the standard output.  </dd> 
 
<dd><b>-R</b></dd> 
 
<dd>Checkout directories recursively. This option is on by default.  </dd> 
 
<dd><b>-r </b><i>tag</i><b>[:</b><i>date</i><b>]</b></dd> 
 
<dd>Checkout the revision specified by <i>tag</i> or, when <i>date</i> is specified and <i>tag</i> is a branch tag, the version from the branch <i>tag</i> as it existed on <i>date</i>. This option is sticky, and implies <b>-P</b>. See cvs(GNU) node 'Sticky tags', for more information on sticky tags/dates. Also, see cvs(GNU) node 'Common options'. <p>In addition to those, you can use these special command options with <b>checkout</b>:</p>  </dd> 
 
<dd><b>-A</b></dd> 
 
<dd>Reset any sticky tags, dates, or <b>-k</b> options. See cvs(GNU) node 'Sticky tags', for more information on sticky tags/dates.  </dd> 
 
<dd><b>-c</b></dd> 
 
<dd>Copy the module file, sorted, to the standard output, instead of creating or modifying any files or directories in your working directory.  </dd> 
 
<dd><b>-d </b><i>dir</i><b></b></dd> 
 
<dd>Create a directory called <i>dir</i> for the working files, instead of using the module name. In general, using this flag is equivalent to using <b>mkdir</b> <b></b><i>dir</i><b>; cd </b><i>dir</i><b></b> followed by the checkout command without the <b>-d</b> flag. <p>There is an important exception, however. It is very convenient when checking out a single item to have the output appear in a directory that doesn't contain empty intermediate directories. In this case <i>only</i>, <b>cvs</b> tries to ``shorten'' pathnames to avoid those empty directories.</p> <p>For example, given a module <b>foo</b> that contains the file <b>bar.c</b>, the command <b>cvs co -d dir</b> <b>foo</b> will create directory <b>dir</b> and place <b>bar.c</b> inside. Similarly, given a module <b>bar</b> which has subdirectory <b>baz</b> wherein there is a file <b>quux.c</b>, the command <b>cvs co</b> <b>-d dir bar/baz</b> will create directory <b>dir</b> and place <b>quux.c</b> inside.</p> <p>Using the <b>-N</b> flag will defeat this behavior. Given the same module definitions above, <b>cvs co</b> <b>-N -d dir foo</b> will create directories <b>dir/foo</b> and place <b>bar.c</b> inside, while <b>cvs co -N -d</b> <b>dir bar/baz</b> will create directories <b>dir/bar/baz</b> and place <b>quux.c</b> inside.</p>  </dd> 
 
<dd><b>-j </b><i>tag</i><b></b></dd> 
 
<dd>With two <b>-j</b> options, merge changes from the revision specified with the first <b>-j</b> option to the revision specified with the second <b>j</b> option, into the working directory. <p>With one <b>-j</b> option, merge changes from the ancestor revision to the revision specified with the <b>-j</b> option, into the working directory. The ancestor revision is the common ancestor of the revision which the working directory is based on, and the revision specified in the <b>-j</b> option.</p> <p>In addition, each -j option can contain an optional date specification which, when used with branches, can limit the chosen revision to one within a specific date. An optional date is specified by adding a colon (:) to the tag: <b>-j</b><i>Symbolic_Tag</i><b>:</b><i>Date_Specifier</i><b></b>.</p> <p>See cvs(GNU) node 'Branching and merging'.</p>  </dd> 
 
<dd><b>-N</b></dd> 
 
<dd>Only useful together with <b>-d </b><i>dir</i><b></b>. With this option, <b>cvs</b> will not ``shorten'' module paths in your working directory when you check out a single module. See the <b>-d</b> flag for examples and a discussion.  </dd> 
 
<dd><b>-s</b></dd> 
 
<dd>Like <b>-c</b>, but include the status of all modules, and sort it by the status string. See cvs(GNU) node 'modules', for info about the <b>-s</b> option that is used inside the modules file to set the module status.  </dd>
</dl> <h2>checkout examples</h2>
<p>Get a copy of the module <b>tc</b>:</p>

<dl> 
 
<dd>$ cvs checkout tc</dd> 
 
<dd>Get a copy of the module <b>tc</b> as it looked one day ago:   </dd> 
 
<dd>$ cvs checkout -D yesterday tc</dd> 
 

</dl> <h2>commit</h2> <h3>Check files into the repository</h3>
<ul> <li>Synopsis: commit [-lnRf] [-m 'log_message' | -F file] [-r revision] [files...]</li> <li>Requires: working directory, repository.</li> <li>Changes: repository.</li> <li>Synonym: ci <p>Use <b>commit</b> when you want to incorporate changes from your working source files into the source repository.</p> <p>If you don't specify particular files to commit, all of the files in your working current directory are examined. <b>commit</b> is careful to change in the repository only those files that you have really changed. By default (or if you explicitly specify the <b>-R</b> option), files in subdirectories are also examined and committed if they have changed; you can use the <b>-l</b> option to limit <b>commit</b> to the current directory only.</p> <p><b>commit</b> verifies that the selected files are up to date with the current revisions in the source repository; it will notify you, and exit without committing, if any of the specified files must be made current first with <b>update</b> (see cvs(GNU) node 'update'). <b>commit</b> does not call the <b>update</b> command for you, but rather leaves that for you to do when the time is right.</p> <p>When all is well, an editor is invoked to allow you to enter a log message that will be written to one or more logging programs (see cvs(GNU) node 'modules', and see cvs(GNU) node 'loginfo') and placed in the <b>rcs</b> file inside the repository. This log message can be retrieved with the <b>log</b> command; see cvs(GNU) node 'log'. You can specify the log message on the command line with the <b>-m</b> <b></b><i>message</i><b></b> option, and thus avoid the editor invocation, or use the <b>-F </b><i>file</i><b></b> option to specify that the argument file contains the log message.</p> <p>At <b>commit</b>, a unique commitid is placed in the <b>rcs</b> file inside the repository. All files committed at once get the same commitid, a string consisting only of hexadecimal digits (usually 16 in GNU <b>cvs</b>, 19 in Debian and MirBSD <b>cvs</b>). FSF GNU <b>cvs</b> 1.11 and OpenBSD OpenCVS do not support commitids yet. The commitid can be retrieved with the <b>log</b> and <b>status</b> command; see cvs(GNU) node 'log' and cvs(GNU) node 'File status'.</p>  </li>
</ul> <h2>commit options</h2>
<p>These standard options are supported by <b>commit</b> (see cvs(GNU) node 'Common options', for a complete description of them):</p>

<dl> 
 
<dd><b>-l</b></dd> 
 
<dd>Local; run only in current working directory.  </dd> 
 
<dd><b>-R</b></dd> 
 
<dd>Commit directories recursively. This is on by default.  </dd> 
 
<dd><b>-r </b><i>revision</i><b></b></dd> 
 
<dd>Commit to <i>revision</i>. <i>revision</i> must be either a branch, or a revision on the main trunk that is higher than any existing revision number (see cvs(GNU) node 'Assigning revisions'). You cannot commit to a specific revision on a branch. <p><b>commit</b> also supports these options:</p>  </dd> 
 
<dd><b>-c</b></dd> 
 
<dd>Refuse to commit files unless the user has registered a valid edit on the file via <b>cvs edit</b>. This is most useful when <b>commit -c</b> and <b>edit -c</b> have been placed in all <b>.cvsrc</b> files. A commit can be forced anyways by either regestering an edit retroactively via <b>cvs edit</b> (no changes to the file will be lost) or using the <b>-f</b> option to commit. Support for <b>commit -c</b> requires both client and a server versions 1.12.10 or greater.  </dd> 
 
<dd><b>-F </b><i>file</i><b></b></dd> 
 
<dd>Read the log message from <i>file</i>, instead of invoking an editor.  </dd> 
 
<dd><b>-f</b></dd> 
 
<dd>Note that this is not the standard behavior of the <b>-f</b> option as defined in cvs(GNU) node 'Common options'. <p>Force <b>cvs</b> to commit a new revision even if you haven't made any changes to the file. As of <b>cvs</b> version 1.12.10, it also causes the <b>-c</b> option to be ignored. If the current revision of <i>file</i> is 1.7, then the following two commands are equivalent:</p>   </dd> 
 
<dd>$ cvs commit -f <i>file</i></dd> 
 
<dd>$ cvs commit -r 1.8 <i>file</i></dd> 
 
<dd>The <b>-f</b> option disables recursion (i.e., it implies <b>-l</b>). To force <b>cvs</b> to commit a new revision for all files in all subdirectories, you must use <b>-f -R</b>.  </dd> 
 
<dd><b>-m </b><i>message</i><b></b></dd> 
 
<dd>Use <i>message</i> as the log message, instead of invoking an editor.  </dd>
</dl> <h2>commit examples</h2> <h3>Committing to a branch</h3>
<p>You can commit to a branch revision (one that has an even number of dots) with the <b>-r</b> option. To create a branch revision, use the <b>-b</b> option of the <b>rtag</b> or <b>tag</b> commands (see cvs(GNU) node 'Branching and merging'). Then, either <b>checkout</b> or <b>update</b> can be used to base your sources on the newly created branch. From that point on, all <b>commit</b> changes made within these working sources will be automatically added to a branch revision, thereby not disturbing main-line development in any way. For example, if you had to create a patch to the 1.2 version of the product, even though the 2.0 version is already under development, you might do:</p>

<dl> 
 
<dd>$ cvs rtag -b -r FCS1_2 FCS1_2_Patch product_module</dd> 
 
<dd>$ cvs checkout -r FCS1_2_Patch product_module</dd> 
 
<dd>$ cd product_module</dd> 
 
<dd>[[ hack away ]]</dd> 
 
<dd>$ cvs commit</dd> 
 
<dd>This works automatically since the <b>-r</b> option is sticky.  </dd>
</dl> <h3>Creating the branch after editing</h3>
<p>Say you have been working on some extremely experimental software, based on whatever revision you happened to checkout last week. If others in your group would like to work on this software with you, but without disturbing main-line development, you could commit your change to a new branch. Others can then checkout your experimental stuff and utilise the full benefit of <b>cvs</b> conflict resolution. The scenario might look like:</p>

<dl> 
 
<dd>[[ hacked sources are present ]]</dd> 
 
<dd>$ cvs tag -b EXPR1</dd> 
 
<dd>$ cvs update -r EXPR1</dd> 
 
<dd>$ cvs commit</dd> 
 
<dd>The <b>update</b> command will make the <b>-r</b> <b>EXPR1</b> option sticky on all files. Note that your changes to the files will never be removed by the <b>update</b> command. The <b>commit</b> will automatically commit to the correct branch, because the <b>-r</b> is sticky. You could also do like this:   </dd> 
 
<dd>[[ hacked sources are present ]]</dd> 
 
<dd>$ cvs tag -b EXPR1</dd> 
 
<dd>$ cvs commit -r EXPR1</dd> 
 
<dd>but then, only those files that were changed by you will have the <b>-r EXPR1</b> sticky flag. If you hack away, and commit without specifying the <b>-r EXPR1</b> flag, some files may accidentally end up on the main trunk. <p>To work with you on the experimental change, others would simply do</p>   </dd> 
 
<dd>$ cvs checkout -r EXPR1 whatever_module</dd> 
 

</dl> <h2>diff</h2> <h3>Show differences between revisions</h3>
<ul> <li>Synopsis: diff [-lR] [-k kflag] [format_options] [(-r rev1[:date1] | -D date1) [-r rev2[:date2] | -D date2]] [files...]</li> <li>Requires: working directory, repository.</li> <li>Changes: nothing. <p>The <b>diff</b> command is used to compare different revisions of files. The default action is to compare your working files with the revisions they were based on, and report any differences that are found.</p> <p>If any file names are given, only those files are compared. If any directories are given, all files under them will be compared.</p> <p>The exit status for diff is different than for other <b>cvs</b> commands; for details see cvs(GNU) node 'Exit status'.</p>  </li>
</ul> <h2>diff options</h2>
<p>These standard options are supported by <b>diff</b> (see cvs(GNU) node 'Common options', for a complete description of them):</p>

<dl> 
 
<dd><b>-D </b><i>date</i><b></b></dd> 
 
<dd>Use the most recent revision no later than <i>date</i>. See <b>-r</b> for how this affects the comparison.  </dd> 
 
<dd><b>-k </b><i>kflag</i><b></b></dd> 
 
<dd>Process keywords according to <i>kflag</i>. See cvs(GNU) node 'Keyword substitution'.  </dd> 
 
<dd><b>-l</b></dd> 
 
<dd>Local; run only in current working directory.  </dd> 
 
<dd><b>-R</b></dd> 
 
<dd>Examine directories recursively. This option is on by default.  </dd> 
 
<dd><b>-r </b><i>tag</i><b>[:</b><i>date</i><b>]</b></dd> 
 
<dd>Compare with revision specified by <i>tag</i> or, when <i>date</i> is specified and <i>tag</i> is a branch tag, the version from the branch <i>tag</i> as it existed on <i>date</i>. Zero, one or two <b>-r</b> options can be present. With no <b>-r</b> option, the working file will be compared with the revision it was based on. With one <b>-r</b>, that revision will be compared to your current working file. With two <b>-r</b> options those two revisions will be compared (and your working file will not affect the outcome in any way). <p>One or both <b>-r</b> options can be replaced by a <b>-D </b><i>date</i><b></b> option, described above.</p> <p>The following options specify the format of the output. They have the same meaning as in GNU diff. Most options have two equivalent names, one of which is a single letter preceded by <b>-</b>, and the other of which is a long name preceded by <b>--</b>.</p>  </dd> 
 
<dd><b>-</b><i>lines</i><b></b></dd> 
 
<dd>Show <i>lines</i> (an integer) lines of context. This option does not specify an output format by itself; it has no effect unless it is combined with <b>-c</b> or <b>-u</b>. This option is obsolete. For proper operation, <b>patch</b> typically needs at least two lines of context.  </dd> 
 
<dd><b>-a</b></dd> 
 
<dd>Treat all files as text and compare them line-by-line, even if they do not seem to be text.  </dd> 
 
<dd><b>-b</b></dd> 
 
<dd>Ignore trailing white space and consider all other sequences of one or more white space characters to be equivalent.  </dd> 
 
<dd><b>-B</b></dd> 
 
<dd>Ignore changes that just insert or delete blank lines.  </dd> 
 
<dd><b>--binary</b></dd> 
 
<dd>Read and write data in binary mode.  </dd> 
 
<dd><b>--brief</b></dd> 
 
<dd>Report only whether the files differ, not the details of the differences.  </dd> 
 
<dd><b>-c</b></dd> 
 
<dd>Use the context output format.  </dd> 
 
<dd><b>-C </b><i>lines</i><b></b></dd> 
 
 
 
<dd><b>--context</b>[<b>=</b><i>lines</i><b></b>]<b></b></dd> 
 
<dd>Use the context output format, showing <i>lines</i> (an integer) lines of context, or three if <i>lines</i> is not given. For proper operation, <b>patch</b> typically needs at least two lines of context.  </dd> 
 
<dd><b>--changed-group-format=</b><i>format</i><b></b></dd> 
 
<dd>Use <i>format</i> to output a line group containing differing lines from both files in if-then-else format. See cvs(GNU) node 'Line group formats'.  </dd> 
 
<dd><b>-d</b></dd> 
 
<dd>Change the algorithm to perhaps find a smaller set of changes. This makes <b>diff</b> slower (sometimes much slower).  </dd> 
 
<dd><b>-e</b></dd> 
 
 
 
<dd><b>--ed</b></dd> 
 
<dd>Make output that is a valid <b>ed</b> script.  </dd> 
 
<dd><b>--expand-tabs</b></dd> 
 
<dd>Expand tabs to spaces in the output, to preserve the alignment of tabs in the input files.  </dd> 
 
<dd><b>-f</b></dd> 
 
<dd>Make output that looks vaguely like an <b>ed</b> script but has changes in the order they appear in the file.  </dd> 
 
<dd><b>-F </b><i>regexp</i><b></b></dd> 
 
<dd>In context and unified format, for each hunk of differences, show some of the last preceding line that matches <i>regexp</i>.  </dd> 
 
<dd><b>--forward-ed</b></dd> 
 
<dd>Make output that looks vaguely like an <b>ed</b> script but has changes in the order they appear in the file.  </dd> 
 
<dd><b>-H</b></dd> 
 
<dd>Use heuristics to speed handling of large files that have numerous scattered small changes.  </dd> 
 
<dd><b>--horizon-lines=</b><i>lines</i><b></b></dd> 
 
<dd>Do not discard the last <i>lines</i> lines of the common prefix and the first <i>lines</i> lines of the common suffix.  </dd> 
 
<dd><b>-i</b></dd> 
 
<dd>Ignore changes in case; consider upper- and lower-case letters equivalent.  </dd> 
 
<dd><b>-I </b><i>regexp</i><b></b></dd> 
 
<dd>Ignore changes that just insert or delete lines that match <i>regexp</i>.  </dd> 
 
<dd><b>--ifdef=</b><i>name</i><b></b></dd> 
 
<dd>Make merged if-then-else output using <i>name</i>.  </dd> 
 
<dd><b>--ignore-all-space</b></dd> 
 
<dd>Ignore white space when comparing lines.  </dd> 
 
<dd><b>--ignore-blank-lines</b></dd> 
 
<dd>Ignore changes that just insert or delete blank lines.  </dd> 
 
<dd><b>--ignore-case</b></dd> 
 
<dd>Ignore changes in case; consider upper- and lower-case to be the same.  </dd> 
 
<dd><b>--ignore-matching-lines=</b><i>regexp</i><b></b></dd> 
 
<dd>Ignore changes that just insert or delete lines that match <i>regexp</i>.  </dd> 
 
<dd><b>--ignore-space-change</b></dd> 
 
<dd>Ignore trailing white space and consider all other sequences of one or more white space characters to be equivalent.  </dd> 
 
<dd><b>--initial-tab</b></dd> 
 
<dd>Output a tab rather than a space before the text of a line in normal or context format. This causes the alignment of tabs in the line to look normal.  </dd> 
 
<dd><b>-L </b><i>label</i><b></b></dd> 
 
<dd>Use <i>label</i> instead of the file name in the context format and unified format headers.  </dd> 
 
<dd><b>--label=</b><i>label</i><b></b></dd> 
 
<dd>Use <i>label</i> instead of the file name in the context format and unified format headers.  </dd> 
 
<dd><b>--left-column</b></dd> 
 
<dd>Print only the left column of two common lines in side by side format.  </dd> 
 
<dd><b>--line-format=</b><i>format</i><b></b></dd> 
 
<dd>Use <i>format</i> to output all input lines in if-then-else format. See cvs(GNU) node 'Line formats'.  </dd> 
 
<dd><b>--minimal</b></dd> 
 
<dd>Change the algorithm to perhaps find a smaller set of changes. This makes <b>diff</b> slower (sometimes much slower).  </dd> 
 
<dd><b>-n</b></dd> 
 
<dd>Output RCS-format diffs; like <b>-f</b> except that each command specifies the number of lines affected.  </dd> 
 
<dd><b>-N</b></dd> 
 
 
 
<dd><b>--new-file</b></dd> 
 
<dd>In directory comparison, if a file is found in only one directory, treat it as present but empty in the other directory.  </dd> 
 
<dd><b>--new-group-format=</b><i>format</i><b></b></dd> 
 
<dd>Use <i>format</i> to output a group of lines taken from just the second file in if-then-else format. See cvs(GNU) node 'Line group formats'.  </dd> 
 
<dd><b>--new-line-format=</b><i>format</i><b></b></dd> 
 
<dd>Use <i>format</i> to output a line taken from just the second file in if-then-else format. See cvs(GNU) node 'Line formats'.  </dd> 
 
<dd><b>--old-group-format=</b><i>format</i><b></b></dd> 
 
<dd>Use <i>format</i> to output a group of lines taken from just the first file in if-then-else format. See cvs(GNU) node 'Line group formats'.  </dd> 
 
<dd><b>--old-line-format=</b><i>format</i><b></b></dd> 
 
<dd>Use <i>format</i> to output a line taken from just the first file in if-then-else format. See cvs(GNU) node 'Line formats'.  </dd> 
 
<dd><b>-p</b></dd> 
 
<dd>Show which C function each change is in.  </dd> 
 
<dd><b>--rcs</b></dd> 
 
<dd>Output RCS-format diffs; like <b>-f</b> except that each command specifies the number of lines affected.  </dd> 
 
<dd><b>--report-identical-files</b></dd> 
 
 
 
<dd><b>-s</b></dd> 
 
<dd>Report when two files are the same.  </dd> 
 
<dd><b>--show-c-function</b></dd> 
 
<dd>Show which C function each change is in.  </dd> 
 
<dd><b>--show-function-line=</b><i>regexp</i><b></b></dd> 
 
<dd>In context and unified format, for each hunk of differences, show some of the last preceding line that matches <i>regexp</i>.  </dd> 
 
<dd><b>--side-by-side</b></dd> 
 
<dd>Use the side by side output format.  </dd> 
 
<dd><b>--speed-large-files</b></dd> 
 
<dd>Use heuristics to speed handling of large files that have numerous scattered small changes.  </dd> 
 
<dd><b>--suppress-common-lines</b></dd> 
 
<dd>Do not print common lines in side by side format.  </dd> 
 
<dd><b>-t</b></dd> 
 
<dd>Expand tabs to spaces in the output, to preserve the alignment of tabs in the input files.  </dd> 
 
<dd><b>-T</b></dd> 
 
<dd>Output a tab rather than a space before the text of a line in normal or context format. This causes the alignment of tabs in the line to look normal.  </dd> 
 
<dd><b>--text</b></dd> 
 
<dd>Treat all files as text and compare them line-by-line, even if they do not appear to be text.  </dd> 
 
<dd><b>-u</b></dd> 
 
<dd>Use the unified output format.  </dd> 
 
<dd><b>--unchanged-group-format=</b><i>format</i><b></b></dd> 
 
<dd>Use <i>format</i> to output a group of common lines taken from both files in if-then-else format. See cvs(GNU) node 'Line group formats'.  </dd> 
 
<dd><b>--unchanged-line-format=</b><i>format</i><b></b></dd> 
 
<dd>Use <i>format</i> to output a line common to both files in if-then-else format. See cvs(GNU) node 'Line formats'.  </dd> 
 
<dd><b>-U </b><i>lines</i><b></b></dd> 
 
 
 
<dd><b>--unified</b>[<b>=</b><i>lines</i><b></b>]<b></b></dd> 
 
<dd>Use the unified output format, showing <i>lines</i> (an integer) lines of context, or three if <i>lines</i> is not given. For proper operation, <b>patch</b> typically needs at least two lines of context.  </dd> 
 
<dd><b>-w</b></dd> 
 
<dd>Ignore white space when comparing lines.  </dd> 
 
<dd><b>-W </b><i>columns</i><b></b></dd> 
 
 
 
<dd><b>--width=</b><i>columns</i><b></b></dd> 
 
<dd>Use an output width of <i>columns</i> in side by side format.  </dd> 
 
<dd><b>-y</b></dd> 
 
<dd>Use the side by side output format.  </dd>
</dl> <h2>Line group formats</h2>
<p>Line group formats let you specify formats suitable for many applications that allow if-then-else input, including programming languages and text formatting languages. A line group format specifies the output format for a contiguous group of similar lines.</p>
<p>For example, the following command compares the TeX file <b>myfile</b> with the original version from the repository, and outputs a merged file in which old regions are surrounded by <b>\begin{em}</b>-<b>\end{em}</b> lines, and new regions are surrounded by <b>\begin{bf}</b>-<b>\end{bf}</b> lines.</p>

<dl> 
 
<dd>cvs diff \</dd> 
 
<dd>--old-group-format='\begin{em}</dd> 
 
<dd>%&lt;\end{em}</dd> 
 
<dd>' \</dd> 
 
<dd>--new-group-format='\begin{bf}</dd> 
 
<dd>%&gt;\end{bf}</dd> 
 
<dd>' \</dd> 
 
<dd>myfile</dd> 
 
<dd>The following command is equivalent to the above example, but it is a little more verbose, because it spells out the default line group formats.   </dd> 
 
<dd>cvs diff \</dd> 
 
<dd>--old-group-format='\begin{em}</dd> 
 
<dd>%&lt;\end{em}</dd> 
 
<dd>' \</dd> 
 
<dd>--new-group-format='\begin{bf}</dd> 
 
<dd>%&gt;\end{bf}</dd> 
 
<dd>' \</dd> 
 
<dd>--unchanged-group-format='%=' \</dd> 
 
<dd>--changed-group-format='\begin{em}</dd> 
 
<dd>%&lt;\end{em}</dd> 
 
<dd>\begin{bf}</dd> 
 
<dd>%&gt;\end{bf}</dd> 
 
<dd>' \</dd> 
 
<dd>myfile</dd> 
 
<dd>Here is a more advanced example, which outputs a diff listing with headers containing line numbers in a ``plain English'' style.   </dd> 
 
<dd>cvs diff \</dd> 
 
<dd>--unchanged-group-format='' \</dd> 
 
<dd>--old-group-format='-------- %dn line%(n=1?:s) deleted at %df:</dd> 
 
<dd>%&lt;' \</dd> 
 
<dd>--new-group-format='-------- %dN line%(N=1?:s) added after %de:</dd> 
 
<dd>%&gt;' \</dd> 
 
<dd>--changed-group-format='-------- %dn line%(n=1?:s) changed at %df:</dd> 
 
<dd>%&lt;-------- to:</dd> 
 
<dd>%&gt;' \</dd> 
 
<dd>myfile</dd> 
 
<dd>To specify a line group format, use one of the options listed below. You can specify up to four line group formats, one for each kind of line group. You should quote <i>format</i>, because it typically contains shell metacharacters.  </dd> 
 
<dd><b>--old-group-format=</b><i>format</i><b></b></dd> 
 
<dd>These line groups are hunks containing only lines from the first file. The default old group format is the same as the changed group format if it is specified; otherwise it is a format that outputs the line group as-is.  </dd> 
 
<dd><b>--new-group-format=</b><i>format</i><b></b></dd> 
 
<dd>These line groups are hunks containing only lines from the second file. The default new group format is same as the changed group format if it is specified; otherwise it is a format that outputs the line group as-is.  </dd> 
 
<dd><b>--changed-group-format=</b><i>format</i><b></b></dd> 
 
<dd>These line groups are hunks containing lines from both files. The default changed group format is the concatenation of the old and new group formats.  </dd> 
 
<dd><b>--unchanged-group-format=</b><i>format</i><b></b></dd> 
 
<dd>These line groups contain lines common to both files. The default unchanged group format is a format that outputs the line group as-is. <p>In a line group format, ordinary characters represent themselves; conversion specifications start with <b>%</b> and have one of the following forms.</p>  </dd> 
 
<dd><b>%&lt;</b></dd> 
 
<dd>stands for the lines from the first file, including the trailing newline. Each line is formatted according to the old line format (see cvs(GNU) node 'Line formats').  </dd> 
 
<dd><b>%&gt;</b></dd> 
 
<dd>stands for the lines from the second file, including the trailing newline. Each line is formatted according to the new line format.  </dd> 
 
<dd><b>%=</b></dd> 
 
<dd>stands for the lines common to both files, including the trailing newline. Each line is formatted according to the unchanged line format.  </dd> 
 
<dd><b>%%</b></dd> 
 
<dd>stands for <b>%</b>.  </dd> 
 
<dd><b>%c'</b><i>C</i><b>'</b></dd> 
 
<dd>where <i>C</i> is a single character, stands for <i>C</i>. <i>C</i> may not be a backslash or an apostrophe. For example, <b>%c':'</b> stands for a colon, even inside the then-part of an if-then-else format, which a colon would normally terminate.  </dd> 
 
<dd><b>%c'\</b><i>O</i><b>'</b></dd> 
 
<dd>where <i>O</i> is a string of 1, 2, or 3 octal digits, stands for the character with octal code <i>O</i>. For example, <b>%c'\0'</b> stands for a null character.  </dd> 
 
<dd><b></b><i>F</i><b></b><i>n</i><b></b></dd> 
 
<dd>where <i>F</i> is a <b>printf</b> conversion specification and <i>n</i> is one of the following letters, stands for <i>n</i>'s value formatted with <i>F</i>.  </dd> 
 
<dd><b>e</b></dd> 
 
<dd>The line number of the line just before the group in the old file.  </dd> 
 
<dd><b>f</b></dd> 
 
<dd>The line number of the first line in the group in the old file; equals <i>e</i> + 1.  </dd> 
 
<dd><b>l</b></dd> 
 
<dd>The line number of the last line in the group in the old file.  </dd> 
 
<dd><b>m</b></dd> 
 
<dd>The line number of the line just after the group in the old file; equals <i>l</i> + 1.  </dd> 
 
<dd><b>n</b></dd> 
 
<dd>The number of lines in the group in the old file; equals <i>l</i> - <i>f</i> + 1.  </dd> 
 
<dd><b>E, F, L, M, N</b></dd> 
 
<dd>Likewise, for lines in the new file.  <p>The <b>printf</b> conversion specification can be <b>%d</b>, <b>%o</b>, <b>%x</b>, or <b>%X</b>, specifying decimal, octal, lower case hexadecimal, or upper case hexadecimal output respectively. After the <b>%</b> the following options can appear in sequence: a <b>-</b> specifying left-justification; an integer specifying the minimum field width; and a period followed by an optional integer specifying the minimum number of digits. For example, <b>%5dN</b> prints the number of new lines in the group in a field of width 5 characters, using the <b>printf</b> format <b>&quot;%5d&quot;</b>.</p>  </dd> 
 
<dd><b>(</b><i>A</i><b>=</b><i>B</i><b>?</b><i>T</i><b>:</b><i>E</i><b>)</b></dd> 
 
<dd>If <i>A</i> equals <i>B</i> then <i>T</i> else <i>E</i>. <i>A</i> and <i>B</i> are each either a decimal constant or a single letter interpreted as above. This format spec is equivalent to <i>T</i> if <i>A</i>'s value equals <i>B</i>'s; otherwise it is equivalent to <i>E</i>. <p>For example, <b>%(N=0?no:%dN) line%(N=1?:s)</b> is equivalent to <b>no lines</b> if <i>N</i> (the number of lines in the group in the new file) is 0, to <b>1 line</b> if <i>N</i> is 1, and to <b>%dN lines</b> otherwise.</p>  </dd>
</dl> <h2>Line formats</h2>
<p>Line formats control how each line taken from an input file is output as part of a line group in if-then-else format.</p>
<p>For example, the following command outputs text with a one-column change indicator to the left of the text. The first column of output is <b>-</b> for deleted lines, <b>|</b> for added lines, and a space for unchanged lines. The formats contain newline characters where newlines are desired on output.</p>

<dl> 
 
<dd>cvs diff \</dd> 
 
<dd>--old-line-format='-%l</dd> 
 
<dd>' \</dd> 
 
<dd>--new-line-format='|%l</dd> 
 
<dd>' \</dd> 
 
<dd>--unchanged-line-format=' %l</dd> 
 
<dd>' \</dd> 
 
<dd>myfile</dd> 
 
<dd>To specify a line format, use one of the following options. You should quote <i>format</i>, since it often contains shell metacharacters.  </dd> 
 
<dd><b>--old-line-format=</b><i>format</i><b></b></dd> 
 
<dd>formats lines just from the first file.  </dd> 
 
<dd><b>--new-line-format=</b><i>format</i><b></b></dd> 
 
<dd>formats lines just from the second file.  </dd> 
 
<dd><b>--unchanged-line-format=</b><i>format</i><b></b></dd> 
 
<dd>formats lines common to both files.  </dd> 
 
<dd><b>--line-format=</b><i>format</i><b></b></dd> 
 
<dd>formats all lines; in effect, it sets all three above options simultaneously. <p>In a line format, ordinary characters represent themselves; conversion specifications start with <b>%</b> and have one of the following forms.</p>  </dd> 
 
<dd><b>%l</b></dd> 
 
<dd>stands for the contents of the line, not counting its trailing newline (if any). This format ignores whether the line is incomplete.  </dd> 
 
<dd><b>%L</b></dd> 
 
<dd>stands for the contents of the line, including its trailing newline (if any). If a line is incomplete, this format preserves its incompleteness.  </dd> 
 
<dd><b>%%</b></dd> 
 
<dd>stands for <b>%</b>.  </dd> 
 
<dd><b>%c'</b><i>C</i><b>'</b></dd> 
 
<dd>where <i>C</i> is a single character, stands for <i>C</i>. <i>C</i> may not be a backslash or an apostrophe. For example, <b>%c':'</b> stands for a colon.  </dd> 
 
<dd><b>%c'\</b><i>O</i><b>'</b></dd> 
 
<dd>where <i>O</i> is a string of 1, 2, or 3 octal digits, stands for the character with octal code <i>O</i>. For example, <b>%c'\0'</b> stands for a null character.  </dd> 
 
<dd><b></b><i>F</i><b>n</b></dd> 
 
<dd>where <i>F</i> is a <b>printf</b> conversion specification, stands for the line number formatted with <i>F</i>. For example, <b>%.5dn</b> prints the line number using the <b>printf</b> format <b>&quot;%.5d&quot;</b>. See cvs(GNU) node 'Line group formats', for more about printf conversion specifications.  <p>The default line format is <b>%l</b> followed by a newline character.</p> <p>If the input contains tab characters and it is important that they line up on output, you should ensure that <b>%l</b> or <b>%L</b> in a line format is just after a tab stop (e.g. by preceding <b>%l</b> or <b>%L</b> with a tab character), or you should use the <b>-t</b> or <b>--expand-tabs</b> option.</p> <p>Taken together, the line and line group formats let you specify many different formats. For example, the following command uses a format similar to <b>diff</b>'s normal format. You can tailor this command to get fine control over <b>diff</b>'s output.</p>   </dd> 
 
<dd>cvs diff \</dd> 
 
<dd>--old-line-format='&lt; %l</dd> 
 
<dd>' \</dd> 
 
<dd>--new-line-format='&gt; %l</dd> 
 
<dd>' \</dd> 
 
<dd>--old-group-format='%df%(f=l?:,%dl)d%dE</dd> 
 
<dd>%&lt;' \</dd> 
 
<dd>--new-group-format='%dea%dF%(F=L?:,%dL)</dd> 
 
<dd>%&gt;' \</dd> 
 
<dd>--changed-group-format='%df%(f=l?:,%dl)c%dF%(F=L?:,%dL)</dd> 
 
<dd>%&lt;—</dd> 
 
<dd>%&gt;' \</dd> 
 
<dd>--unchanged-group-format='' \</dd> 
 
<dd>myfile</dd> 
 

</dl> <h2>diff examples</h2>
<p>The following line produces a Unidiff (<b>-u</b> flag) between revision 1.14 and 1.19 of <b>backend.c</b>. Due to the <b>-kk</b> flag no keywords are substituted, so differences that only depend on keyword substitution are ignored.</p>

<dl> 
 
<dd>$ cvs diff -kk -u -r 1.14 -r 1.19 backend.c</dd> 
 
<dd>Suppose the experimental branch EXPR1 was based on a set of files tagged RELEASE_1_0. To see what has happened on that branch, the following can be used:   </dd> 
 
<dd>$ cvs diff -r RELEASE_1_0 -r EXPR1</dd> 
 
<dd>A command like this can be used to produce a context diff between two releases:   </dd> 
 
<dd>$ cvs diff -c -r RELEASE_1_0 -r RELEASE_1_1 &gt; diffs</dd> 
 
<dd>If you are maintaining ChangeLogs, a command like the following just before you commit your changes may help you write the ChangeLog entry. All local modifications that have not yet been committed will be printed.   </dd> 
 
<dd>$ cvs diff -u | less</dd> 
 

</dl> <h2>export</h2> <h3>Export sources from CVS</h3>
<ul> <li>Synopsis: export [-flNnR] (-r rev[:date] | -D date) [-k subst] [-d dir] module...</li> <li>Requires: repository.</li> <li>Changes: current directory. <p>This command is a variant of <b>checkout</b>; use it when you want a copy of the source for module without the <b>cvs</b> administrative directories. For example, you might use <b>export</b> to prepare source for shipment off-site. This command requires that you specify a date or tag (with <b>-D</b> or <b>-r</b>), so that you can count on reproducing the source you ship to others (and thus it always prunes empty directories).</p> <p>One often would like to use <b>-kv</b> with <b>cvs</b> <b>export</b>. This causes any keywords to be expanded such that an import done at some other site will not lose the keyword revision information. But be aware that doesn't handle an export containing binary files correctly. Also be aware that after having used <b>-kv</b>, one can no longer use the <b>ident</b> command (which is part of the <b>rcs</b> suite—see <a href="/docs/linux/man/1-ident/">ident</a>(1)) which looks for keyword strings. If you want to be able to use <b>ident</b> you must not use <b>-kv</b>.</p>  </li>
</ul> <h2>export options</h2>
<p>These standard options are supported by <b>export</b> (see cvs(GNU) node 'Common options', for a complete description of them):</p>

<dl> 
 
<dd><b>-D </b><i>date</i><b></b></dd> 
 
<dd>Use the most recent revision no later than <i>date</i>.  </dd> 
 
<dd><b>-f</b></dd> 
 
<dd>If no matching revision is found, retrieve the most recent revision (instead of ignoring the file).  </dd> 
 
<dd><b>-l</b></dd> 
 
<dd>Local; run only in current working directory.  </dd> 
 
<dd><b>-n</b></dd> 
 
<dd>Do not run any checkout program.  </dd> 
 
<dd><b>-R</b></dd> 
 
<dd>Export directories recursively. This is on by default.  </dd> 
 
<dd><b>-r </b><i>tag</i><b>[:</b><i>date</i><b>]</b></dd> 
 
<dd>Export the revision specified by <i>tag</i> or, when <i>date</i> is specified and <i>tag</i> is a branch tag, the version from the branch <i>tag</i> as it existed on <i>date</i>. See cvs(GNU) node 'Common options'. <p>In addition, these options (that are common to <b>checkout</b> and <b>export</b>) are also supported:</p>  </dd> 
 
<dd><b>-d </b><i>dir</i><b></b></dd> 
 
<dd>Create a directory called <i>dir</i> for the working files, instead of using the module name. See cvs(GNU) node 'checkout options', for complete details on how <b>cvs</b> handles this flag.  </dd> 
 
<dd><b>-k </b><i>subst</i><b></b></dd> 
 
<dd>Set keyword expansion mode (see cvs(GNU) node 'Substitution modes').  </dd> 
 
<dd><b>-N</b></dd> 
 
<dd>Only useful together with <b>-d </b><i>dir</i><b></b>. See cvs(GNU) node 'checkout options', for complete details on how <b>cvs</b> handles this flag.  </dd>
</dl> <h2>history</h2> <h3>Show repository access history</h3>
<ul> <li>Synopsis: history [-report] [-flags] [-options args] [files...]</li> <li>Requires: the file <b>$CVSROOT/CVSROOT/history</b></li> <li>Changes: nothing. <p><b>cvs</b> can keep a history log that tracks each use of most <b>cvs</b> commands. You can use <b>history</b> to display this information in various formats.</p> <p>To enable logging, the <b>LogHistory</b> config option must be set to some value other than the empty string and the history file specified by the <b>HistoryLogPath</b> option must be writable by all users who may run the <b>cvs</b> executable (see cvs(GNU) node 'config').</p> <p>To enable the <b>history</b> command, logging must be enabled as above and the <b>HistorySearchPath</b> config option (see cvs(GNU) node 'config') must be set to specify some number of the history logs created thereby and these files must be readable by each user who might run the <b>history</b> command.</p> <p>Creating a repository via the <b>cvs init</b> command will enable logging of all possible events to a single history log file (<b>$CVSROOT/CVSROOT/history</b>) with read and write permissions for all users (see cvs(GNU) node 'Creating a repository').</p> <p><i>Note: </i><b>history</b><i> uses </i><b>-f</b><i>, </i><b>-l</b><i>,</i> <i></i><b>-n</b><i>, and </i><b>-p</b><i> in ways that conflict with the</i> <i>normal use inside </i><b>cvs</b><i> (see cvs(GNU) node 'Common options').</i></p>  </li>
</ul> <h2>history options</h2>
<p>Several options (shown above as <b>-report</b>) control what kind of report is generated:</p>

<dl> 
 
<dd><b>-c</b></dd> 
 
<dd>Report on each time commit was used (i.e., each time the repository was modified).  </dd> 
 
<dd><b>-e</b></dd> 
 
<dd>Everything (all record types). Equivalent to specifying <b>-x</b> with all record types. Of course, <b>-e</b> will also include record types which are added in a future version of <b>cvs</b>; if you are writing a script which can only handle certain record types, you'll want to specify <b>-x</b>.  </dd> 
 
<dd><b>-m </b><i>module</i><b></b></dd> 
 
<dd>Report on a particular module. (You can meaningfully use <b>-m</b> more than once on the command line.)  </dd> 
 
<dd><b>-o</b></dd> 
 
<dd>Report on checked-out modules. This is the default report type.  </dd> 
 
<dd><b>-T</b></dd> 
 
<dd>Report on all tags.  </dd> 
 
<dd><b>-x </b><i>type</i><b></b></dd> 
 
<dd>Extract a particular set of record types <i>type</i> from the <b>cvs</b> history. The types are indicated by single letters, which you may specify in combination. <p>Certain commands have a single record type:</p>  </dd> 
 
<dd><b>F</b></dd> 
 
<dd>release</dd> 
 
<dd><b>O</b></dd> 
 
<dd>checkout</dd> 
 
<dd><b>E</b></dd> 
 
<dd>export</dd> 
 
<dd><b>T</b></dd> 
 
<dd>rtag <p>One of five record types may result from an update:</p>  </dd> 
 
<dd><b>C</b></dd> 
 
<dd>A merge was necessary but collisions were detected (requiring manual merging).</dd> 
 
<dd><b>G</b></dd> 
 
<dd>A merge was necessary and it succeeded.</dd> 
 
<dd><b>U</b></dd> 
 
<dd>A working file was copied from the repository.</dd> 
 
<dd><b>P</b></dd> 
 
<dd>A working file was patched to match the repository.</dd> 
 
<dd><b>W</b></dd> 
 
<dd>The working copy of a file was deleted during update (because it was gone from the repository). <p>One of three record types results from commit:</p>  </dd> 
 
<dd><b>A</b></dd> 
 
<dd>A file was added for the first time.</dd> 
 
<dd><b>M</b></dd> 
 
<dd>A file was modified.</dd> 
 
<dd><b>R</b></dd> 
 
<dd>A file was removed. <p>The options shown as <b>-flags</b> constrain or expand the report without requiring option arguments:</p>  </dd> 
 
<dd><b>-a</b></dd> 
 
<dd>Show data for all users (the default is to show data only for the user executing <b>history</b>).  </dd> 
 
<dd><b>-l</b></dd> 
 
<dd>Show last modification only.  </dd> 
 
<dd><b>-w</b></dd> 
 
<dd>Show only the records for modifications done from the same working directory where <b>history</b> is executing. <p>The options shown as <b>-options </b><i>args</i><b></b> constrain the report based on an argument:</p>  </dd> 
 
<dd><b>-b </b><i>str</i><b></b></dd> 
 
<dd>Show data back to a record containing the string <i>str</i> in either the module name, the file name, or the repository path.  </dd> 
 
<dd><b>-D </b><i>date</i><b></b></dd> 
 
<dd>Show data since <i>date</i>. This is slightly different from the normal use of <b>-D </b><i>date</i><b></b>, which selects the newest revision older than <i>date</i>.  </dd> 
 
<dd><b>-f </b><i>file</i><b></b></dd> 
 
<dd>Show data for a particular file (you can specify several <b>-f</b> options on the same command line). This is equivalent to specifying the file on the command line.  </dd> 
 
<dd><b>-n </b><i>module</i><b></b></dd> 
 
<dd>Show data for a particular module (you can specify several <b>-n</b> options on the same command line).  </dd> 
 
<dd><b>-p </b><i>repository</i><b></b></dd> 
 
<dd>Show data for a particular source repository (you can specify several <b>-p</b> options on the same command line).  </dd> 
 
<dd><b>-r </b><i>rev</i><b></b></dd> 
 
<dd>Show records referring to revisions since the revision or tag named <i>rev</i> appears in individual <b>rcs</b> files. Each <b>rcs</b> file is searched for the revision or tag.  </dd> 
 
<dd><b>-t </b><i>tag</i><b></b></dd> 
 
<dd>Show records since tag <i>tag</i> was last added to the history file. This differs from the <b>-r</b> flag above in that it reads only the history file, not the <b>rcs</b> files, and is much faster.  </dd> 
 
<dd><b>-u </b><i>name</i><b></b></dd> 
 
<dd>Show records for user <i>name</i>.  </dd> 
 
<dd><b>-z </b><i>timezone</i><b></b></dd> 
 
<dd>Show times in the selected records using the specified time zone instead of UTC.  </dd>
</dl> <h2>import</h2> <h3>Import sources into CVS</h3>
<ul> <li>Synopsis: import [-options] repository vendortag releasetag...</li> <li>Requires: Repository, source distribution directory.</li> <li>Changes: repository. <p>Use <b>import</b> to incorporate an entire source distribution from an outside source (e.g., a source vendor) into your source repository directory. You can use this command both for initial creation of a repository, and for wholesale updates to the module from the outside source. See cvs(GNU) node 'Tracking sources', for a discussion on this subject.</p> <p>The <i>repository</i> argument gives a directory name (or a path to a directory) under the <b>cvs</b> root directory for repositories; if the directory did not exist, import creates it.</p> <p>When you use import for updates to source that has been modified in your source repository (since a prior import), it will notify you of any files that conflict in the two branches of development; use <b>checkout</b> <b>-j</b> to reconcile the differences, as import instructs you to do.</p> <p>If <b>cvs</b> decides a file should be ignored (see cvs(GNU) node 'cvsignore'), it does not import it and prints <b>I </b> followed by the filename (see cvs(GNU) node 'import output', for a complete description of the output).</p> <p>If the file <b>$CVSROOT/CVSROOT/cvswrappers</b> exists, any file whose names match the specifications in that file will be treated as packages and the appropriate filtering will be performed on the file/directory before being imported. See cvs(GNU) node 'Wrappers'.</p> <p>The outside source is saved in a first-level branch, by default 1.1.1. Updates are leaves of this branch; for example, files from the first imported collection of source will be revision 1.1.1.1, then files from the first imported update will be revision 1.1.1.2, and so on.</p> <p>At least three arguments are required. <i>repository</i> is needed to identify the collection of source. <i>vendortag</i> is a tag for the entire branch (e.g., for 1.1.1). You must also specify at least one <i>releasetag</i> to uniquely identify the files at the leaves created each time you execute <b>import</b>. The <i>releasetag</i> should be new, not previously existing in the repository file, and uniquely identify the imported release,</p> <p>Note that <b>import</b> does <i>not</i> change the directory in which you invoke it. In particular, it does not set up that directory as a <b>cvs</b> working directory; if you want to work with the sources import them first and then check them out into a different directory (see cvs(GNU) node 'Getting the source').</p>  </li>
</ul> <h2>import options</h2>
<p>This standard option is supported by <b>import</b> (see cvs(GNU) node 'Common options', for a complete description):</p>

<dl> 
 
<dd><b>-m </b><i>message</i><b></b></dd> 
 
<dd>Use <i>message</i> as log information, instead of invoking an editor. <p>There are the following additional special options.</p>  </dd> 
 
<dd><b>-b </b><i>branch</i><b></b></dd> 
 
<dd>See cvs(GNU) node 'Multiple vendor branches'.  </dd> 
 
<dd><b>-k </b><i>subst</i><b></b></dd> 
 
<dd>Indicate the keyword expansion mode desired. This setting will apply to all files created during the import, but not to any files that previously existed in the repository. See cvs(GNU) node 'Substitution modes', for a list of valid <b>-k</b> settings.  </dd> 
 
<dd><b>-I </b><i>name</i><b></b></dd> 
 
<dd>Specify file names that should be ignored during import. You can use this option repeatedly. To avoid ignoring any files at all (even those ignored by default), specify `-I !'. <p><i>name</i> can be a file name pattern of the same type that you can specify in the <b>.cvsignore</b> file. See cvs(GNU) node 'cvsignore'.</p>  </dd> 
 
<dd><b>-W </b><i>spec</i><b></b></dd> 
 
<dd>Specify file names that should be filtered during import. You can use this option repeatedly. <p><i>spec</i> can be a file name pattern of the same type that you can specify in the <b>.cvswrappers</b> file. See cvs(GNU) node 'Wrappers'.</p>  </dd> 
 
<dd><b>-X</b></dd> 
 
<dd>Modify the algorithm used by <b>cvs</b> when importing new files so that new files do not immediately appear on the main trunk. <p>Specifically, this flag causes <b>cvs</b> to mark new files as if they were deleted on the main trunk, by taking the following steps for each file in addition to those normally taken on import: creating a new revision on the main trunk indicating that the new file is <b>dead</b>, resetting the new file's default branch, and placing the file in the Attic (see cvs(GNU) node 'Attic') directory.</p> <p>Setting the <b>ImportNewFilesToVendorBranchOnly</b> option in CVSROOT/config (see cvs(GNU) node 'config') forces use of this option on a repository-wide basis.</p>  </dd>
</dl> <h2>import output</h2>
<p><b>import</b> keeps you informed of its progress by printing a line for each file, preceded by one character indicating the status of the file:</p>

<dl> 
 
<dd><b>U </b><i>file</i><b></b></dd> 
 
<dd>The file already exists in the repository and has not been locally modified; a new revision has been created (if necessary).  </dd> 
 
<dd><b>N </b><i>file</i><b></b></dd> 
 
<dd>The file is a new file which has been added to the repository.  </dd> 
 
<dd><b>C </b><i>file</i><b></b></dd> 
 
<dd>The file already exists in the repository but has been locally modified; you will have to merge the changes.  </dd> 
 
<dd><b>I </b><i>file</i><b></b></dd> 
 
<dd>The file is being ignored (see cvs(GNU) node 'cvsignore').  </dd> 
 
<dd><b>L </b><i>file</i><b></b></dd> 
 
<dd>The file is a symbolic link; <b>cvs import</b> ignores symbolic links. People periodically suggest that this behavior should be changed, but if there is a consensus on what it should be changed to, it is not apparent. (Various options in the <b>modules</b> file can be used to recreate symbolic links on checkout, update, etc.; see cvs(GNU) node 'modules'.)  </dd>
</dl> <h2>import examples</h2>
<p>See cvs(GNU) node 'Tracking sources', and cvs(GNU) node 'From files'.</p>
 <h2>log</h2> <h3>Print out history information for files</h3>
<ul> <li>Synopsis: log [options] [files...] <p>rlog [options] [files...]</p> </li> <li>Requires: repository, working directory.</li> <li>Changes: nothing. <p>Display log information for files. <b>log</b> used to call the <b>rcs</b> utility <b>rlog</b>. Although this is no longer true in the current sources, this history determines the format of the output and the options, which are not quite in the style of the other <b>cvs</b> commands.</p> <p>The output includes the location of the <b>rcs</b> file, the <i>head</i> revision (the latest revision on the trunk), all symbolic names (tags) and some other things. For each revision, the revision number, the date, the author, the number of lines added/deleted, the commitid and the log message are printed. All dates are displayed in local time at the client. This is typically specified in the <b>$TZ</b> environment variable, which can be set to govern how <b>log</b> displays dates.</p> <p><i>Note: </i><b>log</b><i> uses </i><b>-R</b><i> in a way that conflicts</i> <i>with the normal use inside </i><b>cvs</b><i> (see cvs(GNU) node 'Common options').</i></p>  </li>
</ul> <h2>log options</h2>
<p>By default, <b>log</b> prints all information that is available. All other options restrict the output. Note that the revision selection options (<b>-d</b>, <b>-r</b>, <b>-s</b>, and <b>-w</b>) have no effect, other than possibly causing a search for files in Attic directories, when used in conjunction with the options that restrict the output to only <b>log</b> header fields (<b>-b</b>, <b>-h</b>, <b>-R</b>, and <b>-t</b>) unless the <b>-S</b> option is also specified.</p>

<dl> 
 
<dd><b>-b</b></dd> 
 
<dd>Print information about the revisions on the default branch, normally the highest branch on the trunk.  </dd> 
 
<dd><b>-d </b><i>dates</i><b></b></dd> 
 
<dd>Print information about revisions with a checkin date/time in the range given by the semicolon-separated list of dates. The date formats accepted are those accepted by the <b>-D</b> option to many other <b>cvs</b> commands (see cvs(GNU) node 'Common options'). Dates can be combined into ranges as follows:  </dd> 
 
<dd><b></b><i>d1</i><b>&lt;</b><i>d2</i><b></b></dd> 
 
 
 
<dd><b></b><i>d2</i><b>&gt;</b><i>d1</i><b></b></dd> 
 
<dd>Select the revisions that were deposited between <i>d1</i> and <i>d2</i>.  </dd> 
 
<dd><b>&lt;</b><i>d</i><b></b></dd> 
 
 
 
<dd><b></b><i>d</i><b>&gt;</b></dd> 
 
<dd>Select all revisions dated <i>d</i> or earlier.  </dd> 
 
<dd><b></b><i>d</i><b>&lt;</b></dd> 
 
 
 
<dd><b>&gt;</b><i>d</i><b></b></dd> 
 
<dd>Select all revisions dated <i>d</i> or later.  </dd> 
 
<dd><b></b><i>d</i><b></b></dd> 
 
<dd>Select the single, latest revision dated <i>d</i> or earlier. <p>The <b>&gt;</b> or <b>&lt;</b> characters may be followed by <b>=</b> to indicate an inclusive range rather than an exclusive one.</p> <p>Note that the separator is a semicolon (;).</p>  </dd> 
 
<dd><b>-h</b></dd> 
 
<dd>Print only the name of the <b>rcs</b> file, name of the file in the working directory, head, default branch, access list, locks, symbolic names, and suffix.  </dd> 
 
<dd><b>-l</b></dd> 
 
<dd>Local; run only in current working directory. (Default is to run recursively).  </dd> 
 
<dd><b>-N</b></dd> 
 
<dd>Do not print the list of tags for this file. This option can be very useful when your site uses a lot of tags, so rather than &quot;more&quot;'ing over 3 pages of tag information, the log information is presented without tags at all.  </dd> 
 
<dd><b>-R</b></dd> 
 
<dd>Print only the name of the <b>rcs</b> file.  </dd> 
 
<dd><b>-r</b><i>revisions</i><b></b></dd> 
 
<dd>Print information about revisions given in the comma-separated list <i>revisions</i> of revisions and ranges. The following table explains the available range formats:  </dd> 
 
<dd><b></b><i>rev1</i><b>:</b><i>rev2</i><b></b></dd> 
 
<dd>Revisions <i>rev1</i> to <i>rev2</i> (which must be on the same branch).  </dd> 
 
<dd><b></b><i>rev1</i><b>::</b><i>rev2</i><b></b></dd> 
 
<dd>The same, but excluding <i>rev1</i>.  </dd> 
 
<dd><b>:</b><i>rev</i><b></b></dd> 
 
 
 
<dd><b>::</b><i>rev</i><b></b></dd> 
 
<dd>Revisions from the beginning of the branch up to and including <i>rev</i>.  </dd> 
 
<dd><b></b><i>rev</i><b>:</b></dd> 
 
<dd>Revisions starting with <i>rev</i> to the end of the branch containing <i>rev</i>.  </dd> 
 
<dd><b></b><i>rev</i><b>::</b></dd> 
 
<dd>Revisions starting just after <i>rev</i> to the end of the branch containing <i>rev</i>.  </dd> 
 
<dd><b></b><i>branch</i><b></b></dd> 
 
<dd>An argument that is a branch means all revisions on that branch.  </dd> 
 
<dd><b></b><i>branch1</i><b>:</b><i>branch2</i><b></b></dd> 
 
 
 
<dd><b></b><i>branch1</i><b>::</b><i>branch2</i><b></b></dd> 
 
<dd>A range of branches means all revisions on the branches in that range.  </dd> 
 
<dd><b></b><i>branch</i><b>.</b></dd> 
 
<dd>The latest revision in <i>branch</i>. <p>A bare <b>-r</b> with no revisions means the latest revision on the default branch, normally the trunk. There can be no space between the <b>-r</b> option and its argument.</p>  </dd> 
 
<dd><b>-S</b></dd> 
 
<dd>Suppress the header if no revisions are selected.  </dd> 
 
<dd><b>-s </b><i>states</i><b></b></dd> 
 
<dd>Print information about revisions whose state attributes match one of the states given in the comma-separated list <i>states</i>. Individual states may be any text string, though <b>cvs</b> commonly only uses two states, <b>Exp</b> and <b>dead</b>. See cvs(GNU) node 'admin options' for more information.  </dd> 
 
<dd><b>-t</b></dd> 
 
<dd>Print the same as <b>-h</b>, plus the descriptive text.  </dd> 
 
<dd><b>-w</b><i>logins</i><b></b></dd> 
 
<dd>Print information about revisions checked in by users with login names appearing in the comma-separated list <i>logins</i>. If <i>logins</i> is omitted, the user's login is assumed. There can be no space between the <b>-w</b> option and its argument. <p><b>log</b> prints the intersection of the revisions selected with the options <b>-d</b>, <b>-s</b>, and <b>-w</b>, intersected with the union of the revisions selected by <b>-b</b> and <b>-r</b>.</p>  </dd>
</dl> <h2>log examples</h2>
<p>Since <b>log</b> shows dates in local time, you might want to see them in Coordinated Universal Time (UTC) or some other timezone. To do this you can set your <b>$TZ</b> environment variable before invoking <b>cvs</b>:</p>

<dl> 
 
<dd>$ TZ=UTC cvs log foo.c</dd> 
 
<dd>$ TZ=EST cvs log bar.c</dd> 
 
<dd>(If you are using a <b>csh</b>-style shell, like <b>tcsh</b>, you would need to prefix the examples above with <b>env</b>.)  </dd>
</dl> <h2>ls &amp; rls</h2> <h3>List files in the repository</h3>
<ul> <li>ls [-e | -l] [-RP] [-r tag[:date]] [-D date] [path...] <p>rls [-e | -l] [-RP] [-r tag[:date]] [-D date] [path...]</p> </li> <li>Requires: repository for <b>rls</b>, repository &amp; working directory for <b>ls</b>.</li> <li>Changes: nothing.</li> <li>Synonym: <b>dir</b> &amp; <b>list</b> are synonyms for <b>ls</b> and <b>rdir</b> &amp; <b>rlist</b> are synonyms for <b>rls</b>. <p>The <b>ls</b> and <b>rls</b> commands are used to list files and directories in the repository.</p> <p>By default <b>ls</b> lists the files and directories that belong in your working directory, what would be there after an <b>update</b>.</p> <p>By default <b>rls</b> lists the files and directories on the tip of the trunk in the topmost directory of the repository.</p> <p>Both commands accept an optional list of file and directory names, relative to the working directory for <b>ls</b> and the topmost directory of the repository for <b>rls</b>. Neither is recursive by default.</p>  </li>
</ul> <h2>ls &amp; rls options</h2>
<p>These standard options are supported by <b>ls</b> &amp; <b>rls</b>:</p>

<dl> 
 
<dd><b>-d</b></dd> 
 
<dd>Show dead revisions (with tag when specified).  </dd> 
 
<dd><b>-e</b></dd> 
 
<dd>Display in CVS/Entries format. This format is meant to remain easily parsable by automation.  </dd> 
 
<dd><b>-l</b></dd> 
 
<dd>Display all details.  </dd> 
 
<dd><b>-P</b></dd> 
 
<dd>Don't list contents of empty directories when recursing.  </dd> 
 
<dd><b>-R</b></dd> 
 
<dd>List recursively.  </dd> 
 
<dd><b>-r </b><i>tag</i><b>[:</b><i>date</i><b>]</b></dd> 
 
<dd>Show files specified by <i>tag</i> or, when <i>date</i> is specified and <i>tag</i> is a branch tag, the version from the branch <i>tag</i> as it existed on <i>date</i>. See cvs(GNU) node 'Common options'.  </dd> 
 
<dd><b>-D </b><i>date</i><b></b></dd> 
 
<dd>Show files from date.  </dd>
</dl> <h2>rls examples</h2>

<dl> 
 
<dd>$ cvs rls</dd> 
 
<dd>cvs rls: Listing module: `.'</dd> 
 
<dd>CVSROOT</dd> 
 
<dd>first-dir</dd> 
 
 
 
<dd>$ cvs rls CVSROOT</dd> 
 
<dd>cvs rls: Listing module: `CVSROOT'</dd> 
 
<dd>checkoutlist</dd> 
 
<dd>commitinfo</dd> 
 
<dd>config</dd> 
 
<dd>cvswrappers</dd> 
 
<dd>loginfo</dd> 
 
<dd>modules</dd> 
 
<dd>notify</dd> 
 
<dd>rcsinfo</dd> 
 
<dd>taginfo</dd> 
 
<dd>verifymsg  </dd> 
 

</dl> <h2>rdiff</h2> <h3>Create 'patch' format diffs between revisions</h3>
<ul> <li>rdiff [-flags] [-V vn] (-r tag1[:date1] | -D date1) [-r tag2[:date2] | -D date2] modules...</li> <li>Requires: repository.</li> <li>Changes: nothing.</li> <li>Synonym: patch <p>Builds a Larry Wall format <a href="/docs/linux/man/1-patch/">patch</a>(1) file between two releases, that can be fed directly into the <b>patch</b> program to bring an old release up-to-date with the new release. (This is one of the few <b>cvs</b> commands that operates directly from the repository, and doesn't require a prior checkout.) The diff output is sent to the standard output device.</p> <p>You can specify (using the standard <b>-r</b> and <b>-D</b> options) any combination of one or two revisions or dates. If only one revision or date is specified, the patch file reflects differences between that revision or date and the current head revisions in the <b>rcs</b> file.</p> <p>Note that if the software release affected is contained in more than one directory, then it may be necessary to specify the <b>-p</b> option to the <b>patch</b> command when patching the old sources, so that <b>patch</b> is able to find the files that are located in other directories.</p>  </li>
</ul> <h2>rdiff options</h2>
<p>These standard options are supported by <b>rdiff</b> (see cvs(GNU) node 'Common options', for a complete description of them):</p>

<dl> 
 
<dd><b>-D </b><i>date</i><b></b></dd> 
 
<dd>Use the most recent revision no later than <i>date</i>.  </dd> 
 
<dd><b>-f</b></dd> 
 
<dd>If no matching revision is found, retrieve the most recent revision (instead of ignoring the file).  </dd> 
 
<dd><b>-k </b><i>kflag</i><b></b></dd> 
 
<dd>Process keywords according to <i>kflag</i>. See cvs(GNU) node 'Keyword substitution'.  </dd> 
 
<dd><b>-l</b></dd> 
 
<dd>Local; don't descend subdirectories.  </dd> 
 
<dd><b>-R</b></dd> 
 
<dd>Examine directories recursively. This option is on by default.  </dd> 
 
<dd><b>-r </b><i>tag</i><b></b></dd> 
 
<dd>Use the revision specified by <i>tag</i>, or when <i>date</i> is specified and <i>tag</i> is a branch tag, the version from the branch <i>tag</i> as it existed on <i>date</i>. See cvs(GNU) node 'Common options'. <p>In addition to the above, these options are available:</p>  </dd> 
 
<dd><b>-c</b></dd> 
 
<dd>Use the context diff format. This is the default format.  </dd> 
 
<dd><b>-p</b></dd> 
 
<dd>Show which C function each change is in.  </dd> 
 
<dd><b>-s</b></dd> 
 
<dd>Create a summary change report instead of a patch. The summary includes information about files that were changed or added between the releases. It is sent to the standard output device. This is useful for finding out, for example, which files have changed between two dates or revisions.  </dd> 
 
<dd><b>-t</b></dd> 
 
<dd>A diff of the top two revisions is sent to the standard output device. This is most useful for seeing what the last change to a file was.  </dd> 
 
<dd><b>-u</b></dd> 
 
<dd>Use the unidiff format for the context diffs. Remember that old versions of the <b>patch</b> program can't handle the unidiff format, so if you plan to post this patch to the net you should probably not use <b>-u</b>.  </dd> 
 
<dd><b>-V </b><i>vn</i><b></b></dd> 
 
<dd>Expand keywords according to the rules current in <b>rcs</b> version <i>vn</i> (the expansion format changed with <b>rcs</b> version 5). Note that this option is no longer accepted. <b>cvs</b> will always expand keywords the way that <b>rcs</b> version 5 does.  </dd>
</dl> <h2>rdiff examples</h2>
<p>Suppose you receive mail from foo@example.net asking for an update from release 1.2 to 1.4 of the tc compiler. You have no such patches on hand, but with <b>cvs</b> that can easily be fixed with a command such as this:</p>

<dl> 
 
<dd>$ cvs rdiff -c -r FOO1_2 -r FOO1_4 tc | \</dd> 
 
<dd>$$ Mail -s 'The patches you asked for' foo@example.net</dd> 
 
<dd>Suppose you have made release 1.3, and forked a branch called <b>R_1_3fix</b> for bug fixes. <b>R_1_3_1</b> corresponds to release 1.3.1, which was made some time ago. Now, you want to see how much development has been done on the branch. This command can be used:   </dd> 
 
<dd>$ cvs patch -s -r R_1_3_1 -r R_1_3fix module-name</dd> 
 
<dd>cvs rdiff: Diffing module-name</dd> 
 
<dd>File ChangeLog,v changed from revision 1.52.2.5 to 1.52.2.6</dd> 
 
<dd>File foo.c,v changed from revision 1.52.2.3 to 1.52.2.4</dd> 
 
<dd>File bar.h,v changed from revision 1.29.2.1 to 1.2</dd> 
 

</dl> <h2>release</h2> <h3>Indicate that a directory is no longer in use</h3>
<ul> <li>release [-d] directories...</li> <li>Requires: Working directory.</li> <li>Changes: Working directory, history log. <p>This command is meant to safely cancel the effect of <b>cvs checkout</b>. Since <b>cvs</b> doesn't lock files, it isn't strictly necessary to use this command. You can always simply delete your working directory, if you like; but you risk losing changes you may have forgotten, and you leave no trace in the <b>cvs</b> history file (see cvs(GNU) node 'history file') that you've abandoned your checkout.</p> <p>Use <b>cvs release</b> to avoid these problems. This command checks that no uncommitted changes are present; that you are executing it from immediately above a <b>cvs</b> working directory; and that the repository recorded for your files is the same as the repository defined in the module database.</p> <p>If all these conditions are true, <b>cvs release</b> leaves a record of its execution (attesting to your intentionally abandoning your checkout) in the <b>cvs</b> history log.</p>  </li>
</ul> <h2>release options</h2>
<p>The <b>release</b> command supports one command option:</p>

<dl> 
 
<dd><b>-d</b></dd> 
 
<dd>Delete your working copy of the file if the release succeeds. If this flag is not given your files will remain in your working directory. <p><i>WARNING: The </i><b>release</b><i> command deletes</i> <i>all directories and files recursively. This</i> <i>has the very serious side-effect that any directory</i> <i>that you have created inside your checked-out sources,</i> <i>and not added to the repository (using the </i><b>add</b><i></i> <i>command; see cvs(GNU) node 'Adding files') will be silently deleted—even</i> <i>if it is non-empty!</i></p>  </dd>
</dl> <h2>release output</h2>
<p>Before <b>release</b> releases your sources it will print a one-line message for any file that is not up-to-date.</p>

<dl> 
 
<dd><b>U </b><i>file</i><b></b></dd> 
 
 
 
<dd><b>P </b><i>file</i><b></b></dd> 
 
<dd>There exists a newer revision of this file in the repository, and you have not modified your local copy of the file (<b>U</b> and <b>P</b> mean the same thing).  </dd> 
 
<dd><b>A </b><i>file</i><b></b></dd> 
 
<dd>The file has been added to your private copy of the sources, but has not yet been committed to the repository. If you delete your copy of the sources this file will be lost.  </dd> 
 
<dd><b>R </b><i>file</i><b></b></dd> 
 
<dd>The file has been removed from your private copy of the sources, but has not yet been removed from the repository, since you have not yet committed the removal. See cvs(GNU) node 'commit'.  </dd> 
 
<dd><b>M </b><i>file</i><b></b></dd> 
 
<dd>The file is modified in your working directory. There might also be a newer revision inside the repository.  </dd> 
 
<dd><b>? </b><i>file</i><b></b></dd> 
 
<dd><i>file</i> is in your working directory, but does not correspond to anything in the source repository, and is not in the list of files for <b>cvs</b> to ignore (see the description of the <b>-I</b> option, and see cvs(GNU) node 'cvsignore'). If you remove your working sources, this file will be lost.  </dd>
</dl> <h2>release examples</h2>
<p>Release the <b>tc</b> directory, and delete your local working copy of the files.</p>

<dl> 
 
<dd>$ cd .. # You must stand immediately above the</dd> 
 
<dd># sources when you issue <b>cvs release</b>.</dd> 
 
<dd>$ cvs release -d tc</dd> 
 
<dd>You have [0] altered files in this repository.</dd> 
 
<dd>Are you sure you want to release (and delete) directory `tc': y</dd> 
 
<dd>$</dd> 
 

</dl> <h2>server &amp; pserver</h2> <h3>Act as a server for a client on stdin/stdout</h3>
<ul> <li>pserver [-c path] <p>server [-c path]</p> </li> <li>Requires: repository, client conversation on stdin/stdout</li> <li>Changes: Repository or, indirectly, client working directory. <p>The <b>cvs</b> <b>server</b> and <b>pserver</b> commands are used to provide repository access to remote clients and expect a client conversation on stdin &amp; stdout. Typically these commands are launched from <b>inetd</b> or via <b>ssh</b> (see cvs(GNU) node 'Remote repositories').</p> <p><b>server</b> expects that the client has already been authenticated somehow, typically via <b>ssh</b>, and <b>pserver</b> attempts to authenticate the client itself.</p> <p>Only one option is available with the <b>server</b> and <b>pserver</b> commands:</p>  </li>
</ul>
<dl> 
 
<dd><b>-c path</b></dd> 
 
<dd>Load configuration from the given <i>path</i> rather than from the default location <b>$CVSROOT/CVSROOT/config</b> (see cvs(GNU) node 'config'). <i>path</i> must be <b>/etc/cvs.conf</b> or prefixed by <b>/etc/cvs/</b>. This option is supported beginning with <b>cvs</b> release 1.12.13.  </dd>
</dl> <h2>suck</h2> <h3>Download RCS</h3>
<ul> <li>suck module/pa/th</li> <li>Requires: repository <p>Locates the file module/pa/th,v or module/pa/Attic/th,v and downloads it raw as RCS comma-v file.</p> <p>Output consists of the real pathname of the comma-v file, relative to the CVS repository, followed by a newline and the binary file content immediately thereafter.</p>  </li>
</ul> <h2>update</h2> <h3>Bring work tree in sync with repository</h3>
<ul> <li>update [-ACdflPpR] [-I name] [-j rev [-j rev]] [-k kflag] [-r tag[:date] | -D date] [-W spec] files...</li> <li>Requires: repository, working directory.</li> <li>Changes: working directory. <p>After you've run checkout to create your private copy of source from the common repository, other developers will continue changing the central source. From time to time, when it is convenient in your development process, you can use the <b>update</b> command from within your working directory to reconcile your work with any revisions applied to the source repository since your last checkout or update. Without the <b>-C</b> option, <b>update</b> will also merge any differences between the local copy of files and their base revisions into any destination revisions specified with <b>-r</b>, <b>-D</b>, or <b>-A</b>.</p>  </li>
</ul> <h2>update options</h2>
<p>These standard options are available with <b>update</b> (see cvs(GNU) node 'Common options', for a complete description of them):</p>

<dl> 
 
<dd><b>-D date</b></dd> 
 
<dd>Use the most recent revision no later than <i>date</i>. This option is sticky, and implies <b>-P</b>. See cvs(GNU) node 'Sticky tags', for more information on sticky tags/dates.  </dd> 
 
<dd><b>-f</b></dd> 
 
<dd>Only useful with the <b>-D</b> or <b>-r</b> flags. If no matching revision is found, retrieve the most recent revision (instead of ignoring the file).  </dd> 
 
<dd><b>-k </b><i>kflag</i><b></b></dd> 
 
<dd>Process keywords according to <i>kflag</i>. See cvs(GNU) node 'Keyword substitution'. This option is sticky; future updates of this file in this working directory will use the same <i>kflag</i>. The <b>status</b> command can be viewed to see the sticky options. See cvs(GNU) node 'Invoking CVS', for more information on the <b>status</b> command.  </dd> 
 
<dd><b>-l</b></dd> 
 
<dd>Local; run only in current working directory. See cvs(GNU) node 'Recursive behavior'.  </dd> 
 
<dd><b>-P</b></dd> 
 
<dd>Prune empty directories. See cvs(GNU) node 'Moving directories'.  </dd> 
 
<dd><b>-p</b></dd> 
 
<dd>Pipe files to the standard output.  </dd> 
 
<dd><b>-R</b></dd> 
 
<dd>Update directories recursively (default). See cvs(GNU) node 'Recursive behavior'.  </dd> 
 
<dd><b>-r </b><i>tag</i><b>[:</b><i>date</i><b>]</b></dd> 
 
<dd>Retrieve the revisions specified by <i>tag</i> or, when <i>date</i> is specified and <i>tag</i> is a branch tag, the version from the branch <i>tag</i> as it existed on <i>date</i>. This option is sticky, and implies <b>-P</b>. See cvs(GNU) node 'Sticky tags', for more information on sticky tags/dates. Also see cvs(GNU) node 'Common options'. <p>These special options are also available with <b>update</b>.</p>  </dd> 
 
<dd><b>-A</b></dd> 
 
<dd>Reset any sticky tags, dates, or <b>-k</b> options. See cvs(GNU) node 'Sticky tags', for more information on sticky tags/dates.  </dd> 
 
<dd><b>-C</b></dd> 
 
<dd>Overwrite locally modified files with clean copies from the repository (the modified file is saved in <b>.#</b><i>file</i><b>.</b><i>revision</i><b></b>, however).  </dd> 
 
<dd><b>-d</b></dd> 
 
<dd>Create any directories that exist in the repository if they're missing from the working directory. Normally, <b>update</b> acts only on directories and files that were already enrolled in your working directory. <p>This is useful for updating directories that were created in the repository since the initial checkout; but it has an unfortunate side effect. If you deliberately avoided certain directories in the repository when you created your working directory (either through use of a module name or by listing explicitly the files and directories you wanted on the command line), then updating with <b>-d</b> will create those directories, which may not be what you want.</p>  </dd> 
 
<dd><b>-I </b><i>name</i><b></b></dd> 
 
<dd>Ignore files whose names match <i>name</i> (in your working directory) during the update. You can specify <b>-I</b> more than once on the command line to specify several files to ignore. Use <b>-I !</b> to avoid ignoring any files at all. See cvs(GNU) node 'cvsignore', for other ways to make <b>cvs</b> ignore some files.  </dd> 
 
<dd><b>-W</b><i>spec</i><b></b></dd> 
 
<dd>Specify file names that should be filtered during update. You can use this option repeatedly. <p><i>spec</i> can be a file name pattern of the same type that you can specify in the <b>.cvswrappers</b> file. See cvs(GNU) node 'Wrappers'.</p>  </dd> 
 
<dd><b>-j</b><i>revision</i><b></b></dd> 
 
<dd>With two <b>-j</b> options, merge changes from the revision specified with the first <b>-j</b> option to the revision specified with the second <b>j</b> option, into the working directory. <p>With one <b>-j</b> option, merge changes from the ancestor revision to the revision specified with the <b>-j</b> option, into the working directory. The ancestor revision is the common ancestor of the revision which the working directory is based on, and the revision specified in the <b>-j</b> option.</p> <p>Note that using a single <b>-j </b><i>tagname</i><b></b> option rather than <b>-j </b><i>branchname</i><b></b> to merge changes from a branch will often not remove files which were removed on the branch. See cvs(GNU) node 'Merging adds and removals', for more.</p> <p>In addition, each <b>-j</b> option can contain an optional date specification which, when used with branches, can limit the chosen revision to one within a specific date. An optional date is specified by adding a colon (:) to the tag: <b>-j</b><i>Symbolic_Tag</i><b>:</b><i>Date_Specifier</i><b></b>.</p> <p>See cvs(GNU) node 'Branching and merging'.</p>   </dd>
</dl> <h2>update output</h2>
<p><b>update</b> and <b>checkout</b> keep you informed of their progress by printing a line for each file, preceded by one character indicating the status of the file:</p>

<dl> 
 
<dd><b>U </b><i>file</i><b></b></dd> 
 
<dd>The file was brought up to date with respect to the repository. This is done for any file that exists in the repository but not in your working directory, and for files that you haven't changed but are not the most recent versions available in the repository.  </dd> 
 
<dd><b>P </b><i>file</i><b></b></dd> 
 
<dd>Like <b>U</b>, but the <b>cvs</b> server sends a patch instead of an entire file. This accomplishes the same thing as <b>U</b> using less bandwidth.  </dd> 
 
<dd><b>A </b><i>file</i><b></b></dd> 
 
<dd>The file has been added to your private copy of the sources, and will be added to the source repository when you run <b>commit</b> on the file. This is a reminder to you that the file needs to be committed.  </dd> 
 
<dd><b>R </b><i>file</i><b></b></dd> 
 
<dd>The file has been removed from your private copy of the sources, and will be removed from the source repository when you run <b>commit</b> on the file. This is a reminder to you that the file needs to be committed.  </dd> 
 
<dd><b>M </b><i>file</i><b></b></dd> 
 
<dd>The file is modified in your working directory. <p><b>M</b> can indicate one of two states for a file you're working on: either there were no modifications to the same file in the repository, so that your file remains as you last saw it; or there were modifications in the repository as well as in your copy, but they were merged successfully, without conflict, in your working directory.</p> <p><b>cvs</b> will print some messages if it merges your work, and a backup copy of your working file (as it looked before you ran <b>update</b>) will be made. The exact name of that file is printed while <b>update</b> runs.</p>  </dd> 
 
<dd><b>C </b><i>file</i><b></b></dd> 
 
<dd>A conflict was detected while trying to merge your changes to <i>file</i> with changes from the source repository. <i>file</i> (the copy in your working directory) is now the result of attempting to merge the two revisions; an unmodified copy of your file is also in your working directory, with the name <b>.#</b><i>file</i><b>.</b><i>revision</i><b></b> where <i>revision</i> is the revision that your modified file started from. Resolve the conflict as described in cvs(GNU) node 'Conflicts example'. (Note that some systems automatically purge files that begin with <b>.#</b> if they have not been accessed for a few days. If you intend to keep a copy of your original file, it is a very good idea to rename it.) Under <b>vms</b>, the file name starts with <b>__</b> rather than <b>.#</b>.  </dd> 
 
<dd><b>? </b><i>file</i><b></b></dd> 
 
<dd><i>file</i> is in your working directory, but does not correspond to anything in the source repository, and is not in the list of files for <b>cvs</b> to ignore (see the description of the <b>-I</b> option, and see cvs(GNU) node 'cvsignore').</dd>
</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Dick Grune</dt> 
<dd>Original author of the <b>cvs</b> shell script version posted to <b>comp.sources.unix</b> in the volume6 release of December, 1986. Credited with much of the <b>cvs</b> conflict resolution algorithms.</dd> 
<dt>Brian Berliner</dt> 
<dd>Coder and designer of the <b>cvs</b> program itself in April, 1989, based on the original work done by Dick.</dd> 
<dt>Jeff Polk</dt> 
<dd>Helped Brian with the design of the <b>cvs</b> module and vendor branch support and author of the <b>checkin</b>(<b>1</b>) shell script (the ancestor of <b>cvs import</b>).</dd> 
<dt>Larry Jones, Derek R. Price, and Mark D. Baushke</dt> 
<dd>Have helped maintain <b>cvs</b> for many years.</dd>
</dl>
<p>And many others too numerous to mention here.</p> <h2>SEE ALSO</h2>
<p>The most comprehensive manual for CVS is Version Management with CVS by Per Cederqvist et al. (see <i>NOTE</i> at top).</p>
<p>For CVS updates, more information on documentation, software related to CVS, development of CVS, and more, see: <br/>
</p>

<dl> 
 
<dd><b>http://www.nongnu.org/cvs/</b> <p><b>ci</b>(<b>1</b>), <b>co</b>(<b>1</b>), <b>cvs</b>(<b>5</b>), <b>cvsbug</b>(<b>8</b>), <b>diff</b>(<b>1</b>), <b>grep</b>(<b>1</b>), <b>patch</b>(<b>1</b>), <b>rcs</b>(<b>1</b>), <b>rcsdiff</b>(<b>1</b>), <b>rcsintro</b>(<b>1</b>), <b>rcsmerge</b>(<b>1</b>), <b>rlog</b>(<b>1</b>), <b>re_format</b>(<b>7</b>).</p> </dd> 
 
<dd>Note that MirBSD is the de-facto maintainer of GNU CVS 1.12 despite the upstream mailing lists continuing on their own.</dd>
</dl>
