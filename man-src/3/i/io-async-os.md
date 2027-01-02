---
title: "IO::Async::OS(3)"
name: "io-async-os"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-async-os/"
description: "\"IO::Async::OS\" – operating system abstractions for \"IO::Async\""
---

<p>&quot;IO::Async::OS&quot; – operating system abstractions for &quot;IO::Async&quot;</p> <h2>DESCRIPTION</h2>
<p>This module acts as a class to provide a number of utility methods whose exact behaviour may depend on the type of OS it is running on. It is provided as a class so that specific kinds of operating system can override methods in it.</p>
<p>As well as these support functions it also provides a number of constants, all with names beginning &quot;HAVE_&quot; which describe various features that may or may not be available on the OS or perl build. Most of these are either hard-coded per OS, or detected at runtime.</p>
<p>The following constants may be overridden by environment variables.</p>
<ul> <li>HAVE_POSIX_FORK <p>True if the fork() call has full POSIX semantics (full process separation). This is true on most OSes but false on MSWin32.</p> <p>This may be overridden to be false by setting the environment variable &quot;IO_ASYNC_NO_FORK&quot;.</p> </li> <li>HAVE_THREADS <p>True if &quot;ithreads&quot; are available, meaning that the &quot;threads&quot; module can be used. This depends on whether perl was built with threading support.</p> <p>This may be overridable to be false by setting the environment variable &quot;IO_ASYNC_NO_THREADS&quot;.</p> </li>
</ul> <h3>getfamilybyname</h3>
<pre>   $family = IO::Async::OS-&gt;getfamilybyname( $name )
</pre>
<p>Return a protocol family value based on the given name. If $name looks like a number it will be returned as-is. The string values &quot;inet&quot;, &quot;inet6&quot; and &quot;unix&quot; will be converted to the appropriate &quot;AF_*&quot; constant.</p> <h3>getsocktypebyname</h3>
<pre>   $socktype = IO::Async::OS-&gt;getsocktypebyname( $name );
</pre>
<p>Return a socket type value based on the given name. If $name looks like a number it will be returned as-is. The string values &quot;stream&quot;, &quot;dgram&quot; and &quot;raw&quot; will be converted to the appropriate &quot;SOCK_*&quot; constant.</p> <h3>socketpair</h3>
<pre>   ( $S1, $S2 ) = IO::Async::OS-&gt;socketpair( $family, $socktype, $proto );
</pre>
<p>An abstraction of the <a href="/docs/linux/man/2-socketpair/">socketpair</a>(2) syscall, where any argument may be missing (or given as &quot;undef&quot;).</p>
<p>If $family is not provided, a suitable value will be provided by the OS (likely &quot;AF_UNIX&quot; on POSIX-based platforms). If $socktype is not provided, then &quot;SOCK_STREAM&quot; will be used.</p>
<p>Additionally, this method supports building connected &quot;SOCK_STREAM&quot; or &quot;SOCK_DGRAM&quot; pairs in the &quot;AF_INET&quot; family even if the underlying platform's <a href="/docs/linux/man/2-socketpair/">socketpair</a>(2) does not, by connecting two normal sockets together.</p>
<p>$family and $socktype may also be given symbolically as defined by &quot;getfamilybyname&quot; and &quot;getsocktypebyname&quot;.</p> <h3>pipepair</h3>
<pre>   ( $rd, $wr ) = IO::Async::OS-&gt;pipepair;
</pre>
<p>An abstraction of the <a href="/docs/linux/man/2-pipe/">pipe</a>(2) syscall, which returns the two new handles.</p> <h3>pipequad</h3>
<pre>   ( $rdA, $wrA, $rdB, $wrB ) = IO::Async::OS-&gt;pipequad;
</pre>
<p>This method is intended for creating two pairs of filehandles that are linked together, suitable for passing as the STDIN/STDOUT pair to a child process. After this function returns, $rdA and $wrA will be a linked pair, as will $rdB and $wrB.</p>
<p>On platforms that support <a href="/docs/linux/man/2-socketpair/">socketpair</a>(2), this implementation will be preferred, in which case $rdA and $wrB will actually be the same filehandle, as will $rdB and $wrA. This saves a file descriptor in the parent process.</p>
<p>When creating a IO::Async::Stream or subclass of it, the &quot;read_handle&quot; and &quot;write_handle&quot; parameters should always be used.</p>

<pre>   my ( $childRd, $myWr, $myRd, $childWr ) = IO::Async::OS-&gt;pipequad;
   $loop-&gt;open_process(
      stdin  =&gt; $childRd,
      stdout =&gt; $childWr,
      ...
   );
   my $str = IO::Async::Stream-&gt;new(
      read_handle  =&gt; $myRd,
      write_handle =&gt; $myWr,
      ...
   );
   $loop-&gt;add( $str );
</pre> <h3>signame2num</h3>
<pre>   $signum = IO::Async::OS-&gt;signame2num( $signame );
</pre>
<p>This utility method converts a signal name (such as &quot;TERM&quot;) into its system- specific signal number. This may be useful to pass to &quot;POSIX::SigSet&quot; or use in other places which use numbers instead of symbolic names.</p> <h3>signum2name</h3>
<pre>   $signame = IO::Async::OS-&gt;signum2name( $signum );
</pre>
<p>The inverse of signame2num; this method convers signal numbers into readable names.</p> <h3>extract_addrinfo</h3>
<pre>   ( $family, $socktype, $protocol, $addr ) = IO::Async::OS-&gt;extract_addrinfo( $ai );
</pre>
<p>Given an ARRAY or HASH reference value containing an addrinfo, returns a family, socktype and protocol argument suitable for a &quot;socket&quot; call and an address suitable for &quot;connect&quot; or &quot;bind&quot;.</p>
<p>If given an ARRAY it should be in the following form:</p>

<pre>   [ $family, $socktype, $protocol, $addr ]
</pre>
<p>If given a HASH it should contain the following keys:</p>

<pre>   family socktype protocol addr
</pre>
<p>Each field in the result will be initialised to 0 (or empty string for the address) if not defined in the $ai value.</p>
<p>The family type may also be given as a symbolic string as defined by &quot;getfamilybyname&quot;.</p>
<p>The socktype may also be given as a symbolic string; &quot;stream&quot;, &quot;dgram&quot; or &quot;raw&quot;; this will be converted to the appropriate &quot;SOCK_*&quot; constant.</p>
<p>Note that the &quot;addr&quot; field, if provided, must be a packed socket address, such as returned by &quot;pack_sockaddr_in&quot; or &quot;pack_sockaddr_un&quot;.</p>
<p>If the HASH form is used, rather than passing a packed socket address in the &quot;addr&quot; field, certain other hash keys may be used instead for convenience on certain named families.</p>
<dl> 
<dt>family =&gt; 'inet'</dt> 
<dd>Will pack an IP address and port number from keys called &quot;ip&quot; and &quot;port&quot;. If &quot;ip&quot; is missing it will be set to &quot;0.0.0.0&quot;. If &quot;port&quot; is missing it will be set to 0.</dd> 
<dt>family =&gt; 'inet6'</dt> 
<dd>Will pack an IP address and port number from keys called &quot;ip&quot; and &quot;port&quot;. If &quot;ip&quot; is missing it will be set to &quot;::&quot;. If &quot;port&quot; is missing it will be set to 0. Optionally will also include values from &quot;scopeid&quot; and &quot;flowinfo&quot; keys if provided. <p>This will only work if a &quot;pack_sockaddr_in6&quot; function can be found in &quot;Socket&quot;</p> </dd> 
<dt>family =&gt; 'unix'</dt> 
<dd>Will pack a UNIX socket path from a key called &quot;path&quot;.</dd>
</dl> <h3>make_addr_for_peer</h3>
<pre>   $connectaddr = IO::Async::OS-&gt;make_addr_for_peer( $family, $listenaddr );
</pre>
<p>Given the &quot;sockdomain&quot; and &quot;sockname&quot; of a listening socket. creates an address suitable to connect() to it.</p>
<p>This method will handle specially any &quot;AF_INET&quot; address bound to &quot;INADDR_ANY&quot; or any &quot;AF_INET6&quot; address bound to &quot;IN6ADDR_ANY&quot;, as some OSes do not allow <a href="/docs/linux/man/2-connect/">connect</a>(2)ing to those and would instead insist on receiving &quot;INADDR_LOOPBACK&quot; or &quot;IN6ADDR_LOOPBACK&quot; respectively.</p>
<p>This method is used by the &quot;-&gt;connect( peer =&gt; $sock )&quot; parameter of handle and loop connect methods.</p> <h2>LOOP IMPLEMENTATION METHODS</h2>
<p>The following methods are provided on &quot;IO::Async::OS&quot; because they are likely to require OS-specific implementations, but are used by IO::Async::Loop to implement its functionality. It can use the HASH reference &quot;$loop-&gt;{os}&quot; to store other data it requires.</p> <h3>loop_watch_signal</h3> <h3>loop_unwatch_signal</h3>
<pre>   IO::Async::OS-&gt;loop_watch_signal( $loop, $signal, $code );
   IO::Async::OS-&gt;loop_unwatch_signal( $loop, $signal );
</pre>
<p>Used to implement the &quot;watch_signal&quot; / &quot;unwatch_signal&quot; Loop pair.</p> <h3>potentially_open_fds</h3>
<pre>   @fds = IO::Async::OS-&gt;potentially_open_fds;
</pre>
<p>Returns a list of filedescriptors which might need closing. By default this will return &quot;0 .. _SC_OPEN_MAX&quot;. OS-specific subclasses may have a better guess.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
