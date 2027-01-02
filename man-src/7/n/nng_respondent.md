---
title: "nng_respondent(7)"
name: "nng_respondent"
section: "7"
letter: "n"
url: "/docs/linux/man/7-nng_respondent/"
description: "nng_respondent – respondent protocol"
---

<p>nng_respondent – respondent protocol</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/protocol/survey0/respond.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <i>respondent</i> protocol is one half of a survey pattern. In this pattern, a surveyor sends a survey, which is broadcast to all peer respondents. The respondents then have a chance to reply (but are not obliged to reply). The survey itself is a timed event, so that responses received after the survey has finished are discarded.</p>

<p><br/>
<b>Tip</b></p><p>This protocol is useful in solving voting problems, such as leader <br/> election in cluster configurations, as well as certain kinds of service discovery problems.</p>
 <p>The <i>respondent</i> protocol is the respondent side, and the <i>surveyor</i> protocol is the surveyor side.</p> <h3>Socket Operations</h3>
<p>The nng_respondent0_open() functions create a respondent socket. This socket may be used to receive messages, and then to send replies. A reply can only be sent after receiving a survey, and generally the reply will be sent to surveyor from whom the last survey was received.</p>
<p>Respondents may discard a survey by simply not replying to it.</p>
<p>Raw mode sockets (set with NNG_OPT_RAW) ignore all these restrictions.</p> <h3>Context Operations</h3>
<p>This protocol supports the creation of contexts for concurrent use cases using nng_ctx_open().</p>
<p>Incoming surveys will be routed to and received by only one context. Additional surveys may be received by other contexts in parallel. Replies made using a context will be returned to the the surveyor that issued the survey most recently received by that context. The restrictions for order of operations with sockets apply equally well for contexts, except that each context will be treated as if it were a separate socket.</p> <h3>Protocol Versions</h3>
<p>Only version 0 of this protocol is supported. (At the time of writing, no other versions of this protocol have been defined. An earlier and incompatible version of the protocol was used in older pre-releases of <i>nanomsg</i> &lt;http://nanomsg.org&gt;, but was not released in any production version.)</p> <h3>Protocol Options</h3>
<p>The <i>respondent</i> protocol has no protocol-specific options.</p> <h3>Protocol Headers</h3>
<p>The <i>respondent</i> protocol uses a <i>backtrace</i> in the header. This is more fully documented in the <i>surveyor</i> manual.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-nng_respondent_open/">nng_respondent_open</a>(3), nng_surveyor(7), nng(7)</p>
