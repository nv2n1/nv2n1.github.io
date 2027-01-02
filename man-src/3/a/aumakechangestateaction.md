---
title: "AuMakeChangeStateAction(3)"
name: "aumakechangestateaction"
section: "3"
letter: "a"
url: "/docs/linux/man/3-aumakechangestateaction/"
description: "AuMakeChangeStateAction"
---

<h2><b>Name</b></h2>
<p><b>AuMakeChangeStateAction</b> - initialize an action</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;
AuMakeChangeStateAction(action, trigger_state, trigger_prev_state, trigger_reason, flow, element_num, new_state)
AuElementAction action; /* RETURN */
unsigned char trigger_state;
unsigned char trigger_prev_state;
unsigned char trigger_reason;
AuFlowID flow;
unsigned char element_num;
unsigned char new_state;</code></pre><h2><b>Arguments</b></h2>
<dl> 
<dt><i>action</i></dt> 
<dd>Returns the initialized action.</dd> 
<dt><i>trigger_state</i></dt> 
<dd>Specifies the state that triggers the action. This must be one of these constants: <b>AuStateStop</b>, <b>AuStateStart</b>, <b>AuStatePause</b>, or <b>AuStateAny</b>.</dd> 
<dt><i>trigger_prev_state</i></dt> 
<dd>Specifies the previous state for the trigger. This must be one of these constants: <b>AuStateStop</b>, <b>AuStateStart</b>, <b>AuStatePause</b>, or <b>AuStateAny</b>.</dd> 
<dt><i>trigger_reason</i></dt> 
<dd>Specifies the reason for the action. This must be one of these constants: <b>AuReasonUser</b>, <b>AuReasonUnderrun</b>, <b>AuReasonOverrun</b>, <b>AuReasonEOF</b>, <b>AuReasonWatermark</b>, <b>AuReasonHardware</b>, or <b>AuReasonAny</b>.</dd> 
<dt><i>flow</i></dt> 
<dd>Specifies the ID of the flow to affect.</dd> 
<dt><i>element_num</i></dt> 
<dd>Specifies the index of the element to affect.</dd> 
<dt><i>new_state</i></dt> 
<dd>Specifies the new state for the flow. This must be one of thses constants: <b>AuStateStop</b>, <b>AuStateStart</b>, or <b>AuStatePause</b>.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>AuMakeChangeStateAction</b> sets the <b>action</b> field of <i>action</i> to <b>AuElementActionChangeState</b> and initializes the other fields with the remaining arguments.</p>
<p><b>AuMakeChangeStateAction</b> is implemented as a macro.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>AuMakeSendNotifyAction</b>, <b>AuMakeNoopAction</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
