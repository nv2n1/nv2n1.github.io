---
title: "Tk::InputO(3)"
name: "tk-inputo"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-inputo/"
description: "Tk::InputO – Create and manipulate TIX InputO widgets"
---

<p>Tk::InputO – Create and manipulate TIX InputO widgets</p> <h2>SYNOPSIS</h2>
<pre><code>$inputonly = $parent-&gt;InputO(?options?);</code></pre><h2>STANDARD OPTIONS</h2>
<p>Only the following three standard options are supported by <b>InputO</b>:</p>
<p><b>cursor</b>	<b>width</b>	<b>height</b></p>
<p>See Tk::options for details of the standard options.</p> <h2>WIDGET-SPECIFIC OPTIONS</h2>
<p><b>InputO</b> does not have any widget specific options.</p> <h2>DESCRIPTION</h2>
<p>The <b>InputO</b> method creates a new window (given by the $widget argument) and makes it into a <b>InputO</b> widget. Additional options, described above, may be specified on the command line or in the option database to configure aspects of the <b>InputO</b> such as its cursor or width.</p>
<p><b>InputO</b> widgets are not visible to the user. The only purpose of <b>InputO</b> widgets are to accept inputs from the user, which can be done with the <b>bind</b> method.</p> <h2>WIDGET METHODS</h2>
<p>The <b>InputO</b> method creates a widget object. This object supports the <b>configure</b> and <b>cget</b> methods described in Tk::options which can be used to enquire and modify the options described above. The widget also inherits all the methods provided by the generic Tk::Widget class.</p> <h2>BINDINGS</h2>
<p><b>InputO</b> widgets have no default bindings.</p>
