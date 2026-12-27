---
title: "IO::Pty(3)"
name: "io-pty"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-pty/"
description: "IO::Pty – Pseudo TTY object class"
---

<p>IO::Pty – Pseudo TTY object class</p> <h2>VERSION</h2>
<p>1.31</p> <h2>SYNOPSIS</h2>
<pre><code>    use IO::Pty;
    $pty = IO::Pty-&gt;new;
    $slave  = $pty-&gt;slave;
    foreach $val (1..10) {
        print $pty "$val\n";
        $_ = &lt;$slave&gt;;
        print "$_";
    }
    close($slave);</code></pre><h2>DESCRIPTION</h2>
<p>&quot;IO::Pty&quot; provides an interface to allow the creation of a pseudo tty.</p>
<p>&quot;IO::Pty&quot; inherits from IO::Handle and so provide all the methods defined by the IO::Handle package.</p>
<p>Please note that pty creation is very system-dependent. If you have problems, see IO::Tty for help.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>new</dt> 
<dd>The &quot;new&quot; constructor takes no arguments and returns a new file object which is the master side of the pseudo tty.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt><b>ttyname()</b></dt> 
<dd>Returns the name of the slave pseudo tty. On UNIX machines this will be the pathname of the device. Use this name for informational purpose only, to get a slave filehandle, use <b>slave()</b>.</dd> 
<dt><b>slave()</b></dt> 
<dd>The &quot;slave&quot; method will return the slave filehandle of the given master pty, opening it anew if necessary. If IO::Stty is installed, you can then call &quot;$slave-&gt;stty()&quot; to modify the terminal settings.</dd> 
<dt><b>close_slave()</b></dt> 
<dd>The slave filehandle will be closed and destroyed. This is necessary in the parent after forking to get rid of the open filehandle, otherwise the parent will not notice if the child exits. Subsequent calls of slave() will return a newly opened slave filehandle.</dd> 
<dt><b>make_slave_controlling_terminal()</b></dt> 
<dd>This will set the slave filehandle as the controlling terminal of the current process, which will become a session leader, so this should only be called by a child process after a <b>fork()</b>, e.g. in the callback to sync_exec() (see Proc::SyncExec). See the &quot;try&quot; script (also &quot;test.pl&quot;) for an example how to correctly spawn a subprocess.</dd> 
<dt><b>set_raw()</b></dt> 
<dd>Will set the pty to raw. Note that this is a one-way operation, you need IO::Stty to set the terminal settings to anything else. <p>On some systems, the master pty is not a tty. This method checks for that and returns success anyway on such systems. Note that this method must be called on the slave, and probably should be called on the master, just to be sure, i.e.</p>  <pre>  $pty-&gt;slave-&gt;set_raw();
  $pty-&gt;set_raw();
    </pre> </dd> 
<dt>clone_winsize_from(\*FH)</dt> 
<dd>Gets the terminal size from filehandle FH (which must be a terminal) and transfers it to the pty. Returns true on success and undef on failure. Note that this must be called upon the <i>slave</i>, i.e.  <pre> $pty-&gt;slave-&gt;clone_winsize_from(\*STDIN);
    </pre> <p>On some systems, the master pty also isatty. I actually have no idea if setting terminal sizes there is passed through to the slave, so if this method is called for a master that is not a tty, it silently returns OK.</p> <p>See the &quot;try&quot; script for example code how to propagate SIGWINCH.</p> </dd> 
<dt><b>get_winsize()</b></dt> 
<dd>Returns the terminal size, in a 4-element list.  <pre> ($row, $col, $xpixel, $ypixel) = $tty-&gt;get_winsize()
    </pre> </dd> 
<dt>set_winsize($row, $col, $xpixel, $ypixel)</dt> 
<dd>Sets the terminal size. If not specified, $xpixel and $ypixel are set to 0. As with &quot;clone_winsize_from&quot;, this must be called upon the <i>slave</i>.</dd>
</dl> <h2>SEE ALSO</h2>
<p>IO::Tty, IO::Tty::Constant, IO::Handle, Expect, Proc::SyncExec</p>
<p>Source code and issue tracker at &lt;https://github.com/cpan-authors/IO-Tty&gt;.</p> <h2>AUTHORS</h2>
<p>Originally by Graham Barr &lt;<i>gbarr@pobox.com</i>&gt;, based on the Ptty module by Nick Ing-Simmons &lt;<i>nik@tiuk.ti.com</i>&gt;.</p>
<p>Heavily rewritten by Roland Giersig &lt;<i>RGiersig@cpan.org</i>&gt;.</p>
<p>Currently maintained by Todd Rinaldo.</p>
<p>Contains copyrighted stuff from openssh v3.0p1, authored by Tatu Ylonen &lt;ylo@cs.hut.fi&gt;, Markus Friedl and Todd C. Miller &lt;Todd.Miller@courtesan.com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Now all code is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>Nevertheless the above AUTHORS retain their copyrights to the various parts and want to receive credit if their source code is used. See the source for details.</p> <h2>DISCLAIMER</h2>
<p>THIS SOFTWARE IS PROVIDED ``AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL THE AUTHORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
<p>In other words: Use at your own risk. Provided as is. Your mileage may vary. Read the source, Luke!</p>
<p>And finally, just to be sure:</p>
<p>Any Use of This Product, in Any Manner Whatsoever, Will Increase the Amount of Disorder in the Universe. Although No Liability Is Implied Herein, the Consumer Is Warned That This Process Will Ultimately Lead to the Heat Death of the Universe.</p>
