---
title: "SoTranReceiver(3)"
name: "sotranreceiver"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sotranreceiver/"
description: "SoTranReceiver – interprets database changes for transcription"
---

<p>SoTranReceiver – interprets database changes for transcription</p> <h2>INHERITS FROM</h2>
<p>SoTranReceiver</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/misc/SoTranscribe.h&gt;</code></pre><p>Methods from class SoTranReceiver:</p><pre><code>SoTranReceiver(SoGroup *rootNode)
~SoTranReceiver()
SbBool interpret(SoInput *in)</code></pre><h2>DESCRIPTION</h2>
<p>This class is used for transcribing Inventor data. Transcription is the process of packaging changes to a database and sending them over a &quot;wire&quot; to another database.</p>
<p>The <b>SoTranReceiver</b> class is used on the receiving side of transcription. It interprets changes to a Inventor database packaged up by an <b>SoTranSender</b>.</p> <h2>METHODS</h2><p><b>	</b><b></b><b>SoTranReceiver</b><b>(SoGroup *rootNode)</b> <br/> <br/> The constructor takes a pointer to an SoGroup instance that is the root node of the scene graph on the receiving end. All changes to the database are made relative to this root.</p>
<p> <br/> <br/> <b>	</b><b></b><b>~SoTranReceiver</b><b>()</b> <br/> <br/> Destructor.</p>
<p> <br/> <br/> <b>SbBool	</b><b></b><b>interpret</b><b>(SoInput *in)</b> <br/> <br/> Interprets the transcription commands found in the given input stream. Returns FALSE on any error. Note: some errors (such as invalid node references) are recoverable, while others (such as syntax errors) are not.</p>
 <h2>SEE ALSO</h2>
<p><b>SoInput, SoTranSender</b></p>
