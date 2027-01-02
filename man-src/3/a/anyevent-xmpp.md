---
title: "AnyEvent::XMPP(3)"
name: "anyevent-xmpp"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-xmpp/"
description: "AnyEvent::XMPP – An implementation of the XMPP Protocol"
---

<p>AnyEvent::XMPP – An implementation of the XMPP Protocol</p> <h2>VERSION</h2>
<p>Version 0.55</p> <h2>SYNOPSIS</h2>
<pre><code>   use AnyEvent::XMPP::Connection;</code></pre><p>or:</p><pre><code>   use AnyEvent::XMPP::IM::Connection;</code></pre><p>or:</p><pre><code>   use AnyEvent::XMPP::Client;</code></pre><h2>DESCRIPTION</h2>
<p>This is the head module of the AnyEvent::XMPP XMPP client protocol (as described in RFC 3920 and RFC 3921) framework.</p>
<p>AnyEvent::XMPP::Connection is a RFC 3920 conforming &quot;XML&quot; stream implementation for clients, which handles TCP connect up to the resource binding. And provides low level access to the XML nodes on the XML stream along with some high level methods to send the predefined XML stanzas.</p>
<p>AnyEvent::XMPP::IM::Connection is a more high level module, which is derived from AnyEvent::XMPP::Connection. It handles all the instant messaging client functionality described in RFC 3921.</p>
<p>AnyEvent::XMPP::Client is a multi account client class. It manages connections to multiple XMPP accounts and tries to offer a nice high level interface to XMPP communication.</p>
<p>For a list of &quot;Supported extensions&quot; see below.</p>
<p>There are also other modules in this distribution, for example: AnyEvent::XMPP::Util, AnyEvent::XMPP::Writer, AnyEvent::XMPP::Parser and those I forgot :-) Those modules might be helpful and/or required if you want to use this framework for XMPP.</p>
<p>See also AnyEvent::XMPP::Writer for a discussion about the brokenness of XML in the XMPP specification.</p>
<p>If you have any questions or seek for help look below under &quot;SUPPORT&quot;.</p> <h2>REQUIREMENTS</h2>
<p>One of the major drawbacks I see for AnyEvent::XMPP is the long list of required modules to make it work.</p>
<dl> 
<dt>AnyEvent</dt> 
<dd>For the I/O events, timers, TCP, TLS, DNS and I/O buffering.</dd> 
<dt>Object::Event</dt> 
<dd>The former AnyEvent::XMPP::Event module has been outsourced to the Object::Event module to provide a more generic way for more other modules to register and call event callbacks.</dd> 
<dt>XML::Writer</dt> 
<dd>For writing &quot;XML&quot;.</dd> 
<dt>XML::Parser::Expat</dt> 
<dd>For parsing partial &quot;XML&quot; stuff.</dd> 
<dt>MIME::Base64</dt> 
<dd>For SASL authentication</dd> 
<dt>Authen::SASL</dt> 
<dd>For SASL authentication</dd> 
<dt>Net::LibIDN</dt> 
<dd>For stringprep profiles to handle JIDs.</dd> 
<dt>Digest::SHA</dt> 
<dd>For component authentication and old-style authentication.</dd>
</dl>
<p>And yes, all these are essential for XMPP communication. Even though 'instant messaging' and 'presence' is a quite simple problem XMPP somehow was successful at making the task complicated enough to keep me busy for a long time. But all of that time wasn't only for the technology required to get it started, mostly it was for all the quirks, hacks and badly applied &quot;XML&quot; in the protocol which complicated the matter.</p> <h2>RELEASE NOTES</h2>
<p>Here are some notes to the last releases (release of this version is at top):</p> <h3>Version</h3>
<ul> <li>0.55 <p>Bugfixes, see Changes file.</p> </li> <li>0.54 <p>Add AnyEvent::XMPP::Ext::Receipts, small bugfixes, see Changes file.</p> </li> <li>0.53 <p>Maintenance release. Patches for various small issues, see Changes file.</p> </li> <li>0.52 <p>Maintenance release.</p> </li> <li>0.51 <p>Maintenance release. Added a patch which fixes Object::Event compatibility and another fix w.r.t. memory leak in the parser. And added the original node to AnyEvent::XMPP::IM::Message (thanks go to mons@cpan.org).</p> <p><b>NOTE:</b> Version 0.6 of AnyEvent::XMPP will be API incompatible! If you are already eager to try the new version out contact me!</p> </li> <li>0.5 <p>Maintenance release. Added a patch from Marcus Dubois for Ext::Pubsub. Also fixed some memleaks in AnyEvent::XMPP::Parser.</p> <p>Also wanted to note that the next version of AnyEvent::XMPP will have an incompatible API. If you are eager to try out the new complete rewrite of AnyEvent::XMPP contact me.</p> </li> <li>0.4 <p>Minor fixes and feature enhancements: Added old_style_ssl option for direct port 5223 SSL connections. Providing 'get_own_contact' for keeping track of own resources.</p> <p>The AnyEvent::XMPP::Ext::MUC extension was rewritten and provides a more sane API now.</p> <p>For details consult the Changes file in the distribution.</p> </li> <li>0.3 <p>Fixed some small bugs and improved documentation a bit, especially w.r.t. parameter passing of host and ports.</p> </li> <li>0.2 <p>Renamed module from Net::XMPP2 to AnyEvent::XMPP. Net::XMPP2 is herby deprecated!</p> <p>Rewrote the low-level socket stuff to use AnyEvent::Socket and AnyEvent::Handle. Removed blocking write functionality, which can't be supported that easily with AnyEvent::Handle (however, if you want to wait until the send-buffer is empty you best use the &quot;send_buffer_empty&quot; event of AnyEvent::XMPP::Connection).</p> <p>For more details consult the Changes file of the AnyEvent::XMPP distribution.</p> </li> <li>older <p>For older release notes please have a look at the Changes file or CPAN.</p> </li>
</ul> <h3>TODO</h3>
<p>There are still lots of items on the TODO list (see also the TODO file in the distribution of AnyEvent::XMPP).</p> <h2>TEST SUITE</h2>
<p>If you are a developer and want to test either a server or maybe just whether this module passes some basic tests you might want to run the developer test suite.</p>
<p>This test suite is not enabled by default because it requires some human interaction to set it up, please see AnyEvent::XMPP::TestClient for hints about the setup procedure for the test suite.</p>
<p>I wrote the test suite mostly because I wanted to make sure I didn't break something essential before a release. The tests don't cover everything and I don't plan to write a test for every single function in the API, that would slow down development considerably for me. But I hope that some grave show stopper bugs in releases are prevented with this test suite.</p>
<p>The tests are also useful if you want to test a server implementation. But there are maybe of course conformance issues with AnyEvent::XMPP itself, so if you find something where AnyEvent::XMPP doesn't conform to the XMPP RFCs or XEPs consult the BUGS section below.</p>
<p>If you find a server that doesn't handle something correctly but you need to interact with it you are free to implement workarounds and send me a patch, or even ask me whether I might want to look into the issue (I can't guarantee anything here, but I want this module to be as interoperable as possible. But if the implementation of a workaround for some non-conformant software will complicate the code too much I'm probably not going to implement it.).</p>
<p>Of course, if you find a bug in some server implementation don't forget to file a bugreport to them, one hack less in AnyEvent::XMPP means more time for bug fixing and improvements and new features.</p> <h2>Why (yet) another XMPP module?</h2>
<p>The main outstanding feature of this module in comparison to the other XMPP (aka Jabber) modules out there is the support for AnyEvent. AnyEvent permits you to use this module together with other I/O event based programs and libraries (ie. Gtk2 or Event).</p>
<p>The other modules could often only be integrated in those applications or libraries by using threads. I decided to write this module because I think CPAN lacks an event based XMPP module. Threads are unfortunately not an alternative in Perl at the moment due the limited threading functionality they provide and the global speed hit. I also think that a simple event based I/O framework might be a bit easier to handle than threads.</p>
<p>Another thing was that I didn't like the APIs of the other modules. In AnyEvent::XMPP I try to provide low level modules for speaking XMPP as defined in RFC 3920 and RFC 3921 (see also AnyEvent::XMPP::Connection and AnyEvent::XMPP::IM::Connection). But I also try to provide a high level API for easier usage for instant messaging tasks and clients (eg. AnyEvent::XMPP::Client).</p> <h2>Supported extensions</h2>
<p>See AnyEvent::XMPP::Ext for a list.</p> <h2>EXAMPLES</h2>
<p>Following examples are included in this distribution:</p>
<dl> 
<dt><b>samples/simple_example_1</b></dt> 
<dd>This example script just connects to a server and sends a message and also displays incoming messages on stdout.</dd> 
<dt><b>samples/conference_lister</b></dt> 
<dd>See below.</dd> 
<dt><b>samples/room_lister</b></dt> 
<dd>See below.</dd> 
<dt><b>samples/room_lister_stat</b></dt> 
<dd>These three scripts implements a global room scan. &quot;conference_lister&quot; takes a list of servers (the file is called &quot;servers.xml&quot; which has the same format as the xml file at &lt;http://www.jabber.org/servers.xml&gt;). It then scans all servers for chat room services and lists them into a file &quot;conferences.stor&quot;, which is a Storable dump. <p>&quot;room_lister&quot; then reads that file and queries all services for rooms, and then all rooms for their occupants. The output file is &quot;room_data.stor&quot;, also a Storable dump, which in turn can be read with &quot;room_lister_stat&quot;, which transform the data structures into something human readable.</p> <p>These scripts are a bit hacky and quite complicated, but maybe it's of any value for someone. You might note &quot;EVQ.pm&quot; in samples which is a module that handles request-throttling (You don't want to flood the server and risk getting the admins attention :).</p> </dd> 
<dt><b>samples/simple_component</b></dt> 
<dd>This is a (basic) skeleton for a jabber component.</dd> 
<dt><b>samples/simple_oob_retriever</b></dt> 
<dd>This is a simple out of band file transfer receiver bot. It uses &quot;curl&quot; to fetch the files and also has the sample functionality of sending a file url for someone who sends the bot a 'send &lt;filename&gt;' message.</dd> 
<dt><b>samples/simple_register_example</b></dt> 
<dd>This is a example script which allows you to register, unregister and change your password for accounts. Execute it without arguments for more details.</dd> 
<dt><b>samples/disco_info</b></dt> 
<dd>This is a small example tool that allows you to fetch the software version, disco info and disco items information about a JID.</dd> 
<dt><b>samples/talkbot</b></dt> 
<dd>This is a simple bot that will read lines from a file and recite them when you send it a message. It will also automatically allow you to subscribe to it. Start it without commandline arguments to be informed about the usage.</dd> 
<dt><b>samples/retrieve_roster</b></dt> 
<dd>This is a simple example script that will retrieve the roster for an account and print it to stdout. You start it like this:  <pre>   samples/# ./retrieve_roster &lt;jid&gt; &lt;password&gt;
    </pre> </dd> 
<dt><b>samples/display_avatar</b></dt> 
<dd>This is just a small example which should display the avatar of the account you connect to. It can be used like this:  <pre>   samples/# ./display_avatar &lt;jid&gt; &lt;password&gt;
    </pre> </dd>
</dl>
<p>For others, which the author might forgot or didn't want to list here see the &quot;samples/&quot; directory.</p>
<p>More examples will be included in later releases, please feel free to ask the &quot;AUTHOR&quot; if you have any questions about the API. There is also an IRC channel, see &quot;SUPPORT&quot;.</p> <h2>AUTHOR</h2>
<p>Robin Redeker, &quot;&lt;elmex at ta-sa.org&gt;&quot;, JID: &quot;&lt;elmex at jabber.org&gt;&quot;</p> <h2>BUGS</h2>
<p>Please note that I'm currently (July 2007) the only developer on this project and I'm very busy with my studies in Computer Science. If you want to ease my workload or want timely releases, please send me patches instead of bug reports or feature requests. I won't forget the reports or requests if you can't or didn't send patches, but I can't gurantee immediate response. But I will of course try to fix/implement them as soon as possible!</p>
<p>Also try to be as precise as possible with bug reports, if you can't send a patch, it would be best if you find out which code doesn't work and tell me why.</p>
<p>Please report any bugs or feature requests to &quot;bug-net-xmpp2 at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=AnyEvent-XMPP&gt;. I will be notified and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc AnyEvent::XMPP
</pre>
<p>You can also look for information at:</p>
<ul> <li>IRC: AnyEvent::XMPP IRC Channel  <pre>  IRC Network: http://freenode.net/
  Server     : chat.freenode.net
  Channel    : #ae_xmpp
  Feel free to join and ask questions!
    </pre> </li> <li>AnyEvent::XMPP Project Site <p>&lt;http://www.ta-sa.org/net_xmpp2&gt;</p> </li> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/AnyEvent-XMPP&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/AnyEvent-XMPP&gt;</p> </li> <li>RT: CPAN's request tracker <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=AnyEvent-XMPP&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/AnyEvent-XMPP&gt;</p> </li>
</ul> <h2>ACKNOWLEDGEMENTS</h2>
<p>Thanks to the XSF for the development of an open instant messaging protocol (even though it uses &quot;XML&quot;).</p>
<p>And thanks to all people who had to listen to my desperate curses about the brokenness/braindeadness of XMPP. Without you I would've never brought this module to a usable state.</p>
<p>Thanks to:</p>
<ul> <li>J. Cameijo Cerdeira <p>For pointing out a serious bug in &quot;split_jid&quot; in AnyEvent::XMPP::Util and suggesting to add a timeout argument to the &quot;connect&quot; method of AnyEvent::XMPP::SimpleConnection.</p> </li> <li>Carlo von Loesch (aka lynX) &lt;http://www.psyced.org/&gt; <p>For pointing out some typos.</p> </li> <li>All other people .. <p>... I mentioned in the CONTRIBUTORS file which comes with the AnyEvent::XMPP distribution.</p> </li>
</ul> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2007, 2008 Robin Redeker, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
