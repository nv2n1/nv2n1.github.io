---
title: "POE(3)"
name: "poe"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe/"
description: "POE – portable multitasking and networking framework for any event loop"
---

<p>POE – portable multitasking and networking framework for any event loop</p> <h2>SYNOPSIS</h2>
<pre><code>  #!/usr/bin/perl
  use warnings;
  use strict;
  use POE;  # Auto-includes POE::Kernel and POE::Session.
  sub handler_start {
    my ($kernel, $heap, $session) = @_[KERNEL, HEAP, SESSION];
    print "Session ", $session-&gt;ID, " has started.\n";
    $heap-&gt;{count} = 0;
    $kernel-&gt;yield('increment');
  }
  sub handler_increment {
    my ($kernel, $heap, $session) = @_[KERNEL, HEAP, SESSION];
    print "Session ", $session-&gt;ID, " counted to ", ++$heap-&gt;{count}, ".\n";
    $kernel-&gt;yield('increment') if $heap-&gt;{count} &lt; 10;
  }
  sub handler_stop {
    print "Session ", $_[SESSION]-&gt;ID, " has stopped.\n";
  }
  for (1..10) {
    POE::Session-&gt;create(
      inline_states =&gt; {
        _start    =&gt; \&amp;handler_start,
        increment =&gt; \&amp;handler_increment,
        _stop     =&gt; \&amp;handler_stop,
      }
    );
  }
  POE::Kernel-&gt;run();
  exit;</code></pre><h2>DESCRIPTION</h2>
<p>POE is a framework for cooperative, event driven multitasking and networking in Perl. Other languages have similar frameworks. Python has Twisted. TCL has &quot;the event loop&quot;.</p>
<p>POE provides a unified interface for several other event loops, including <b>select()</b>, IO::Poll, Glib, Gtk, Tk, Wx, and Gtk2. Many of these event loop interfaces were written by others, with the help of POE::Test::Loops. They may be found on the CPAN.</p>
<p>POE achieves its high degree of portability to different operating systems and Perl versions by being written entirely in Perl. CPAN hosts optional XS modules for POE if speed is more desirable than portability.</p>
<p>POE is designed in layers. Each layer builds atop the lower level ones. Programs are free to use POE at any level of abstraction, and different levels can be mixed and matched seamlessly within a single program. Remember, though, that higher-level abstractions often require more resources than lower-level ones. The conveniences they provide are not free.</p>
<p>POE's bundled abstraction layers are the tip of a growing iceberg. Sprocket, POE::Stage, and other CPAN distributions build upon this work. You're encouraged to look around.</p>
<p>No matter how high you go, though, it all boils down to calls to POE::Kernel. So your down-to-earth code can easily cooperate with stratospheric systems.</p> <h3>Layer 1: Kernel and Sessions</h3>
<p>The lowest public layer is comprised of POE::Kernel, POE::Session, and other session types.</p>
<p>POE::Kernel does most of the heavy lifting. It provides a portable interface for filehandle activity detection, multiple alarms and other timers, signal handling, and other less-common features.</p>
<p>POE::Session and derived classes encapsulate the notion of an event driven task. They also customize event dispatch to a particular calling convention. POE::NFA, for example, is more of a proper state machine. The CPAN has several other kinds of sessions.</p>
<p>Everything ultimately builds on these classes or the concepts they implement. If you're short on time, the things to read besides this are POE::Kernel and POE::Session.</p> <h3>Layer 2: Wheels, Filters, and Drivers</h3>
<p>POE::Wheel objects are dynamic mix-ins for POE::Session instances. These &quot;wheels&quot; perform very common, generic tasks in a highly reusable and customizable way. POE::Wheel::ReadWrite, for example, implements non-blocking buffered I/O. Nearly everybody needs this, so why require people to reinvent it all the time?</p>
<p>POE::Filter objects customize wheels in a modular way. Filters act as I/O layers, turning raw streams into structured data, and serializing structures into something suitable for streams. The CPAN also has several of these.</p>
<p>Drivers are where the wheels meet the road. In this case, the road is some type of file handle. Drivers do the actual reading and writing in a standard way so wheels don't need to know the difference between <b>send()</b> and <b>syswrite()</b>.</p>
<p>POE::Driver objects get relatively short shrift because very few are needed. The most common driver, POE::Driver::SysRW is ubiquitous and also the default, so most people will never need to specify one.</p> <h3>Layer 3: Components</h3>
<p>POE::Component classes are essentially Perl classes that use POE to perform tasks in a non-blocking or cooperative way. This is a very broad definition, and POE components are all over the abstraction map.</p>
<p>Many components, such as POE::Component::Server::SMTP, encapsulate the generic details of an entire application. Others perform rather narrow tasks, such as POE::Component::DirWatch::Object.</p>
<p>POE components are often just plain Perl objects. The previously mentioned POE::Component::DirWatch::Object uses Moose. Other object and meta-object frameworks are compatible.</p>
<p>Also of interest is POE::Component::Generic, which allows you to create a POE component from nearly any blocking module.</p>
<p>There are quite a lot of components on the CPAN. &lt;http://search.cpan.org/search?query=poe+component&amp;mode=all&gt;</p> <h3>Layer 4 and Beyond: Frameworks and Object Metaphors</h3>
<p>It's possible to abstract POE entirely behind a different framework. In fact we encourage people to write domain-specific abstractions that entirely hide POE if necessary. The nice thing here is that even at these high levels of abstraction, things will continue to interoperate all the way down to layer 1.</p>
<p>Two examples of ultra-high level abstraction are Sprocket, a networking framework that does its own thing, and POE::Stage, which is POE's creator's attempt to formalize and standardize POE components.</p>
<p>It is also possible to communicate between POE processes. This is called IKC, for <i>Inter-Kernel Communication</i>. There are a few IKC components on the CPAN (&lt;http://search.cpan.org/search?query=IKC&amp;mode=all&gt;), notably POE::Component::IKC and POE::TIKC.</p> <h3>Layer 0: POE's Internals</h3>
<p>POE's layered architecture continues below the surface. POE's guts are broken into specific POE::Loop classes for each event loop it supports. Internals are divided up by type, giving POE::Resource classes for Aliases, Controls, Events, Extrefs, FileHandles, SIDs, Sessions and Signals.</p>
<p>POE::Kernel's APIs are extensible through POE::API mix-in classes. Some brave souls have even published new APIs on CPAN, such as POE::API::Peek (which gives you access to some of the internal POE::Resource methods).</p>
<p>By design, it's possible to implement new POE::Kernel guts by creating another POE::Resource class. One can then expose the functionality with a new POE::API mix-in.</p> <h2>DOCUMENTATION ROADMAP</h2>
<p>You're reading the main POE documentation. It's the general entry point to the world of POE. You already know this, however, so let's talk about something more interesting.</p> <h3>Basic Features</h3>
<p>POE's basic features are documented mainly in POE::Kernel and POE::Session. Methods are documented in the classes that implement them. Broader concepts are covered in the most appropriate class, and sometimes they are divided among classes that share in their implementation.</p> <h3>Basic Usage</h3>
<p>Basic usage, even for POE.pm, is documented in POE::Kernel. That's where most of POE's work is done, and POE.pm is little more than a class loader.</p> <h3>@_[KERNEL, HEAP, etc.]</h3>
<p>Event handler calling conventions, that weird @_[KERNEL, HEAP] stuff, is documented in POE::Session. That's because POE::Session implements the calling convention, and other session types often do it differently.</p> <h3>Base Classes Document Common Features</h3>
<p>The POE::Wheel, POE::Driver, POE::Filter, and POE::Component base classes describe what's common among each class. It's a good idea to at least skim the base class documentation since the subclasses tend not to rehash the common things.</p>
<p>POE::Queue, POE::Resource, and POE::Loop document the concepts and sometimes the standard interfaces behind multiple subclasses. You're encouraged to have a look.</p> <h3>Helper Classes</h3>
<p>POE includes some helper classes for portability. POE::Pipe, and its subclasses POE::Pipe::OneWay and POE::Pipe::TwoWay are portable pipes.</p> <h3>Event Loop Bridges</h3>
<p>POE::Loop documents and specifies the interface for all of POE's event loop bridges. The individual classes may document specific details, but generally they adhere to the spec strongly enough that they don't need to.</p>
<p>Many of the existing POE::Loop bridges provided in POE's base distribution will move out to separate distributions shortly. The documentation will probably remain the same, however.</p> <h3>POE::Queue and POE::Queue::Array</h3>
<p>POE's event queue is basically a priority heap implemented as an ordered array. POE::Queue documents the standard interface for POE event queues, and POE::Queue::Array implements the ordered array queue. Tony Cook has released POE::XS::Queue::Array, which is a drop-in C replacement for POE::Queue::Array. You might give it a try if you need more performance. POE's event queue is some of the hottest code in the system.</p> <h3>This Section Isn't Complete</h3>
<p>Help organize the documentation. Obviously we can't think of everything. We're well aware of this and welcome audience participation.</p> <h3>See SEE ALSO</h3>
<p>Wherever possible, the SEE ALSO section will cross-reference one module to related ones.</p> <h3>Don't Forget the Web</h3>
<p>Finally, there are many POE resources on the web. The CPAN contains a growing number of POE modules. &lt;http://poe.perl.org/&gt; hosts POE's wiki, which includes tutorials, an extensive set of examples, documentation, and more. Plus it's a wiki, so you can trivially pitch in your two cents.</p> <h2>SYSTEM REQUIREMENTS</h2>
<p>POE's basic requirements are rather light. Most are included with modern versions of Perl, and the rest (if any) should be generally portable by now.</p>
<p>Time::HiRes is highly recommended, even for older Perls that don't include it. POE will work without it, but alarms and other features will be much more accurate if it's included. POE::Kernel will use Time::HiRes automatically if it's available.</p>
<p>POE::Filter::Reference needs a module to serialize data for transporting it across a network. It will use Storable, FreezeThaw, YAML, or some other package with <b>freeze()</b> and <b>thaw()</b> methods. It can also use Compress::Zlib to conserve bandwidth and reduce latency over slow links, but it's not required.</p>
<p>If you want to write web servers, you'll need to install libwww-perl, which requires libnet. This is a small world of modules that includes HTTP::Status, HTTP::Request, HTTP::Date, and HTTP::Response. They are generally good to have, and modern versions of Perl even include them.</p>
<p>Programs that use POE::Wheel::Curses will of course require the Curses module, which in turn requires some sort of curses library.</p>
<p>If you're using POE with Tk, you'll need Tk installed.</p>
<p>And other obvious things. Let us know if we've overlooked a non-obvious detail.</p> <h2>COMPATIBILITY ISSUES</h2>
<p>One of POE's design goals is to be as portable as possible. That's why it's written in &quot;Plain Perl&quot;. XS versions of POE modules are available as third-party distributions. Parts of POE that require nonstandard libraries are optional, and not having those libraries should not prevent POE from installing.</p>
<p>Despite Chris Williams' efforts, we can't test POE everywhere. Please see the GETTING HELP section if you run into a problem.</p>
<p>POE is expected to work on most forms of UNIX, including FreeBSD, MacOS X, Linux, Solaris. Maybe even AIX and QNX, but we're not sure.</p>
<p>POE is also tested on Windows XP, using the latest version of ActiveState, Strawberry and Cygwin Perl. POE is fully supported with Strawberry Perl, as it's included in the Strawberry distribution.</p>
<p>OS/2 and MacOS 9 have been reported to work in the past, but nobody seems to be testing there anymore. Reports and patches are still welcome.</p>
<p>Past versions of POE have been tested with Perl versions as far back as 5.6.2 and as recent as &quot;blead&quot;, today's development build. We can no longer guarantee each release will work everywhere, but we will be happy to work with you if you need special support for a really old system. You can always use older POE releases that works on your version, please check BackPAN &lt;http://backpan.perl.org/authors/id/R/RC/RCAPUTO/&gt;.</p>
<p>POE's quality is due in large part to the fine work of Chris Williams and the other CPAN testers. They have dedicated resources towards ensuring CPAN distributions pass their own tests, and we watch their reports religiously. You can, too. The latest POE test reports can be found at &lt;http://cpantesters.org/distro/P/POE.html&gt;.</p>
<p>Thanks also go out to Benjamin Smith and the 2006 Google Summer of Code. Ben was awarded a grant to improve POE's test suite, which he did admirably.</p> <h3>Windows Issues</h3>
<p>POE seems to work very nicely with Perl compiled for Cygwin. If you must use ActiveState Perl, please use the absolute latest version. ActiveState Perl's compatibility fluctuates from one build to another, so we tend not to support older releases.</p>
<p>Windows and ActiveState Perl are considered an esoteric platform due to the complex interactions between various versions. POE therefore relies on user feedback and support here.</p>
<p>A number of people have helped bring POE's Windows support this far, through contributions of time, patches, and other resources. Some of them are: Sean Puckett, Douglas Couch, Andrew Chen, Uhlarik Ondoej, Nick Williams, and Chris Williams (no relation).</p> <h3>Linux/Unix Issues</h3>
<p><i>pty woes</i></p>
<p>Some distributions chose to not completely setup the pseudo-tty support. This is needed for POE::Wheel::Run to interact with the subprocess. If you see something like this while running &quot;make test&quot; please look at your distribution's documentation on how to fix it. For example, on Debian-based systems the solution was to execute &quot;sudo apt-get install udev&quot;.</p>

<pre>  t/30_loops/io_poll/wheel_run.t ..................... 1/99
  pty_allocate(nonfatal): posix_openpt(): No such file or directory at /usr/local/lib/perl/5.10.0/IO/Pty.pm line 24.
  ...
  Cannot open a pty at /home/apoc/poe/blib/lib/POE/Wheel/Run.pm line 251
  Compilation failed in require at t/30_loops/io_poll/wheel_run.t line 24.
  # Looks like you planned 99 tests but ran 5.
  # Looks like your test exited with 22 just after 5.
  t/30_loops/io_poll/wheel_run.t ..................... Dubious, test returned 22 (wstat 5632, 0x1600)
</pre> <h3>Other Compatibility Issues</h3>
<p>None currently known. See GETTING HELP below if you've run into something.</p> <h2>GETTING HELP</h2>
<p>POE's developers take pride in its quality. If you encounter a problem, please let us know.</p> <h3>POE's Request Tracker</h3>
<p>You're welcome to e-mail questions and bug reports to &lt;bug-POE@rt.cpan.org&gt;. This is not a realtime support channel, though. If you need a more immediate response, try one of the methods below.</p> <h3>POE's Mailing List</h3>
<p>POE has a dedicated mailing list where developers and users discuss the software and its use. You're welcome to join us. Send an e-mail to &lt;poe-help@perl.org&gt; for subscription instructions. The subject and message body are ignored.</p> <h3>POE's Web Site</h3>
<p>&lt;http://poe.perl.org&gt; contains recent information, tutorials, and examples. It's also a wiki, so people are invited to share tips and code snippets there as well.</p> <h3>POE's Source Code</h3>
<p>The following command will fetch the most current version of POE into the &quot;poe&quot; subdirectory:</p>

<pre>  git clone https://github.com/rcaputo/poe.git
</pre> <h3>SourceForge</h3>
<p>http://sourceforge.net/projects/poe/ is POE's project page.</p> <h3>Internet Relay Chat (IRC)</h3>
<p>irc.perl.org channel #poe is an informal place to waste some time and maybe even discuss Perl and POE. Consider an SSH relay if your workplace frowns on IRC. But only if they won't fire you if you're caught.</p> <h3>Personal Support</h3>
<p>Unfortunately we don't have resources to provide free one-on-one personal support anymore. We'll do it for a fee, though. Send Rocco an e-mail via his CPAN address.</p> <h2>SEE ALSO</h2>
<p>Broken down by abstraction layer.</p> <h3>Layer 1</h3>
<p>POE::Kernel, POE::Session, POE::NFA</p> <h3>Layer 2</h3>
<p>POE::Wheel, POE::Wheel::Curses, POE::Wheel::FollowTail, POE::Wheel::ListenAccept, POE::Wheel::ReadLine, POE::Wheel::ReadWrite, POE::Wheel::Run, POE::Wheel::SocketFactory</p>
<p>POE::Driver, POE::Driver::SysRW</p>
<p>POE::Filter, POE::Filter::Block, POE::Filter::Grep, POE::Filter::HTTPD, POE::Filter::Line, POE::Filter::Map, POE::Filter::RecordBlock, POE::Filter::Reference, POE::Filter::Stackable, POE::Filter::Stream</p> <h3>Layer 3</h3>
<p>POE::Component, POE::Component::Client::TCP, POE::Component::Server::TCP</p> <h3>Layer 0</h3>
<p>POE::Loop, POE::Loop::Event, POE::Loop::Gtk, POE::Loop::IO_Poll, POE::Loop::Select, POE::Loop::Tk</p>
<p>POE::Queue, POE::Queue::Array</p>
<p>POE::Resource, POE::Resource::Aliases, POE::Resource::Events, POE::Resource::Extrefs, POE::Resource::FileHandles, POE::Resource::SIDs, POE::Resource::Sessions, POE::Resource::Signals</p> <h3>Helpers</h3>
<p>POE::Pipe, POE::Pipe::OneWay, POE::Pipe::TwoWay</p> <h3>Home Page</h3>
<p>http://poe.perl.org/</p> <h3>Bug Tracker</h3>
<p>https://rt.cpan.org/Dist/Display.html?Status=Active&amp;Queue=POE</p> <h3>Repositories and Changes</h3>
<p>You can browse the POE source and complete change logs at https://github.com/rcaputo/poe. It also provides an RSS news feed for those who want to follow development in near-realtime.</p> <h3>Other Resources</h3>
<p>https://metacpan.org/module/POE</p>
<p>http://search.cpan.org/dist/POE</p> <h2>AUTHORS &amp; COPYRIGHT</h2>
<p>POE is the combined effort of quite a lot of people. This is an incomplete list of some early contributors. A more complete list can be found in POE's change log.</p>
<dl> 
<dt>Ann Barcomb</dt> 
<dd>Ann Barcomb is &lt;kudra@domaintje.com&gt;, aka &quot;kudra&quot;. Ann contributed large portions of POE::Simple and the code that became the ReadWrite support in POE::Component::Server::TCP. Her ideas also inspired Client::TCP component, introduced in version 0.1702.</dd> 
<dt>Artur Bergman</dt> 
<dd>Artur Bergman is &lt;sky@cpan.org&gt;. He contributed many hours' work into POE and quite a lot of ideas. Years later, I decide he's right and actually implement them. <p>Artur is the author of Filter::HTTPD and Filter::Reference, as well as bits and pieces throughout POE. His feedback, testing, design and inspiration have been instrumental in making POE what it is today.</p> <p>Artur is investing his time heavily into perl 5's iThreads and PONIE at the moment. This project has far-reaching implications for POE's future.</p> </dd> 
<dt>Jos Boumans</dt> 
<dd>Jos Boumans is &lt;kane@cpan.org&gt;, aka &quot;kane&quot;. Jos is a major driving force behind the POE::Simple movement and has helped inspire the POE::Components for TCP clients and servers.</dd> 
<dt>Matt Cashner</dt> 
<dd>Matt Cashner is &lt;sungo@pobox.com&gt;, aka &quot;sungo&quot;. Matt is one of POE's core developers. He's spearheaded the movement to simplify POE for new users, flattening the learning curve and making the system more accessible to everyone. He uses the system in mission critical applications, folding feedback and features back into the distribution for everyone's enjoyment.</dd> 
<dt>Andrew Chen</dt> 
<dd>Andrew Chen is &lt;achen-poe@micropixel.com&gt;. Andrew is the resident POE/Windows guru. He contributes much needed testing for Solaris on the SPARC and Windows on various Intel platforms.</dd> 
<dt>Douglas Couch</dt> 
<dd>Douglas Couch is &lt;dscouch@purdue.edu&gt;. Douglas helped port and maintain POE for Windows early on.</dd> 
<dt>Jeffrey Goff</dt> 
<dd>Jeffrey Goff is &lt;jgoff@blackboard.com&gt;. Jeffrey is the author of several POE modules, including a tokenizing filter and a component for managing user information, PoCo::UserBase. He's also co-author of &quot;A Beginner's Introduction to POE&quot; at www.perl.com.</dd> 
<dt>Philip Gwyn</dt> 
<dd>Philip Gwyn is &lt;gwynp@artware.qc.ca&gt;. He extended the Wheels I/O abstraction to support hot-swappable filters, and he eventually convinced Rocco that unique session and kernel IDs were a good thing. <p>Philip also enhanced POE::Filter::Reference to support different serialization methods. He has also improved POE's quality by finding and fixing several bugs. He provided POE a much needed code review around version 0.06.</p> <p>Lately, Philip tracked down the race condition in signal handling and fixed it with the signal pipe.</p> </dd> 
<dt>Arnar M. Hrafnkelsson</dt> 
<dd>Arnar is &lt;addi@umich.edu&gt;. Addi tested POE and POE::Component::IRC on Windows, finding bugs and testing fixes. He appears throughout the Changes file. He has also written &quot;cpoe&quot;, which is a POE-like library for C.</dd> 
<dt>Dave Paris</dt> 
<dd>Dave Paris is &lt;dparis@w3works.com&gt;. Dave tested and benchmarked POE around version 0.05, discovering some subtle (and not so subtle) timing problems. The pre-forking server sample was his idea. Versions 0.06 and later scaled to higher loads because of his work. He has contributed a lot of testing and feedback, much of which is tagged in the Changes file as a-mused. The man is scarily good at testing and troubleshooting.</dd> 
<dt>Dieter Pearcey</dt> 
<dd>Dieter Pearcey is &lt;dieter@bullfrog.perlhacker.org&gt;. He goes by several Japanese nicknames. Dieter's current area of expertise is in Wheels and Filters. He greatly improved POE::Wheel::FollowTail, and his Filter contributions include the basic Block filter, as well as Stackable, RecordBlock, Grep and Map.</dd> 
<dt>Plixer International</dt> 
<dd>Plixer International is at &lt;http://plixer.com/&gt;. Their sponsorship has helped POE 1.300 and beyond be significantly more robust using iThreads, especially when using <b>fork()</b> in Windows.</dd> 
<dt>Robert Seifer</dt> 
<dd>Robert Seifer is &lt;e-mail unknown&gt;. He rotates IRC nicknames regularly. <p>Robert contributed entirely too much time, both his own and his computers, towards the detection and eradication of a memory corruption bug that POE tickled in earlier Perl versions. In the end, his work produced a simple compile-time hack that worked around a problem relating to anonymous subs, scope and @{} processing.</p> </dd> 
<dt>Matt Sergeant</dt> 
<dd>Matt contributed &quot;POE::Kernel::Poll&quot;, a more efficient way to watch multiple files than <b>select()</b>. It's since been moved to POE::Loop::IO_Poll.</dd> 
<dt>Richard Soderberg</dt> 
<dd>Richard Soderberg is &lt;poe@crystalflame.net&gt;, aka &quot;coral&quot;. Richard is a collaborator on several side projects involving POE. His work provides valuable testing and feedback from a user's point of view.</dd> 
<dt>Dennis Taylor</dt> 
<dd>Dennis Taylor is &lt;dennis@funkplanet.com&gt;. Dennis has been testing, debugging and patching bits here and there, such as Filter::Line which he improved by leaps in 0.1102. He's also the author of POE::Component::IRC, the widely popular POE-based successor to his wildly popular Net::IRC library.</dd> 
<dt>David Davis</dt> 
<dd>David Davis, aka Xantus is &lt;xantus@cpan.org&gt;. David contributed patches to the HTTPD filter, and added CALLER_STATE to POE::Session. He is the author of Sprocket, a networking framework built on POE.</dd> 
<dt>Others?</dt> 
<dd>Please contact the author if you've been forgotten and would like to be included here.</dd>
</dl> <h3>Author</h3>
<dl> 
<dt>Rocco Caputo</dt> 
<dd>Rocco Caputo is &lt;rcaputo@cpan.org&gt;. POE is his brainchild. He wishes to thank you for your interest, and he has more thanks than he can count for all the people who have contributed. POE would not be nearly as cool without you. <p>Except where otherwise noted, POE is Copyright 1998-2013 Rocco Caputo. All rights reserved. POE is free software; you may redistribute it and/or modify it under the same terms as Perl itself.</p> </dd>
</dl>
<p>Thank you for reading!</p>
