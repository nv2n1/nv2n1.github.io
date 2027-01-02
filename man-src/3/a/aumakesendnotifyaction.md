---
title: "AuMakeSendNotifyAction(3)"
name: "aumakesendnotifyaction"
section: "3"
letter: "a"
url: "/docs/linux/man/3-aumakesendnotifyaction/"
description: "AuMakeSendNotifyAction"
---

<h2><b>Name</b></h2>
<p><b>AuMakeSendNotifyAction</b> - initialize an action</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;
AuMakeSendNotifyAction(action, trigger_state, trigger_prev_state, trigger_reason)
AuElementAction action; /* RETURN */
unsigned char trigger_state;
unsigned char trigger_prev_state;
unsigned char trigger_reason;</code></pre><h2><b>Arguments</b></h2>
<dl> 
<dt><i>action</i></dt> 
<dd>Returns the initialized action.</dd> 
<dt><i>trigger_state</i></dt> 
<dd>Specifies the state that triggers the action. This must be one of thses constants: <b>AuStateStop</b>, <b>AuStateStart</b>, or <b>AuStatePause</b>.</dd> 
<dt><i>trigger_prev_state</i></dt> 
<dd>Specifies the previous state for the trigger. This must be one of thses constants: <b>AuStateStop</b>, <b>AuStateStart</b>, <b>AuStatePause</b>, or <b>AuStateAny</b>.</dd> 
<dt><i>trigger_reason</i></dt> 
<dd>Specifies the reason for the action. This must be one of these constants: <b>AuReasonUser</b>, <b>AuReasonUnderrun</b>, <b>AuReasonOverrun</b>, <b>AuReasonEOF</b>, <b>AuReasonWatermark</b>, <b>AuReasonHardware</b>, or <b>AuReasonAny</b>.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>AuMakeSendNotifyAction</b> sets the <i>action</i> field of <i>action</i> to <b>AuElementActionSendNotify</b> and initializes the other fields with the remaining arguments.</p>
<p><b>AuMakeSendNotifyAction</b> is implemented as a macro.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>AuMakeChangeStateAction</b>, <b>AuMakeNoopAction</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
