---
title: "uevent(3)"
name: "uevent"
section: "3"
letter: "u"
url: "/docs/linux/man/3-uevent/"
description: "uevent – User events"
---

<p>uevent – User events</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require uevent ?0.3.2?</p><p>package require logger</p><p>::uevent::bind tag event command</p><p>command tag event details</p><p>::uevent::unbind token</p><p>::uevent::generate tag event ?details?</p><p>::uevent::list</p><p>::uevent::list tag</p><p>::uevent::list tag event</p><p>::uevent::watch::tag::add pattern command</p><p>{*}command bound tag</p><p>{*}command unbound tag</p><p>::uevent::watch::tag::remove token</p><p>::uevent::watch::event::add tag_pattern event_pattern command</p><p>{*}command bound tag event</p><p>{*}command unbound tag event</p><p>::uevent::watch::event::remove token</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides a general facility for the handling of user events. Allows the binding of arbitrary commands to arbitrary events on arbitrary tags, removal of bindings, and event generation.</p>
<p>The main difference to the event system built into the Tcl/Tk core is that the latter can generate only virtual events, and only for widgets. It is not possible to use the builtin facilities to bind to events on arbitrary (pseudo-)objects, nor is it able to generate events for such.</p>
<p>Here we can, by assuming that each object in question is represented by its own tag. Which is possible as we allow arbitrary tags.</p>
<p>More differences:</p>
<dl> 
<dt>[1]</dt> 
<dd>The package uses only a two-level hierarchy, tags and events, to handle everything, whereas the Tcl/Tk system uses three levels, i.e. objects, tags, and events, with a n:m relationship between objects and tags.</dd> 
<dt>[2]</dt> 
<dd>This package triggers all bound commands for a tag/event combination, and they are independent of each other. A bound command cannot force the event processing core to abort the processing of command coming after it.</dd>
</dl> <h2>API</h2>
<p>The package exports eight commands, as specified below. Note that when the package is used from within Tcl 8.5+ all the higher commands are ensembles, i.e. the :: separators can be replaceed by spaces.</p>
<dl> 
<dt><b>::uevent::bind</b> <i>tag</i> <i>event</i> <i>command</i></dt> 
<dd>Using this command registers the <i>command</i> prefix to be triggered when the <i>event</i> occurs for the <i>tag</i>. The result of the command is an opaque token representing the binding. Note that if the same combination of &lt;<i>tag</i>,<i>event</i>,<i>command</i>&gt; is used multiple times the same token is returned by every call. <p>The signature of the <i>command</i> prefix is</p> </dd>
</dl> <dl> 
<dt><b>command</b> <i>tag</i> <i>event</i> <i>details</i></dt> 

</dl> <p>where <i>details</i> contains the argument(s) of the event. Its contents are event specific and have to be agreed upon between actual event generator and consumer. This package simply transfers the information and does not perform any processing beyond that.</p>
<dl> 
<dt><b>::uevent::unbind</b> <i>token</i></dt> 
<dd>This command releases the event binding represented by the <i>token</i>. The token has to be the result of a call to <b>::uevent::bind</b>. The result of the command is the empty string.</dd> 
<dt><b>::uevent::generate</b> <i>tag</i> <i>event</i> ?<i>details</i>?</dt> 
<dd>This command generates an <i>event</i> for the <i>tag</i>, triggering all commands bound to that combination. The <i>details</i> argument is simply passed unchanged to all event handlers. It is the responsibility of the code generating and consuming the event to have an agreement about the format and contents of the information carried therein. The result of the command is the empty string. <p>Note that all bound commands are triggered, independently of each other. The event handlers cannot assume a specific order. They are also <i>not</i> called synchronously with the invokation of this command, but simply put into the event queue for processing when the system returns to the event loop.</p> <p>Generating an event for an unknown tag, or for a &lt;<i>tag</i>,<i>event</i>&gt; combination which has no commands bound to it is allowed, such calls will be ignored.</p> </dd> 
<dt><b>::uevent::list</b></dt> 
<dd>In this form the command returns a list containing the names of all tags which have events with commands bound to them.</dd> 
<dt><b>::uevent::list</b> <i>tag</i></dt> 
<dd>In this format the command returns a list containing the names of all events for the <i>tag</i> with commands bound to them. Specifying an unknown tag, i.e. a tag without event and commands, will cause the command to throw an error.</dd> 
<dt><b>::uevent::list</b> <i>tag</i> <i>event</i></dt> 
<dd>In this format the command returns a list containing all commands bound to the <i>event</i> for the <i>tag</i>. Specifying an unknown tag or unknown event, will cause the command to throw an error.</dd> 
<dt><b>::uevent::watch::tag::add</b> <i>pattern</i> <i>command</i></dt> 
<dd>This command sets up a sort of reverse events. Events generated, i.e. the <i>command</i> prefix invoked, when observers bind to and unbind from specific tags. <p>Note that the command prefix is only invoked twice per tag, first when the first command is bound to any event of the tag, and second when the last command bound to the tag is removed.</p> <p>The signature of the <i>command</i> prefix is</p> </dd>
</dl> <dl> 
<dt><b>{*}command</b> <b>bound</b> <i>tag</i></dt> 
 
<dt><b>{*}command</b> <b>unbound</b> <i>tag</i></dt> 

</dl> <p>The result of the command is a token representing the watcher.</p>
<dl> 
<dt><b>::uevent::watch::tag::remove</b> <i>token</i></dt> 
<dd>This command removes a watcher for (un)bind events on tags. <p>The result of the command is the empty string.</p> </dd> 
<dt><b>::uevent::watch::event::add</b> <i>tag_pattern</i> <i>event_pattern</i> <i>command</i></dt> 
<dd>This command sets up a sort of reverse events. Events generated, i.e. the <i>command</i> prefix invoked, when observers bind to and unbind from specific combinations of tags and events. <p>Note that the command prefix is only invoked twice per tag/event combination, first when the first command is bound to it, and second when the last command bound to the it is removed.</p> <p>The signature of the <i>command</i> prefix is</p> </dd>
</dl> <dl> 
<dt><b>{*}command</b> <b>bound</b> <i>tag</i> <i>event</i></dt> 
 
<dt><b>{*}command</b> <b>unbound</b> <i>tag</i> <i>event</i></dt> 

</dl> <p>The result of the command is a token representing the watcher.</p>
<dl> 
<dt><b>::uevent::watch::event::remove</b> <i>token</i></dt> 
<dd>This command removes a watcher for (un)bind events on tag/event combinations. <p>The result of the command is the empty string.</p> </dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>uevent</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>SEE ALSO</h2>
<p>hook(3tcl)</p> <h2>KEYWORDS</h2>
<p>bind, event, generate event, hook, unbind</p> <h2>CATEGORY</h2>
<p>Programming tools</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2007-2012 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
