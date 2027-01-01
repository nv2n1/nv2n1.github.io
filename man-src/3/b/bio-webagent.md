---
title: "Bio::WebAgent(3)"
name: "bio-webagent"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-webagent/"
description: "Bio::WebAgent – A base class for Web (any protocol) access"
---

<p>Bio::WebAgent – A base class for Web (any protocol) access</p> <h2>SYNOPSIS</h2>
<pre><code>  # This is a abstract superclass for bioperl modules accessing web
  # resources - normally you do not instantiate it but one of its
  # subclasess.</code></pre><h2>DESCRIPTION</h2>
<p>This abstract superclass is a subclass of LWP::UserAgent which allows protocol independent access of remote locations over the Net.</p>
<p>It takes care of error handling, proxies and various net protocols. BioPerl classes accessing the net should inherit from it. For details, see LWP::UserAgent.</p>
<p>The interface is still evolving. For now, two public methods have been copied from Bio::DB::WebDBSeqI: <b>delay()</b> and delay_policy. These are used to prevent overwhelming the server by rapidly repeated . Ideally there should be a common abstract superclass with these. See delay.</p> <h2>SEE ALSO</h2>
<p>LWP::UserAgent, Bio::DB::WebDBSeqI,</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR</h2>
<p>Heikki Lehvaslaiho, heikki-at-bioperl-dot-org</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2003, Heikki Lehvaslaiho and EMBL-EBI. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER</h2>
<p>This software is provided &quot;as is&quot; without warranty of any kind.</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>url</h3>
<pre> Usage   : $agent-&gt;url
 Returns : URL to reach out to Net
 Args    : string
</pre> <h3>delay</h3>
<pre> Title   : delay
 Usage   : $secs = $self-&gt;delay([$secs])
 Function: get/set number of seconds to delay between fetches
 Returns : number of seconds to delay
 Args    : new value
</pre>
<p>NOTE: the default is to use the value specified by <b>delay_policy()</b>. This can be overridden by calling this method, or by passing the -delay argument to <b>new()</b>.</p> <h3>delay_policy</h3>
<pre> Title   : delay_policy
 Usage   : $secs = $self-&gt;delay_policy
 Function: return number of seconds to delay between calls to remote db
 Returns : number of seconds to delay
 Args    : none
</pre>
<p>NOTE: The default delay policy is 3s. Override in subclasses to implement other delays. The timer has only second resolution, so the delay will actually be +/- 1s.</p> <h3>sleep</h3>
<pre> Title   : sleep
 Usage   : $self-&gt;sleep
 Function: sleep for a number of seconds indicated by the delay policy
 Returns : none
 Args    : none
</pre>
<p>NOTE: This method keeps track of the last time it was called and only imposes a sleep if it was called more recently than the <b>delay_policy()</b> allows.</p>
