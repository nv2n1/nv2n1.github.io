---
title: "File::chmod(3)"
name: "file-chmod"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-chmod/"
description: "File::chmod – Implements symbolic and ls chmod modes"
---

<p>File::chmod – Implements symbolic and ls chmod modes</p> <h2>VERSION</h2>
<p>version 0.42</p> <h2>SYNOPSIS</h2>
<pre><code>  use File::chmod;
  $File::chmod::UMASK = 0;
  # It is recommended that you explicitly set $File::chmod::UMASK
  # as the default will change in the future
  #
  # 0 is recommended to behave like system chmod
  # 1 if you want File::chmod to apply your environment set umask.
  # 2 is how we detect that it's internally set, undef will become the
  # default in the future, eventually a lexicaly scoped API may be designed
  # chmod takes all three types
  # these all do the same thing
  chmod(0666,@files);
  chmod("=rw",@files);
  chmod("-rw-rw-rw-",@files);
  # or
  use File::chmod qw( symchmod lschmod );
  chmod(0666,@files);           # this is the normal chmod
  symchmod("=rw",@files);       # takes symbolic modes only
  lschmod("-rw-rw-rw-",@files); # takes "ls" modes only
  # more functions, read on to understand</code></pre><h2>DESCRIPTION</h2>
<p>File::chmod is a utility that allows you to bypass system calls or bit processing of a file's permissions. It overloads the <b>chmod()</b> function with its own that gets an octal mode, a symbolic mode (see below), or an &quot;ls&quot; mode (see below). If you wish not to overload <b>chmod()</b>, you can export <b>symchmod()</b> and <b>lschmod()</b>, which take, respectively, a symbolic mode and an &quot;ls&quot; mode.</p>
<p>An added feature to version 0.30 is the $UMASK variable, explained in detail below; if &quot;symchmod()&quot; is called and this variable is true, then the function uses the (also new) $MASK variable (which defaults to &quot;umask()&quot;) as a mask against the new mode. This mode is on by default, and changes the behavior from what you would expect if you are used to UNIX &quot;chmod&quot;. <b>This may change in the future.</b></p>
<p>Symbolic modes are thoroughly described in your <b><a href="/docs/linux/man/1-chmod/">chmod</a></b>(1) man page, but here are a few examples.</p>

<pre>  chmod(&quot;+x&quot;,&quot;file1&quot;,&quot;file2&quot;);  # overloaded chmod(), that is...
  # turns on the execute bit for all users on those two files
  chmod(&quot;o=,g-w&quot;,&quot;file1&quot;,&quot;file2&quot;);
  # removes 'other' permissions, and the write bit for 'group'
  chmod(&quot;=u&quot;,&quot;file1&quot;,&quot;file2&quot;);
  # sets all bits to those in 'user'
</pre>
<p>&quot;ls&quot; modes are the type produced on the left-hand side of an &quot;ls -l&quot; on a directory. Examples are:</p>

<pre>  chmod(&quot;-rwxr-xr-x&quot;,&quot;file1&quot;,&quot;file2&quot;);
  # the 0755 setting; user has read-write-execute, group and others
  # have read-execute priveleges
  chmod(&quot;-rwsrws---&quot;,&quot;file1&quot;,&quot;file2&quot;);
  # sets read-write-execute for user and group, none for others
  # also sets set-uid and set-gid bits
</pre>
<p>The regular <b>chmod()</b> and <b>lschmod()</b> are absolute; that is, they are not appending to or subtracting from the current file mode. They set it, regardless of what it had been before. <b>symchmod()</b> is useful for allowing the modifying of a file's permissions without having to run a system call or determining the file's permissions, and then combining that with whatever bits are appropriate. It also operates separately on each file.</p> <h2>FUNCTIONS - EXPORT</h2> <h3>chmod(MODE,FILES)</h3>
<p>Takes an octal, symbolic, or &quot;ls&quot; mode, and then chmods each file appropriately.</p> <h3>getchmod(MODE,FILES)</h3>
<p>Returns a list of modified permissions, without chmodding files. Accepts any of the three kinds of modes.</p>

<pre>  @newmodes = getchmod(&quot;+x&quot;,&quot;file1&quot;,&quot;file2&quot;);
  # @newmodes holds the octal permissions of the files'
  # modes, if they were to be sent through chmod(&quot;+x&quot;...)
</pre> <h2>FUNCTIONS - EXPORT_OK</h2> <h3>symchmod(MODE,FILES)</h3>
<p>Takes a symbolic permissions mode, and chmods each file.</p> <h3>lschmod(MODE,FILES)</h3>
<p>Takes an &quot;ls&quot; permissions mode, and chmods each file.</p> <h3>getsymchmod(MODE,FILES)</h3>
<p>Returns a list of modified permissions, without chmodding files. Accepts only symbolic permission modes.</p> <h3>getlschmod(MODE,FILES)</h3>
<p>Returns a list of modified permissions, without chmodding files. Accepts only &quot;ls&quot; permission modes.</p> <h3>getmod(FILES)</h3>
<p>Returns a list of the current mode of each file.</p> <h2>VARIABLES</h2> <h3>$File::chmod::DEBUG</h3>
<p>If set to a true value, it will report warnings, similar to those produced by <b>chmod()</b> on your system. Otherwise, the functions will not report errors. Example: a file can not have file-locking and the set-gid bits on at the same time. If $File::chmod::DEBUG is true, the function will report an error. If not, you are not warned of the conflict. It is set to 1 as default.</p> <h3>$File::chmod::MASK</h3>
<p>Contains the umask to apply to new file modes when using <b>getsymchmod()</b>. This defaults to the return value of <b>umask()</b> at compile time. Is only applied if $UMASK is true.</p> <h3>$File::chmod::UMASK</h3>
<p>This is a boolean which tells <b>getsymchmod()</b> whether or not to apply the umask found in $MASK. It defaults to true.</p> <h2>PORTING</h2>
<p>This is only good on Unix-like boxes. I would like people to help me work on File::chmod for any OS that deserves it. If you would like to help, please email me (address below) with the OS and any information you might have on how <b>chmod()</b> should work on it; if you don't have any specific information, but would still like to help, hey, that's good too. I have the following information (from &quot;perlport&quot;):</p>
<dl> 
<dt>Win32</dt> 
<dd>Only good for changing &quot;owner&quot; read-write access, &quot;group&quot;, and &quot;other&quot; bits are meaningless. <i>NOTE: Win32::File and Win32::FileSecurity already do</i> <i>this. I do not currently see a need to port File::chmod.</i></dd> 
<dt>MacOS</dt> 
<dd>Only limited meaning. Disabling/enabling write permission is mapped to locking/unlocking the file.</dd> 
<dt>RISC OS</dt> 
<dd>Only good for changing &quot;owner&quot; and &quot;other&quot; read-write access.</dd>
</dl> <h2>SEE ALSO</h2>
<pre>  Stat::lsMode (by Mark-James Dominus, CPAN ID: MJD)
  chmod(1) manpage
  perldoc -f chmod
  perldoc -f stat
</pre> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website https://github.com/xenoterracide/file-chmod/issues</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>CONTRIBUTORS</h2>
<ul> <li>David Steinbrunner &lt;dsteinbrunner@pobox.com&gt;</li> <li>Slaven Rezic &lt;slaven@rezic.de&gt;</li> <li>Steve Throckmorton &lt;arrestee@gmail.com&gt;</li> <li>Tim &lt;oylenshpeegul@gmail.com&gt;</li>
</ul> <h2>AUTHORS</h2>
<ul> <li>Jeff Pinyan &lt;japhy.734+CPAN@gmail.com&gt;</li> <li>Caleb Cushing &lt;xenoterracide@gmail.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015 by Caleb Cushing and Jeff Pinyan.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
