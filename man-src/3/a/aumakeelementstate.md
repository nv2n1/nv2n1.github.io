---
title: "AuMakeElementState(3)"
name: "aumakeelementstate"
section: "3"
letter: "a"
url: "/docs/linux/man/3-aumakeelementstate/"
description: "AuMakeElementState"
---

<h2><b>Name</b></h2>
<p><b>AuMakeElementState</b> - initialize an element state structure</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;
AuMakeElementState(state, flow, element_num, state)
AuElementState *state; /* RETURN */
AuFlowID flow;
unsigned char element_num;
unsigned char state;</code></pre><h2><b>Arguments</b></h2>
<dl> 
<dt><i>state</i></dt> 
<dd>Returns the initialized element state structure.</dd> 
<dt><i>flow</i></dt> 
<dd>Specifies the ID of the flow.</dd> 
<dt><i>element_num</i></dt> 
<dd>Specifies the index of the element in <i>flow</i>. Use <b>AuElementAll</b> to specify the flow.</dd> 
<dt><i>state</i></dt> 
<dd>Specifies the state of the element. This should be one of thses constants: <b>AuStateStop</b>, <b>AuStateStart</b>, or <b>AuStatePause</b>.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>AuMakeElementState</b> initializes an <b>AuElementState</b> structure for use in a subsequent call to <b>AuGetElementStates</b> or <b>AuSetElementStates</b>.</p>
<p><b>AuMakeElementState</b> is implemented as a macro.</p> <h2><b>Errors</b></h2>
<p><b>AuBadFlow</b>, <b>AuBadElement</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
