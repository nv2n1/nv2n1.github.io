---

title: "foomatic-printjob(1)"
name: "foomatic-printjob"
section: "1"
letter: "f"
url: "/docs/linux/man/1-foomatic-printjob/"
description: "foomatic-printjob – manage printer jobs in a spooler-independent fashion"
---

<p>foomatic-printjob – manage printer jobs in a spooler-independent fashion</p> <h2>SYNOPSIS</h2>
<p>foomatic-printjob [ -s spooler ] [ -P queuename ] [ -o option1=value1 -o option2 ... ] [ -i ] [ file1 file2 ... ]</p><p>foomatic-printjob -Q [ -s spooler ] [ -P queuename ] [ -i ] [ -a ] [ user1 user2 ... ]</p><p>foomatic-printjob -R [ -s spooler ] [ -P queuename ] [ -i ] [ - | jobid1 jobid2 ... ]</p><p>foomatic-printjob -C [ -s spooler ] [ -i ] command [ arguments ]</p><p>foomatic-printjob -S [ -s spooler ] [ -i ]</p><p>foomatic-printjob -h [ -s spooler ] [ -P queuename ] [ -i ]</p><h2>DESCRIPTION</h2>
<p><b>foomatic-printjob</b> provides a spooler-independent interface to creating and managing printer jobs and print queues. Note that the first argument changes the mode of the command, as it combines the functionality of several System V-style printing commands.</p>
 <h3>OPTIONS</h3>
<dl> 
<dt><b>-s</b><i>spooler</i></dt> 
<dd>Explicit spooler type.  </dd> 
<dt><b>-P</b><i>queuename</i></dt> 
<dd>Any commands specified should apply to this queue instead of the default.  </dd> 
<dt><b>-o</b><i>option=value</i></dt> 
<dd>Set option to value  </dd> 
<dt><b>-o</b><i>option</i></dt> 
<dd>Set the switch option  </dd> 
<dt><b>-#</b><i>n</i></dt> 
<dd>Print n copies  </dd> 
<dt><b>file1  file2  ...</b></dt> 
<dd>Files to be printed, when no file is given, standard input will be printed  </dd> 
<dt><b>-Q</b></dt> 
<dd>Query the jobs in a queue. If a list of users is specified, only those users' jobs will be queried.  </dd> 
<dt><b>-Q -a</b></dt> 
<dd>Query the jobs in all queues. If a list of users is specified, only those users' jobs will be queried.  </dd> 
<dt><b>-R [ - | jobid1 jobid2 ... ]</b></dt> 
<dd>Remove a job from a queue. Using <i>-</i> will remove all jobs.  </dd> 
<dt><b>-C command [ arguments ]</b></dt> 
<dd>Execute control commands for queue/job manipulation. The commands are the ones of the BSD &quot;lpc&quot; utility. Use the control command &quot;help&quot; to get a list of supported commands. Note: the amount of commands varies with the spooler, but the same commands given under different spoolers do the same thing.  </dd> 
<dt><b>-i</b></dt> 
<dd>Interactive mode: You will be asked if foomatic-printjob is in doubt about something. Otherwise foomatic-printjob uses auto-detection or quits with an error.  </dd> 
<dt><b>-S</b></dt> 
<dd>Save the chosen spooler as the default spooler  </dd> 
<dt><b>-h</b></dt> 
<dd>Show this message or show a list of available options if a queue is specified  </dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-foomatic-configure/">foomatic-configure</a>(1) and the documentation for your print spooler.</p>
 <h2>AUTHOR</h2>
<p>Manfred Wassmann &lt;<i>manolo@NCC-1701.B.Shuttle.de</i>&gt; and Chris Lawrence &lt;<i>lawrencc@debian.org</i>&gt; for the foomatic project using output from the associated binary.</p>
 <h2>BUGS</h2>
<p>This manpage still needs some editing.</p>
