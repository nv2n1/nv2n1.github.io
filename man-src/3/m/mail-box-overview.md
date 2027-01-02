---
title: "Mail::Box-Overview(3)"
name: "mail-box-overview"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-box-overview/"
description: "Mail::Box-Overview – objects used by Mail::Box"
---

<p>Mail::Box-Overview – objects used by Mail::Box</p> <h2>DESCRIPTION</h2> <h3>Introduction</h3>
<p>The MailBox package is a suite of classes for accessing and managing email folders in a folder-independent manner. This package is an alternative to the &quot;Mail::Folder&quot; and &quot;MIME::*&quot; packages. It abstracts the details of messages, message storage, and message threads, while providing better performance than older mail packages. It is meant to provide an object-oriented toolset for all kinds of e-mail applications, under which Mail User-Agents (MUA) and mail filtering programs.</p>
<p>This package is modular --parts of it can be used independently of the rest. For example, the Mail::Box::Manager can automatically determine that a folder is in Mbox format and return an object of the Mail::Box::Mbox class, or the user program can bypass the manager and create Mail::Box::Mbox objects directly. Similarly, if the user program is only manipulating a single message, a Mail::Message.</p>
<p>The Mail::Box package has special features to help MUA's access folder data quickly in random order. You will not really benefit (neither slower) if you need the full folder sequentially.</p>
<p>You may want to have a look at the sample scripts in the &quot;scripts&quot; directory.</p> <h3>Distributions</h3>
<p>Up to MailBox v2, all &quot;Mail::*&quot; modules were released as a single distribution. From v3, there are a few separate distributions in an attempt to reduce the dependencies:</p>
<ul> <li>Mail::Message</li> <li>Mail::Transport</li> <li>Mail::Box</li> <li>Mail::Box::IMAP4</li> <li>Mail::Box::POP3</li> <li>Mail::Box::Parser::C</li>
</ul>
<p>The names of the classes are not always ideal: the 'Mail' namespace on CPAN is quite full.</p> <h3>The class relations</h3>
<p>Mail::Box::Manager objects play a central role in any program which is built with MailBox. Each program will create one manager, and then open folders via that manager. Besides folders, the manager can also be used to discover message threads: sequences of messages with their follow-ups.</p>

<pre>                       &lt;has-a&gt;      Mail::Box::Mbox
  Mail::Box::Manager &lt;---------*    (Mail::Box::MH)
         ^                :         (Mail::Box::Maildir)
         |           (maintains)    (Mail::Box::POP3)
         |                :
         |                :
         `---------------------*  Mail::Box::Thread::Manager
                      (&lt;has-a&gt;)
</pre>
<p>Each folder maintains a list of messages. Much effort is made to hide differences between folder types and kinds of messages. Your program can be used for MBOX, MH, Maildir, and POP3 folders with no change at all (as long as you stick to the rules).</p>

<pre> Mail::Box::Mbox  &lt;-----------* Mail::Box::Mbox::Message
        |             &lt;has-a&gt;            |
        | &lt;isa&gt;                          | &lt;isa&gt;
        |                                |
    Mail::Box     ............. Mail::Box::Message
                                         |
                                         | &lt;isa&gt;
                                         |
                                   Mail::Message
                                        / \
                                       &lt;has-a&gt;  
                                      /     \
                           Mail::Message   Mail::Message 
                             ::Body            ::Head
</pre>
<p>The situation for MH and Maildir folders is a little more complicated, because they have an extra intermediate level of abstraction: Mail::Box::Dir. The POP3 folder has an intermediate Mail::Box::Net.</p>
<p>MailBox actively use inheritance. For folders, the structure is just like this depicted for Message class relations:</p>

<pre>    MB::MH::Message              MB::POP3::Message
    MB::Maildir::Message         MB::IMAP4::Message
          \                              /
           \      MB::Mbox::Message     /
            \             |            /
             \    MB::File::Message   /
              \           |          /
        MB::Dir::Message  |   MB::Net::Message
                    \     |     /
                     \    |    /
                  Mail::Box::Message
                          |
                     Mail::Message
</pre>
<p>Any Message has the structure of the Mail::Message</p>

<pre>                                 MM::Head::Complete
                                         |
   Mail::Message                        isa
         |                               |
         `---has a---&gt; Mail::Message::Head::Partial
         |             `-- has many --&gt; MM::Field::Fast
         |             `-- has many --&gt; MM::Field::Full
         |
         `---has a---&gt; Mail::Message::Body
                       | one of:
                       `--- MMB::Lines
                       `--- MMB::String
                       `--- MMB::File  
                       `--- MMB::Nested
                       |     `--- one ---&gt; MM:Message
                       `--- MMB::Multipart  
                             `--- many --&gt; MM:Part
                                      isa Mail::Message
</pre>
<p>The header is not always totally known, for instance via IMAP or when the message is located in a file. Basically, only used Fields are cached until the whole header is needed for additions, deletes, or changes.</p>
<p>The &quot;Full&quot; Fields have a very detailed, perfect handling of the RFCs. You will get them via study() methods. The default Fast field is sloppy: just text strings.</p> <h3>The Manager</h3>
<p>The mailbox manager Mail::Box::Manager encapsulates folder management issues. It maintains a set of open mail folders (mailboxes), and provides methods for opening and closing them, efficiently moving messages between folders, and efficiently appending messages to folders. It contains Mail::Box objects which may be of different types. Most folder types can be detected automatically.</p>
<p>The main manager also manages message-thread detector objects, and informs them when the contents of a folder have changed. This manager class is the only one you instantiate yourself: objects of all other classes will be provided by your folder manager.</p>
<p>You are strongly advised to use this object, but you can often do without it and open a specific folder-type directly.</p> <h3>The Messages</h3>
<dl> 
<dt>Mail::Message</dt> 
<dd>A base class that defines an interface for manipulating the head and body of a message. There are various header object types (Mail::Message::Head's) and a bunch of body object types (Mail::Message::Body's). <p>The Mail::Message::Construct package is loaded when more complex tasks have to be performed on messages, like creating replies, bounces, or a forward message. These functionalities are described and implemented in the ::Construct file, but are automatically added to the Mail::Message namespace when used.</p> <p>Message types which are foreign to MailBox can be used in the MailBox environment: there are some converters implemented via Mail::Message::Convert. Particularly the popular Mail::Internet and MIME::Entity are supported.</p> </dd> 
<dt>Mail::Box::Message</dt> 
<dd>An abstract base class which defines an interface for mail messages which are stored in any folder. It inherits from Mail::Message, and adds the basic idea of <i>location</i> to a message.</dd> 
<dt>Mail::Message::Body</dt> 
<dd>This is the base class for all message bodies. It describes what you can do with any kind of body. The body types differ on the way how the keep the body content during the run of your program. <p>One special case of the body types is the Mail::Message::Body::Multipart, which contains a set of Mail::Message::Part objects. These are just like normal messages, except that they are contained in an other message. The Mail::Message::Body::Nested body type is comparible, but contains only one message: they are used for &quot;message/rfc822&quot; message encodings.</p> <p>When needed, the functionality of the body objects is extended with Mail::Message::Body::Construct and Mail::Message::Body::Encode. The former package implements things like concatenation, the later controls message encoding and decoding. In the current implementation this is limited to transfer encodings (implemented in the Mail::Message::TransferEnc packages). Automatic character and mime recodings are on the wish-list.</p> </dd> 
<dt>Mail::Message::Head</dt> 
<dd>The header for a single message. Maintains a set of Mail::Message::Field objects, each containing one header line. Fields are the only objects which have no logging and tracing facilities, purely for reasons of performance. <p>The header object has three sub-classes: the Mail::Message::Head::Complete version knows all lines for sure, Mail::Message::Head::Subset maintains an unknown subset of lines, and the Mail::Message::Head::Delayed has no lines yet but knows where to get them.</p> <p>The latter two will automatically get the missing header lines from the mailbox files when needed, and so transform into a &quot;::Complete&quot; header. It is fully transparent to the user of MailBox in which shape the header really is on the moment.</p> </dd>
</dl> <h3>The Folder types</h3>
<dl> 
<dt>Mail::Box</dt> 
<dd>A base class that defines a standard interface for mail boxes which is independent of mailbox type. Objects of this class contain a Mail::Box::Locker and a list of Mail::Box::Message objects.</dd> 
<dt>Mail::Box::Dir</dt> 
<dd>The base class for all folders which use a directory organization: each message is a separate entity (file) grouped in a directory. Each Mail::Box::Dir::Message represents one message, one such entity.</dd> 
<dt>Mail::Box::Net</dt> 
<dd>The base class for all folders which have the messages outside direct reach of the MailBox library, for instance on a remote system, or in a database.</dd> 
<dt>Mail::Box::Mbox</dt> 
<dd>This class derives from Mail::Box, and implements its interface for mbox-style folders. It maintains a set of Mail::Box::Mbox::Message objects, which are derived from a Mail::Box::Message. <p>Mbox-style folders have one file containing multiple messages per folder. When folders get large, access tends to get slow.</p> </dd> 
<dt>Mail::Box::MH</dt> 
<dd>This class derives from Mail::Box::Dir, and implements its interface for MH-style folders. It maintains a set of Mail::Box::MH::Message objects, which are derived from a Mail::Box::Dir::Message. <p>MH-style folders are represented by a directory, where each message is stored in a separate file. The message files are sequentially numbered. It is fast to open one single message, but hard to get an overview.</p> </dd> 
<dt>Mail::Box::MH::Index</dt> 
<dd>The base class for MH mailbox indexes which provides methods for reading, writing, and managing message indexes. These indexes are used to speed-up access to directory based folders.</dd> 
<dt>Mail::Box::MH::Labels</dt> 
<dd>Also for efficiency reasons, a separate file is maintained which contains flags about the messages. This file for instance lists new files. This way, the MH message files do not have to be opened to find that out.</dd> 
<dt>Mail::Box::Maildir</dt> 
<dd>Like the MH folder type, this class derives from Mail::Box::Dir. It implements its interface for Maildir-style folders. It maintains a set of Mail::Box::Maildir::Message objects, which are derived from a Mail::Box::Dir::Message.</dd> 
<dt>Mail::Box::POP3</dt> 
<dd>Implements the POP3 protocol based on Mail::Box::Net. The Mail::Transport::POP3 implementation handles the protocol details. In this kind of folders, you can only read and delete messages.</dd>
</dl> <h3>Various Other Classes</h3>
<dl> 
<dt>Mail::Box::Thread::Manager</dt> 
<dd>Maintains a set of message-threads over one or more folders. A message-thread is a start message with all the replies on it. And the replies on replies, and so on. This object is used to construct the thread for a set of open folders. <p>This object maintains linked lists of Mail::Box::Thread::Node objects. Mail::Message::Dummy's fill-up some holes.</p> </dd> 
<dt>Mail::Box::Locker</dt> 
<dd>Provides a folder locking interface which is inherited by the Mail::Box class. Currently it supports dot-file locking (&quot;filename.lock&quot;), flock filehandle locking, and locking over NFS. Each is implemented in a separate class. A multi-locker, using a set of lock-methods at the same time is also available.</dd> 
<dt>Mail::Box::Search</dt> 
<dd>The set of search packages implement various search techniques in an uniformal way. Although implementing your own search algorithm is simple in general, in practice multiparts, encodings, and mime-types complicate things.</dd> 
<dt>Mail::Box::Parser</dt> 
<dd>The parser reads messages, and transforms them into data-structures such that the content of header and body can be used within the program. The first parser is implemented in pure Perl. A second parser is under development, and will written in C, to gain speed.</dd> 
<dt>Mail::Box::Tie</dt> 
<dd>Provides hash (Mail::Box::Tie::HASH) or array tied (Mail::Box::Tie::ARRAY) access to any mail folder derived from Mail::Box. This beautifies your code in some applications.</dd> 
<dt>Mail::Transport</dt> 
<dd>Various ways of sending and receiving messages are implemented. Sending is possible via external programs, like &quot;mail&quot;, &quot;Mailx&quot;, &quot;sendmail&quot;, or autonomously with direct SMTP. Receiving is currently only implemented via POP3.</dd> 
<dt>Mail::Reporter</dt> 
<dd>A debugging and logging class which is inherited by most of the Mail:: modules. For each object, you can say what log and error reports must be kept or directly presented to the user. This way you can decide to have Mail::Box report about problems, or do it all yourself.</dd>
</dl>
<p>All classes are written to be extensible.</p> <h2>SEE ALSO</h2>
<p>This module is part of Mail-Box version 4.02, built on April 10, 2026. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2001-2026 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
