---
title: "AnyEvent::Intro(3)"
name: "anyevent-intro"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-intro/"
description: "AnyEvent::Intro – an introductory tutorial to AnyEvent"
---

<p>AnyEvent::Intro – an introductory tutorial to AnyEvent</p> <h2>Introduction to AnyEvent</h2>
<p>This is a tutorial that will introduce you to the features of AnyEvent.</p>
<p>The first part introduces the core AnyEvent module (after swamping you a bit in evangelism), which might already provide all you ever need: If you are only interested in AnyEvent's event handling capabilities, read no further.</p>
<p>The second part focuses on network programming using sockets, for which AnyEvent offers a lot of support you can use, and a lot of workarounds around portability quirks.</p> <h2>What is AnyEvent?</h2>
<p>If you don't care for the whys and want to see code, skip this section!</p>
<p>AnyEvent is first of all just a framework to do event-based programming. Typically such frameworks are an all-or-nothing thing: If you use one such framework, you can't (easily, or even at all) use another in the same program.</p>
<p>AnyEvent is different - it is a thin abstraction layer on top of other event loops, just like DBI is an abstraction of many different database APIs. Its main purpose is to move the choice of the underlying framework (the event loop) from the module author to the program author using the module.</p>
<p>That means you can write code that uses events to control what it does, without forcing other code in the same program to use the same underlying framework as you do - i.e. you can create a Perl module that is event-based using AnyEvent, and users of that module can still choose between using Gtk2, Tk, Event (or run inside Irssi or rxvt-unicode) or any other supported event loop. AnyEvent even comes with its own pure-perl event loop implementation, so your code works regardless of other modules that might or might not be installed. The latter is important, as AnyEvent does not have any hard dependencies to other modules, which makes it easy to install, for example, when you lack a C compiler. No matter what environment, AnyEvent will just cope with it.</p>
<p>A typical limitation of existing Perl modules such as Net::IRC is that they come with their own event loop: In Net::IRC, a program which uses it needs to start the event loop of Net::IRC. That means that one cannot integrate this module into a Gtk2 GUI for instance, as that module, too, enforces the use of its own event loop (namely Glib).</p>
<p>Another example is LWP: it provides no event interface at all. It's a pure blocking HTTP (and FTP etc.) client library, which usually means that you either have to start another process or have to fork for a HTTP request, or use threads (e.g. Coro::LWP), if you want to do something else while waiting for the request to finish.</p>
<p>The motivation behind these designs is often that a module doesn't want to depend on some complicated XS-module (Net::IRC), or that it doesn't want to force the user to use some specific event loop at all (LWP), out of fear of severely limiting the usefulness of the module: If your module requires Glib, it will not run in a Tk program.</p>
<p>AnyEvent solves this dilemma, by <b>not</b> forcing module authors to either:</p>
<dl> 
<dt>- write their own event loop (because it guarantees the availability of an event loop everywhere - even on windows with no extra modules installed).</dt> 
 
<dt>- choose one specific event loop (because AnyEvent works with most event loops available for Perl).</dt> 

</dl>
<p>If the module author uses AnyEvent for all his (or her) event needs (IO events, timers, signals, ...) then all other modules can just use his module and don't have to choose an event loop or adapt to his event loop. The choice of the event loop is ultimately made by the program author who uses all the modules and writes the main program. And even there he doesn't have to choose, he can just let AnyEvent choose the most efficient event loop available on the system.</p>
<p>Read more about this in the main documentation of the AnyEvent module.</p> <h2>Introduction to Event-Based Programming</h2>
<p>So what exactly is programming using events? It quite simply means that instead of your code actively waiting for something, such as the user entering something on STDIN:</p>

<pre>   $| = 1; print &quot;enter your name&gt; &quot;;
   my $name = &lt;STDIN&gt;;
</pre>
<p>You instead tell your event framework to notify you in the event of some data being available on STDIN, by using a callback mechanism:</p>

<pre>   use AnyEvent;
   $| = 1; print &quot;enter your name&gt; &quot;;
   my $name;
   my $wait_for_input = AnyEvent-&gt;io (
      fh   =&gt; \*STDIN, # which file handle to check
      poll =&gt; &quot;r&quot;,     # which event to wait for (&quot;r&quot;ead data)
      cb   =&gt; sub {    # what callback to execute
         $name = &lt;STDIN&gt;; # read it
      }
   );
   # do something else here
</pre>
<p>Looks more complicated, and surely is, but the advantage of using events is that your program can do something else instead of waiting for input (side note: combining AnyEvent with a thread package such as Coro can recoup much of the simplicity, effectively getting the best of two worlds).</p>
<p>Waiting as done in the first example is also called &quot;blocking&quot; the process because you &quot;block&quot;/keep your process from executing anything else while you do so.</p>
<p>The second example avoids blocking by only registering interest in a read event, which is fast and doesn't block your process. The callback will be called only when data is available and can be read without blocking.</p>
<p>The &quot;interest&quot; is represented by an object returned by &quot;AnyEvent-&gt;io&quot; called a &quot;watcher&quot; object - thus named because it &quot;watches&quot; your file handle (or other event sources) for the event you are interested in.</p>
<p>In the example above, we create an I/O watcher by calling the &quot;AnyEvent-&gt;io&quot; method. A lack of further interest in some event is expressed by simply forgetting about its watcher, for example by &quot;undef&quot;-ing the only variable it is stored in. AnyEvent will automatically clean up the watcher if it is no longer used, much like Perl closes your file handles if you no longer use them anywhere.</p>
<p><i>A short note on callbacks</i></p>
<p>A common issue that hits people is the problem of passing parameters to callbacks. Programmers used to languages such as C or C++ are often used to a style where one passes the address of a function (a function reference) and some data value, e.g.:</p>

<pre>   sub callback {
      my ($arg) = @_;
      $arg-&gt;method;
   }
   my $arg = ...;
   call_me_back_later \&amp;callback, $arg;
</pre>
<p>This is clumsy, as the place where behaviour is specified (when the callback is registered) is often far away from the place where behaviour is implemented. It also doesn't use Perl syntax to invoke the code. There is also an abstraction penalty to pay as one has to <i>name</i> the callback, which often is unnecessary and leads to nonsensical or duplicated names.</p>
<p>In Perl, one can specify behaviour much more directly by using <i>closures</i>. Closures are code blocks that take a reference to the enclosing scope(s) when they are created. This means lexical variables in scope when a closure is created can be used inside the closure:</p>

<pre>   my $arg = ...;
   call_me_back_later sub { $arg-&gt;method };
</pre>
<p>Under most circumstances, closures are faster, use fewer resources and result in much clearer code than the traditional approach. Faster, because parameter passing and storing them in local variables in Perl is relatively slow. Fewer resources, because closures take references to existing variables without having to create new ones, and clearer code because it is immediately obvious that the second example calls the &quot;method&quot; method when the callback is invoked.</p>
<p>Apart from these, the strongest argument for using closures with AnyEvent is that AnyEvent does not allow passing parameters to the callback, so closures are the only way to achieve that in most cases :-&gt;</p>
<p><i>A little hint to catch mistakes</i></p>
<p>AnyEvent does not check the parameters you pass in, at least not by default. to enable checking, simply start your program with &quot;AE_STRICT=1&quot; in the environment, or put &quot;use AnyEvent::Strict&quot; near the top of your program:</p>

<pre>   AE_STRICT=1 perl myprogram
</pre>
<p>You can find more info on this and additional debugging aids later in this introduction.</p> <h3>Condition Variables</h3>
<p>Back to the I/O watcher example: The code is not yet a fully working program, and will not work as-is. The reason is that your callback will not be invoked out of the blue; you have to run the event loop first. Also, event-based programs need to block sometimes too, such as when there is nothing to do, and everything is waiting for new events to arrive.</p>
<p>In AnyEvent, this is done using condition variables. Condition variables are named &quot;condition variables&quot; because they represent a condition that is initially false and needs to be fulfilled.</p>
<p>You can also call them &quot;merge points&quot;, &quot;sync points&quot;, &quot;rendezvous ports&quot; or even callbacks and many other things (and they are often called these names in other frameworks). The important point is that you can create them freely and later wait for them to become true.</p>
<p>Condition variables have two sides - one side is the &quot;producer&quot; of the condition (whatever code detects and flags the condition), the other side is the &quot;consumer&quot; (the code that waits for that condition).</p>
<p>In our example in the previous section, the producer is the event callback and there is no consumer yet - let's change that right now:</p>

<pre>   use AnyEvent;
   $| = 1; print &quot;enter your name&gt; &quot;;
   my $name;
   my $name_ready = AnyEvent-&gt;condvar;
   my $wait_for_input = AnyEvent-&gt;io (
      fh   =&gt; \*STDIN,
      poll =&gt; &quot;r&quot;,
      cb   =&gt; sub {
         $name = &lt;STDIN&gt;;
         $name_ready-&gt;send;
      }
   );
   # do something else here
   # now wait until the name is available:
   $name_ready-&gt;recv;
   undef $wait_for_input; # watcher no longer needed
   print &quot;your name is $name\n&quot;;
</pre>
<p>This program creates an AnyEvent condvar by calling the &quot;AnyEvent-&gt;condvar&quot; method. It then creates a watcher as usual, but inside the callback it &quot;send&quot;s the $name_ready condition variable, which causes whoever is waiting on it to continue.</p>
<p>The &quot;whoever&quot; in this case is the code that follows, which calls &quot;$name_ready-&gt;recv&quot;: The producer calls &quot;send&quot;, the consumer calls &quot;recv&quot;.</p>
<p>If there is no $name available yet, then the call to &quot;$name_ready-&gt;recv&quot; will halt your program until the condition becomes true.</p>
<p>As the names &quot;send&quot; and &quot;recv&quot; imply, you can actually send and receive data using this, for example, the above code could also be written like this, without an extra variable to store the name in:</p>

<pre>   use AnyEvent;
   $| = 1; print &quot;enter your name&gt; &quot;;
   my $name_ready = AnyEvent-&gt;condvar;
   my $wait_for_input = AnyEvent-&gt;io (
      fh =&gt; \*STDIN, poll =&gt; &quot;r&quot;,
      cb =&gt; sub { $name_ready-&gt;send (scalar &lt;STDIN&gt;) }
   );
   # do something else here
   # now wait and fetch the name
   my $name = $name_ready-&gt;recv;
   undef $wait_for_input; # watcher no longer needed
   print &quot;your name is $name\n&quot;;
</pre>
<p>You can pass any number of arguments to &quot;send&quot;, and every subsequent call to &quot;recv&quot; will return them.</p> <h3>The &quot;main loop&quot;</h3>
<p>Most event-based frameworks have something called a &quot;main loop&quot; or &quot;event loop run function&quot; or something similar.</p>
<p>Just like in &quot;recv&quot; AnyEvent, these functions need to be called eventually so that your event loop has a chance of actually looking for the events you are interested in.</p>
<p>For example, in a Gtk2 program, the above example could also be written like this:</p>

<pre>   use Gtk2 -init;
   use AnyEvent;
   ############################################
   # create a window and some label
   my $window = new Gtk2::Window &quot;toplevel&quot;;
   $window-&gt;add (my $label = new Gtk2::Label &quot;soon replaced by name&quot;);
   $window-&gt;show_all;
   ############################################
   # do our AnyEvent stuff
   $| = 1; print &quot;enter your name&gt; &quot;;
   my $wait_for_input = AnyEvent-&gt;io (
      fh =&gt; \*STDIN, poll =&gt; &quot;r&quot;,
      cb =&gt; sub {
         # set the label
         $label-&gt;set_text (scalar &lt;STDIN&gt;);
         print &quot;enter another name&gt; &quot;;
      }
   );
   ############################################
   # Now enter Gtk2's event loop
   main Gtk2;
</pre>
<p>No condition variable anywhere in sight - instead, we just read a line from STDIN and replace the text in the label. In fact, since nobody &quot;undef&quot;s $wait_for_input you can enter multiple lines.</p>
<p>Instead of waiting for a condition variable, the program enters the Gtk2 main loop by calling &quot;Gtk2-&gt;main&quot;, which will block the program and wait for events to arrive.</p>
<p>This also shows that AnyEvent is quite flexible - you didn't have to do anything to make the AnyEvent watcher use Gtk2 (actually Glib) - it just worked.</p>
<p>Admittedly, the example is a bit silly - who would want to read names from standard input in a Gtk+ application? But imagine that instead of doing that, you make an HTTP request in the background and display its results. In fact, with event-based programming you can make many HTTP requests in parallel in your program and still provide feedback to the user and stay interactive.</p>
<p>And in the next part you will see how to do just that - by implementing an HTTP request, on our own, with the utility modules AnyEvent comes with.</p>
<p>Before that, however, let's briefly look at how you would write your program using only AnyEvent, without ever calling some other event loop's run function.</p>
<p>In the example using condition variables, we used those to start waiting for events, and in fact, condition variables are the solution:</p>

<pre>   my $quit_program = AnyEvent-&gt;condvar;
   # create AnyEvent watchers (or not) here
   $quit_program-&gt;recv;
</pre>
<p>If any of your watcher callbacks decide to quit (this is often called an &quot;unloop&quot; in other frameworks), they can just call &quot;$quit_program-&gt;send&quot;. Of course, they could also decide not to and call &quot;exit&quot; instead, or they could decide never to quit (e.g. in a long-running daemon program).</p>
<p>If you don't need some clean quit functionality and just want to run the event loop, you can do this:</p>

<pre>   AnyEvent-&gt;condvar-&gt;recv;
</pre>
<p>And this is, in fact, the closest to the idea of a main loop run function that AnyEvent offers.</p> <h3>Timers and other event sources</h3>
<p>So far, we have used only I/O watchers. These are useful mainly to find out whether a socket has data to read, or space to write more data. On sane operating systems this also works for console windows/terminals (typically on standard input), serial lines, all sorts of other devices, basically almost everything that has a file descriptor but isn't a file itself. (As usual, &quot;sane&quot; excludes windows - on that platform you would need different functions for all of these, complicating code immensely - think &quot;socket only&quot; on windows).</p>
<p>However, I/O is not everything - the second most important event source is the clock. For example when doing an HTTP request you might want to time out when the server doesn't answer within some predefined amount of time.</p>
<p>In AnyEvent, timer event watchers are created by calling the &quot;AnyEvent-&gt;timer&quot; method:</p>

<pre>   use AnyEvent;
   my $cv = AnyEvent-&gt;condvar;
   my $wait_one_and_a_half_seconds = AnyEvent-&gt;timer (
      after =&gt; 1.5,  # after how many seconds to invoke the cb?
      cb    =&gt; sub { # the callback to invoke
         $cv-&gt;send;
      },
   );
   # can do something else here
   # now wait till our time has come
   $cv-&gt;recv;
</pre>
<p>Unlike I/O watchers, timers are only interested in the amount of seconds they have to wait. When (at least) that amount of time has passed, AnyEvent will invoke your callback.</p>
<p>Unlike I/O watchers, which will call your callback as many times as there is data available, timers are normally one-shot: after they have &quot;fired&quot; once and invoked your callback, they are dead and no longer do anything.</p>
<p>To get a repeating timer, such as a timer firing roughly once per second, you can specify an &quot;interval&quot; parameter:</p>

<pre>   my $once_per_second = AnyEvent-&gt;timer (
      after =&gt; 0,    # first invoke ASAP
      interval =&gt; 1, # then invoke every second
      cb    =&gt; sub { # the callback to invoke
         $cv-&gt;send;
      },
   );
</pre>
<p><i>More esoteric sources</i></p>
<p>AnyEvent also has some other, more esoteric event sources you can tap into: signal, child and idle watchers.</p>
<p>Signal watchers can be used to wait for &quot;signal events&quot;, which means your process was sent a signal (such as &quot;SIGTERM&quot; or &quot;SIGUSR1&quot;).</p>
<p>Child-process watchers wait for a child process to exit. They are useful when you fork a separate process and need to know when it exits, but you do not want to wait for that by blocking.</p>
<p>Idle watchers invoke their callback when the event loop has handled all outstanding events, polled for new events and didn't find any, i.e., when your process is otherwise idle. They are useful if you want to do some non-trivial data processing that can be done when your program doesn't have anything better to do.</p>
<p>All these watcher types are described in detail in the main AnyEvent manual page.</p>
<p>Sometimes you also need to know what the current time is: &quot;AnyEvent-&gt;now&quot; returns the time the event toolkit uses to schedule relative timers, and is usually what you want. It is often cached (which means it can be a bit outdated). In that case, you can use the more costly &quot;AnyEvent-&gt;time&quot; method which will ask your operating system for the current time, which is slower, but also more up to date.</p> <h2>Network programming and AnyEvent</h2>
<p>So far you have seen how to register event watchers and handle events.</p>
<p>This is a great foundation to write network clients and servers, and might be all that your module (or program) ever requires, but writing your own I/O buffering again and again becomes tedious, not to mention that it attracts errors.</p>
<p>While the core AnyEvent module is still small and self-contained, the distribution comes with some very useful utility modules such as AnyEvent::Handle, AnyEvent::DNS and AnyEvent::Socket. These can make your life as a non-blocking network programmer a lot easier.</p>
<p>Here is a quick overview of these three modules:</p> <h3>AnyEvent::DNS</h3>
<p>This module allows fully asynchronous DNS resolution. It is used mainly by AnyEvent::Socket to resolve hostnames and service ports for you, but is a great way to do other DNS resolution tasks, such as reverse lookups of IP addresses for log files.</p> <h3>AnyEvent::Handle</h3>
<p>This module handles non-blocking IO on (socket-, pipe- etc.) file handles in an event based manner. It provides a wrapper object around your file handle that provides queueing and buffering of incoming and outgoing data for you.</p>
<p>It also implements the most common data formats, such as text lines, or fixed and variable-width data blocks.</p> <h3>AnyEvent::Socket</h3>
<p>This module provides you with functions that handle socket creation and IP address magic. The two main functions are &quot;tcp_connect&quot; and &quot;tcp_server&quot;. The former will connect a (streaming) socket to an internet host for you and the later will make a server socket for you, to accept connections.</p>
<p>This module also comes with transparent IPv6 support, this means: If you write your programs with this module, you will be IPv6 ready without doing anything special.</p>
<p>It also works around a lot of portability quirks (especially on the windows platform), which makes it even easier to write your programs in a portable way (did you know that windows uses different error codes for all socket functions and that Perl does not know about these? That &quot;Unknown error 10022&quot; (which is &quot;WSAEINVAL&quot;) can mean that our &quot;connect&quot; call was successful? That unsuccessful TCP connects might never be reported back to your program? That &quot;WSAEINPROGRESS&quot; means your &quot;connect&quot; call was ignored instead of being in progress? AnyEvent::Socket works around all of these Windows/Perl bugs for you).</p> <h3>Implementing a parallel finger client with non-blocking connects and AnyEvent::Socket</h3>
<p>The finger protocol is one of the simplest protocols in use on the internet. Or in use in the past, as almost nobody uses it anymore.</p>
<p>It works by connecting to the finger port on another host, writing a single line with a user name and then reading the finger response, as specified by that user. OK, RFC 1288 specifies a vastly more complex protocol, but it basically boils down to this:</p>

<pre>   # telnet freebsd.org finger
   Trying 8.8.178.135...
   Connected to freebsd.org (8.8.178.135).
   Escape character is '^]'.
   larry
   Login: lile                             Name: Larry Lile
   Directory: /home/lile                   Shell: /usr/local/bin/bash
   No Mail.
   Mail forwarded to: lile@stdio.com
   No Plan.
</pre>
<p>So let's write a little AnyEvent function that makes a finger request:</p>

<pre>   use AnyEvent;
   use AnyEvent::Socket;
   sub finger($$) {
      my ($user, $host) = @_;
      # use a condvar to return results
      my $cv = AnyEvent-&gt;condvar;
      # first, connect to the host
      tcp_connect $host, &quot;finger&quot;, sub {
         # the callback receives the socket handle - or nothing
         my ($fh) = @_
            or return $cv-&gt;send;
         # now write the username
         syswrite $fh, &quot;$user\015\012&quot;;
         my $response;
         # register a read watcher
         my $read_watcher; $read_watcher = AnyEvent-&gt;io (
            fh   =&gt; $fh,
            poll =&gt; &quot;r&quot;,
            cb   =&gt; sub {
               my $len = sysread $fh, $response, 1024, length $response;
               if ($len &lt;= 0) {
                  # we are done, or an error occurred, lets ignore the latter
                  undef $read_watcher; # no longer interested
                  $cv-&gt;send ($response); # send results
               }
            },
         );
      };
      # pass $cv to the caller
      $cv
   }
</pre>
<p>That's a mouthful! Let's dissect this function a bit, first the overall function and execution flow:</p>

<pre>   sub finger($$) {
      my ($user, $host) = @_;
      # use a condvar to return results
      my $cv = AnyEvent-&gt;condvar;
      # first, connect to the host
      tcp_connect $host, &quot;finger&quot;, sub {
         ...
      };
      $cv
   }
</pre>
<p>This isn't too complicated, just a function with two parameters that creates a condition variable $cv, initiates a TCP connect to $host, and returns $cv. The caller can use the returned $cv to receive the finger response, but one could equally well pass a third argument, a callback, to the function.</p>
<p>Since we are programming event'ish, we do not wait for the connect to finish - it could block the program for a minute or longer!</p>
<p>Instead, we pass &quot;tcp_connect&quot; a callback to invoke when the connect is done. The callback is called with the socket handle as its first argument if the connect succeeds, and no arguments otherwise. The important point is that it will always be called as soon as the outcome of the TCP connect is known.</p>
<p>This style of programming is also called &quot;continuation style&quot;: the &quot;continuation&quot; is simply the way the program continues - normally at the next line after some statement (the exception is loops or things like &quot;return&quot;). When we are interested in events, however, we instead specify the &quot;continuation&quot; of our program by passing a closure, which makes that closure the &quot;continuation&quot; of the program.</p>
<p>The &quot;tcp_connect&quot; call is like saying &quot;return now, and when the connection is established or the attempt failed, continue there&quot;.</p>
<p>Now let's look at the callback/closure in more detail:</p>

<pre>         # the callback receives the socket handle - or nothing
         my ($fh) = @_
            or return $cv-&gt;send;
</pre>
<p>The first thing the callback does is to save the socket handle in $fh. When there was an error (no arguments), then our instinct as expert Perl programmers would tell us to &quot;die&quot;:</p>

<pre>         my ($fh) = @_
            or die &quot;$host: $!&quot;;
</pre>
<p>While this would give good feedback to the user (if he happens to watch standard error), our program would probably stop working here, as we never report the results to anybody, certainly not the caller of our &quot;finger&quot; function, and most event loops continue even after a &quot;die&quot;!</p>
<p>This is why we instead &quot;return&quot;, but also call &quot;$cv-&gt;send&quot; without any arguments to signal to the condvar consumer that something bad has happened. The return value of &quot;$cv-&gt;send&quot; is irrelevant, as is the return value of our callback. The &quot;return&quot; statement is used for the side effect of, well, returning immediately from the callback. Checking for errors and handling them this way is very common, which is why this compact idiom is so handy.</p>
<p>As the next step in the finger protocol, we send the username to the finger daemon on the other side of our connection (the kernel.org finger service doesn't actually wait for a username, but the net is running out of finger servers fast):</p>

<pre>         syswrite $fh, &quot;$user\015\012&quot;;
</pre>
<p>Note that this isn't 100% clean socket programming - the socket could, for whatever reasons, not accept our data. When writing a small amount of data like in this example it doesn't matter, as a socket buffer is almost always big enough for a mere &quot;username&quot;, but for real-world cases you might need to implement some kind of write buffering - or use AnyEvent::Handle, which handles these matters for you, as shown in the next section.</p>
<p>What we <i>do</i> have to do is implement our own read buffer - the response data could arrive late or in multiple chunks, and we cannot just wait for it (event-based programming, you know?).</p>
<p>To do that, we register a read watcher on the socket which waits for data:</p>

<pre>         my $read_watcher; $read_watcher = AnyEvent-&gt;io (
            fh   =&gt; $fh,
            poll =&gt; &quot;r&quot;,
</pre>
<p>There is a trick here, however: the read watcher isn't stored in a global variable, but in a local one - if the callback returns, it would normally destroy the variable and its contents, which would in turn unregister our watcher.</p>
<p>To avoid that, we refer to the watcher variable in the watcher callback. This means that, when the &quot;tcp_connect&quot; callback returns, perl thinks (quite correctly) that the read watcher is still in use - namely inside the inner callback - and thus keeps it alive even if nothing else in the program refers to it anymore (it is much like Baron Münchhausen keeping himself from dying by pulling himself out of a swamp).</p>
<p>The trick, however, is that instead of:</p>

<pre>   my $read_watcher = AnyEvent-&gt;io (...
</pre>
<p>The program does:</p>

<pre>   my $read_watcher; $read_watcher = AnyEvent-&gt;io (...
</pre>
<p>The reason for this is a quirk in the way Perl works: variable names declared with &quot;my&quot; are only visible in the <i>next</i> statement. If the whole &quot;AnyEvent-&gt;io&quot; call, including the callback, would be done in a single statement, the callback could not refer to the $read_watcher variable to &quot;undef&quot;ine it, so it is done in two statements.</p>
<p>Whether you'd want to format it like this is of course a matter of style. This way emphasizes that the declaration and assignment really are one logical statement.</p>
<p>The callback itself calls &quot;sysread&quot; for as many times as necessary, until &quot;sysread&quot; returns either an error or end-of-file:</p>

<pre>            cb   =&gt; sub {
               my $len = sysread $fh, $response, 1024, length $response;
               if ($len &lt;= 0) {
</pre>
<p>Note that &quot;sysread&quot; has the ability to append data it reads to a scalar if we specify an offset, a feature which we make use of in this example.</p>
<p>When &quot;sysread&quot; indicates we are done, the callback &quot;undef&quot;ines the watcher and then &quot;send&quot;s the response data to the condition variable. All this has the following effects:</p>
<p>Undefining the watcher destroys it, as our callback was the only one still having a reference to it. When the watcher gets destroyed, it destroys the callback, which in turn means the $fh handle is no longer used, so that gets destroyed as well. The result is that all resources will be nicely cleaned up by perl for us.</p>
<p><i>Using the finger client</i></p>
<p>Now, we could probably write the same finger client in a simpler way if we used &quot;IO::Socket::INET&quot;, ignored the problem of multiple hosts and ignored IPv6 and a few other things that &quot;tcp_connect&quot; handles for us.</p>
<p>But the main advantage is that we can not only run this finger function in the background, we even can run multiple sessions in parallel, like this:</p>

<pre>   my $f1 = finger &quot;kuriyama&quot;, &quot;freebsd.org&quot;;
   my $f2 = finger &quot;icculus?listarchives=1&quot;, &quot;icculus.org&quot;;
   my $f3 = finger &quot;mikachu&quot;, &quot;icculus.org&quot;;
   print &quot;kuriyama's gpg key\n&quot;    , $f1-&gt;recv, &quot;\n&quot;;
   print &quot;icculus' plan archive\n&quot; , $f2-&gt;recv, &quot;\n&quot;;
   print &quot;mikachu's plan zomgn\n&quot;  , $f3-&gt;recv, &quot;\n&quot;;
</pre>
<p>It doesn't look like it, but in fact all three requests run in parallel. The code waits for the first finger request to finish first, but that doesn't keep it from executing them parallel: when the first &quot;recv&quot; call sees that the data isn't ready yet, it serves events for all three requests automatically, until the first request has finished.</p>
<p>The second &quot;recv&quot; call might either find the data is already there, or it will continue handling events until that is the case, and so on.</p>
<p>By taking advantage of network latencies, which allows us to serve other requests and events while we wait for an event on one socket, the overall time to do these three requests will be greatly reduced, typically all three are done in the same time as the slowest of the three requests.</p>
<p>By the way, you do not actually have to wait in the &quot;recv&quot; method on an AnyEvent condition variable - after all, waiting is evil - you can also register a callback:</p>

<pre>   $f1-&gt;cb (sub {
      my $response = shift-&gt;recv;
      # ...
   });
</pre>
<p>The callback will be invoked only when &quot;send&quot; is called. In fact, instead of returning a condition variable you could also pass a third parameter to your finger function, the callback to invoke with the response:</p>

<pre>   sub finger($$$) {
      my ($user, $host, $cb) = @_;
</pre>
<p>How you implement it is a matter of taste - if you expect your function to be used mainly in an event-based program you would normally prefer to pass a callback directly. If you write a module and expect your users to use it &quot;synchronously&quot; often (for example, a simple http-get script would not really care much for events), then you would use a condition variable and tell them &quot;simply &quot;-&gt;recv&quot; the data&quot;.</p>
<p><i>Problems with the implementation and how to fix them</i></p>
<p>To make this example more real-world-ready, we would not only implement some write buffering (for the paranoid, or maybe denial-of-service aware security expert), but we would also have to handle timeouts and maybe protocol errors.</p>
<p>Doing this quickly gets unwieldy, which is why we introduce AnyEvent::Handle in the next section, which takes care of all these details for you and lets you concentrate on the actual protocol.</p> <h3>Implementing simple HTTP and HTTPS GET requests with AnyEvent::Handle</h3>
<p>The AnyEvent::Handle module has been hyped quite a bit in this document so far, so let's see what it really offers.</p>
<p>As finger is such a simple protocol, let's try something slightly more complicated: HTTP/1.0.</p>
<p>An HTTP GET request works by sending a single request line that indicates what you want the server to do and the URI you want to act it on, followed by as many &quot;header&quot; lines (&quot;Header: data&quot;, same as e-mail headers) as required for the request, followed by an empty line.</p>
<p>The response is formatted very similarly, first a line with the response status, then again as many header lines as required, then an empty line, followed by any data that the server might send.</p>
<p>Again, let's try it out with &quot;telnet&quot; (I condensed the output a bit - if you want to see the full response, do it yourself).</p>

<pre>   # telnet www.google.com 80
   Trying 209.85.135.99...
   Connected to www.google.com (209.85.135.99).
   Escape character is '^]'.
   GET /test HTTP/1.0
   HTTP/1.0 404 Not Found
   Date: Mon, 02 Jun 2008 07:05:54 GMT
   Content-Type: text/html; charset=UTF-8
   &lt;html&gt;&lt;head&gt;
   [...]
   Connection closed by foreign host.
</pre>
<p>The &quot;GET ...&quot; and the empty line were entered manually, the rest of the telnet output is google's response, in this case a &quot;404 not found&quot; one.</p>
<p>So, here is how you would do it with &quot;AnyEvent::Handle&quot;:</p>

<pre>   sub http_get {
      my ($host, $uri, $cb) = @_;
      # store results here
      my ($response, $header, $body);
      my $handle; $handle = new AnyEvent::Handle
         connect  =&gt; [$host =&gt; 'http'],
         on_error =&gt; sub {
            $cb-&gt;(&quot;HTTP/1.0 500 $!&quot;);
            $handle-&gt;destroy; # explicitly destroy handle
         },
         on_eof   =&gt; sub {
            $cb-&gt;($response, $header, $body);
            $handle-&gt;destroy; # explicitly destroy handle
         };
      $handle-&gt;push_write (&quot;GET $uri HTTP/1.0\015\012\015\012&quot;);
      # now fetch response status line
      $handle-&gt;push_read (line =&gt; sub {
         my ($handle, $line) = @_;
         $response = $line;
      });
      # then the headers
      $handle-&gt;push_read (line =&gt; &quot;\015\012\015\012&quot;, sub {
         my ($handle, $line) = @_;
         $header = $line;
      });
      # and finally handle any remaining data as body
      $handle-&gt;on_read (sub {
         $body .= $_[0]-&gt;rbuf;
         $_[0]-&gt;rbuf = &quot;&quot;;
      });
   }
</pre>
<p>And now let's go through it step by step. First, as usual, the overall &quot;http_get&quot; function structure:</p>

<pre>   sub http_get {
      my ($host, $uri, $cb) = @_;
      # store results here
      my ($response, $header, $body);
      my $handle; $handle = new AnyEvent::Handle
         ... create handle object
      ... push data to write
      ... push what to expect to read queue
   }
</pre>
<p>Unlike in the finger example, this time the caller has to pass a callback to &quot;http_get&quot;. Also, instead of passing a URL as one would expect, the caller has to provide the hostname and URI - normally you would use the &quot;URI&quot; module to parse a URL and separate it into those parts, but that is left to the inspired reader :)</p>
<p>Since everything else is left to the caller, all &quot;http_get&quot; does is initiate the connection by creating the AnyEvent::Handle object (which calls &quot;tcp_connect&quot; for us) and leave everything else to its callback.</p>
<p>The handle object is created, unsurprisingly, by calling the &quot;new&quot; method of AnyEvent::Handle:</p>

<pre>      my $handle; $handle = new AnyEvent::Handle
         connect  =&gt; [$host =&gt; 'http'],
         on_error =&gt; sub {
            $cb-&gt;(&quot;HTTP/1.0 500 $!&quot;);
            $handle-&gt;destroy; # explicitly destroy handle
         },
         on_eof   =&gt; sub {
            $cb-&gt;($response, $header, $body);
            $handle-&gt;destroy; # explicitly destroy handle
         };
</pre>
<p>The &quot;connect&quot; argument tells AnyEvent::Handle to call &quot;tcp_connect&quot; for the specified host and service/port.</p>
<p>The &quot;on_error&quot; callback will be called on any unexpected error, such as a refused connection, or unexpected end-of-file while reading headers.</p>
<p>Instead of having an extra mechanism to signal errors, connection errors are signalled by crafting a special &quot;response status line&quot;, like this:</p>

<pre>   HTTP/1.0 500 Connection refused
</pre>
<p>This means the caller cannot distinguish (easily) between locally-generated errors and server errors, but it simplifies error handling for the caller a lot.</p>
<p>The error callback also destroys the handle explicitly, because we are not interested in continuing after any errors. In AnyEvent::Handle callbacks you have to call &quot;destroy&quot; explicitly to destroy a handle. Outside of those callbacks you can just forget the object reference and it will be automatically cleaned up.</p>
<p>Last but not least, we set an &quot;on_eof&quot; callback that is called when the other side indicates it has stopped writing data, which we will use to gracefully shut down the handle and report the results. This callback is only called when the read queue is empty - if the read queue expects some data and the handle gets an EOF from the other side this will be an error - after all, you did expect more to come.</p>
<p>If you wanted to write a server using AnyEvent::Handle, you would use &quot;tcp_accept&quot; and then create the AnyEvent::Handle with the &quot;fh&quot; argument.</p>
<p><i>The write queue</i></p>
<p>The next line sends the actual request:</p>

<pre>   $handle-&gt;push_write (&quot;GET $uri HTTP/1.0\015\012\015\012&quot;);
</pre>
<p>No headers will be sent (this is fine for simple requests), so the whole request is just a single line followed by an empty line to signal the end of the headers to the server.</p>
<p>The more interesting question is why the method is called &quot;push_write&quot; and not just write. The reason is that you can <i>always</i> add some write data without blocking, and to do this, AnyEvent::Handle needs some write queue internally - and &quot;push_write&quot; pushes some data onto the end of that queue, just like Perl's &quot;push&quot; pushes data onto the end of an array.</p>
<p>The deeper reason is that at some point in the future, there might be &quot;unshift_write&quot; as well, and in any case, we will shortly meet &quot;push_read&quot; and &quot;unshift_read&quot;, and it's usually easiest to remember if all those functions have some symmetry in their name. So &quot;push&quot; is used as the opposite of &quot;unshift&quot; in AnyEvent::Handle, not as the opposite of &quot;pull&quot; - just like in Perl.</p>
<p>Note that we call &quot;push_write&quot; right after creating the AnyEvent::Handle object, before it has had time to actually connect to the server. This is fine, pushing the read and write requests will queue them in the handle object until the connection has been established. Alternatively, we could do this &quot;on demand&quot; in the &quot;on_connect&quot; callback.</p>
<p>If &quot;push_write&quot; is called with more than one argument, then you can do <i>formatted</i> I/O. For example, this would JSON-encode your data before pushing it to the write queue:</p>

<pre>   $handle-&gt;push_write (json =&gt; [1, 2, 3]);
</pre>
<p>This pretty much summarises the write queue, there is little else to it.</p>
<p>Reading the response is far more interesting, because it involves the more powerful and complex <i>read queue</i>:</p>
<p><i>The read queue</i></p>
<p>The response consists of three parts: a single line with the response status, a single paragraph of headers ended by an empty line, and the request body, which is the remaining data on the connection.</p>
<p>For the first two, we push two read requests onto the read queue:</p>

<pre>   # now fetch response status line
   $handle-&gt;push_read (line =&gt; sub {
      my ($handle, $line) = @_;
      $response = $line;
   });
   # then the headers
   $handle-&gt;push_read (line =&gt; &quot;\015\012\015\012&quot;, sub {
      my ($handle, $line) = @_;
      $header = $line;
   });
</pre>
<p>While one can just push a single callback to parse all the data on the queue, formatted I/O really comes to our aid here, since there is a ready-made &quot;read line&quot; read type. The first read expects a single line, ended by &quot;\015\012&quot; (the standard end-of-line marker in internet protocols).</p>
<p>The second &quot;line&quot; is actually a single paragraph - instead of reading it line by line we tell &quot;push_read&quot; that the end-of-line marker is really &quot;\015\012\015\012&quot;, which is an empty line. The result is that the whole header paragraph will be treated as a single line and read. The word &quot;line&quot; is interpreted very freely, much like Perl itself does it.</p>
<p>Note that push read requests are pushed immediately after creating the handle object - since AnyEvent::Handle provides a queue we can push as many requests as we want, and AnyEvent::Handle will handle them in order.</p>
<p>There is, however, no read type for &quot;the remaining data&quot;. For that, we install our own &quot;on_read&quot; callback:</p>

<pre>   # and finally handle any remaining data as body
   $handle-&gt;on_read (sub {
      $body .= $_[0]-&gt;rbuf;
      $_[0]-&gt;rbuf = &quot;&quot;;
   });
</pre>
<p>This callback is invoked every time data arrives and the read queue is empty - which in this example will only be the case when both response and header have been read. The &quot;on_read&quot; callback could actually have been specified when constructing the object, but doing it this way preserves logical ordering.</p>
<p>The read callback adds the current read buffer to its $body variable and, most importantly, <i>empties</i> the buffer by assigning the empty string to it.</p>
<p>Given these instructions, AnyEvent::Handle will handle incoming data - if all goes well, the callback will be invoked with the response data; if not, it will get an error.</p>
<p>In general, you can implement pipelining (a semi-advanced feature of many protocols) very easily with AnyEvent::Handle: If you have a protocol with a request/response structure, your request methods/functions will all look like this (simplified):</p>

<pre>   sub request {
      # send the request to the server
      $handle-&gt;push_write (...);
      # push some response handlers
      $handle-&gt;push_read (...);
   }
</pre>
<p>This means you can queue as many requests as you want, and while AnyEvent::Handle goes through its read queue to handle the response data, the other side can work on the next request - queueing the request just appends some data to the write queue and installs a handler to be called later.</p>
<p>You might ask yourself how to handle decisions you can only make <i>after</i> you have received some data (such as handling a short error response or a long and differently-formatted response). The answer to this problem is &quot;unshift_read&quot;, which we will introduce together with an example in the coming sections.</p>
<p><i>Using </i><i>&quot;http_get&quot;</i></p>
<p>Finally, here is how you would use &quot;http_get&quot;:</p>

<pre>   http_get &quot;www.google.com&quot;, &quot;/&quot;, sub {
      my ($response, $header, $body) = @_;
      print
         $response, &quot;\n&quot;,
         $body;
   };
</pre>
<p>And of course, you can run as many of these requests in parallel as you want (and your memory supports).</p>
<p><i>HTTPS</i></p>
<p>Now, as promised, let's implement the same thing for HTTPS, or more correctly, let's change our &quot;http_get&quot; function into a function that speaks HTTPS instead.</p>
<p>HTTPS is a standard TLS connection (<b>T</b>ransport <b>L</b>ayer <b>S</b>ecurity is the official name for what most people refer to as &quot;SSL&quot;) that contains standard HTTP protocol exchanges. The only other difference to HTTP is that by default it uses port 443 instead of port 80.</p>
<p>To implement these two differences we need two tiny changes, first, in the &quot;connect&quot; parameter, we replace &quot;http&quot; by &quot;https&quot; to connect to the https port:</p>

<pre>         connect  =&gt; [$host =&gt; 'https'],
</pre>
<p>The other change deals with TLS, which is something AnyEvent::Handle does for us if the Net::SSLeay module is available. To enable TLS with AnyEvent::Handle, we pass an additional &quot;tls&quot; parameter to the call to &quot;AnyEvent::Handle::new&quot;:</p>

<pre>         tls      =&gt; &quot;connect&quot;,
</pre>
<p>Specifying &quot;tls&quot; enables TLS, and the argument specifies whether AnyEvent::Handle is the server side (&quot;accept&quot;) or the client side (&quot;connect&quot;) for the TLS connection, as unlike TCP, there is a clear server/client relationship in TLS.</p>
<p>That's all.</p>
<p>Of course, all this should be handled transparently by &quot;http_get&quot; after parsing the URL. If you need this, see the part about exercising your inspiration earlier in this document. You could also use the AnyEvent::HTTP module from CPAN, which implements all this and works around a lot of quirks for you too.</p>
<p><i>The read queue - revisited</i></p>
<p>HTTP always uses the same structure in its responses, but many protocols require parsing responses differently depending on the response itself.</p>
<p>For example, in SMTP, you normally get a single response line:</p>

<pre>   220 mail.example.net Neverusesendmail 8.8.8 &lt;mailme@example.net&gt;
</pre>
<p>But SMTP also supports multi-line responses:</p>

<pre>   220-mail.example.net Neverusesendmail 8.8.8 &lt;mailme@example.net&gt;
   220-hey guys
   220 my response is longer than yours
</pre>
<p>To handle this, we need &quot;unshift_read&quot;. As the name (we hope) implies, &quot;unshift_read&quot; will not append your read request to the end of the read queue, but will prepend it to the queue instead.</p>
<p>This is useful in the situation above: Just push your response-line read request when sending the SMTP command, and when handling it, you look at the line to see if more is to come, and &quot;unshift_read&quot; another reader callback if required, like this:</p>

<pre>   my $response; # response lines end up in here
   my $read_response; $read_response = sub {
      my ($handle, $line) = @_;
      $response .= &quot;$line\n&quot;;
      # check for continuation lines (&quot;-&quot; as 4th character&quot;)
      if ($line =~ /^...-/) {
         # if yes, then unshift another line read
         $handle-&gt;unshift_read (line =&gt; $read_response);
      } else {
         # otherwise we are done
         # free callback
         undef $read_response;
         
         print &quot;we are don reading: $response\n&quot;;
      }
   };
   $handle-&gt;push_read (line =&gt; $read_response);
</pre>
<p>This recipe can be used for all similar parsing problems, for example in NNTP, the response code to some commands indicates that more data will be sent:</p>

<pre>   $handle-&gt;push_write (&quot;article 42&quot;);
   # read response line
   $handle-&gt;push_read (line =&gt; sub {
      my ($handle, $status) = @_;
      # article data following?
      if ($status =~ /^2/) {
         # yes, read article body
         
         $handle-&gt;unshift_read (line =&gt; &quot;\012.\015\012&quot;, sub {
            my ($handle, $body) = @_;
            $finish-&gt;($status, $body);
         });
      } else {
         # some error occurred, no article data
         
         $finish-&gt;($status);
      }
   }
</pre>
<p><i>Your own read queue handler</i></p>
<p>Sometimes your protocol doesn't play nice, and uses lines or chunks of data not formatted in a way handled out of the box by AnyEvent::Handle. In this case you have to implement your own read parser.</p>
<p>To make up a contorted example, imagine you are looking for an even number of characters followed by a colon (&quot;:&quot;). Also imagine that AnyEvent::Handle has no &quot;regex&quot; read type which could be used, so you'd have to do it manually.</p>
<p>To implement a read handler for this, you would &quot;push_read&quot; (or &quot;unshift_read&quot;) a single code reference.</p>
<p>This code reference will then be called each time there is (new) data available in the read buffer, and is expected to either successfully eat/consume some of that data (and return true) or to return false to indicate that it wants to be called again.</p>
<p>If the code reference returns true, then it will be removed from the read queue (because it has parsed/consumed whatever it was supposed to consume), otherwise it stays in the front of it.</p>
<p>The example above could be coded like this:</p>

<pre>   $handle-&gt;push_read (sub {
      my ($handle) = @_;
      # check for even number of characters + &quot;:&quot;
      # and remove the data if a match is found.
      # if not, return false (actually nothing)
      $handle-&gt;{rbuf} =~ s/^( (?:..)* ) ://x
         or return;
      # we got some data in $1, pass it to whoever wants it
      $finish-&gt;($1);
      # and return true to indicate we are done
      1
   });
</pre> <h2>Debugging aids</h2>
<p>Now that you have seen how to use AnyEvent, here's what to use when you don't use it correctly, or simply hit a bug somewhere and want to debug it:</p>
<dl> 
<dt>Enable strict argument checking during development</dt> 
<dd>AnyEvent does not, by default, do any argument checking. This can lead to strange and unexpected results especially if you are just trying to find your way with AnyEvent. <p>AnyEvent supports a special &quot;strict&quot; mode - off by default - which does very strict argument checking, at the expense of slowing down your program. During development, however, this mode is very useful because it quickly catches the msot common errors.</p> <p>You can enable this strict mode either by having an environment variable &quot;AE_STRICT&quot; with a true value in your environment:</p>  <pre>   AE_STRICT=1 perl myprog
    </pre> <p>Or you can write &quot;use AnyEvent::Strict&quot; in your program, which has the same effect (do not do this in production, however).</p> </dd> 
<dt>Increase verbosity, configure logging</dt> 
<dd>AnyEvent, by default, only logs critical messages. If something doesn't work, maybe there was a warning about it that you didn't see because it was suppressed. <p>So during development it is recommended to push up the logging level to at least warn level (5):</p>  <pre>   AE_VERBOSE=5 perl myprog
    </pre> <p>Other levels that might be helpful are debug (8) or even trace (9).</p> <p>AnyEvent's logging is quite versatile - the AnyEvent::Log manpage has all the details.</p> </dd> 
<dt>Watcher wrapping, tracing, the shell</dt> 
<dd>For even more debugging, you can enable watcher wrapping:  <pre>  AE_DEBUG_WRAP=2 perl myprog
    </pre> <p>This will have the effect of wrapping every watcher into a special object that stores a backtrace of when it was created, stores a backtrace when an exception occurs during watcher execution, and stores a lot of other information. If that slows down your program too much, then &quot;AE_DEBUG_WRAP=1&quot; avoids the costly backtraces.</p> <p>Here is an example of what of information is stored:</p>  <pre>   59148536 DC::DB:472(Server::run)&gt;io&gt;DC::DB::Server::fh_read
   type:    io watcher
   args:    poll r fh GLOB(0x35283f0)
   created: 2011-09-01 23:13:46.597336 +0200 (1314911626.59734)
   file:    ./blib/lib/Deliantra/Client/private/DC/DB.pm
   line:    472
   subname: DC::DB::Server::run
   context: 
   tracing: enabled
   cb:      CODE(0x2d1fb98) (DC::DB::Server::fh_read)
   invoked: 0 times
   created
   (eval 25) line 6        AnyEvent::Debug::Wrap::__ANON__('AnyEvent','fh',GLOB(0x35283f0),'poll','r','cb',CODE(0x2d1fb98)=DC::DB::Server::fh_read)
   DC::DB line 472         AE::io(GLOB(0x35283f0),'0',CODE(0x2d1fb98)=DC::DB::Server::fh_read)
   bin/deliantra line 2776 DC::DB::Server::run()
   bin/deliantra line 2941 main::main()
    </pre> <p>There are many ways to get at this data - see the AnyEvent::Debug and AnyEvent::Log manpages for more details.</p> <p>The most interesting and interactive way is to create a debug shell, for example by setting &quot;AE_DEBUG_SHELL&quot;:</p>  <pre>  AE_DEBUG_WRAP=2 AE_DEBUG_SHELL=$HOME/myshell ./myprog
  # while myprog is running:
  socat readline $HOME/myshell
    </pre> <p>Note that anybody who can access <i>$HOME</i><i>/myshell</i> can make your program do anything he or she wants, so if you are not the only user on your machine, better put it into a secure location (<i></i><i>$HOME</i><i></i> might not be secure enough).</p> <p>If you don't have &quot;socat&quot; (a shame!) and care even less about security, you can also use TCP and &quot;telnet&quot;:</p>  <pre>  AE_DEBUG_WRAP=2 AE_DEBUG_SHELL=127.0.0.1:1234 ./myprog
  telnet 127.0.0.1 1234
    </pre> <p>The debug shell can enable and disable tracing of watcher invocations, can display the trace output, give you a list of watchers and lets you investigate watchers in detail.</p> </dd>
</dl>
<p>This concludes our little tutorial.</p> <h2>Where to go from here?</h2>
<p>This introduction should have explained the key concepts of AnyEvent - event watchers and condition variables, AnyEvent::Socket - basic networking utilities, and AnyEvent::Handle - a nice wrapper around sockets.</p>
<p>You could either start coding stuff right away, look at those manual pages for the gory details, or roam CPAN for other AnyEvent modules (such as AnyEvent::IRC or AnyEvent::HTTP) to see more code examples (or simply to use them).</p>
<p>If you need a protocol that doesn't have an implementation using AnyEvent, remember that you can mix AnyEvent with one other event framework, such as POE, so you can always use AnyEvent for your own tasks plus modules of one other event framework to fill any gaps.</p>
<p>And last not least, you could also look at Coro, especially Coro::AnyEvent, to see how you can turn event-based programming from callback style back to the usual imperative style (also called &quot;inversion of control&quot; - AnyEvent calls <i>you</i>, but Coro lets <i>you</i> call AnyEvent).</p> <h2>Authors</h2>
<p>Robin Redeker &quot;&lt;elmex at ta-sa.org&gt;&quot;, Marc Lehmann &lt;schmorp@schmorp.de&gt;.</p>
