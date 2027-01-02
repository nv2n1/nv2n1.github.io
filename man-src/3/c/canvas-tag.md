---
title: "canvas::tag(3)"
name: "canvas-tag"
section: "3"
letter: "c"
url: "/docs/linux/man/3-canvas-tag/"
description: "canvas::tag – Easier management of the tags on canvas items or item groups"
---

<p>canvas::tag – Easier management of the tags on canvas items or item groups</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5</p><p>package require Tk 8.5</p><p>package require canvas::tag ?0.1?</p><p>::canvas::tag append canvas tagOrId tag...</p><p>::canvas::tag prepend canvas tagOrId tag...</p><p>::canvas::tag append canvas tagOrId index tag...</p><p>::canvas::tag remove canvas tagOrId tag...</p><p>::canvas::tag match canvas tagOrId pattern</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides utility commands for easier management of the tag lists associated with canvas items or item groups.</p>
<p>The problem with the existing canvas API is that a tag list can only be set as a whole, making adding and removing of tags from such lists relatively complex operations reading the current tag list, modifying it, and then writing the changed list back.</p>
<p>The commands provided by this package hide all this complexity from the user.</p> <h2>API</h2>
<dl> 
<dt><b>::canvas::tag</b> <b>append</b> <i>canvas</i> <i>tagOrId</i> <i>tag</i>...</dt> 
<dd>This command adds the tags <i>tag</i>... to the tag list for the items identified by the <i>tagOrId</i> in the <i>canvas</i> widget. The new tags are added at the end of the list. <p>The result of the command is the empty string.</p> </dd> 
<dt><b>::canvas::tag</b> <b>prepend</b> <i>canvas</i> <i>tagOrId</i> <i>tag</i>...</dt> 
<dd>This command adds the tags <i>tag</i>... to the tag list for the items identified by the <i>tagOrId</i> in the <i>canvas</i> widget. The new tags are added at the beginning of the list. <p>The result of the command is the empty string.</p> </dd> 
<dt><b>::canvas::tag</b> <b>append</b> <i>canvas</i> <i>tagOrId</i> <i>index</i> <i>tag</i>...</dt> 
<dd>This command adds the tags <i>tag</i>... to the tag list for the items identified by the <i>tagOrId</i> in the <i>canvas</i> widget. The new tags are inserted before the element at <i>index</i>. <p><i>index</i> <b>0</b> refers to the beginning of the list.</p> <p><i>index</i> <b>end</b> refers to after the end of the list.</p> <p>The result of the command is the empty string.</p> </dd> 
<dt><b>::canvas::tag</b> <b>remove</b> <i>canvas</i> <i>tagOrId</i> <i>tag</i>...</dt> 
<dd>This command removes the named tags <i>tag</i>... from the tag list for the items identified by the <i>tagOrId</i> in the <i>canvas</i> widget. <p>The result of the command is the empty string.</p> </dd> 
<dt><b>::canvas::tag</b> <b>match</b> <i>canvas</i> <i>tagOrId</i> <i>pattern</i></dt> 
<dd>This command finds all tags for the items identified by the <i>tagOrId</i> in the <i>canvas</i> widget which match the glob <i>pattern</i>. <p>The result of the command is a list of the matching tags. Which may be empty.</p> </dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>canvas</i> of the <i>Tklib Trackers</i> [http://core.tcl.tk/tklib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p> <h2>KEYWORDS</h2>
<p>append tag, canvas, insert tag, remove tag, tags</p>
