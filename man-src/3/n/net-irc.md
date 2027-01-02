---
title: "Net::IRC(3)"
name: "net-irc"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-irc/"
description: "Net::IRC – DEAD SINCE 2004 Perl interface to the Internet Relay Chat protocol"
---

<p>Net::IRC – DEAD SINCE 2004 Perl interface to the Internet Relay Chat protocol</p> <h2>USE THESE INSTEAD</h2>
<p>This module has been abandoned and is no longer developed. This release serves only to warn current and future users about this and to direct them to supported and actively-developed libraries for connecting Perl to IRC. Most new users will want to use Bot::BasicBot, whereas more advanced users will appreciate the flexibility offered by POE::Component::IRC. We understand that porting code to a new framework can be difficult. Please stop by #perl on irc.freenode.net and we'll be happy to help you out with bringing your bots into the modern era.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Net::IRC;
    $irc = new Net::IRC;
    $conn = $irc-&gt;newconn(Nick    =&gt; 'some_nick',
                          Server  =&gt; 'some.irc.server.com',
                          Port    =&gt;  6667,
                          Ircname =&gt; 'Some witty comment.');
    $irc-&gt;start;</code></pre><h2>DESCRIPTION</h2>
<p>This module has been abandoned and deprecated since 2004. The original authors have moved onto POE::Component::IRC and more modern techniques. This distribution is not maintained and only uploaded to present successively louder &quot;don't use this&quot; warnings to those unaware.</p>
<p>Welcome to Net::IRC, a work in progress. First intended to be a quick tool for writing an IRC script in Perl, Net::IRC has grown into a comprehensive Perl implementation of the IRC protocol (RFC 1459), developed by several members of the EFnet IRC channel #perl, and maintained in channel #net-irc.</p>
<p>There are 4 component modules which make up Net::IRC:</p>
<ul> <li>Net::IRC <p>The wrapper for everything else, containing methods to generate Connection objects (see below) and a connection manager which does an event loop on all available filehandles. Sockets or files which are readable (or writable, or whatever you want it to <b>select()</b> for) get passed to user-supplied handler subroutines in other packages or in user code.</p> </li> <li>Net::IRC::Connection <p>The big time sink on this project. Each Connection instance is a single connection to an IRC server. The module itself contains methods for every single IRC command available to users (Net::IRC isn't designed for writing servers, for obvious reasons), methods to set, retrieve, and call handler functions which the user can set (more on this later), and too many cute comments. Hey, what can I say, we were bored.</p> </li> <li>Net::IRC::Event <p>Kind of a struct-like object for storing info about things that the IRC server tells you (server responses, channel talk, joins and parts, et cetera). It records who initiated the event, who it affects, the event type, and any other arguments provided for that event. Incidentally, the only argument passed to a handler function.</p> </li> <li>Net::IRC::DCC <p>The analogous object to Connection.pm for connecting, sending and retrieving with the DCC protocol. Instances of DCC.pm are invoked from &quot;Connection-&gt;new_{send,get,chat}&quot; in the same way that &quot;IRC-&gt;newconn&quot; invokes &quot;Connection-&gt;new&quot;. This will make more sense later, we promise.</p> </li>
</ul>
<p>The central concept that Net::IRC is built around is that of handlers (or hooks, or callbacks, or whatever the heck you feel like calling them). We tried to make it a completely event-driven model, a la Tk -- for every conceivable type of event that your client might see on IRC, you can give your program a custom subroutine to call. But wait, there's more! There are 3 levels of handler precedence:</p>
<ul> <li>Default handlers <p>Considering that they're hardwired into Net::IRC, these won't do much more than the bare minimum needed to keep the client listening on the server, with an option to print (nicely formatted, of course) what it hears to whatever filehandles you specify (STDOUT by default). These get called only when the user hasn't defined any of his own handlers for this event.</p> </li> <li>User-definable global handlers <p>The user can set up his own subroutines to replace the default actions for <i>every</i> IRC connection managed by your program. These only get invoked if the user hasn't set up a per-connection handler for the same event.</p> </li> <li>User-definable per-connection handlers <p>Simple: this tells a single connection what to do if it gets an event of this type. Supersedes global handlers if any are defined for this event.</p> </li>
</ul>
<p>And even better, you can choose to call your custom handlers before or after the default handlers instead of replacing them, if you wish. In short, it's not perfect, but it's about as good as you can get and still be documentable, given the sometimes horrendous complexity of the IRC protocol.</p> <h2>GETTING STARTED</h2> <h3>Initialization</h3>
<p>To start a Net::IRC script, you need two things: a Net::IRC object, and a Net::IRC::Connection object. The Connection object does the dirty work of connecting to the server; the IRC object handles the input and output for it. To that end, say something like this:</p>

<pre>    use Net::IRC;
    $irc = new Net::IRC;
    $conn = $irc-&gt;newconn(Nick    =&gt; 'some_nick',
                          Server  =&gt; 'some.irc.server.com');
</pre>
<p>...or something similar. Acceptable parameters to <b>newconn()</b> are:</p>
<ul> <li>Nick <p>The nickname you'll be known by on IRC, often limited to a maximum of 9 letters. Acceptable characters for a nickname are &quot;[\w{}[]\`^|-]&quot;. If you don't specify a nick, it defaults to your username.</p> </li> <li>Server <p>The IRC server to connect to. There are dozens of them across several widely-used IRC networks, but the oldest and most popular is EFNet (Eris Free Net), home to #perl. See http://www.irchelp.org/ for lists of popular servers, or ask a friend.</p> </li> <li>Port <p>The port to connect to this server on. By custom, the default is 6667.</p> </li> <li>Username <p>On systems not running identd, you can set the username for your user@host to anything you wish. Note that some IRC servers won't allow connections from clients which don't run identd.</p> </li> <li>Ircname <p>A short (maybe 60 or so chars) piece of text, originally intended to display your real name, which people often use for pithy quotes and URLs. Defaults to the contents of your GECOS field.</p> </li> <li>Password <p>If the IRC server you're trying to write a bot for is password-protected, no problem. Just say &quot;&quot;Password =&quot; 'foo'&gt;&quot; and you're set.</p> </li> <li>SSL <p>If you wish to connect to an irc server which is using SSL, set this to a true value. Ie: &quot;&quot;SSL =&quot; 1&gt;&quot;.</p> </li>
</ul> <h3>Handlers</h3>
<p>Once that's over and done with, you need to set up some handlers if you want your bot to do anything more than sit on a connection and waste resources. Handlers are references to subroutines which get called when a specific event occurs. Here's a sample handler sub:</p>

<pre>    # What to do when the bot successfully connects.
    sub on_connect {
        my $self = shift;
        print &quot;Joining #IRC.pm...&quot;;
        $self-&gt;join(&quot;#IRC.pm&quot;);
        $self-&gt;privmsg(&quot;#IRC.pm&quot;, &quot;Hi there.&quot;);
    }
</pre>
<p>The arguments to a handler function are always the same:</p>
<dl> 
<dt>$_[0]:</dt> 
<dd>The Connection object that's calling it.</dd> 
<dt>$_[1]:</dt> 
<dd>An Event object (see below) that describes what the handler is responding to.</dd>
</dl>
<p>Got it? If not, see the examples in the irctest script that came with this distribution. Anyhow, once you've defined your handler subroutines, you need to add them to the list of handlers as either a global handler (affects all Connection objects) or a local handler (affects only a single Connection). To do so, say something along these lines:</p>

<pre>    $self-&gt;add_global_handler('376', \&amp;on_connect);     # global
    $self-&gt;add_handler('msg', \&amp;on_msg);                # local
</pre>
<p>376, incidentally, is the server number for &quot;end of MOTD&quot;, which is an event that the server sends to you after you're connected. See Event.pm for a list of all possible numeric codes. The 'msg' event gets called whenever someone else on IRC sends your client a private message. For a big list of possible events, see the <b>Event List</b> section in the documentation for Net::IRC::Event.</p> <h3>Getting Connected</h3>
<p>When you've set up all your handlers, the following command will put your program in an infinite loop, grabbing input from all open connections and passing it off to the proper handlers:</p>

<pre>    $irc-&gt;start;
</pre>
<p>Note that new connections can be added and old ones dropped from within your handlers even after you call this. Just don't expect any code below the call to &quot;start()&quot; to ever get executed.</p>
<p>If you're tying Net::IRC into another event-based module, such as perl/Tk, there's a nifty &quot;do_one_loop()&quot; method provided for your convenience. Calling &quot;$irc-&gt;do_one_loop()&quot; runs through the IRC.pm event loop once, hands all ready filehandles over to the appropriate handler subs, then returns control to your program.</p> <h2>METHOD DESCRIPTIONS</h2>
<p>This section contains only the methods in IRC.pm itself. Lists of the methods in Net::IRC::Connection, Net::IRC::Event, or Net::IRC::DCC are in their respective modules' documentation; just &quot;perldoc Net::IRC::Connection&quot; (or Event or DCC or whatever) to read them. Functions take no arguments unless otherwise specified in their description.</p>
<p>By the way, expect Net::IRC to use AutoLoader sometime in the future, once it becomes a little more stable.</p>
<dl> 
<dt>•</dt> 
<dd><b>addconn()</b> <p>Adds the specified object's socket to the select loop in &quot;do_one_loop()&quot;. This is mostly for the use of Connection and DCC objects (and for pre-0.5 compatibility)... for most (read: all) purposes, you can just use &quot;addfh()&quot;, described below.</p> <p>Takes at least 1 arg:</p> </dd>
</dl> <dl> 
<dt>1.</dt> 
<dd>An object whose socket needs to be added to the select loop</dd> 
<dt>2.</dt> 
<dd><b>Optional:</b> A string consisting of one or more of the letters r, w, and e. Passed directly to &quot;addfh()&quot;... see the description below for more info.</dd>
</dl> 
<dl> 
<dt>•</dt> 
<dd><b>addfh()</b> <p>This sub takes a user's socket or filehandle and a sub to handle it with and merges it into &quot;do_one_loop()&quot;'s list of <b>select()</b>able filehandles. This makes integration with other event-based systems (Tk, for instance) a good deal easier than in previous releases.</p> <p>Takes at least 2 args:</p> </dd>
</dl> <dl> 
<dt>1.</dt> 
<dd>A socket or filehandle to monitor</dd> 
<dt>2.</dt> 
<dd>A reference to a subroutine. When &quot;select()&quot; determines that the filehandle is ready, it passes the filehandle to this (presumably user-supplied) sub, where you can read from it, write to it, etc. as your script sees fit.</dd> 
<dt>3.</dt> 
<dd><b>Optional:</b> A string containing any combination of the letters r, w or e (standing for read, write, and error, respectively) which determines what conditions you're expecting on that filehandle. For example, this line <b>select()</b>s $fh (a filehandle, of course) for both reading and writing:  <pre>    $irc-&gt;addfh( $fh, \&amp;callback, &quot;rw&quot; );
    </pre> </dd>
</dl> 
<ul> <li><b>do_one_loop()</b> <p>&quot;select()&quot;s on all open filehandles and passes any ready ones to the appropriate handler subroutines. Also responsible for executing scheduled events from &quot;Net::IRC::Connection-&gt;schedule()&quot; on time.</p> </li> <li><b>new()</b> <p>A fairly vanilla constructor which creates and returns a new Net::IRC object.</p> </li> <li><b>newconn()</b> <p>Creates and returns a new Connection object. All arguments are passed straight to &quot;Net::IRC::Connection-&gt;new()&quot;; examples of common arguments can be found in the <b>Synopsis</b> or <b>Getting Started</b> sections.</p> </li> <li><b>removeconn()</b> <p>Removes the specified object's socket from &quot;do_one_loop()&quot;'s list of <b>select()</b>able filehandles. This is mostly for the use of Connection and DCC objects (and for pre-0.5 compatibility)... for most (read: all) purposes, you can just use &quot;removefh()&quot;, described below.</p> <p>Takes 1 arg:</p> </li>
</ul> <dl> 
<dt>1.</dt> 
<dd>An object whose socket or filehandle needs to be removed from the select loop</dd>
</dl> 
<dl> 
<dt>•</dt> 
<dd><b>removefh()</b> <p>This method removes a given filehandle from &quot;do_one_loop()&quot;'s list of selectable filehandles.</p> <p>Takes 1 arg:</p> </dd>
</dl> <dl> 
<dt>1.</dt> 
<dd>A socket or filehandle to remove</dd>
</dl> 
<ul> <li><b>start()</b> <p>Starts an infinite event loop which repeatedly calls &quot;do_one_loop()&quot; to read new events from all open connections and pass them off to any applicable handlers.</p> </li> <li><b>timeout()</b> <p>Sets or returns the current &quot;select()&quot; timeout for the main event loop, in seconds (fractional amounts allowed). See the documentation for the &quot;select()&quot; function for more info.</p> <p>Takes 1 optional arg:</p> </li>
</ul> <dl> 
<dt>1.</dt> 
<dd><b>Optional:</b> A new value for the &quot;select()&quot; timeout for this IRC object.</dd>
</dl> 
<dl> 
<dt>•</dt> 
<dd><b>flush_output_queue()</b> <p>Flushes any waiting messages in the output queue if pacing is enabled. This method will not return until the output queue is empty.</p> </dd>
</dl> <h2>AUTHORS</h2>
<ul> <li>Conceived and initially developed by Greg Bacon &lt;gbacon@adtran.com&gt; and Dennis Taylor &lt;dennis@funkplanet.com&gt;.</li> <li>Ideas and large amounts of code donated by Nat &quot;King&quot; Torkington &lt;gnat@frii.com&gt;.</li> <li>Currently being hacked on, hacked up, and worked over by the members of the Net::IRC developers mailing list. For details, see http://www.execpc.com/~corbeau/irc/list.html .</li>
</ul> <h2>URL</h2>
<p>Up-to-date source and information about the Net::IRC project can be found at http://www.sourceforge.net/projects/net-irc/ .</p> <h2>SEE ALSO</h2>
<ul> <li><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1).</li> <li>RFC 1459: The Internet Relay Chat Protocol</li> <li>http://www.irchelp.org/, home of fine IRC resources.</li>
</ul>
