---
title: "incrontab(5)"
name: "incrontab"
section: "5"
letter: "i"
url: "/docs/linux/man/5-incrontab/"
description: "incrontab – tables for driving inotify cron (incron)"
---

<p>incrontab – tables for driving inotify cron (incron)</p> <h2>DESCRIPTION</h2>
<p>An incrontab file contains instructions to the <i><a href="/docs/linux/man/8-incrond/">incrond</a></i>(8) daemon of the general form: &quot;run this command on these file events&quot;. There are two categories of tables: system tables (with root privileges) and user tables (with user privileges).</p>
<p>System tables are (by default) located in /etc/incron.d and may have any names. Each system table exists separately inside incron and their watches never collide.</p>
<p>Each user has their own table, and commands in any given incrontab will be executed as the user who owns the incrontab. System users (such as apache, postfix, nobody etc.) may have their own incrontab.</p>
<p>incrontab files are read when the <i><a href="/docs/linux/man/8-incrond/">incrond</a></i>(8) daemon starts and after any change (incrontab file are being hooked when incrond is running).</p>
<p>Blank lines are ignored. The general line format is the following:</p>
<p>&lt;path&gt; &lt;mask&gt; &lt;command&gt;</p>
<p>Where <i>path</i> is an absolute filesystem path, <i>mask</i> is an event mask (in symbolic or numeric form) and <i>command</i> is an executable file (or a script) with its arguments. See below for event mask symbols. The executable file may be noted as an absolute path or only as the name itself (PATH locations are examined).</p>
<p>Please remember that the same path may occur only once per table (otherwise only the first occurrence takes effect and an error message is emitted to the system log). Please not that the * wildcard is allowed to observe a range of files.</p>
 <h2>EVENT SYMBOLS</h2>
<p>These basic event mask symbols are defined:</p>
<p><b>IN_ACCESS</b> 		File was accessed (read) (*) <br/> <b>IN_ATTRIB</b> 		Metadata changed (permissions, timestamps, extended attributes, etc.) (*) <br/> <b>IN_CLOSE_WRITE</b> 	File opened for writing was closed (*) <br/> <b>IN_CLOSE_NOWRITE</b> 	File not opened for writing was closed (*) <br/> <b>IN_CREATE</b> 		File/directory created in watched directory (*) <br/> <b>IN_DELETE</b> 		File/directory deleted from watched directory (*) <br/> <b>IN_DELETE_SELF</b> 		Watched file/directory was itself deleted <br/> <b>IN_MODIFY</b> 		File was modified (*) <br/> <b>IN_MOVE_SELF</b> 		Watched file/directory was itself moved <br/> <b>IN_MOVED_FROM</b> 		File moved out of watched directory (*) <br/> <b>IN_MOVED_TO</b> 		File moved into watched directory (*) <br/> <b>IN_OPEN</b> 			File was opened (*)</p>
<p>When monitoring a directory, the events marked with an asterisk (*) above can occur for files in the directory, in which case the name field in the returned event data identifies the name of the file within the directory.</p>
<p>The <b>IN_ALL_EVENTS</b> symbol is defined as a bit mask of all of the above events. Two additional convenience symbols are <b>IN_MOVE</b>, which is a combination of <b>IN_MOVED_FROM</b> and <b>IN_MOVED_TO</b>, and <b>IN_CLOSE</b> which combines <b>IN_CLOSE_WRITE</b> and <b>IN_CLOSE_NOWRITE</b>.</p>
<p>The following further symbols can be specified in the mask:</p>
<p><b>IN_DONT_FOLLOW</b> 	Don't dereference pathname if it is a symbolic link <br/> <b>IN_ONESHOT</b> 		Monitor pathname for only one event <br/> <b>IN_ONLYDIR</b> 		Only watch pathname if it is a directory</p>
<p>Additionally, there is a symbol which doesn't appear in the inotify symbol set. It is <b>loopable=true</b>. This symbol disables monitoring events until the current one is completely handled (until its child process exits). Also, there is the symbol <b>recursive=false</b>. This symbol limits the observation on the specified directory and does not include subdirectories. Finally, there is also the symbol <b>dotdirs=true</b>. This symbol will include the hidden directories (where the names starts with a dot) in the observation.</p>
 <h2>WILDCARDS</h2>
<p>The following wildards may be used inside command specification:</p>
<p><b>$$</b>	dollar sign <br/> <b>$@</b>	watched filesystem path (see above) <br/> <b>$#</b>	event-related file name <br/> <b>$%</b>	event flags (textually) <br/> <b>$&amp;</b>	event flags (numerically)</p>
 <h2>EXAMPLE</h2>
<p>These are some example rules which can be used in an incrontab file:</p>
<p><b>/tmp IN_ALL_EVENTS abcd $@/$# $%</b></p>
<p><b>/usr/bin IN_ACCESS,loopable=true abcd $#</b></p>
<p><b>/home IN_CREATE /usr/local/bin/abcd $#</b></p>
<p><b>/home IN_CREATE,dotdirs=true /usr/local/bin/abcd $#</b></p>
<p><b>/home IN_CREATE,recursive=false /usr/local/bin/abcd $#</b></p>
<p><b>/var/log 12 abcd $@/$#</b></p>
<p>The first line monitors all events on the /tmp directory. When an event occurs it runs a application called 'abcd' with the full path of the file as the first arguments and the event flags as the second one.</p>
<p>The second line monitors accesses (readings) on the /usr/bin directory. The application 'abcd' is run as a handler and the appropriate event watch is disabled until the program finishes. The file name (without the directory path) is passed in as an argument.</p>
<p>The third example is used for monitoring the /home directory for newly create files or directories (it practically means an event is sent when a new user is added). This event is processed by a program specified by an absolute path.</p>
<p>The fourth example is the third example, but it will include hidden directories in the observation.</p>
<p>The fifth example is the third example, but it will exclude sub-directories from the observation.</p>
<p>And the final line shows how to use numeric event mask instead of textual one. The value 12 is exactly the same as IN_ATTRIB,IN_CLOSE_WRITE.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-incrond/">incrond</a>(8), <a href="/docs/linux/man/1-incrontab/">incrontab</a>(1), <a href="/docs/linux/man/5-incron-conf/">incron.conf</a>(5)</p> <h2>AUTHOR</h2>
<p>Andreas Altair Redmer &lt;altair.ibn.la.ahad.sy@gmail.com&gt; (please report bugs to https://github.com/ar-/incron/issues ). Lukas Jelinek &lt;lukas@aiken.cz&gt; .</p> <h2>COPYING</h2>
<p>This program is free software. It can be used, redistributed and/or modified under the terms of the GNU General Public License, version 2.</p>
