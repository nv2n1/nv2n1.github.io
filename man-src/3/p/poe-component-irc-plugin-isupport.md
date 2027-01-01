---
title: "POE::Component::IRC::Plugin::ISupport(3)"
name: "poe-component-irc-plugin-isupport"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-component-irc-plugin-isupport/"
description: "POE::Component::IRC::Plugin::ISupport – A PoCo-IRC plugin that handles server capabilities"
---

<p>POE::Component::IRC::Plugin::ISupport – A PoCo-IRC plugin that handles server capabilities</p> <h2>DESCRIPTION</h2>
<p>This handles the &quot;irc_005&quot; messages that come from the server. They define the capabilities support by the server.</p> <h2>METHODS</h2> <h3>&quot;new&quot;</h3>
<p>Takes no arguments.</p>
<p>Returns a plugin object suitable for feeding to POE::Component::IRC's &quot;plugin_add&quot; method.</p> <h3>&quot;isupport&quot;</h3>
<p>Takes one argument. the server capability to query. Returns a false value on failure or a value representing the applicable capability. A full list of capabilities is available at &lt;http://www.irc.org/tech_docs/005.html&gt;.</p> <h3>&quot;isupport_dump_keys&quot;</h3>
<p>Takes no arguments, returns a list of the available server capabilities, which can be used with &quot;isupport&quot;.</p> <h2>INPUT</h2>
<p>This module handles the following PoCo-IRC signals:</p> <h3>&quot;irc_005&quot; (RPL_ISUPPORT or RPL_PROTOCTL)</h3>
<p>Denotes the capabilities of the server.</p> <h3>&quot;all&quot;</h3>
<p>Once the next signal is received that is <i>greater</i> than &quot;irc_005&quot;, it emits an &quot;irc_isupport&quot; signal.</p> <h2>OUTPUT EVENTS</h2> <h3>&quot;irc_isupport&quot;</h3>
<p>Emitted by: the first signal received after &quot;irc_005&quot;</p>
<p>&quot;ARG0&quot; will be the plugin object itself for ease of use.</p>
<p>This is emitted when the support report has finished.</p> <h2>AUTHOR</h2>
<p>Jeff &quot;japhy&quot; Pinyan, <i>japhy@perlmonk.org</i></p> <h2>SEE ALSO</h2>
<p>POE::Component::IRC</p>
<p>POE::Component::IRC::Plugin</p>
