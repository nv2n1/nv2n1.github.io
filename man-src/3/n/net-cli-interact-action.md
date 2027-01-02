---
title: "Net::CLI::Interact::Action(3)"
name: "net-cli-interact-action"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-cli-interact-action/"
description: "Net::CLI::Interact::Action – Sent data or matched response from connected device"
---

<p>Net::CLI::Interact::Action – Sent data or matched response from connected device</p> <h2>DESCRIPTION</h2>
<p>This class is used internally by Net::CLI::Interact and it's unlikely that an end-user will need to make use of Action objects directly. The interface is documented here as a matter of record.</p>
<p>An Action object represents <i>either</i> some kind of text or command to send to a connected device, <i>or</i> a regular expression matching the response from a connected device. Such Actions are built up into ActionSets which describe a conversation with the connected device.</p>
<p>If the Action is a &quot;send&quot; type, then after execution it can be cloned and augmented with the response text of the command. If the response is likely to be paged, then the Action may also store instruction in how to trigger and consume the pages.</p> <h2>INTERFACE</h2> <h3>type</h3>
<p>Denotes the kind of Action, which may be &quot;send&quot; or &quot;match&quot;.</p> <h3>value</h3>
<p>In the case of &quot;send&quot;, a String command to send to the device. In the case of &quot;match&quot;, a regular expression reference to match response from the device. In special circumstances an array reference of regular expression references is also valid, and each will be checked for a match against the device response.</p> <h3>no_ors</h3>
<p>Only applies to the &quot;send&quot; kind. Whether to skip appending the <i>output</i> <i>record separator</i> (newline) to the &quot;send&quot; command when sent to the connected device.</p> <h3>continuation</h3>
<p>Only applies to the &quot;send&quot; kind. When response output is likely to be paged, this stores an ActionSet that contains two Actions: one for the &quot;match&quot; which indicates output has paused at the end of a page, and one for the &quot;send&quot; command which triggers printing of the next page.</p> <h3>params</h3>
<p>Only applies to the &quot;send&quot; kind, and contains a list of parameters which are substituted into the &quot;value&quot; using Perl's &quot;sprintf&quot; function. Insufficient parameters causes &quot;sprintf&quot; to die.</p> <h3>num_params</h3>
<p>Only applies to the &quot;send&quot; kind, and returns the number of parameters which are required for the current &quot;value&quot;. Used for error checking when setting &quot;params&quot;.</p> <h3>response</h3>
<p>A stash for the returned prompt which matched and triggered the end of this action.</p> <h3>response_stash</h3>
<p>A stash for the returned output following a &quot;send&quot; command, but not including the matched prompt which ended the action. This slot is used by the &quot;match&quot; action as it slurps output, but the content is then transferred over to the partner &quot;send&quot; in the ActionSet.</p> <h3>prompt_hit</h3>
<p>When a command is successfully issued, the response is terminated by a prompt. However that prompt can be one of a list, defined in the Action. This slot records the regular expression from that list which was actually matched.</p> <h3>clone</h3>
<p>Returns a new Action, which is a shallow clone of the existing one. All the reference based slots will share data, but you can add (for example) a &quot;response&quot; without affecting the original Action. Used when preparing to execute an Action which has been retrieved from the Phrasebook.</p>
