---
title: "SoNodeKit(3)"
name: "sonodekit"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sonodekit/"
description: "SoNodeKit – initializes nodekit classes"
---

<p>SoNodeKit – initializes nodekit classes</p> <h2>INHERITS FROM</h2>
<p>SoNodeKit</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/nodekits/SoNodeKit.h&gt;</code></pre><p>Methods from class SoNodeKit:</p><pre><code>static void init()</code></pre><h2>DESCRIPTION</h2>
<p>This class is used to initialize all nodekit classes.</p> <h2>METHODS</h2><p><b>static void	</b><b></b><b>init</b><b>()</b> <br/> <br/> Initialize all nodekit classes by registering them with the database. This function needs to be called before <i>any</i> other nodekit class may be constructed or accessed. Note that this is called automatically by <b>SoInteraction::init()</b> and <b>SoXt::init()</b>, so if you have made either of these calls, there is no need to call <b>SoNodeKit::init()</b> directly.</p>
 <h2>SEE ALSO</h2>
<p><b>SoAppearanceKit, SoBaseKit, SoCameraKit, SoInteraction, SoLightKit, SoNodeKitDetail, SoNodeKitListPart, SoNodeKitPath, SoNodekitCatalog, SoSceneKit, SoSeparatorKit, SoShapeKit, SoWrapperKit, SoXt</b></p>
