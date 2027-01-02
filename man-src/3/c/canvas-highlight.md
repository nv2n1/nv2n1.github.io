---
title: "canvas::highlight(3)"
name: "canvas-highlight"
section: "3"
letter: "c"
url: "/docs/linux/man/3-canvas-highlight/"
description: "canvas::highlight – Manage the highlighting of canvas items or item groups"
---

<p>canvas::highlight – Manage the highlighting of canvas items or item groups</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5</p><p>package require Tk 8.5</p><p>package require canvas::highlight ?0.1?</p><p>::canvas::highlight on canvas tagOrId cmd</p><p>::canvas::highlight off canvas tagOrId</p><p>{*}cmd on canvas item</p><p>{*}cmd off canvas clientdata</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides utility commands for setting up and tearing down of highlights for canvas items or item groups, the latter identified by a tag.</p> <h2>API</h2>
<dl> 
<dt><b>::canvas::highlight</b> <b>on</b> <i>canvas</i> <i>tagOrId</i> <i>cmd</i></dt> 
<dd>This command sets up a general highlight, with the items of canvas <i>canvas</i> to highlight in this manner identified by <i>tagOrId</i> and the <i>cmd</i> prefix providing the implementation, i.e. the how to perform the highlight. <p>The signature of the command prefix is described later, in section <b>Highlight callback</b>.</p> <p>The result of the command is the empty string.</p> <p>Limitations:</p> </dd>
</dl> <dl> 
<dt>[1]</dt> 
<dd>When a highlight is active no other highlight can be activated. This means that nested highlights are not possible.</dd> 
<dt>[2]</dt> 
<dd>The system may break if a highlight is removed from within its highlight callback.</dd>
</dl> <dl> 
<dt><b>::canvas::highlight</b> <b>off</b> <i>canvas</i> <i>tagOrId</i></dt> 
<dd>This command removes any highlight set on the items of canvas <i>canvas</i> identified by <i>tagOrId</i>. <p>The result of the command is the empty string.</p> </dd>
</dl> <h3>HIGHLIGHT CALLBACK</h3>
<p>The highlight callback is a command prefix invoked in the following two ways:</p>
<dl> 
<dt><b>{*}cmd</b> <b>on</b> <i>canvas</i> <i>item</i></dt> 
<dd>This form is invoked when the mouse has entered (one of) the item(s) the highlight was set up for. The callback now has to perform any reconfiguration necessary to highlight the item (group). <p>The result of the command can be anything. It is stored by the system as client information and passed unchanged to the un-highlight callback for its use. In this manner the highlight callback is able to maintain custom state from highlighting to un-highlighting.</p> <p>Note that the callback does not have to maintain state, nor does it have to actually reconfigure the item (group). In the latter case the callback simply serves as easy enter/leave notification.</p> </dd> 
<dt><b>{*}cmd</b> <b>off</b> <i>canvas</i> <i>clientdata</i></dt> 
<dd>This form is invoked when the mouse has left (one of) the item(s) of the currently active the highlight. The callback now has to perform any reconfiguration necessary to un-highlight the item (group). <p>The result of the command must be a boolean value with the usual value to be <b>true</b>. By returning <b>false</b> instead the callback can veto the removal of the highlight.</p> </dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>canvas</i> of the <i>Tklib Trackers</i> [http://core.tcl.tk/tklib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p> <h2>KEYWORDS</h2>
<p>canvas, enter callback, highlighting, leave callback</p>
