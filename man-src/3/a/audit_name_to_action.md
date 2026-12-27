---
title: "audit_name_to_action(3)"
name: "audit_name_to_action"
section: "3"
letter: "a"
url: "/docs/linux/man/3-audit_name_to_action/"
description: "audit_name_to_action, audit_action_to_name – Convert the action name to the numeric action value to each other"
---

<p>audit_name_to_action, audit_action_to_name – Convert the action name to the numeric action value to each other</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libaudit.h&gt;
int audit_name_to_action(const char *action);
const char *audit_action_to_name(int action);</code></pre><h2>DESCRIPTION</h2>
<p><b>audit_name_to_action</b>() converts the action name (&quot;never&quot;, &quot;possible&quot;, &quot;always&quot;) to the numeric action value (AUDIT_NEVER, AUDIT_POSSIBLE, AUDIT_ALWAYS). <i>action</i> is the action name.</p>
<p><b>audit_action_to_name</b>() converts the numeric action value (AUDIT_NEVER, AUDIT_POSSIBLE, AUDIT_ALWAYS) to the action name (&quot;never&quot;, &quot;possible&quot;, &quot;always&quot;). <i>action</i> is the numeric action value</p>
 <h2>RETURN VALUE</h2>
<p><b>audit_name_to_action</b>() returns -1 if an error occurs; otherwise, the return value is the numeric action value.</p>
<p><b>audit_action_to_name</b>() returns NULL if an error occurs; otherwise, the return value is the action name.</p>
 <h2>AUTHOR</h2>
<p>Steve Grubb</p>
