---
title: "shlock(8)"
name: "shlock"
section: "8"
letter: "s"
url: "/docs/linux/man/8-shlock/"
description: "shlock – Create lock files for use in shell scripts"
---

<p>shlock – Create lock files for use in shell scripts</p> <h2>SYNOPSIS</h2>
<pre><code>shlock [-b|-c|-u] -f name -p pid</code></pre><h2>DESCRIPTION</h2>
<p><b>shlock</b> tries to create a lock file named <i>name</i> and write the process ID <i>pid</i> into it. If the file already exists, <b>shlock</b> will read the process ID from the file and test to see whether the process is currently running. If the process exists, then the file will not be created. <i>shlock</i> exits with a zero status if it could create the lock file, or non-zero if the file refers to a currently active process.</p>
<p>A Perl wrapper around <b>shlock</b> can be used via the &quot;INN::Utils::Shlock&quot; module.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b></dt> 
<dd>Process IDs are normally read and written in ASCII. If the <b>-b</b> flag is used, then they will be written as a binary int.</dd> 
<dt><b>-c</b></dt> 
<dd>If the <b>-c</b> flag is used, then <b>shlock</b> will not create a lock file, but will instead use the file to see if the lock is held by another program. If the lock is valid, the program will exit with a non-zero status; if the lock is not valid (i.e. invoking <b>shlock</b> without the flag would have succeeded), then the program will exit with a zero status.</dd> 
<dt><b>-f</b> <i>name</i></dt> 
<dd><i>name</i> is the name of the lock file <b>shlock</b> attempts to create. If the file already exists, it will read the process ID from the file and exit with a non-zero status if this process is currently active.</dd> 
<dt><b>-p</b> <i>pid</i></dt> 
<dd><i>pid</i> is the process ID to write into the file <i>name</i>.</dd> 
<dt><b>-u</b></dt> 
<dd>For compatibility with other systems, the <b>-u</b> flag is accepted as a synonym for <b>-b</b> since binary locks are used by many UUCP packages.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following example shows how <b>shlock</b> would be used within a shell script:</p>

<pre>    LOCK=&lt;pathrun in inn.conf&gt;/LOCK.send
    trap 'rm -f ${LOCK} ; exit 1' 1 2 3 15
    if shlock -p $$ -f ${LOCK} ; then
        # Do appropriate work.
    else
        echo &quot;Locked by `cat ${LOCK}`&quot;
    fi
</pre> <h2>HISTORY</h2>
<p>Written by Rich $alz &lt;rsalz@uunet.uu.net&gt; for InterNetNews after a description of HDB UUCP locking given by Peter Honeyman, and improved by Berend Reitsma to solve a race condition. Converted to POD by Julien Elie.</p> <h2>SEE ALSO</h2>
<p>INN::Utils::Shlock(3pm).</p>
