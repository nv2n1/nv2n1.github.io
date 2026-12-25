---

title: "ibv_event_type_str(3)"
name: "ibv_event_type_str"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ibv_event_type_str/"
description: "ibv_event_type_str – Return string describing event_type enum value"
---

<p>ibv_event_type_str – Return string describing event_type enum value</p>
<p>ibv_node_type_str - Return string describing node_type enum value</p>
<p>ibv_port_state_str - Return string describing port_state enum value</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/verbs.h&gt;</b>
const char *ibv_event_type_str(<b>enum</b> ibv_event_type event_type);
const char *ibv_node_type_str(<b>enum</b> ibv_node_type node_type);
const char *ibv_port_state_str(<b>enum</b> ibv_port_state port_state);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p><b>ibv_node_type_str()</b> returns a string describing the node type enum value <i>node_type</i>.</p>
<p><b>ibv_port_state_str()</b> returns a string describing the port state enum value <i>port_state</i>.</p>
<p><b>ibv_event_type_str()</b> returns a string describing the event type enum value <i>event_type</i>.</p> <h2>RETURN VALUE</h2>
<p>These functions return a constant string that describes the enum value passed as their argument.</p> <h2>AUTHOR</h2>
<p>Roland Dreier <a href="mailto:rolandd@cisco.com">rolandd@cisco.com</a></p>
