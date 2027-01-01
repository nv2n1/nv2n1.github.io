---
title: "Bio::Event::EventGeneratorI(3)"
name: "bio-event-eventgeneratori"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-event-eventgeneratori/"
description: "Bio::Event::EventGeneratorI – This interface describes the basic event generator class."
---

<p>Bio::Event::EventGeneratorI – This interface describes the basic event generator class.</p> <h2>SYNOPSIS</h2>
<pre><code>    # Do not use this object directly
    # This object has the basic methods for describing an event generator</code></pre><h2>DESCRIPTION</h2>
<p>This object describes the basic event generator system. It basically allows one to attach one or many event handlers.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Jason Stajich</h2>
<p>Email jason@bioperl.org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>attach_EventHandler</h3>
<pre> Title   : attach_EventHandler
 Usage   : $parser-&gt;attatch_EventHandler($handler)
 Function: Adds an event handler to listen for events
 Returns : none
 Args    : Bio::Event::EventHandlerI
</pre>
