---
title: "vileget(1)"
name: "vileget"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vileget/"
description: "vileget – Pass file edit requests to a Vile editor running Vileserv."
---

<p>vileget – Pass file edit requests to a Vile editor running Vileserv.</p> <h2>SYNOPSIS</h2>
<pre><code>vileget [-n] [-d] [-w] [-s socket-path] [-c command] [-C command] [file ...]</code></pre><h2>DESCRIPTION</h2>
<p>Vileget can be used to load files into an already running instance of Vile or XVile. The editor should have already loaded and started the Vileserv perl module. (See the Vileserv documentation for more detail.)</p>
<p>By default, if vileget cannot connect to a running instance of the editor it tries to start a new one. This will only work correctly if you have configured Vile to start Vileserv automatically. (Vileget will try to find an XVile binary first, then look for a Vile binary.)</p>
<p>Vileget looks for the Vileserv socket in the user's home directory (<i>$HOME</i><i>/.vilesock</i>) by default. This can be changed by setting the <b>VILESOCK</b> environment variable, or by using the <b>-s</b> option.</p>
<p>If vileget is handed a directory name, it tries to get the target Vile to load the <b>directory.pm</b> module and popup the appropriate directory listing. This only works for the first directory mentioned on the command line, and it only works if the target Vile is configured to accept remote commands (see the <b>-c/-C</b> options).</p> <h2>COMMAND-LINE OPTIONS</h2>
<dl> 
<dt><b>-d</b></dt> 
<dd>With this option, vileget will change the current working directory of the running Vile to be the directory in which vileget is being run, in addition to loading any requested files.</dd> 
<dt><b>-n</b></dt> 
<dd>This tells vileget NOT to try starting a new instance of Vile if necessary. If vileget cannot connect to a running Vile, it will just die with a connection error instead.</dd> 
<dt><b>-w</b></dt> 
<dd>Vileget waits for given file(s) to be written by Vile before exiting.</dd> 
<dt><b>-s</b> <i>socket-path</i></dt> 
<dd>Tells vileget to use the socket given by <i>socket-path</i>. This overrides the default and the environment variable <b>VILESOCK</b>.</dd> 
<dt><b>-c</b> <i>command</i></dt> 
 
<dt><b>-C</b> <i>command</i></dt> 
<dd>The <b>-c</b> and <b>-C</b> options can be used to pass arbitrary Vile commands to a running instance of Vile. These can be used at the same time that file edits are being requested, or without giving any files at all. When file arguments are used, the <b>-c</b> option can be used to execute a Vile command <i>before</i> the requested files are loaded. The <b>-C</b> option is used to execute a Vile command <i>after</i> the requested files are loaded. If no file arguments are given, then <b>-c</b> and <b>-C</b> are basically the same, except that <b>-c</b> has precedence. These options are non-repeatable, so you can only execute two Vile commands per invocation of vileget. Of course, there are always procedures... <p>You can have a lot of mindless fun with these two options. For example, you can popup and close the buffer list by repeatedly executing:</p>  <pre>   vileget -c '*'
    </pre> <p>As a nod towards security, command execution is disabled by default in Vileserv. To enable it, you can use</p>  <pre>   setv %vileserv-accept-commands true
    </pre> <p>in your <i>.vilerc</i> file. Note that running something like</p>  <pre>   vileget -c 'setv %vileserv-accept-commands false'
    </pre> <p>can be used to disable remote commands dynamically. Naturally, this is considered to be both a security violation *and* a feature...</p> <p>Passing arbitrary commands to Vile may well produce arbitrary results. The author assumes no liability for edit sessions that have collapsed into singularities, or, as a matter of fact, for anything else.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>vileserv</b>(3), <b><a href="/docs/linux/man/1-vile/">vile</a></b>(1)</p> <h2>AUTHOR</h2>
<p>J. Chris Coppick, 1998 (last updated: July 26, 2000)</p>
