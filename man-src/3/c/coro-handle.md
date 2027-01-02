---
title: "Coro::Handle(3)"
name: "coro-handle"
section: "3"
letter: "c"
url: "/docs/linux/man/3-coro-handle/"
description: "Coro::Handle – non-blocking I/O with a blocking interface."
---

<p>Coro::Handle – non-blocking I/O with a blocking interface.</p> <h2>SYNOPSIS</h2>
<pre><code> use Coro::Handle;</code></pre><h2>DESCRIPTION</h2>
<p>This module is an AnyEvent user, you need to make sure that you use and run a supported event loop.</p>
<p>This module implements IO-handles in a coroutine-compatible way, that is, other coroutines can run while reads or writes block on the handle.</p>
<p>It does so by using AnyEvent to wait for readable/writable data, allowing other coroutines to run while one coroutine waits for I/O.</p>
<p>Coro::Handle does NOT inherit from IO::Handle but uses tied objects.</p>
<p>If at all possible, you should <i>always</i> prefer method calls on the handle object over invoking tied methods, i.e.:</p>

<pre>   $fh-&gt;print ($str);         # NOT print $fh $str;
   my $line = $fh-&gt;readline;  # NOT my $line = &lt;$fh&gt;;
</pre>
<p>The reason is that perl recurses within the interpreter when invoking tie magic, forcing the (temporary) allocation of a (big) stack. If you have lots of socket connections and they happen to wait in e.g. &lt;$fh&gt;, then they would all have a costly C coroutine associated with them.</p>
<dl> 
<dt>$fh = new_from_fh Coro::Handle $fhandle [, arg =&gt; value...]</dt> 
<dd>Create a new non-blocking io-handle using the given perl-filehandle. Returns &quot;undef&quot; if no filehandle is given. The only other supported argument is &quot;timeout&quot;, which sets a timeout for each operation.</dd> 
<dt>$fh = unblock $fh</dt> 
<dd>This is a convenience function that just calls &quot;new_from_fh&quot; on the given filehandle. Use it to replace a normal perl filehandle by a non-(coroutine-)blocking equivalent.</dd> 
<dt>$fh-&gt;writable, $fh-&gt;readable</dt> 
<dd>Wait until the filehandle is readable or writable (and return true) or until an error condition happens (and return false).</dd> 
<dt>$fh-&gt;readline ([$terminator])</dt> 
<dd>Similar to the builtin of the same name, but allows you to specify the input record separator in a coroutine-safe manner (i.e. not using a global variable). Paragraph mode is not supported, use &quot;\n\n&quot; to achieve the same effect.</dd> 
<dt>$fh-&gt;autoflush ([...])</dt> 
<dd>Always returns true, arguments are being ignored (exists for compatibility only). Might change in the future.</dd> 
<dt>$fh-&gt;fileno, $fh-&gt;close, $fh-&gt;read, $fh-&gt;sysread, $fh-&gt;syswrite, $fh-&gt;print, $fh-&gt;printf</dt> 
<dd>Work like their function equivalents (except read, which works like sysread. You should not use the read function with Coro::Handle's, it will work but it's not efficient).</dd> 
<dt>connect, listen, bind, getsockopt, setsockopt, send, recv, peername, sockname, shutdown, peerport, peerhost</dt> 
<dd>Do the same thing as the perl builtins or IO::Socket methods (but return true on EINPROGRESS). Remember that these must be method calls.</dd> 
<dt>peeraddr, peerhost, peerport</dt> 
<dd>Return the peer host (as numericla IP address) and peer port (as integer).</dd> 
<dt>($fh, $peername) = $listen_fh-&gt;accept</dt> 
<dd>In scalar context, returns the newly accepted socket (or undef) and in list context return the ($fh, $peername) pair (or nothing).</dd> 
<dt>$fh-&gt;timeout ([...])</dt> 
<dd>The optional argument sets the new timeout (in seconds) for this handle. Returns the current (new) value. <p>0 is a valid timeout, use &quot;undef&quot; to disable the timeout.</p> </dd> 
<dt>$fh-&gt;fh</dt> 
<dd>Returns the &quot;real&quot; (non-blocking) filehandle. Use this if you want to do operations on the file handle you cannot do using the Coro::Handle interface.</dd> 
<dt>$fh-&gt;rbuf</dt> 
<dd>Returns the current contents of the read buffer (this is an lvalue, so you can change the read buffer if you like). <p>You can use this function to implement your own optimized reader when neither readline nor sysread are viable candidates, like this:</p>  <pre>  # first get the _real_ non-blocking filehandle
  # and fetch a reference to the read buffer
  my $nb_fh = $fh-&gt;fh;
  my $buf = \$fh-&gt;rbuf;
  while () {
     # now use buffer contents, modifying
     # if necessary to reflect the removed data
     last if $$buf ne &quot;&quot;; # we have leftover data
     # read another buffer full of data
     $fh-&gt;readable or die &quot;end of file&quot;;
     sysread $nb_fh, $$buf, 8192;
  }
    </pre> </dd>
</dl> <h2>BUGS</h2>
<pre> - Perl's IO-Handle model is THE bug.
</pre> <h2>AUTHOR/SUPPORT/CONTACT</h2>
<pre>   Marc A. Lehmann &lt;schmorp@schmorp.de&gt;
   http://software.schmorp.de/pkg/Coro.html
</pre>
