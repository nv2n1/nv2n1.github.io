---
title: "rte_port_in_action_profile_action_register(3)"
name: "rte_port_in_action_profile_action_register"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_port_in_action_profile_action_register/"
description: "rte_port_in_action.h"
---

<p>rte_port_in_action.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;rte_compat.h&gt;
#include &lt;rte_table_hash.h&gt;
#include 'rte_pipeline.h'</code></pre><h3>Data Structures</h3><p>struct rte_port_in_action_fltr_config struct rte_port_in_action_fltr_params struct rte_port_in_action_lb_config struct rte_port_in_action_lb_params</p><h3>Macros</h3><pre><code>#define RTE_PORT_IN_ACTION_FLTR_KEY_SIZE 16
#define RTE_PORT_IN_ACTION_LB_KEY_SIZE_MIN 8
#define RTE_PORT_IN_ACTION_LB_KEY_SIZE_MAX 64
#define RTE_PORT_IN_ACTION_LB_TABLE_SIZE 16</code></pre><h3>Enumerations</h3><p>enum rte_port_in_action_type { RTE_PORT_IN_ACTION_FLTR = 0, RTE_PORT_IN_ACTION_LB }</p><h3>Functions</h3><pre><code>__rte_experimental struct rte_port_in_action_profile * rte_port_in_action_profile_create (uint32_t socket_id)
__rte_experimental int rte_port_in_action_profile_free (struct rte_port_in_action_profile *profile)
__rte_experimental int rte_port_in_action_profile_action_register (struct rte_port_in_action_profile *profile, enum rte_port_in_action_type type, void *action_config)
__rte_experimental int rte_port_in_action_profile_freeze (struct rte_port_in_action_profile *profile)
__rte_experimental struct rte_port_in_action * rte_port_in_action_create (struct rte_port_in_action_profile *profile, uint32_t socket_id)
__rte_experimental int rte_port_in_action_free (struct rte_port_in_action *action)
__rte_experimental int rte_port_in_action_params_get (struct rte_port_in_action *action, struct rte_pipeline_port_in_params *params)
__rte_experimental int rte_port_in_action_apply (struct rte_port_in_action *action, enum rte_port_in_action_type type, void *action_params)</code></pre><h2>Detailed Description</h2>
<p>RTE Pipeline Input Port Actions</p>

<p>This API provides a common set of actions for pipeline input ports to speed up application development.</p>

<p>Each pipeline input port can be assigned an action handler to be executed on every input packet during the pipeline execution. The pipeline library allows the user to define his own input port actions by providing customized input port action handler. While the user can still follow this process, this API is intended to provide a quicker development alternative for a set of predefined actions.</p>

<p>The typical steps to use this API are:</p>
<ul> <li>Define an input port action profile. This is a configuration template that can potentially be shared by multiple input ports from the same or different pipelines, with different input ports from the same pipeline able to use different action profiles. For every input port using a given action profile, the profile defines the set of actions and the action configuration to be executed by the input port. API functions: <b>rte_port_in_action_profile_create()</b>, <b>rte_port_in_action_profile_action_register()</b>, <b>rte_port_in_action_profile_freeze()</b>.</li> <li>Instantiate the input port action profile to create input port action objects. Each pipeline input port has its own action object. API functions: <b>rte_port_in_action_create()</b>.</li> <li>Use the input port action object to generate the input port action handler invoked by the pipeline. API functions: <b>rte_port_in_action_params_get()</b>.</li> <li>Use the input port action object to generate the internal data structures used by the input port action handler based on given action parameters. API functions: <b>rte_port_in_action_apply()</b>.</li>
</ul>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice</p>
<p>Definition in file <b>rte_port_in_action.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_PORT_IN_ACTION_FLTR_KEY_SIZE 16</h3>
<p>RTE_PORT_IN_ACTION_FLTR Filter key size (number of bytes)</p>
<p>Definition at line <b>73</b> of file <b>rte_port_in_action.h</b>.</p> <h3>#define RTE_PORT_IN_ACTION_LB_KEY_SIZE_MIN 8</h3>
<p>RTE_PORT_IN_ACTION_LB Load balance key size min (number of bytes).</p>
<p>Definition at line <b>113</b> of file <b>rte_port_in_action.h</b>.</p> <h3>#define RTE_PORT_IN_ACTION_LB_KEY_SIZE_MAX 64</h3>
<p>Load balance key size max (number of bytes).</p>
<p>Definition at line <b>116</b> of file <b>rte_port_in_action.h</b>.</p> <h3>#define RTE_PORT_IN_ACTION_LB_TABLE_SIZE 16</h3>
<p>Load balance table size.</p>
<p>Definition at line <b>119</b> of file <b>rte_port_in_action.h</b>.</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>rte_port_in_action_type</b></h3>
<p>Input port actions.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_PORT_IN_ACTION_FLTR </i></b></dt> 
<dd>Filter selected input packets.</dd> 
<dt><b><i>RTE_PORT_IN_ACTION_LB </i></b></dt> 
<dd>Load balance.</dd>
</dl>
<p>Definition at line <b>61</b> of file <b>rte_port_in_action.h</b>.</p> <h2>Function Documentation</h2> <h3>__rte_experimental struct rte_port_in_action_profile * rte_port_in_action_profile_create (uint32_t socket_id)</h3>
<p>Input port action profile create.</p>

<p><b>Parameters</b></p>
<p><i>socket_id</i> CPU socket ID for the internal data structures memory allocation.</p>
<p><b>Returns</b></p>
<p>Input port action profile handle on success, NULL otherwise.</p> <h3>__rte_experimental int rte_port_in_action_profile_free (struct rte_port_in_action_profile * profile)</h3>
<p>Input port action profile free.</p>

<p><b>Parameters</b></p>
<p><i>profile</i> Input port action profile handle (needs to be valid). If profile is NULL, no operation is performed.</p>
<p><b>Returns</b></p>
<p>Always zero.</p> <h3>__rte_experimental int rte_port_in_action_profile_action_register (struct rte_port_in_action_profile * profile, enum <b>rte_port_in_action_type</b> type, void * action_config)</h3>
<p>Input port action profile action register.</p>

<p><b>Parameters</b></p>
<p><i>profile</i> Input port action profile handle (needs to be valid and not in frozen state).
<br/>
<i>type</i> Specific input port action to be registered for <i>profile</i>.
<br/>
<i>action_config</i> Configuration for the <i>type</i> action. If struct rte_port_in_action_*type*_config is defined, it needs to point to a valid instance of this structure, otherwise it needs to be set to NULL.</p>
<p><b>Returns</b></p>
<p>Zero on success, non-zero error code otherwise.</p> <h3>__rte_experimental int rte_port_in_action_profile_freeze (struct rte_port_in_action_profile * profile)</h3>
<p>Input port action profile freeze.</p>

<p>Once this function is called successfully, the given profile enters the frozen state with the following immediate effects: no more actions can be registered for this profile, so the profile can be instantiated to create input port action objects.</p>

<p><b>Parameters</b></p>
<p><i>profile</i> Input port profile action handle (needs to be valid and not in frozen state).</p>
<p><b>Returns</b></p>
<p>Zero on success, non-zero error code otherwise.</p>
<p><b>See also</b></p>
<p><b>rte_port_in_action_create()</b></p> <h3>__rte_experimental struct rte_port_in_action * rte_port_in_action_create (struct rte_port_in_action_profile * profile, uint32_t socket_id)</h3>
<p>Input port action create.</p>

<p>Instantiates the given input port action profile to create an input port action object.</p>

<p><b>Parameters</b></p>
<p><i>profile</i> Input port profile action handle (needs to be valid and in frozen state).
<br/>
<i>socket_id</i> CPU socket ID where the internal data structures required by the new input port action object should be allocated.</p>
<p><b>Returns</b></p>
<p>Handle to input port action object on success, NULL on error.</p> <h3>__rte_experimental int rte_port_in_action_free (struct rte_port_in_action * action)</h3>
<p>Input port action free.</p>

<p><b>Parameters</b></p>
<p><i>action</i> Handle to input port action object (needs to be valid). If action is NULL, no operation is performed.</p>
<p><b>Returns</b></p>
<p>Always zero.</p> <h3>__rte_experimental int rte_port_in_action_params_get (struct rte_port_in_action * action, struct <b>rte_pipeline_port_in_params</b> * params)</h3>
<p>Input port params get.</p>

<p><b>Parameters</b></p>
<p><i>action</i> Handle to input port action object (needs to be valid).
<br/>
<i>params</i> Pipeline input port parameters (needs to be pre-allocated).</p>
<p><b>Returns</b></p>
<p>Zero on success, non-zero error code otherwise.</p> <h3>__rte_experimental int rte_port_in_action_apply (struct rte_port_in_action * action, enum <b>rte_port_in_action_type</b> type, void * action_params)</h3>
<p>Input port action apply.</p>

<p><b>Parameters</b></p>
<p><i>action</i> Handle to input port action object (needs to be valid).
<br/>
<i>type</i> Specific input port action previously registered for the input port action profile of the <i>action</i> object.
<br/>
<i>action_params</i> Parameters for the <i>type</i> action. If struct rte_port_in_action_*type*_params is defined, it needs to point to a valid instance of this structure, otherwise it needs to be set to NULL.</p>
<p><b>Returns</b></p>
<p>Zero on success, non-zero error code otherwise.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
