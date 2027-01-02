---
title: "Paranoid::Process(3)"
name: "paranoid-process"
section: "3"
letter: "p"
url: "/docs/linux/man/3-paranoid-process/"
description: "Paranoid::Process – Process Management Functions"
---

<p>Paranoid::Process – Process Management Functions</p> <h2>VERSION</h2>
<p>$Id: lib/Paranoid/Process.pm, 2.10 2022/03/08 00:01:04 acorliss Exp $</p> <h2>SYNOPSIS</h2>
<pre><code>  use Paranoid::Process qw(:all);
  $rv = daemonize();
  MAXCHILDREN = 100;
  $SIG{CHLD} = \&amp;sigchld;
  $count = childrenCount();
  installChldHandler(&amp;cleanup);
  $rv = pfork();
  $rv = pcommFork($rh, $wh);
  $uid = ptranslateUser("foo");
  $gid = ptranslateGroup("foo");
  $rv = switchUser($user, $group);
  $rv = pcapture($cmd, $crv, $out);
  installSIGH('INT', &amp;sigint1):
  installSIGH('INT', &amp;sigint2):
  installSIGH('INT', &amp;sigint3):
  uninstallSIGH('INT', &amp;sigint2);
  installSIGD();
  uninstallSIGD();</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a few functions meant to make life easier when managing processes.</p> <h2>IMPORT LISTS</h2>
<p>This module exports the following symbols by default:</p>

<pre>    switchUser daemonize
</pre>
<p>The following specialized import lists also exist:</p>

<pre>    List        Members
    --------------------------------------------------------
    misc        pcapture
    pfork       MAXCHILDREN childrenCount installChldHandler
                sigchld pfork pcommFork daemonize
    signal      installSIGH uninstallSIGH installSIGD 
                uninstallSIGD
    user        switchUser ptranslateUser ptranslateGroup
    all         @misc @pfork @signal @user
</pre> <h2>IMPORT LISTS</h2>
<p>This module exports the following symbols by default:</p>

<pre>    switchUser daemonize
</pre>
<p>The following specialized import lists also exist:</p>

<pre>    List        Members
    --------------------------------------------------------
    pfork       MAXCHILDREN childrenCount installChldHandler
                sigchld pfork pcommFork daemonize
    signal      installSIGH uninstallSIGH installSIGD 
                uninstallSIGD
    user        switchUser ptranslateUser ptranslateGroup
    misc        pcapture
</pre> <h2>SUBROUTINES/METHODS</h2> <h3>MAXCHILDREN</h3>
<p>Setting this lvalue subroutine sets a limit to how many children will be forked at a time by <b>pfork</b>. The default is zero, which allows unlimited children. Once the limit is met pfork becomes a blocking call until a child exits so the new one can be spawned.</p>
<p><b>NOTE:</b> This limit on children is enforced on a per-process basis. That means that while a process is limited to the max threshold, its children could also fork their own batch of children as well, up to whatever max is set in those processes.</p> <h3>childrenCount</h3>
<pre>  $count = childrenCount();
</pre>
<p>This function returns the current number of children spawned by <b>pfork</b>.</p> <h3>installChldHandler</h3>
<pre>  installChldHandler(&amp;cleanup);
</pre>
<p>This function takes a reference to a subroutine. If used the subroutine will be called every time a child exits and triggers sigchild. That subroutine will be called with the child's PID and exit value as arguments.</p> <h3>sigchld</h3>
<pre>  $SIG{CHLD} = \&amp;sigchld;
  # Or, if using the signal dispatcher
  installSIGH('CHLD', &amp;sigchld);
  installSIGD();
</pre>
<p>This function decrements the child counter necessary for pfork's operation, as well as calling the user's signal handler with each child's PID and exit value.</p> <h3>daemonize</h3>
<pre>    $rv = daemonize();
</pre>
<p>This function forks a child who reopens all STD* filehandles on /dev/null and starts a new process group. The parent exits cleanly. If the fork fails for any reason it returns a false value. The child will also change its directory to <b>/</b>.</p> <h3>pfork</h3>
<pre>  $rv = pfork();
</pre>
<p>This function should be used in lieu of Perl's fork if you want to take advantage of a blocking fork call that respects the MAXCHILDREN limit. Use of this function, however, also assumes the use of <b>sigchld</b> as the signal handler for SIGCHLD.</p> <h3>pcommFork</h3>
<pre>    $rv = pcommFork($rh, $wh);
</pre>
<p>This function extends <b>pfork</b> by automatically setting up bidirectional pipes for interprocess communication. The two scalars passed as arguments will have the appropriate ends of the pipe returned to both the parent and the child.</p>
<p>In the event that a fork fails, <b>undef</b> will be assigned to both scalars.</p>
<p>The return value will be the result of the <b>fork</b> call.</p> <h3>ptranslateUser</h3>
<pre>  $uid = ptranslateUser(&quot;foo&quot;);
</pre>
<p>This function takes a username and returns the corresponding UID as returned by <b>getpwent</b>. If no match is found it returns undef.</p> <h3>ptranslateGroup</h3>
<pre>  $gid = ptranslateGroup(&quot;foo&quot;);
</pre>
<p>This function takes a group name and returns the corresponding GID as returned by <b>getgrent</b>. If no match is found it returns undef.</p> <h3>switchUser</h3>
<pre>  $rv = switchUser($user);
  $rv = switchUser($user, $group);
</pre>
<p>This function can be fed one or two arguments, both either named user or group, or UID or GID. Both user and group arguments are optional as long as one of them is defined.</p> <h3>pcapture</h3>
<pre>  $rv = pcapture($cmd, $crv, $out);
</pre>
<p>This function executes the passed shell command and returns one of the following three values:</p>

<pre>  RV    Description
  =======================================================
  -1    Command failed to execute or died with signal
   0    Command executed but exited with a non-0 RV
   1    Command executed and exited with a 0 RV
</pre>
<p>The actual return value is populated in the passed scalar, while all command output (including STDERR) is stored in the next scalar. Any errors executing the command will have the error string stored in <b>Paranoid::ERROR</b>.</p>
<p>If the command exited cleanly it will automatically be bit shifted eight bits.</p>
<p><b>NOTE:</b> Unlike many other functions in this suite it is up to you to detaint the command passed to this function yourself. There's simply no way for me to know ahead of time what kind of convoluted arguments you might be handing this call before system is called. Failing to detaint that argument will cause your script to exit under taint mode.</p> <h3>installSIGH</h3>
<pre>  installSIGH($signal, &amp;subroutine);
</pre>
<p>This installs another subroutine in the queue for the specified signal. Subroutines are called in the order that they're added to the queue. Adding a specific subroutine more than once is filtered out so each subroutine in the queue is unique.</p>
<p><b>NOTE:</b> Installing handlers for various signals just populates a signal queue with code references. In order for the queue to actuall act upon a signal, however, one must always install the signal dispatcher via <b>installSIGD</b>.</p> <h3>uninstallSIGH</h3>
<pre>  uninstallSIGH($signal, &amp;subroutine);
</pre>
<p>Removes a subroutine from the specified queue.</p> <h3>installSIGD</h3>
<pre>  installSIGD();
</pre>
<p>Inserts the dispatcher for each signal with subroutines in the queue.</p> <h3>uninstallSIGD</h3>
<pre>  uninstallSIGD();
</pre>
<p>Removes the dispatcher for each signal that's using the dispatcher. The signal handler installed is what ever was set when this module's code was loaded and initialized.</p> <h2>DEPENDENCIES</h2>
<dl> 
<dt>o</dt> 
<dd>Carp</dd> 
<dt>o</dt> 
<dd>Paranoid</dd> 
<dt>o</dt> 
<dd>Paranoid::Debug</dd> 
<dt>o</dt> 
<dd>POSIX</dd>
</dl> <h2>EXAMPLES</h2> <h3>pfork</h3>
<p>This following example caps the number of children processes to three at a time:</p>

<pre>  $SIG{CHLD}  = \&amp;sigchld;
  MAXCHILDREN = 3;
  for (1 .. 5) {
    # Only the children execute the following block
    unless ($pid = pfork()) {
      # ....
      exit 0;
    }
  }
</pre>
<p>You can also install a child-exit routine to be called by sigchld. For instance, to track the children's history in the parent:</p>

<pre>  sub recordChild ($$) {
    my ($cpid, $cexit) = @_;
    push(@chistory, [$cpid, $cexit]);
  }
  installChldHandler(&amp;recordChild);
  for (1 .. 5) {
    unless ($pid = pfork()) {
      # ....
      exit $rv;
    }
  }
  # Prints the child process history
  foreach (@chistory) { print &quot;PID: $$_[0] EXIT: $$_[1]\n&quot; };
</pre> <h2>BUGS AND LIMITATIONS</h2>
<p>On Solaris <b>pcapture</b> doesn't return a -1 for non-existant commands, but a 0. On Linux this appears to work as intended.</p> <h2>AUTHOR</h2>
<p>Arthur Corliss (corliss@digitalmages.com)</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>This software is free software. Similar to Perl, you can redistribute it and/or modify it under the terms of either:</p>

<pre>  a)     the GNU General Public License
         &lt;https://www.gnu.org/licenses/gpl-1.0.html&gt; as published by the 
         Free Software Foundation &lt;http://www.fsf.org/&gt;; either version 1
         &lt;https://www.gnu.org/licenses/gpl-1.0.html&gt;, or any later version
         &lt;https://www.gnu.org/licenses/license-list.html#GNUGPL&gt;, or
  b)     the Artistic License 2.0
         &lt;https://opensource.org/licenses/Artistic-2.0&gt;,
</pre>
<p>subject to the following additional term: No trademark rights to &quot;Paranoid&quot; have been or are conveyed under any of the above licenses. However, &quot;Paranoid&quot; may be used fairly to describe this unmodified software, in good faith, but not as a trademark.</p>
<p>(c) 2005 - 2020, Arthur Corliss (corliss@digitalmages.com) (tm) 2008 - 2020, Paranoid Inc. (www.paranoid.com)</p>
