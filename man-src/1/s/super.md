---
title: "super(1)"
name: "super"
section: "1"
letter: "s"
url: "/docs/linux/man/1-super/"
description: "super – execute commands setuid root."
---

<p>super – execute commands setuid root.</p> <h2>SYNOPSIS</h2>
<p>To execute a command: super [ -r reqpath] command [ args ] super [ -r reqpath] -o path [ args ] command [ args ]</p><p>To list available commands: super [-H|-f] [-S]</p><p>For usage and/or version information: super [-h] [-V]</p><p>For debugging and development: super -b super -c [ superfile ] super [-d|-D|-t] [-S] [MasqOptions] [-H|-f|command...]</p><p>MasqOptions:</p><pre><code>-F file
-T hh:mm/dayname
-G gid
-U uid
-M mach</code></pre><h2>DESCRIPTION</h2>
<p><b>Super</b> allows specified users to execute scripts (or other commands) as if they were root; or it can set the uid, gid, and/or supplementary groups on a per-command basis before executing the command. It is intended to be a secure alternative to making scripts setuid root. Super also allows ordinary users to supply commands for execution by others; these execute with the uid, gid, and groups of the user offering the command.</p>
<p><b>Super</b> consults a ``<i>super.tab</i>'' file to see if the user is allowed to execute the requested <i>command</i>. If permission is granted, <b>super</b> will exec <i>pgm </i>[ <i>args </i>], where <i>pgm</i> is the program that is associated with this <i>command.</i> (Root is allowed execution by default, but can still be denied if a rule excludes root. Ordinary users are disallowed execution by default.)</p>
<p>The most common sort of entry in a <i>super.tab</i> file pairs a simple <i>command</i> with a <i>pgm</i> path. But in fact, the command in the <i>super.tab</i> file is actually treated as a pattern, and <i>any</i> user-entered command that matches this pattern causes the associated <i>pgm</i> to be executed. If the listed <i>pgm</i> contains an asterisk, then the asterisk is replaced with the command entered by the user. One use of this is to let any program in a certain directory be executed by a user. For example, if the entry contains the command/pgm pairs <i>CommandPattern		Program</i> <br/> <b>scripts/*	→	/usr/local/super/*</b> <br/> <b>   *	→	/usr/local/somedir/*</b> <br/> then the translations made are <i>User's Command		Executed Program</i> <br/> <b>scripts/xyz	→	/usr/local/super/scripts/xyz</b> <br/> <b>xyz	→	/usr/local/somedir/xyz</b> <br/>
</p>
<p>Some commands can only be run after the user enters his or her password. These commands can then be run multiple times until some expiration time, at which point the password needs to be re-entered. The list of password-requiring commands and the password durations are set in the same file that records the valid users for each command.</p>
<p>If <i>command</i> is a symbolic link (or hard link, too) to the <b>super</b> program, then typing % <i>command args</i> <br/> is equivalent to typing % <b>super</b> <i>command args</i> <br/> (The <i>command</i> must not be <b>super</b>, or <b>super</b> will not recognize that it's being invoked via a link.)</p>
<p><b>Super</b> without any arguments will display the list of commands that may be executed by the user.</p>
<p>For security, the following precautions are taken before exec'ing:</p>
<dl> 
<dt>(a)</dt> 
<dd>all descriptors save 0,1,2 are closed;</dd> 
<dt>(b)</dt> 
<dd>all of the user's environment variables are discarded, save for TERM, LINES, and COLUMNS. If TERM contains any characters other than {-/:+._a-zA-Z0-9}, it is discarded. If LINES or COLUMNS contains any characters other than [0-9], it is discarded. To these are added reasonable values for:</dd>
</dl> <p>USER and LOGNAME: both are set to the username associated with the real uid of the program running under <b>super</b>;</p>
<p>HOME: set to the login directory of the user running <b>super</b>;</p>
<p>ORIG_USER, ORIG_LOGNAME, ORIG_HOME: the values of USER, LOGNAME, and HOME that refer to the user who invoked <b>super</b>. (These values are computed by <b>super</b>, and are not the values set by the caller, so they are a reliable description of the caller. These are normally the same values as USER, LOGNAME, and HOME, but they will differ if the super command changes uid or gid before executing the program.);</p>
<p>IFS: set to blank, tab, newline;</p>
<p>PATH: set to <i>/bin:/usr/bin</i>.</p>
<p>SUPERCMD: set to <i>command</i>.</p>
<p>additional environment variables as specified in the <i>super.tab</i> file (see below).</p><dl> 
<dt>(c)</dt> 
<dd>all signal handling is reset to the default.</dd>
</dl>
<p>If <i>Super</i> is executed without arguments, it will print the commands that the user may execute, one command per line. <b>Super -H</b> prints a long-winded description of each command that the user may execute. <br/> The <i>CmdPat</i> is the command pattern, and <i>FullPath</i> is the full path that will be executed. The super.tab file can specify initial arguments that that precede any user-supplied arguments; these arguments, if any, are printed after the <i>FullPath</i> column.</p> <h2>User-Defined Super.tab Files</h2>
<p>Ordinary users can supply their own super files. This lets users give well-controlled setuid/setgid access to their programs: the user who offers the program gets the assurance of safe IFS settings, safe environment variable settings, etc; and the user who executes the program knows that it will execute under the uid and gid of the offering user. If a <i>command</i> is entered in the form</p>
<p><b>super</b> <i>loginname</i><b>:</b><i>cmd</i></p><p><i>super</i> looks for <i>cmd</i> in the file <b>.supertab</b>, in the home directory of account <i>loginname</i>. The <i>cmd</i> will be executed using the uid, gid, and supplementary groups (if any) of user <i>loginname</i>.</p><p>The usual super options (such as <b>-H</b>) can be applied to a user's .supertab file. For example, help information about one command can be had by using: <b>super -H</b> <i>loginname</i><b>:</b><i>cmd</i> <br/> Likewise, help information about all of <i>loginname</i>'s commands can be obtained with: <b>super -H</b> <i>loginname</i><b>:</b> <br/>
</p>
<p>Links to per-user commands can be created and used in a manner similar to making symlinks to <i>super</i> itself. If <i>command</i> is a symbolic link to a user's .supertab file, and that .supertab file is</p> <p>(a)	executable, and <br/>
</p>
<p>(b)	begins with</p>
<p><b>#! /path/to/super -o</b></p> <p>then the following pair are completely equivalent:</p>
<p><i>%</i><b> super</b><i> loginname</i><b>:</b><i>command</i>
<br/>
<i>% command</i></p><p>If the <b>#!</b>-line would be longer than the typical Unix limit of 32 characters, you can instead start the .supertab file with:</p><pre>#! /bin/sh
# Keep this backslash -&gt; \
	exec /long/path/to/the/super/executable -o $0 ${1+&quot;$@&quot;}</pre><p>(The above takes advantage of the fact that super allows comments to be backslash-continued, but the shell doesn't.)</p><p>Per-user .supertab linking works as follows: if <i>/path/to/xyz</i> is a symlink to some user's .supertab file, and the .supertab file begins with <i>#! /path/to/super -o</i>, then the shell will invoke <i>super</i> with arguments something like</p>
<p><b>super -o /path/to/xyz [args]</b></p><p>Super checks that <i>/path/to/xyz</i> is a link to a real .supertab file, and then always turns the last part of the path (here <i>xyz</i>) into the command to execute.</p><p> <br/> <b>** Security Warning **</b> <br/> Note that if you use symlinks to a per-user .supertab file, then you must trust that the .supertab file will actually execute a super command, instead of doing something nasty. That is because <i>super</i> itself isn't invoked until the shell has opened the .supertab file and done whatever the .supertab file tells it to do. By contrast, the direct command <b>super</b><i> loginname</i><b>:</b><i>cmd</i> doesn't involve any shell processing of the .supertab file.</p> <h2>REGULAR OPTIONS</h2>
<dl> 
<dt><b>-V</b></dt> 
<dd>Print the super version number.</dd> 
<dt><b>-S</b></dt> 
<dd>When <b>super</b> prompts for a password, this forces it to prompt on stdin, even if the default (<b>/dev/tty</b>) is readable and writable. <i>Note:</i> This only applies to password-type authentication — that is, the older type of authentication wherein <b>super</b> itself prompts for the password; PAM authentication is handled by your system's PAM modules.</dd> 
<dt><b>-f</b></dt> 
<dd>This requests a list of available commands in a terse format useful for processing by scripts. (<b>-f</b> stands for facts, as in ``just the facts, m'am'').</dd> 
<dt><b>-r</b><i>reqpath</i></dt> 
<dd>Tells super to generate an error if the program associated with this <i>command</i> is not <i>reqpath.</i> This helps you write scripts that ensure that super only executes what they expect it to execute. See step 4 of the section, ``Creating Super Scripts'', for an example of its use.</dd> 
<dt><b>-H</b></dt> 
<dd>Causes <b>super</b> to print a verbose listing of the commands available to the user. It prints both the <i>command</i> and its translation to a program <i>pgm</i>. If the displayed <i>pgm</i> contains an asterisk, then the actual program executed is formed by replacing the asterisk with the <i>command</i> entered by the user. The following examples show the kinds of lines that may be displayed with the <b>-H</b> option: <p><i>Example 1.</i> <b>super skill</b> → <i>/usr/local/bin/skill</i></p> <p>Typing <b>super skill</b> will execute <b>/usr/local/bin/skill</b>.</p> <p><i>Example 2.</i> <b>super {lp*}</b> → <i>/usr/bin/*</i></p> <p>This example contains asterisks on both the left and right sides. The left side shows the valid pattern you must match to execute the command shown on the right-hand side. Usually, the right-hand side has no asterisk, just a full path to a command to execute. If there <i>is</i> an asterisk present, it is replaced by the command you entered, thereby forming the actual executed command. Thus, if you type <b>super lp</b><i>xxx</i> (where <i>xxx</i> is any string), <b>super</b> will execute <b>/usr/bin/lp</b><i>xxx.</i></p> <p><i>Example 3.</i> <b>super {co*}</b> → <i>/usr/bin/compress</i></p> <p>The asterisk on the left-hand side means you can enter <b>super co</b><i>xxx</i> (where <i>xxx</i> is any string), but since the right-hand side doesn't contain an asterisk, <b>co</b><i>xxx</i> will always execute <b>/usr/bin/compress</b>.</p> </dd> 
<dt><b>-t</b></dt> 
<dd>This enables ``test'' mode. It does all normal checks except for those requiring user input (passwords and variables that the user must enter), but doesn't execute any command. Instead, it exits with status code 0 if the command is ok to execute, else 1. All normal error message output is generated in the usual way, but no special debug messages are generated. Thus, it is a useful means for a script to check if a command is likely to work, and hence reasonable to exec super. Let's say that a script /usr/local/bin/foo wants to invoke itself using <i>super foo</i> (See the section ``Creating Super Scripts'' for how to avoid infinite loops when doing this!) the script can use the <b>-r</b> option to ensure that <i>super foo</i> refers to the correct file, and it can use test mode to ensure that <i>super foo</i> is a valid command: <br/> <pre>prog=`basename $0`
/usr/local/bin/super -t -r $0 $prog
case $? in
0 ) exec /usr/local/bin/super -t -r $0 $prog ;;
* ) echo &quot;Super $prog doesn't work!&quot;
    ... So take appropriate action ...
    ;;
esac</pre> </dd>
</dl> <h2>DEBUG AND DEVELOPMENT OPTIONS</h2>
<p>These options are useful when creating and debugging <i>super.tab</i> files. They have little or no value to the everyday user. With the exception of the <b>-b</b> option, they can be combined with the regular options, above.</p>
<dl> 
<dt><b>-b</b></dt> 
<dd>Print the names and values of built-in variables, then exit. Useful for administrators to learn the values against which builtin variables can be tested.</dd> 
<dt><b>-c</b>[<i>superfile</i>]</dt> 
<dd>Tells <i>super</i> to check the syntax of the entries in the <i>superfile</i>, but not to execute any command. If no <i>superfile</i> is given, the regular <i>super.tab</i> is checked. The exit code is 0 if the file's syntax is ok; otherwise the exit code is 1 (and an error message is printed). After modifying a super file, you should use this option to check its integrity. <p>Note that <i>super -c</i> isn't a complete check that you've correctly set up an entry, because you can create syntactically valid entries that don't do exactly what you want. Therefore, you should also use <i>super -d cmd</i> to make sure that the command you've entered will be executed with the correct arguments, uid, gid, umask, and so on.</p> </dd> 
<dt><b>-d</b></dt> 
<dd>This enables debug mode, in which case (a) debugging information is printed while checking a user for validity, and (b) the command isn't actually executed. Useful to check if a new entry in the <i>super.tab</i> file (see below) has been handled properly.</dd> 
<dt><b>-D</b></dt> 
<dd>Same as <b>-d</b>, plus prints more information about variables defined in the <i>super.tab</i> file.</dd> 
<dt><b>-F</b><i>superfile</i></dt> 
<dd>This option is only used for debugging, and lets you test a superfile before installing it. No command will actually be executed. It also turns on a non-verbose debugging, showing the matched command names and reasons for accepting or rejecting the command.</dd> 
<dt><b>-G</b><i>gid</i></dt> 
<dd>This option is also used for debugging, and tells <i>super</i> to act as if the caller's groupid or groupname was <i>gid</i>. It carries the same restrictions and debug info as the -F option.</dd> 
<dt><b>-U</b><i>uid</i></dt> 
<dd>This option is also used for debugging, and tells <i>super</i> to act as if the caller's uid or username was <i>uid</i>. It carries the same restrictions and debug info as the -F option.</dd> 
<dt><b>-M</b><i>mach</i></dt> 
<dd>This option is also used for debugging, and tells <i>super</i> to act as if the caller's host (machine) was <i>mach</i>. It carries the same restrictions and debug info as the -F option.</dd> 
<dt><b>-T</b><i>hh</i>:<i>mm</i>/<i>dayname</i></dt> 
<dd>This option is also used for debugging, and tells <i>super</i> to act as if the execution time is <i>hh</i>:<i>mm</i>/<i>dayname</i>. This lets you check if a time specification in the <i>super.tab</i> file is properly restricting execution. It carries the same restrictions and debug info as the -F option.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/etc/super.tab</i></dt> 
<dd>contains the list of commands that <b>super</b> may execute, along with the names of the user/group combinations who may execute each command. The valid-user line can restrict use to particular users or groups on different hosts, so a single super.tab file can be used across a network.</dd> 
<dt><i>/run/superstamps/</i>username</dt> 
<dd>is used as a timestamp for the last time that the user entered his or her password.</dd>
</dl> <h2>CREATING SUPER SCRIPTS</h2>
<p>You must be exceedingly careful when writing scripts for <b>super</b>. A surprising variety of ordinary commands can, when run setuid-root, be exploited for nasty purposes. Always make your scripts do as little as possible, and give the user as few options as possible.</p>
<p>Think twice about side-effects and alternative uses of these scripts. For instance, make sure your script doesn't quietly invoke the user's <i>.cshrc</i> or similar file. Or, you might write a script to allow users to mount cd-rom's by executing <b><a href="/docs/linux/man/8-mount/">mount</a>(8)</b>. But if you don't write it carefully, a user could mount a floppy disk containing, say, a setuid-root shell.</p>
<p>Security issues aside, here are some hints on creating super scripts:</p>
<dl> 
<dt>1.</dt> 
<dd>Scripts must begin with <b>#! </b><i>interpreter-path</i>.</dd> 
<dt>2.</dt> 
<dd>Some variants of csh will not run setuid scripts unless the -b flag (force a &quot;break&quot; from option processing) is set: #!/bin/csh -fb <br/> Similarly, if your <i>super.tab</i> file starts a shell such as csh or tcsh, you may want to include the -b option in the <i>super.tab</i> file, so that you don't have to remember to type it on the command line every time; use a line like the following in the <i>super.tab</i> file: SHELL &quot;/usr/bin/csh -fb&quot; some_priv_user <br/> N.B. This is by way of example only; it's not a very good idea to really let somebody become root without any password check.</dd> 
<dt>3.</dt> 
<dd>Better still, avoid csh scripts entirely -- they are harder to write safely than Bourne-shell scripts.</dd> 
<dt>4.</dt> 
<dd>It's nice to make the <b>super</b> call transparent to users, so that they can type % <b>cdmount</b> <i>args</i> <br/> instead of % <b>super cdmount</b> <i>args</i> <br/> You can make a script <b>super</b> itself by beginning the script in the following way: <br/> <pre>#!/bin/sh
prog=`basename $0`
test &quot;X$SUPERCMD&quot; = &quot;X$prog&quot; ||
		exec /usr/local/bin/super -r $0 $prog ${1+&quot;$@&quot;}</pre> Here, the path that is exec'd should be replaced with the path at your site that leads to <i>super.</i> The option <i>-r</i>$0 is a sanity-check option: it tells super that it's an error if ``super $prog'' doesn't execute ``$0'', ie this self-same program. (Also, see the <b>-t</b> option for how a script can check that <i>super $prog</i> will work before doing an <i>exec super</i>.)</dd> 
<dt>5.</dt> 
<dd>Some programs need certain directories in the path. Your super scripts may have to add directories like <i>/etc</i> or <i>/usr/etc</i> to make commands work. For instance, SunOS 4.1 needs <i>/usr/etc</i> in the path before it can mount filesystems of type ``hsfs''.</dd> 
<dt>6.</dt> 
<dd>By default, <b>super</b> only changes the effective uid. Some programs (e.g. <b>exportfs</b> under SunOS 4.1.x) require the real uid to be root. In that case, you should put an option like ``<i>uid=root</i>'' or ``<i>u+g=root</i>'' into the <i>super.tab</i> file.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>super.tab</b>(5).</p> <h2>AUTHOR</h2>
<p>Will Deich <br/> will@ucolick.org</p> <h2>NOTES</h2>
<p>If the <i>super.tab</i> file isn't owned by root, or if it is group- or world-writable, <b>super</b> won't run setuid-root. (If the user's real uid is root, <b>super</b> won't run at all; otherwise, the effective uid reverts to real uid.)</p>
<p>There is a race condition when using password-requiring commands, but it doesn't affect security: if a user is running two copies of <b>super</b> simultaneously, and both processes try to update the user's password timestamp file at the same time, then it is possible for one of the <b>super</b> commands to fail. Workaround: a single user shouldn't execute two password-requiring <b>super</b> programs simultaneously.</p>
