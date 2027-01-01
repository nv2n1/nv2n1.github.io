---
title: "control(3)"
name: "control"
section: "3"
letter: "c"
url: "/docs/linux/man/3-control/"
description: "control – Procedures for control flow structures."
---

<p>control – Procedures for control flow structures.</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require control ?0.1.4?</p><p>control::control command option ?arg arg ...?</p><p>control::assert expr ?arg arg ...?</p><p>control::do body ?option test?</p><p>control::no-op ?arg arg ...?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>control</b> package provides a variety of commands that provide additional flow of control structures beyond the built-in ones provided by Tcl. These are commands that in many programming languages might be considered <i>keywords</i>, or a part of the language itself. In Tcl, control flow structures are just commands like everything else.</p> <h2>COMMANDS</h2>
<dl> 
<dt><b>control::control</b> <i>command</i> <i>option</i> ?<i>arg arg ...</i>?</dt> 
<dd>The <b>control</b> command is used as a configuration command for customizing the other public commands of the control package. The <i>command</i> argument names the command to be customized. The set of valid <i>option</i> and subsequent arguments are determined by the command being customized, and are documented with the command.</dd> 
<dt><b>control::assert</b> <i>expr</i> ?<i>arg arg ...</i>?</dt> 
<dd>When disabled, the <b>assert</b> command behaves exactly like the <b>no-op</b> command. <p>When enabled, the <b>assert</b> command evaluates <i>expr</i> as an expression (in the same way that <b>expr</b> evaluates its argument). If evaluation reveals that <i>expr</i> is not a valid boolean expression (according to [<b>string is boolean -strict</b>]), an error is raised. If <i>expr</i> evaluates to a true boolean value (as recognized by <b>if</b>), then <b>assert</b> returns an empty string. Otherwise, the remaining arguments to <b>assert</b> are used to construct a message string. If there are no arguments, the message string is &quot;assertion failed: $expr&quot;. If there are arguments, they are joined by <b>join</b> to form the message string. The message string is then appended as an argument to a callback command, and the completed callback command is evaluated in the global namespace.</p> <p>The <b>assert</b> command can be customized by the <b>control</b> command in two ways:</p> <p>[<b>control::control assert enabled</b> ?<i>boolean</i>?] queries or sets whether <b>control::assert</b> is enabled. When called without a <i>boolean</i> argument, a boolean value is returned indicating whether the <b>control::assert</b> command is enabled. When called with a valid boolean value as the <i>boolean</i> argument, the <b>control::assert</b> command is enabled or disabled to match the argument, and an empty string is returned.</p> <p>[<b>control::control assert callback</b> ?<i>command</i>?] queries or sets the callback command that will be called by an enabled <b>assert</b> on assertion failure. When called without a <i>command</i> argument, the current callback command is returned. When called with a <i>command</i> argument, that argument becomes the new assertion failure callback command. Note that an assertion failure callback command is always defined, even when <b>assert</b> is disabled. The default callback command is [<b>return -code error</b>].</p> <p>Note that <b>control::assert</b> has been written so that in combination with [<b>namespace import</b>], it is possible to use enabled <b>assert</b> commands in some namespaces and disabled <b>assert</b> commands in other namespaces at the same time. This capability is useful so that debugging efforts can be independently controlled module by module.</p>  </dd>
</dl> <pre>% package require control
% control::control assert enabled 1
% namespace eval one namespace import ::control::assert
% control::control assert enabled 0
% namespace eval two namespace import ::control::assert
% one::assert {1 == 0}
assertion failed: 1 == 0
% two::assert {1 == 0}
</pre> <dl> 
<dt><b>control::do</b> <i>body</i> ?<i>option test</i>?</dt> 
<dd>The <b>do</b> command evaluates the script <i>body</i> repeatedly <i>until</i> the expression <i>test</i> becomes true or as long as (<i>while</i>) <i>test</i> is true, depending on the value of <i>option</i> being <b>until</b> or <b>while</b>. If <i>option</i> and <i>test</i> are omitted the body is evaluated exactly once. After normal completion, <b>do</b> returns an empty string. Exceptional return codes (<b>break</b>, <b>continue</b>, <b>error</b>, etc.) during the evaluation of <i>body</i> are handled in the same way the <b>while</b> command handles them, except as noted in <b>LIMITATIONS</b>, below.</dd> 
<dt><b>control::no-op</b> ?<i>arg arg ...</i>?</dt> 
<dd>The <b>no-op</b> command takes any number of arguments and does nothing. It returns an empty string.</dd>
</dl> <h2>LIMITATIONS</h2>
<p>Several of the commands provided by the <b>control</b> package accept arguments that are scripts to be evaluated. Due to fundamental limitations of Tcl's <b>catch</b> and <b>return</b> commands, it is not possible for these commands to properly evaluate the command [<b>return -code $code</b>] within one of those script arguments for any value of <i>$code</i> other than <i>ok</i>. In this way, the commands of the <b>control</b> package are limited as compared to Tcl's built-in control flow commands (such as <b>if</b>, <b>while</b>, etc.) and those control flow commands that can be provided by packages coded in C. An example of this difference:</p>
 <pre>% package require control
% proc a {} {while 1 {return -code error a}}
% proc b {} {control::do {return -code error b} while 1}
% catch a
1
% catch b
0
</pre> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>control</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>SEE ALSO</h2>
<p>break, continue, expr, if, join, namespace, return, string, while</p> <h2>KEYWORDS</h2>
<p>assert, control, do, flow, no-op, structure</p> <h2>CATEGORY</h2>
<p>Programming tools</p>
