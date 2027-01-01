---
title: "lmbench-rccs(1)"
name: "lmbench-rccs"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lmbench-rccs/"
description: "rccs – apply RCS commands to sets of files"
---

<p>rccs – apply RCS commands to sets of files</p> <h2>SYNOPSIS</h2>
<pre><code>rccs command [ options ] [ filename and/or directory ... ]</code></pre><h2>DESCRIPTION</h2>
<p><b>rccs</b> is a perl script that tries to emulate the Berkeley <b>SCCS</b> program for <b>RCS</b>. If your fingers know how to type commands to <b>SCCS</b>, just do the same thing to <b>rccs</b>.</p>
<p>A subset of the <b>SCCS</b> commands are implemented, the ones that I use. Some new commands have been added. It is easy to add more commands, see the <i>Example</i> routine at the bottom of <b>rccs</b> to see how.</p>
<p>This interface does not require a list of files/directories for most commands; the implied list is *,v and/or RCS/*,v. Destructive commands, such as clean -f, unedit, unget, do <b>not</b> have an implied list. In other words, <b>rccs diffs</b> is the same as <b>rccs diffs RCS</b> but <b>rccs unedit</b> is not the same as <b>rccs unedit RCS</b>.</p> <h2>COMMANDS</h2>
<dl> 
<dt>options</dt> 
<dd>Note that RCS options are typically passed through to RCS. The options that made sense to SCCS commands are translated to RCS options.</dd> 
<dt>ci</dt> 
<dd>Alias for delta. Checks in files.</dd> 
<dt>clean [-e] [-f] [-d|y'message'] [files]</dt> 
<dd>Without any arguments, this command removes all files that are read only and have an associated RCS file. With the -e argument, clean removes files that have been checked out writable but have not been modified. The -d|y|m option may be combined with -e to check in the set of files that have been modified. With the -f option, clean removes all working files, <b>including</b> files that have been modified since the check out. Be careful.</dd> 
<dt>co</dt> 
<dd>Alias for get. Checks out files.</dd> 
<dt>create [-y|d'message'] [-g] files</dt> 
<dd>Initial check in of files to the RCS system. The files are then checked out readonly unless the -g option is present. The -y or -d options may be used to set the descriptive text message. Differs from SCCS in that the original files are not preserved.</dd> 
<dt>deledit</dt> 
<dd>Alias for delta followed by a get -e.</dd> 
<dt>delget</dt> 
<dd>Alias for delta followed by a get.</dd> 
<dt>delta [-y|d'message'] [-q] [files]</dt> 
<dd>Check in a delta of the file. -q is changed to RCS' -s and means to be quiet about hwat is happening. -y'message' or -d'message' or -m'message' all get sent through to RCS as the check in message. No other arguments are translated.</dd> 
<dt>diffs [-C|c] [-r&lt;rev&gt;] [-sdiff] [files]</dt> 
<dd>Shows changes between the working files and the RCS file. Note that the files do not need to be checked out, only writable. -C or -c means do a context diff. -sdiff means do a side by side diff. The sdiff option will figure out your screen width if it knows how - see the source to make this work on your system.</dd> 
<dt>edit</dt> 
<dd>Alias for get -e.</dd> 
<dt>enter</dt> 
<dd>Alias for create -g.</dd> 
<dt>fix</dt> 
<dd>Useful if you just checked in the file and then realized you forgot something. The fix command will remove the top delta from the history and leave you with an editable working file with the top delta as the contents.</dd> 
<dt>get [-e] [-p] [-k] [-s] [files]</dt> 
<dd>Get, or check out, the file. Without any options, get just gets the latest revision of the RCS file in the working file. With -e, check out the file writable. With -p, send the file to stdout. With -k, supress expansion of key words. With -s, be quiet about what is happening.</dd> 
<dt>help</dt> 
<dd>Get a brief help screen of information.</dd> 
<dt>history [files]</dt> 
<dd>Print the RCS history (my format) of the specified files.</dd> 
<dt>info [files]</dt> 
<dd>Print the list of files being edited.</dd> 
<dt>print</dt> 
<dd>Alias for a loop that prints the history of each file followed by the contents of the file.</dd> 
<dt>prs</dt> 
<dd>Alias for history.</dd> 
<dt>prt</dt> 
<dd>Alias for history.</dd> 
<dt>unedit</dt> 
<dd>Alias for clean -f.</dd> 
<dt>unget</dt> 
<dd>Alias for clean -f.</dd>
</dl> <h2>GLOBAL OPTIONS</h2>
<dl> 
<dt>-debug</dt> 
<dd>Turn on debugging. Used when debugging <b>rccs</b> itself.</dd> 
<dt>-verbose</dt> 
<dd>Be more verbose about what is happening.</dd>
</dl> <h2>EXAMPLES</h2>
<p>To start off, add a bunch of files to RCS:</p>

<pre>rccs create -y'my program name' myprog.c myprog.h

</pre><p><br/>
Now let's edit them all:</p>
<pre>rccs get -e

</pre><p><br/>
If we didn't change anything, the following gives us a clean directory:</p>
<pre>rccs clean -e 

</pre><p><br/>
If we changed myprog.h, the following gives us a clean directory after checking in myprog.h:</p>
<pre>rccs clean -e -d'some message'

</pre><p><br/>
If we want to see what we changed:</p>
<pre>rccs diffs

</pre><h2>SEE ALSO</h2>
<p><b>RCS commands</b>, <b>SCCS commands</b>, <b><a href="/docs/linux/man/1-sdiff/">sdiff</a></b>(1), <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1).</p> <h2>TODO</h2>
<p>It would be nice to implement a <b>-i</b> option that prompted before each action, especially the destructive ones.</p>
