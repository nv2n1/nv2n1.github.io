---
title: "SoTranSender(3)"
name: "sotransender"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sotransender/"
description: "SoTranSender – sends database changes for transcription"
---

<p>SoTranSender – sends database changes for transcription</p> <h2>INHERITS FROM</h2>
<p>SoTranSender</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/misc/SoTranscribe.h&gt;</code></pre><p>Methods from class SoTranSender:</p><pre><code>SoTranSender(SoOutput *output)
~SoTranSender()
SoOutput * getOutput() const
void insert(SoNode *node)
void insert(SoNode *node, SoNode *parent, int n)
void remove(SoNode *parent, int n)
void replace(SoNode *parent, int n, SoNode *newNode)
void modify(SoNode *node)
void prepareToSend()</code></pre><h2>DESCRIPTION</h2>
<p>This class is used for transcribing Inventor data. Transcription is the process of packaging changes to a database and sending them over a &quot;wire&quot; to another database.</p>
<p>The <b>SoTranSender</b> class is used on the sending side of transcription. It packages up changes to a Inventor database into a file or memory area defined by an <b>SoOutput</b> instance. It supports a limited set of changes to a database; each change is stored as a command in the transcription area. The <b>SoTranReceiver</b> class can be used at the other end to interpret the transcribed commands.</p> <h2>METHODS</h2><p><b>	</b><b></b><b>SoTranSender</b><b>(SoOutput *output)</b> <br/> <br/> The constructor takes a pointer to an <b>SoOutput</b> instance that determines what the transcription area is (file or memory).</p>
<p> <br/> <br/> <b>	</b><b></b><b>~SoTranSender</b><b>()</b> <br/> <br/> Destructor.</p>
<p> <br/> <br/> <b>SoOutput *	</b><b></b><b>getOutput</b><b>() const</b> <br/> <br/> Returns pointer to current <b>SoOutput</b> instance.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>insert</b><b>(SoNode *node)</b> <br/> <br/> Adds an INSERT command to the transcription area. The given node will be added as the last child of the root node on the receiving end.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>insert</b><b>(SoNode *node, SoNode *parent, int n)</b> <br/> <br/> Adds an INSERT command to the transcription area. The given node will be added as the <b>n</b>th child of the given parent node on the receiving end. A NULL parent node causes the node to be added to the receiving end's root node.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>remove</b><b>(SoNode *parent, int n)</b> <br/> <br/> Adds a REMOVE command to the transcription area. The <b>n</b>th child of the given (non-NULL) parent node on the receiving end will be removed.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>replace</b><b>(SoNode *parent, int n, SoNode *newNode)</b> <br/> <br/> Adds a REPLACE command to the transcription area. The <b>n</b>th child of the given (non-NULL) parent node on the receiving end will be replaced with <b>newNode</b>.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>modify</b><b>(SoNode *node)</b> <br/> <br/> Adds a MODIFY command to the transcription area. Updates the field data for the given node to the new contents. Note that this changes only field data; children of groups are not affected, nor is any non-field instance data.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>prepareToSend</b><b>()</b> <br/> <br/> Prepares a <b>SoTranSender</b> instance for transcription, making sure the transcription area is complete and all packaged to go. This must be called before the transcription can be performed.</p>
 <h2>SEE ALSO</h2>
<p><b>SoOutput, SoTranReceiver</b></p>
