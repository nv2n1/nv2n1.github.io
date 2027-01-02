---
title: "pts_interactive(1)"
name: "pts_interactive"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pts_interactive/"
description: "pts_interactive – Enters interactive mode"
---

<p>pts_interactive – Enters interactive mode</p> <h2>SYNOPSIS</h2>
<p>pts interactive [-cell] &lt;cell name&gt; [-noauth] [-auth] [-localauth] [-force] [-help] [-encrypt] [-config &lt;config directory&gt;]</p><p>pts in [-c] &lt;cell name&gt; [-n] [-f] [-h] [-a] [-e] [-co &lt;config directory&gt;]</p><h2>DESCRIPTION</h2>
<p>The <b>pts interactive</b> command allows the user to enter an interactive mode, useful for running bulk commands like creating new users or groups.</p>
<p><b>pts interactive</b> uses the authentication state supplied on its command line to run all bulk commands. However, if a bulk command is supplied with authentication options such as <b>-cell</b>, <b>-localauth</b>, <b>-auth</b> or <b>-noauth</b> then it, and all subsequent bulk commands, will be run with those options.</p> <h2>CAUTIONS</h2>
<p>Prior to OpenAFS 1.4.5 and OpenAFS 1.5.23, the <b>pts interactive</b> command was only available on Unix or Linux and when OpenAFS was compiled with the supergroups option (disabled by default). As of OpenAFS 1.4.5 and 1.5.23, it is always available.</p>
<p>Running bulk <b>pts</b> commands may degrade the performance of the Protection Server while they are run and server resources may not be released immediately after commands are run. The <b>pts sleep</b> command can be used in interactive mode or with <b>pts source</b> to give the Protection Server a change to catch up.</p> <h2>OPTIONS</h2>
<p><b>pts interactive</b> only takes the standard <b>pts</b> options.</p>
<dl> 
<dt><b>-auth</b></dt> 
<dd>Use the calling user's tokens to communicate with the Protection Server. For more details, see <b>pts</b>(1).</dd> 
<dt><b>-cell</b> &lt;<i>cell name</i>&gt;</dt> 
<dd>Names the cell in which to run the command. For more details, see <b>pts</b>(1).</dd> 
<dt><b>-config</b> &lt;<i>config directory</i>&gt;</dt> 
<dd>Use an alternate config directory. For more details, see <b>pts</b>(1).</dd> 
<dt><b>-encrypt</b></dt> 
<dd>Encrypts any communication with the Protection Server. For more details, see <b>pts</b>(1).</dd> 
<dt><b>-force</b></dt> 
<dd>Enables the command to continue executing as far as possible when errors or other problems occur, rather than halting execution at the first error.</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd> 
<dt><b>-localauth</b></dt> 
<dd>Constructs a server ticket using a key from the local <i>/etc/openafs/server/KeyFile</i> file. Do not combine this flag with the <b>-cell</b> or <b>-noauth</b> options. For more details, see <b>pts</b>(1).</dd> 
<dt><b>-noauth</b></dt> 
<dd>Assigns the unprivileged identity anonymous to the issuer. For more details, see <b>pts</b>(1).</dd>
</dl> <h2>OUTPUT</h2>
<p>The output is the same as if each individual command were run from the command line.</p> <h2>EXAMPLES</h2>
<p>Here is an example of a <b>pts interactive</b> session:</p>

<pre>   % pts interactive
   pts&gt; examine admin
   Name: admin, id: 1, owner: system:administrators, creator: anonymous,
     membership: 2, flags: S----, group quota: 20.
   pts&gt; help
   pts: Commands are:
   adduser         add a user to a group
   apropos         search by help text
   chown           change ownership of a group
   creategroup     create a new group
   createuser      create a new user
   delete          delete a user or group from database
   examine         examine an entry
   help            get help on commands
   interactive     enter interactive mode
   listentries     list users/groups in the protection database
   listmax         list max id
   listowned       list groups owned by an entry or zero id gets orphaned groups
   membership      list membership of a user or group
   quit            exit program
   removeuser      remove a user from a group
   rename          rename user or group
   setfields       set fields for an entry
   setmax          set max id
   sleep           pause for a bit
   source          read commands from file
   pts&gt; quit
   %
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The same privilege is required to run the command in interactive mode as is required to run the command by itself on the command line. Some commands such as <b>pts createuser</b> require that the user belong to the system:administrators group, while others do not.</p> <h2>SEE ALSO</h2>
<p><b>pts</b>(1), <b>pts_quit</b>(1), <b>pts_sleep</b>(1), <b>pts_source</b>(1), <b>ptserver</b>(8)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2007 Jason Edgecombe &lt;jason@rampaginggeek.com&gt;</p>
<p>This documentation is covered by the BSD License as written in the doc/LICENSE file. This man page was written by Jason Edgecombe for OpenAFS.</p>
