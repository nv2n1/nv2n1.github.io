---
title: "IO::Async::Resolver(3)"
name: "io-async-resolver"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-async-resolver/"
description: "\"IO::Async::Resolver\" – performing name resolutions asynchronously"
---

<p>&quot;IO::Async::Resolver&quot; – performing name resolutions asynchronously</p> <h2>SYNOPSIS</h2>
<p>This object is used indirectly via an IO::Async::Loop:</p><pre><code>   use Future::AsyncAwait;
   use IO::Async::Loop;
   my $loop = IO::Async::Loop-&gt;new;
   my @results = await $loop-&gt;resolver-&gt;getaddrinfo(
      host    =&gt; "www.example.com",
      service =&gt; "http",
   );
   foreach my $addr ( @results ) {
      printf "http://www.example.com can be reached at " .
         "socket(%d,%d,%d) + connect('%v02x')\n",
         @{$addr}{qw( family socktype protocol addr )};
   }
   my @pwent = await $loop-&gt;resolve( type =&gt; 'getpwuid', data =&gt; [ $&lt; ] );
   print "My passwd ent: " . join( "|", @pwent ) . "\n";</code></pre><h2>DESCRIPTION</h2>
<p>This module extends an IO::Async::Loop to use the system's name resolver functions asynchronously. It provides a number of named resolvers, each one providing an asynchronous wrapper around a single resolver function.</p>
<p>Because the system may not provide asynchronous versions of its resolver functions, this class is implemented using a IO::Async::Function object that wraps the normal (blocking) functions. In this case, name resolutions will be performed asynchronously from the rest of the program, but will likely be done by a single background worker process, so will be processed in the order they were requested; a single slow lookup will hold up the queue of other requests behind it. To mitigate this, multiple worker processes can be used; see the &quot;workers&quot; argument to the constructor.</p>
<p>The &quot;idle_timeout&quot; parameter for the underlying IO::Async::Function object is set to a default of 30 seconds, and &quot;min_workers&quot; is set to 0. This ensures that there are no spare processes sitting idle during the common case of no outstanding requests.</p> <h2>METHODS</h2>
<p>The following methods documented in &quot;await&quot; expressions return Future instances.</p> <h3>resolve</h3>
<pre>   @result = await $loop-&gt;resolve( %params );
</pre>
<p>Performs a single name resolution operation, as given by the keys in the hash.</p>
<p>The %params hash keys the following keys:</p>
<dl> 
<dt>type =&gt; STRING</dt> 
<dd>Name of the resolution operation to perform. See BUILT-IN RESOLVERS for the list of available operations.</dd> 
<dt>data =&gt; ARRAY</dt> 
<dd>Arguments to pass to the resolver function. Exact meaning depends on the specific function chosen by the &quot;type&quot;; see BUILT-IN RESOLVERS.</dd> 
<dt>timeout =&gt; NUMBER</dt> 
<dd>Optional. Timeout in seconds, after which the resolver operation will abort with a timeout exception. If not supplied, a default of 10 seconds will apply.</dd>
</dl>
<p>On failure, the fail category name is &quot;resolve&quot;; the details give the individual resolver function name (e.g. &quot;getaddrinfo&quot;), followed by other error details specific to the resolver in question.</p>

<pre>   -&gt;fail( $message, resolve =&gt; $type =&gt; @details )
</pre> <h3>resolve (void)</h3>
<pre>   $resolver-&gt;resolve( %params );
</pre>
<p>When not returning a future, additional parameters can be given containing the continuations to invoke on success or failure:</p>
<dl> 
<dt>on_resolved =&gt; CODE</dt> 
<dd>A continuation that is invoked when the resolver function returns a successful result. It will be passed the array returned by the resolver function.  <pre>   $on_resolved-&gt;( @result )
    </pre> </dd> 
<dt>on_error =&gt; CODE</dt> 
<dd>A continuation that is invoked when the resolver function fails. It will be passed the exception thrown by the function.</dd>
</dl> <h3>getaddrinfo</h3>
<pre>   @addrs = await $resolver-&gt;getaddrinfo( %args );
</pre>
<p>A shortcut wrapper around the &quot;getaddrinfo&quot; resolver, taking its arguments in a more convenient form.</p>
<dl> 
<dt>host =&gt; STRING</dt> 
 
<dt>service =&gt; STRING</dt> 
<dd>The host and service names to look up. At least one must be provided.</dd> 
<dt>family =&gt; INT or STRING</dt> 
 
<dt>socktype =&gt; INT or STRING</dt> 
 
<dt>protocol =&gt; INT</dt> 
<dd>Hint values used to filter the results.</dd> 
<dt>flags =&gt; INT</dt> 
<dd>Flags to control the <a href="/docs/linux/man/3-getaddrinfo/">getaddrinfo</a>(3) function. See the &quot;AI_*&quot; constants in Socket's &quot;getaddrinfo&quot; function for more detail.</dd> 
<dt>passive =&gt; BOOL</dt> 
<dd>If true, sets the &quot;AI_PASSIVE&quot; flag. This is provided as a convenience to avoid the caller from having to import the &quot;AI_PASSIVE&quot; constant from &quot;Socket&quot;.</dd> 
<dt>timeout =&gt; NUMBER</dt> 
<dd>Time in seconds after which to abort the lookup with a &quot;Timed out&quot; exception</dd>
</dl>
<p>On success, the future will yield the result as a list of HASH references; each containing one result. Each result will contain fields called &quot;family&quot;, &quot;socktype&quot;, &quot;protocol&quot; and &quot;addr&quot;. If requested by &quot;AI_CANONNAME&quot; then the &quot;canonname&quot; field will also be present.</p>
<p>On failure, the detail field will give the error number, which should match one of the &quot;Socket::EAI_*&quot; constants.</p>

<pre>   -&gt;fail( $message, resolve =&gt; getaddrinfo =&gt; $eai_errno )
</pre>
<p>As a specific optimisation, this method will try to perform a lookup of numeric values synchronously, rather than asynchronously, if it looks likely to succeed.</p>
<p>Specifically, if the service name is entirely numeric, and the hostname looks like an IPv4 or IPv6 string, a synchronous lookup will first be performed using the &quot;AI_NUMERICHOST&quot; flag. If this gives an &quot;EAI_NONAME&quot; error, then the lookup is performed asynchronously instead.</p> <h3>getaddrinfo (void)</h3>
<pre>   $resolver-&gt;getaddrinfo( %args );
</pre>
<p>When not returning a future, additional parameters can be given containing the continuations to invoke on success or failure:</p>
<dl> 
<dt>on_resolved =&gt; CODE</dt> 
<dd>Callback which is invoked after a successful lookup.  <pre>   $on_resolved-&gt;( @addrs );
    </pre> </dd> 
<dt>on_error =&gt; CODE</dt> 
<dd>Callback which is invoked after a failed lookup, including for a timeout.  <pre>   $on_error-&gt;( $exception );
    </pre> </dd>
</dl> <h3>getnameinfo</h3>
<pre>   ( $host, $service ) = await $resolver-&gt;getnameinfo( %args );
</pre>
<p>A shortcut wrapper around the &quot;getnameinfo&quot; resolver, taking its arguments in a more convenient form.</p>
<dl> 
<dt>addr =&gt; STRING</dt> 
<dd>The packed socket address to look up.</dd> 
<dt>flags =&gt; INT</dt> 
<dd>Flags to control the <a href="/docs/linux/man/3-getnameinfo/">getnameinfo</a>(3) function. See the &quot;NI_*&quot; constants in Socket's &quot;getnameinfo&quot; for more detail.</dd> 
<dt>numerichost =&gt; BOOL</dt> 
 
<dt>numericserv =&gt; BOOL</dt> 
 
<dt>dgram =&gt; BOOL</dt> 
<dd>If true, set the &quot;NI_NUMERICHOST&quot;, &quot;NI_NUMERICSERV&quot; or &quot;NI_DGRAM&quot; flags.</dd> 
<dt>numeric =&gt; BOOL</dt> 
<dd>If true, sets both &quot;NI_NUMERICHOST&quot; and &quot;NI_NUMERICSERV&quot; flags.</dd> 
<dt>timeout =&gt; NUMBER</dt> 
<dd>Time in seconds after which to abort the lookup with a &quot;Timed out&quot; exception</dd>
</dl>
<p>On failure, the detail field will give the error number, which should match one of the &quot;Socket::EAI_*&quot; constants.</p>

<pre>   -&gt;fail( $message, resolve =&gt; getnameinfo =&gt; $eai_errno )
</pre>
<p>As a specific optimisation, this method will try to perform a lookup of numeric values synchronously, rather than asynchronously, if both the &quot;NI_NUMERICHOST&quot; and &quot;NI_NUMERICSERV&quot; flags are given.</p> <h3>getnameinfo (void)</h3>
<pre>   $resolver-&gt;getnameinfo( %args );
</pre>
<p>When not returning a future, additional parameters can be given containing the continuations to invoke on success or failure:</p>
<dl> 
<dt>on_resolved =&gt; CODE</dt> 
<dd>Callback which is invoked after a successful lookup.  <pre>   $on_resolved-&gt;( $host, $service );
    </pre> </dd> 
<dt>on_error =&gt; CODE</dt> 
<dd>Callback which is invoked after a failed lookup, including for a timeout.  <pre>   $on_error-&gt;( $exception );
    </pre> </dd>
</dl> <h2>FUNCTIONS</h2> <h3>register_resolver</h3>
<pre>   register_resolver( $name, $code );
</pre>
<p>Registers a new named resolver function that can be called by the &quot;resolve&quot; method. All named resolvers must be registered before the object is constructed.</p>
<dl> 
<dt>$name</dt> 
<dd>The name of the resolver function; must be a plain string. This name will be used by the &quot;type&quot; argument to the &quot;resolve&quot; method, to identify it.</dd> 
<dt>$code</dt> 
<dd>A CODE reference to the resolver function body. It will be called in list context, being passed the list of arguments given in the &quot;data&quot; argument to the &quot;resolve&quot; method. The returned list will be passed to the &quot;on_resolved&quot; callback. If the code throws an exception at call time, it will be passed to the &quot;on_error&quot; continuation. If it returns normally, the list of values it returns will be passed to &quot;on_resolved&quot;.</dd>
</dl> <h2>BUILT-IN RESOLVERS</h2>
<p>The following resolver names are implemented by the same-named perl function, taking and returning a list of values exactly as the perl function does:</p>

<pre>   getpwnam getpwuid
   getgrnam getgrgid
   getservbyname getservbyport
   gethostbyname gethostbyaddr
   getnetbyname getnetbyaddr
   getprotobyname getprotobynumber
</pre>
<p>The following three resolver names are implemented using the Socket module.</p>

<pre>   getaddrinfo
   getaddrinfo_array
   getnameinfo
</pre>
<p>The &quot;getaddrinfo&quot; resolver takes arguments in a hash of name/value pairs and returns a list of hash structures, as the &quot;Socket::getaddrinfo&quot; function does. For neatness it takes all its arguments as named values; taking the host and service names from arguments called &quot;host&quot; and &quot;service&quot; respectively; all the remaining arguments are passed into the hints hash. This name is also aliased as simply &quot;getaddrinfo&quot;.</p>
<p>The &quot;getaddrinfo_array&quot; resolver behaves more like the &quot;Socket6&quot; version of the function. It takes hints in a flat list, and mangles the result of the function, so that the returned value is more useful to the caller. It splits up the list of 5-tuples into a list of ARRAY refs, where each referenced array contains one of the tuples of 5 values.</p>
<p>As an extra convenience to the caller, both resolvers will also accept plain string names for the &quot;family&quot; argument, converting &quot;inet&quot; and possibly &quot;inet6&quot; into the appropriate &quot;AF_*&quot; value, and for the &quot;socktype&quot; argument, converting &quot;stream&quot;, &quot;dgram&quot; or &quot;raw&quot; into the appropriate &quot;SOCK_*&quot; value.</p>
<p>The &quot;getnameinfo&quot; resolver returns its result in the same form as &quot;Socket&quot;.</p>
<p>Because this module simply uses the system's &quot;getaddrinfo&quot; resolver, it will be fully IPv6-aware if the underlying platform's resolver is. This allows programs to be fully IPv6-capable.</p> <h2>EXAMPLES</h2>
<p>The following somewhat contrieved example shows how to implement a new resolver function. This example just uses in-memory data, but a real function would likely make calls to OS functions to provide an answer. In traditional Unix style, a pair of functions are provided that each look up the entity by either type of key, where both functions return the same type of list. This is purely a convention, and is in no way required or enforced by the IO::Async::Resolver itself.</p>

<pre>   @numbers = qw( zero  one   two   three four
                  five  six   seven eight nine  );
   register_resolver getnumberbyindex =&gt; sub {
      my ( $index ) = @_;
      die &quot;Bad index $index&quot; unless $index &gt;= 0 and $index &lt; @numbers;
      return ( $index, $numbers[$index] );
   };
   register_resolver getnumberbyname =&gt; sub {
      my ( $name ) = @_;
      foreach my $index ( 0 .. $#numbers ) {
         return ( $index, $name ) if $numbers[$index] eq $name;
      }
      die &quot;Bad name $name&quot;;
   };
</pre> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
