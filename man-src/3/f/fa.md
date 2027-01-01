---
title: "fa(3)"
name: "fa"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fa/"
description: "grammar::fa – Create and manipulate finite automatons"
---

<p>grammar::fa – Create and manipulate finite automatons</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require snit 1.3</p><p>package require struct::list</p><p>package require struct::set</p><p>package require grammar::fa::op ?0.3?</p><p>package require grammar::fa ?0.6?</p><p>::grammar::fa faName ?=|:=|&lt;--|as|deserialize src|fromRegex re ?over??</p><p>faName option ?arg arg ...?</p><p>faName destroy</p><p>faName clear</p><p>faName = srcFA</p><p>faName --&gt; dstFA</p><p>faName serialize</p><p>faName deserialize serialization</p><p>faName states</p><p>faName state add s1 ?s2 ...?</p><p>faName state delete s1 ?s2 ...?</p><p>faName state exists s</p><p>faName state rename s snew</p><p>faName startstates</p><p>faName start add s1 ?s2 ...?</p><p>faName start remove s1 ?s2 ...?</p><p>faName start? s</p><p>faName start?set stateset</p><p>faName finalstates</p><p>faName final add s1 ?s2 ...?</p><p>faName final remove s1 ?s2 ...?</p><p>faName final? s</p><p>faName final?set stateset</p><p>faName symbols</p><p>faName symbols@ s ?d?</p><p>faName symbols@set stateset</p><p>faName symbol add sym1 ?sym2 ...?</p><p>faName symbol delete sym1 ?sym2 ...?</p><p>faName symbol rename sym newsym</p><p>faName symbol exists sym</p><p>faName next s sym ?--&gt; next?</p><p>faName !next s sym ?--&gt; next?</p><p>faName nextset stateset sym</p><p>faName is deterministic</p><p>faName is complete</p><p>faName is useful</p><p>faName is epsilon-free</p><p>faName reachable_states</p><p>faName unreachable_states</p><p>faName reachable s</p><p>faName useful_states</p><p>faName unuseful_states</p><p>faName useful s</p><p>faName epsilon_closure s</p><p>faName reverse</p><p>faName complete</p><p>faName remove_eps</p><p>faName trim ?what?</p><p>faName determinize ?mapvar?</p><p>faName minimize ?mapvar?</p><p>faName complement</p><p>faName kleene</p><p>faName optional</p><p>faName union fa ?mapvar?</p><p>faName intersect fa ?mapvar?</p><p>faName difference fa ?mapvar?</p><p>faName concatenate fa ?mapvar?</p><p>faName fromRegex regex ?over?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides a container class for <i>finite automatons</i> (Short: FA). It allows the incremental definition of the automaton, its manipulation and querying of the definition. While the package provides complex operations on the automaton (via package <b>grammar::fa::op</b>), it does not have the ability to execute a definition for a stream of symbols. Use the packages <b>grammar::fa::dacceptor</b> and <b>grammar::fa::dexec</b> for that. Another package related to this is <b>grammar::fa::compiler</b>. It turns a FA into an executor class which has the definition of the FA hardwired into it. The output of this package is configurable to suit a large number of different implementation languages and paradigms.</p>
<p>For more information about what a finite automaton is see section <b>FINITE AUTOMATONS</b>.</p> <h2>API</h2>
<p>The package exports the API described here.</p>
<dl> 
<dt><b>::grammar::fa</b> <i>faName</i> ?<b>=</b>|<b>:=</b>|<b>&lt;--</b>|<b>as</b>|<b>deserialize</b> <i>src</i>|<b>fromRegex</b> <i>re</i> ?<i>over</i>??</dt> 
<dd>Creates a new finite automaton with an associated global Tcl command whose name is <i>faName</i>. This command may be used to invoke various operations on the automaton. It has the following general form:</dd>
</dl> <dl> 
<dt><b>faName</b> <i>option</i> ?<i>arg arg ...</i>?</dt> 
<dd><i>Option</i> and the <i>arg</i>s determine the exact behavior of the command. See section <b>FA METHODS</b> for more explanations. The new automaton will be empty if no <i>src</i> is specified. Otherwise it will contain a copy of the definition contained in the <i>src</i>. The <i>src</i> has to be a FA object reference for all operators except <b>deserialize</b> and <b>fromRegex</b>. The <b>deserialize</b> operator requires <i>src</i> to be the serialization of a FA instead, and <b>fromRegex</b> takes a regular expression in the form a of a syntax tree. See <b>::grammar::fa::op::fromRegex</b> for more detail on that.</dd>
</dl> <h2>FA METHODS</h2>
<p>All automatons provide the following methods for their manipulation:</p>
<dl> 
<dt><i>faName</i> <b>destroy</b></dt> 
<dd>Destroys the automaton, including its storage space and associated command.</dd> 
<dt><i>faName</i> <b>clear</b></dt> 
<dd>Clears out the definition of the automaton contained in <i>faName</i>, but does <i>not</i> destroy the object.</dd> 
<dt><i>faName</i> <b>=</b> <i>srcFA</i></dt> 
<dd>Assigns the contents of the automaton contained in <i>srcFA</i> to <i>faName</i>, overwriting any existing definition. This is the assignment operator for automatons. It copies the automaton contained in the FA object <i>srcFA</i> over the automaton definition in <i>faName</i>. The old contents of <i>faName</i> are deleted by this operation. <p>This operation is in effect equivalent to</p>  </dd>
</dl> <pre>    <i>faName</i> <b>deserialize</b> [<i>srcFA</i> <b>serialize</b>]
</pre> <dl> 
<dt><i>faName</i> <b>--&gt;</b> <i>dstFA</i></dt> 
<dd>This is the reverse assignment operator for automatons. It copies the automation contained in the object <i>faName</i> over the automaton definition in the object <i>dstFA</i>. The old contents of <i>dstFA</i> are deleted by this operation. <p>This operation is in effect equivalent to</p>  </dd>
</dl> <pre>    <i>dstFA</i> <b>deserialize</b> [<i>faName</i> <b>serialize</b>]
</pre> <dl> 
<dt><i>faName</i> <b>serialize</b></dt> 
<dd>This method serializes the automaton stored in <i>faName</i>. In other words it returns a tcl <i>value</i> completely describing that automaton. This allows, for example, the transfer of automatons over arbitrary channels, persistence, etc. This method is also the basis for both the copy constructor and the assignment operator. <p>The result of this method has to be semantically identical over all implementations of the <b>grammar::fa</b> interface. This is what will enable us to copy automatons between different implementations of the same interface.</p> <p>The result is a list of three elements with the following structure:</p> </dd>
</dl> <dl> 
<dt>[1]</dt> 
<dd>The constant string <b>grammar::fa</b>.</dd> 
<dt>[2]</dt> 
<dd>A list containing the names of all known input symbols. The order of elements in this list is not relevant.</dd> 
<dt>[3]</dt> 
<dd>The last item in the list is a dictionary, however the order of the keys is important as well. The keys are the states of the serialized FA, and their order is the order in which to create the states when deserializing. This is relevant to preserve the order relationship between states. <p>The value of each dictionary entry is a list of three elements describing the state in more detail.</p> </dd>
</dl> <dl> 
<dt>[1]</dt> 
<dd>A boolean flag. If its value is <b>true</b> then the state is a start state, otherwise it is not.</dd> 
<dt>[2]</dt> 
<dd>A boolean flag. If its value is <b>true</b> then the state is a final state, otherwise it is not.</dd> 
<dt>[3]</dt> 
<dd>The last element is a dictionary describing the transitions for the state. The keys are symbols (or the empty string), and the values are sets of successor states.</dd>
</dl> <p>Assuming the following FA (which describes the life of a truck driver in a very simple way :)</p>
 <pre>    Drive -- yellow --&gt; Brake -- red --&gt; (Stop) -- red/yellow --&gt; Attention -- green --&gt; Drive
    (...) is the start state.
</pre> <p>a possible serialization is</p>
 <pre>    grammar::fa \
    {yellow red green red/yellow} \
    {Drive     {0 0 {yellow     Brake}} \
     Brake     {0 0 {red        Stop}} \
     Stop      {1 0 {red/yellow Attention}} \
     Attention {0 0 {green      Drive}}}
</pre> <p>A possible one, because I did not care about creation order here</p>
<dl> 
<dt><i>faName</i> <b>deserialize</b> <i>serialization</i></dt> 
<dd>This is the complement to <b>serialize</b>. It replaces the automaton definition in <i>faName</i> with the automaton described by the <i>serialization</i> value. The old contents of <i>faName</i> are deleted by this operation.</dd> 
<dt><i>faName</i> <b>states</b></dt> 
<dd>Returns the set of all states known to <i>faName</i>.</dd> 
<dt><i>faName</i> <b>state</b> <b>add</b> <i>s1</i> ?<i>s2</i> ...?</dt> 
<dd>Adds the states <i>s1</i>, <i>s2</i>, et cetera to the FA definition in <i>faName</i>. The operation will fail any of the new states is already declared.</dd> 
<dt><i>faName</i> <b>state</b> <b>delete</b> <i>s1</i> ?<i>s2</i> ...?</dt> 
<dd>Deletes the state <i>s1</i>, <i>s2</i>, et cetera, and all associated information from the FA definition in <i>faName</i>. The latter means that the information about in- or outbound transitions is deleted as well. If the deleted state was a start or final state then this information is invalidated as well. The operation will fail if the state <i>s</i> is not known to the FA.</dd> 
<dt><i>faName</i> <b>state</b> <b>exists</b> <i>s</i></dt> 
<dd>A predicate. It tests whether the state <i>s</i> is known to the FA in <i>faName</i>. The result is a boolean value. It will be set to <b>true</b> if the state <i>s</i> is known, and <b>false</b> otherwise.</dd> 
<dt><i>faName</i> <b>state</b> <b>rename</b> <i>s</i> <i>snew</i></dt> 
<dd>Renames the state <i>s</i> to <i>snew</i>. Fails if <i>s</i> is not a known state. Also fails if <i>snew</i> is already known as a state.</dd> 
<dt><i>faName</i> <b>startstates</b></dt> 
<dd>Returns the set of states which are marked as <i>start</i> states, also known as <i>initial</i> states. See <b>FINITE AUTOMATONS</b> for explanations what this means.</dd> 
<dt><i>faName</i> <b>start</b> <b>add</b> <i>s1</i> ?<i>s2</i> ...?</dt> 
<dd>Mark the states <i>s1</i>, <i>s2</i>, et cetera in the FA <i>faName</i> as <i>start</i> (aka <i>initial</i>).</dd> 
<dt><i>faName</i> <b>start</b> <b>remove</b> <i>s1</i> ?<i>s2</i> ...?</dt> 
<dd>Mark the states <i>s1</i>, <i>s2</i>, et cetera in the FA <i>faName</i> as <i>not start</i> (aka <i>not accepting</i>).</dd> 
<dt><i>faName</i> <b>start?</b> <i>s</i></dt> 
<dd>A predicate. It tests if the state <i>s</i> in the FA <i>faName</i> is <i>start</i> or not. The result is a boolean value. It will be set to <b>true</b> if the state <i>s</i> is <i>start</i>, and <b>false</b> otherwise.</dd> 
<dt><i>faName</i> <b>start?set</b> <i>stateset</i></dt> 
<dd>A predicate. It tests if the set of states <i>stateset</i> contains at least one start state. They operation will fail if the set contains an element which is not a known state. The result is a boolean value. It will be set to <b>true</b> if a start state is present in <i>stateset</i>, and <b>false</b> otherwise.</dd> 
<dt><i>faName</i> <b>finalstates</b></dt> 
<dd>Returns the set of states which are marked as <i>final</i> states, also known as <i>accepting</i> states. See <b>FINITE AUTOMATONS</b> for explanations what this means.</dd> 
<dt><i>faName</i> <b>final</b> <b>add</b> <i>s1</i> ?<i>s2</i> ...?</dt> 
<dd>Mark the states <i>s1</i>, <i>s2</i>, et cetera in the FA <i>faName</i> as <i>final</i> (aka <i>accepting</i>).</dd> 
<dt><i>faName</i> <b>final</b> <b>remove</b> <i>s1</i> ?<i>s2</i> ...?</dt> 
<dd>Mark the states <i>s1</i>, <i>s2</i>, et cetera in the FA <i>faName</i> as <i>not final</i> (aka <i>not accepting</i>).</dd> 
<dt><i>faName</i> <b>final?</b> <i>s</i></dt> 
<dd>A predicate. It tests if the state <i>s</i> in the FA <i>faName</i> is <i>final</i> or not. The result is a boolean value. It will be set to <b>true</b> if the state <i>s</i> is <i>final</i>, and <b>false</b> otherwise.</dd> 
<dt><i>faName</i> <b>final?set</b> <i>stateset</i></dt> 
<dd>A predicate. It tests if the set of states <i>stateset</i> contains at least one final state. They operation will fail if the set contains an element which is not a known state. The result is a boolean value. It will be set to <b>true</b> if a final state is present in <i>stateset</i>, and <b>false</b> otherwise.</dd> 
<dt><i>faName</i> <b>symbols</b></dt> 
<dd>Returns the set of all symbols known to the FA <i>faName</i>.</dd> 
<dt><i>faName</i> <b>symbols@</b> <i>s</i> ?<i>d</i>?</dt> 
<dd>Returns the set of all symbols for which the state <i>s</i> has transitions. If the empty symbol is present then <i>s</i> has epsilon transitions. If two states are specified the result is the set of symbols which have transitions from <i>s</i> to <i>t</i>. This set may be empty if there are no transitions between the two specified states.</dd> 
<dt><i>faName</i> <b>symbols@set</b> <i>stateset</i></dt> 
<dd>Returns the set of all symbols for which at least one state in the set of states <i>stateset</i> has transitions. In other words, the union of [<i>faName</i> <b>symbols@</b> <b>s</b>] for all states <b>s</b> in <i>stateset</i>. If the empty symbol is present then at least one state contained in <i>stateset</i> has epsilon transitions.</dd> 
<dt><i>faName</i> <b>symbol</b> <b>add</b> <i>sym1</i> ?<i>sym2</i> ...?</dt> 
<dd>Adds the symbols <i>sym1</i>, <i>sym2</i>, et cetera to the FA definition in <i>faName</i>. The operation will fail any of the symbols is already declared. The empty string is not allowed as a value for the symbols.</dd> 
<dt><i>faName</i> <b>symbol</b> <b>delete</b> <i>sym1</i> ?<i>sym2</i> ...?</dt> 
<dd>Deletes the symbols <i>sym1</i>, <i>sym2</i> et cetera, and all associated information from the FA definition in <i>faName</i>. The latter means that all transitions using the symbols are deleted as well. The operation will fail if any of the symbols is not known to the FA.</dd> 
<dt><i>faName</i> <b>symbol</b> <b>rename</b> <i>sym</i> <i>newsym</i></dt> 
<dd>Renames the symbol <i>sym</i> to <i>newsym</i>. Fails if <i>sym</i> is not a known symbol. Also fails if <i>newsym</i> is already known as a symbol.</dd> 
<dt><i>faName</i> <b>symbol</b> <b>exists</b> <i>sym</i></dt> 
<dd>A predicate. It tests whether the symbol <i>sym</i> is known to the FA in <i>faName</i>. The result is a boolean value. It will be set to <b>true</b> if the symbol <i>sym</i> is known, and <b>false</b> otherwise.</dd> 
<dt><i>faName</i> <b>next</b> <i>s</i> <i>sym</i> ?<b>--&gt;</b> <i>next</i>?</dt> 
<dd>Define or query transition information. <p>If <i>next</i> is specified, then the method will add a transition from the state <i>s</i> to the <i>successor</i> state <i>next</i> labeled with the symbol <i>sym</i> to the FA contained in <i>faName</i>. The operation will fail if <i>s</i>, or <i>next</i> are not known states, or if <i>sym</i> is not a known symbol. An exception to the latter is that <i>sym</i> is allowed to be the empty string. In that case the new transition is an <i>epsilon transition</i> which will not consume input when traversed. The operation will also fail if the combination of (<i>s</i>, <i>sym</i>, and <i>next</i>) is already present in the FA.</p> <p>If <i>next</i> was not specified, then the method will return the set of states which can be reached from <i>s</i> through a single transition labeled with symbol <i>sym</i>.</p> </dd> 
<dt><i>faName</i> <b>!next</b> <i>s</i> <i>sym</i> ?<b>--&gt;</b> <i>next</i>?</dt> 
<dd>Remove one or more transitions from the Fa in <i>faName</i>. <p>If <i>next</i> was specified then the single transition from the state <i>s</i> to the state <i>next</i> labeled with the symbol <i>sym</i> is removed from the FA. Otherwise <i>all</i> transitions originating in state <i>s</i> and labeled with the symbol <i>sym</i> will be removed.</p> <p>The operation will fail if <i>s</i> and/or <i>next</i> are not known as states. It will also fail if a non-empty <i>sym</i> is not known as symbol. The empty string is acceptable, and allows the removal of epsilon transitions.</p> </dd> 
<dt><i>faName</i> <b>nextset</b> <i>stateset</i> <i>sym</i></dt> 
<dd>Returns the set of states which can be reached by a single transition originating in a state in the set <i>stateset</i> and labeled with the symbol <i>sym</i>. <p>In other words, this is the union of [<i>faName</i> next <b>s</b> <i>symbol</i>] for all states <b>s</b> in <i>stateset</i>.</p> </dd> 
<dt><i>faName</i> <b>is</b> <b>deterministic</b></dt> 
<dd>A predicate. It tests whether the FA in <i>faName</i> is a deterministic FA or not. The result is a boolean value. It will be set to <b>true</b> if the FA is deterministic, and <b>false</b> otherwise.</dd> 
<dt><i>faName</i> <b>is</b> <b>complete</b></dt> 
<dd>A predicate. It tests whether the FA in <i>faName</i> is a complete FA or not. A FA is complete if it has at least one transition per state and symbol. This also means that a FA without symbols, or states is also complete. The result is a boolean value. It will be set to <b>true</b> if the FA is deterministic, and <b>false</b> otherwise. <p>Note: When a FA has epsilon-transitions transitions over a symbol for a state S can be indirect, i.e. not attached directly to S, but to a state in the epsilon-closure of S. The symbols for such indirect transitions count when computing completeness.</p> </dd> 
<dt><i>faName</i> <b>is</b> <b>useful</b></dt> 
<dd>A predicate. It tests whether the FA in <i>faName</i> is an useful FA or not. A FA is useful if all states are <i>reachable</i> and <i>useful</i>. The result is a boolean value. It will be set to <b>true</b> if the FA is deterministic, and <b>false</b> otherwise.</dd> 
<dt><i>faName</i> <b>is</b> <b>epsilon-free</b></dt> 
<dd>A predicate. It tests whether the FA in <i>faName</i> is an epsilon-free FA or not. A FA is epsilon-free if it has no epsilon transitions. This definition means that all deterministic FAs are epsilon-free as well, and epsilon-freeness is a necessary pre-condition for deterministic'ness. The result is a boolean value. It will be set to <b>true</b> if the FA is deterministic, and <b>false</b> otherwise.</dd> 
<dt><i>faName</i> <b>reachable_states</b></dt> 
<dd>Returns the set of states which are reachable from a start state by one or more transitions.</dd> 
<dt><i>faName</i> <b>unreachable_states</b></dt> 
<dd>Returns the set of states which are not reachable from any start state by any number of transitions. This is  </dd>
</dl> <pre>	 [faName states] - [faName reachable_states]
</pre> <dl> 
<dt><i>faName</i> <b>reachable</b> <i>s</i></dt> 
<dd>A predicate. It tests whether the state <i>s</i> in the FA <i>faName</i> can be reached from a start state by one or more transitions. The result is a boolean value. It will be set to <b>true</b> if the state can be reached, and <b>false</b> otherwise.</dd> 
<dt><i>faName</i> <b>useful_states</b></dt> 
<dd>Returns the set of states which are able to reach a final state by one or more transitions.</dd> 
<dt><i>faName</i> <b>unuseful_states</b></dt> 
<dd>Returns the set of states which are not able to reach a final state by any number of transitions. This is  </dd>
</dl> <pre>	 [faName states] - [faName useful_states]
</pre> <dl> 
<dt><i>faName</i> <b>useful</b> <i>s</i></dt> 
<dd>A predicate. It tests whether the state <i>s</i> in the FA <i>faName</i> is able to reach a final state by one or more transitions. The result is a boolean value. It will be set to <b>true</b> if the state is useful, and <b>false</b> otherwise.</dd> 
<dt><i>faName</i> <b>epsilon_closure</b> <i>s</i></dt> 
<dd>Returns the set of states which are reachable from the state <i>s</i> in the FA <i>faName</i> by one or more epsilon transitions, i.e transitions over the empty symbol, transitions which do not consume input. This is called the <i>epsilon closure</i> of <i>s</i>.</dd> 
<dt><i>faName</i> <b>reverse</b></dt> 
 
<dt><i>faName</i> <b>complete</b></dt> 
 
<dt><i>faName</i> <b>remove_eps</b></dt> 
 
<dt><i>faName</i> <b>trim</b> ?<i>what</i>?</dt> 
 
<dt><i>faName</i> <b>determinize</b> ?<i>mapvar</i>?</dt> 
 
<dt><i>faName</i> <b>minimize</b> ?<i>mapvar</i>?</dt> 
 
<dt><i>faName</i> <b>complement</b></dt> 
 
<dt><i>faName</i> <b>kleene</b></dt> 
 
<dt><i>faName</i> <b>optional</b></dt> 
 
<dt><i>faName</i> <b>union</b> <i>fa</i> ?<i>mapvar</i>?</dt> 
 
<dt><i>faName</i> <b>intersect</b> <i>fa</i> ?<i>mapvar</i>?</dt> 
 
<dt><i>faName</i> <b>difference</b> <i>fa</i> ?<i>mapvar</i>?</dt> 
 
<dt><i>faName</i> <b>concatenate</b> <i>fa</i> ?<i>mapvar</i>?</dt> 
 
<dt><i>faName</i> <b>fromRegex</b> <i>regex</i> ?<i>over</i>?</dt> 
<dd>These methods provide more complex operations on the FA. Please see the same-named commands in the package <b>grammar::fa::op</b> for descriptions of what they do.</dd>
</dl>  <h2>FINITE AUTOMATONS</h2>
<p>For the mathematically inclined, a FA is a 5-tuple (S,Sy,St,Fi,T) where</p>
<ul> <li>S is a set of <i>states</i>,</li> <li>Sy a set of <i>input symbols</i>,</li> <li>St is a subset of S, the set of <i>start</i> states, also known as <i>initial</i> states.</li> <li>Fi is a subset of S, the set of <i>final</i> states, also known as <i>accepting</i>.</li> <li>T is a function from S x (Sy + epsilon) to {S}, the <i>transition function</i>. Here <b>epsilon</b> denotes the empty input symbol and is distinct from all symbols in Sy; and {S} is the set of subsets of S. In other words, T maps a combination of State and Input (which can be empty) to a set of <i>successor states</i>.</li>
</ul>
<p>In computer theory a FA is most often shown as a graph where the nodes represent the states, and the edges between the nodes encode the transition function: For all n in S' = T (s, sy) we have one edge between the nodes representing s and n resp., labeled with sy. The start and accepting states are encoded through distinct visual markers, i.e. they are attributes of the nodes.</p>
<p>FA's are used to process streams of symbols over Sy.</p>
<p>A specific FA is said to <i>accept</i> a finite stream sy_1 sy_2 ... sy_n if there is a path in the graph of the FA beginning at a state in St and ending at a state in Fi whose edges have the labels sy_1, sy_2, etc. to sy_n. The set of all strings accepted by the FA is the <i>language</i> of the FA. One important equivalence is that the set of languages which can be accepted by an FA is the set of <i>regular languages</i>.</p>
<p>Another important concept is that of deterministic FAs. A FA is said to be <i>deterministic</i> if for each string of input symbols there is exactly one path in the graph of the FA beginning at the start state and whose edges are labeled with the symbols in the string. While it might seem that non-deterministic FAs to have more power of recognition, this is not so. For each non-deterministic FA we can construct a deterministic FA which accepts the same language (--&gt; Thompson's subset construction).</p>
<p>While one of the premier applications of FAs is in <i>parsing</i>, especially in the <i>lexer</i> stage (where symbols == characters), this is not the only possibility by far.</p>
<p>Quite a lot of processes can be modeled as a FA, albeit with a possibly large set of states. For these the notion of accepting states is often less or not relevant at all. What is needed instead is the ability to act to state changes in the FA, i.e. to generate some output in response to the input. This transforms a FA into a <i>finite transducer</i>, which has an additional set OSy of <i>output symbols</i> and also an additional <i>output function</i> O which maps from &quot;S x (Sy + epsilon)&quot; to &quot;(Osy + epsilon)&quot;, i.e a combination of state and input, possibly empty to an output symbol, or nothing.</p>
<p>For the graph representation this means that edges are additional labeled with the output symbol to write when this edge is traversed while matching input. Note that for an application &quot;writing an output symbol&quot; can also be &quot;executing some code&quot;.</p>
<p>Transducers are not handled by this package. They will get their own package in the future.</p> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>grammar_fa</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>automaton, finite automaton, grammar, parsing, regular expression, regular grammar, regular languages, state, transducer</p> <h2>CATEGORY</h2>
<p>Grammars and finite automata</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2004-2009 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
