---
title: "lcagentrc(5)"
name: "lcagentrc"
section: "5"
letter: "l"
url: "/docs/linux/man/5-lcagentrc/"
description: "lcagentrc – lcagent rcfile"
---

<p>lcagentrc – lcagent rcfile</p> <h2>DESCRIPTION</h2>
<p>The rcfile consists of some global options followed by a list of channels with their settings and commands.</p> <h3>Comments</h3>
<p>A comment begins with # and all the following characters up to a NEWLINE are ignored.</p> <h2>OPTIONS</h2> <h3>Global Options</h3>
<dl> 
<dt><b>debug</b></dt> 
<dd>Enable debug logging. The same as setting --debug on the command line.</dd> 
<dt><b>directory <i>directory</i></b></dt> 
<dd>Set the default directory for channels. Change to this <i>directory</i> before executing any commands.</dd> 
<dt><b>enable</b></dt> 
<dd>Enable channels. The default. Can be overridden by <i>noenable</i> per channel.</dd> 
<dt><b>join</b></dt> 
<dd>Join channels. The default. Can be overridden by <i>nojoin</i> per channel.</dd> 
<dt><b>logfile</b></dt> 
<dd>Set the path to the logfile. Logs will be written here instead of to <i>stderr</i>.</dd> 
<dt><b>noenable | disable</b></dt> 
<dd>Do not enable channels. Can be overridden by <i>enable</i> per channel.</dd> 
<dt><b>nojoin</b></dt> 
<dd>Do not join channels. Can be overridden by <i>join</i> per channel.</dd> 
<dt><b>seed <i>seed</i></b></dt> 
<dd>Generate a symmetric key from <i>seed</i> and use it to encrypt and decrypt data sent and received on all channels.</dd>
</dl>
<p>If an encryption seed is used, the permissions for the rcfile must not be world readable or lcagent will refuse to run and print an error.</p> <h3>Channel Options</h3>
<dl> 
<dt><b>enable</b></dt> 
<dd>Enable this channel. The default, unless <i>noenable</i> is set globally.</dd> 
<dt><b>directory</b></dt> 
<dd>Change to this <i>directory</i> before executing any commands for this channel.</dd> 
<dt><b>join</b></dt> 
<dd>Join channel. The default, unless <i>nojoin</i> is set globally.</dd> 
<dt><b>noenable | disable</b></dt> 
<dd>The channel is not enabled. The channel will still be joined (unless <i>nojoin</i> is also set, and attempts to execute it will be logged, but no commands will execute. This also prevents execution with <b>lcagent</b> exec.</dd> 
<dt><b>nojoin</b></dt> 
<dd>Do not join the Librecast Channel. The channel commands can still be executed by calling <b>lcagent</b> exec.</dd> 
<dt><b>command <i>command</i></b></dt> 
<dd>Execute <i>command</i>. If it fails, do not execute any following commands. The channel will continue listening.</dd> 
<dt><b>try <i>command</i></b></dt> 
<dd>Execute <i>command</i>. If it fails, continue executing any subsequent commands anyway.</dd>
</dl> <h2>EXAMPLE</h2>
<pre># This is an example rcfile for lcagent(1)
# Comments begin with a hash and run until the end of the line.
# Whitespace, including blank lines are ignored.
# Indenting channel settings is optional, but is recommended for readability.
# Leaving a blank line between channels is also advised.
# enable debug logging and set logfile
debug
logfile /var/log/lcagent.log
seed somepassword
# set any global options
# these can be overridden by individual channel options
# these are the defaults:
join
enable
channel &quot;my very first channel&quot;
	# we usually indent the settings for each channel
	noenable             # this channel will not be executed
	command &quot;/this/command/not/executed&quot;
# this channel will not be joined, but can still be executed
# with `lcagent exec`
channel 'single quotes are valid string delimiters too'
	nojoin               # this channel will not be joined
	command &quot;cat &gt; /tmp/somefile&quot;
	command &quot;bzip2 /tmp/somefile&quot;
	reload               # reload lcagent config on success
channel unquoted-string-channel
	try &quot;/bin/false&quot;     # this can fail, and we still continue
	command &quot;/bin/true&quot;  # this command must succeed, or we stop
	command &quot;/usr/local/bin/someplugin&quot;
	restart              # restart lcagent config on success
# this channel will apply a git patch sent to it which was created
# with git-format-patch(1).
# If the patch applies without error, `gmake test` is run
channel &quot;lcagent patchtest&quot;
        directory /home/lcagent/src/lcagent
        command &quot;git am --committer-date-is-author-date&quot;
        command &quot;gmake test&quot;
</pre> <h2>SEE ALSO</h2>
<p><b>lcagent</b>(1), <b>librecast</b>(7)</p>
