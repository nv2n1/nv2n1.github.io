---
title: "Net::CLI::Interact::ActionSet(3)"
name: "net-cli-interact-actionset"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-cli-interact-actionset/"
description: "Net::CLI::Interact::ActionSet – Conversation of Send and Match Actions"
---

<p>Net::CLI::Interact::ActionSet – Conversation of Send and Match Actions</p> <h2>DESCRIPTION</h2>
<p>This class is used internally by Net::CLI::Interact and it's unlikely that an end-user will need to make use of ActionSet objects directly. The interface is documented here as a matter of record.</p>
<p>An ActionSet comprises a sequence (usefully, two or more) of Actions which describe a conversation with a connected network device. Actions will alternate between type &quot;send&quot; and &quot;match&quot;, perhaps not in their original Phrasebook definition, but certainly by the time they are used.</p>
<p>If the first Action is of type &quot;send&quot; then the ActionSet is a normal sequence of &quot;send a command&quot; then &quot;match a response&quot;, perhaps repeated. If the first Action is of type &quot;match&quot; then the ActionSet represents a &quot;continuation&quot;, which is the method of dealing with paged output.</p> <h2>INTERFACE</h2> <h3>default_continuation</h3>
<p>An ActionSet (&quot;match&quot; then &quot;send&quot;) which will be available for use on all commands sent from this ActionSet. An alternative to explicitly describing the Continuation sequence within the Phrasebook.</p> <h3>current_match</h3>
<p>A stash for the current Prompt (regular expression reference) which Net::CLI::Interact expects to see after each command. This is passed into the constructor and is used when padding Match Actions into the ActionSet (see &quot;execute&quot;, below).</p> <h3>clone</h3>
<p>Returns a new ActionSet which is a shallow clone of the existing one. All the reference based slots will share data, but you can add (for example) a &quot;current_match&quot; without affecting the original ActionSet. Used when preparing to execute an ActionSet which has been retrieved from the Phrasebook.</p> <h3>apply_params</h3>
<p>Accepts a list of parameters which will be used when &quot;sprintf&quot; is called on each Send Action in the set. You must supply sufficient parameters as a list for <i>all</i> Send Actions in the set, and they will be popped off and stashed with the Action(s) according to how many are required.</p> <h3>register_callback</h3>
<p>Allows the Transport to be registered such that when the ActionSet is executed, commands are sent to the registered callback subroutine. May be called more than once, and on execution each of the callbacks will be run, in turn and in order.</p> <h3>execute</h3>
<p>The business end of this class, where the sequence of Actions is prepared for execution and then control passed to the Transport. This process is split into a number of phases:</p>
<dl> 
<dt>Pad &quot;send&quot; with &quot;match&quot;</dt> 
<dd>The Phrasebook allows missing out of the Match statements between Send statements, when they are expected to be the same as the &quot;current_match&quot;. This phase inserts Match statements to restore a complete ActionSet definition.</dd> 
<dt>Forward &quot;continuation&quot; to &quot;match&quot;</dt> 
<dd>In the Phrasebook a user defines a Continuation (&quot;match&quot;, then &quot;send&quot;) following a Send statement (because it deals with the response to the sent command). However they are actually used by the Match, as it's the Match which captures output. <p>This phase copies Continuation ActionSets from Send statements to following Match statements in the ActionSet. It also performs a similar action using the &quot;default_continuation&quot; if one is set and there's no existing Continuation configured.</p> </dd> 
<dt>Callback(s)</dt> 
<dd>Here the registered callbacks are executed (i.e. data is sent to the Transport).</dd> 
<dt>Marshall Responses</dt> 
<dd>Finally, responses which are stashed in the Match Actions are copied back to the Send actions, as more logically they are responses to commands sent. The ActionSet is now ready for access to retrieve the &quot;last_response&quot; from the device.</dd>
</dl> <h2>COMPOSITION</h2>
<p>See the following for further interface details:</p>
<dl> 
<dt>•</dt> 
<dd>Net::CLI::Interact::Role::Iterator</dd>
</dl>
