---
title: "SoInteraction(3)"
name: "sointeraction"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sointeraction/"
description: "SoInteraction – initializes Inventor interaction classes"
---

<p>SoInteraction – initializes Inventor interaction classes</p> <h2>INHERITS FROM</h2>
<p>SoInteraction</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/SoInteraction.h&gt;</code></pre><p>Methods from class SoInteraction:</p><pre><code>static void init()</code></pre><h2>DESCRIPTION</h2>
<p><b>SoInteraction</b> consists of one static function which initializes all Inventor interaction classes, as well as nodekits and the database. Note that <b>SoInteraction::init()</b> is already called by <b>SoXt::init()</b>.</p> <h2>METHODS</h2><p><b>static void	</b><b></b><b>init</b><b>()</b> <br/> <br/> This calls <b>SoDB::init()</b> and <b>SoNodeKit::init()</b>, calls <b>initClasses()</b> on <b>SoDragger</b>, and calls <b>initClass()</b> on the following classes: <b>SoAntiSquish</b>, <b>SoBoxHighlightRenderAction</b>, <b>SoCenterballManip</b>, <b>SoDirectionalLightManip</b>, <b>SoHandleBoxManip</b>, <b>SoInteractionKit</b>, <b>SoJackManip</b>, <b>SoLineHighlightRenderAction</b>, <b>SoPointLightManip</b>, <b>SoSelection</b>, <b>SoSpotLightManip</b>, <b>SoSurroundScale</b>, <b>SoTabBoxManip</b>, <b>SoTrackballManip</b>, <b>SoTransformBoxManip</b>, and <b>SoTransformManip</b>.</p>
 <h2>SEE ALSO</h2>
<p><b>SoDB, SoNodeKit, SoXt</b></p>
