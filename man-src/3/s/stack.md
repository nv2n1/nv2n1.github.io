---
title: "Stack(3)"
name: "stack"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stack/"
description: "Stack – Last-in first-out stacks."
---

<p>Stack – Last-in first-out stacks.</p> <h2>Module</h2>
<p>Module Stack</p> <h2>Documentation</h2>
<p>Module <b>Stack</b> <br/> : <b>sig end</b></p>

<p>Last-in first-out stacks.</p>
<p>This module implements stacks (LIFOs), with in-place modification.</p>

<p><b>Alert unsynchronized_access.</b> Unsynchronized accesses to stacks are a programming error.</p>

<p>Unsynchronized accesses</p>
<p>Unsynchronized accesses to a stack may lead to an invalid queue state. Thus, concurrent accesses to stacks must be synchronized (for instance with a <b>Mutex.t</b> ).</p>
<p><i>type</i> <b>!'a</b> <i>t</i></p>

<p>The type of stacks containing elements of type <b>'a</b> .</p>

<p><i>exception Empty</i></p>

<p>Raised when <b>Stack.pop</b> or <b>Stack.top</b> is applied to an empty stack.</p>

<p><i>val create</i> : <b>unit -&gt; 'a t</b></p>
<p>Return a new stack, initially empty.</p>

<p><i>val push</i> : <b>'a -&gt; 'a t -&gt; unit</b></p>

<p><b>push x s</b> adds the element <b>x</b> at the top of stack <b>s</b> .</p>

<p><i>val pop</i> : <b>'a t -&gt; 'a</b></p>

<p><b>pop s</b> removes and returns the topmost element in stack <b>s</b> , or raises <b>Stack.Empty</b> if the stack is empty.</p>

<p><i>val pop_opt</i> : <b>'a t -&gt; 'a option</b></p>

<p><b>pop_opt s</b> removes and returns the topmost element in stack <b>s</b> , or returns <b>None</b> if the stack is empty.</p>

<p><b>Since</b> 4.08</p>

<p><i>val drop</i> : <b>'a t -&gt; unit</b></p>

<p><b>drop s</b> removes the topmost element in stack <b>s</b> , or raises <b>Stack.Empty</b> if the stack is empty.</p>

<p><b>Since</b> 5.1</p>

<p><i>val top</i> : <b>'a t -&gt; 'a</b></p>

<p><b>top s</b> returns the topmost element in stack <b>s</b> , or raises <b>Stack.Empty</b> if the stack is empty.</p>

<p><i>val top_opt</i> : <b>'a t -&gt; 'a option</b></p>

<p><b>top_opt s</b> returns the topmost element in stack <b>s</b> , or <b>None</b> if the stack is empty.</p>

<p><b>Since</b> 4.08</p>

<p><i>val clear</i> : <b>'a t -&gt; unit</b></p>
<p>Discard all elements from a stack.</p>

<p><i>val copy</i> : <b>'a t -&gt; 'a t</b></p>
<p>Return a copy of the given stack.</p>

<p><i>val is_empty</i> : <b>'a t -&gt; bool</b></p>
<p>Return <b>true</b> if the given stack is empty, <b>false</b> otherwise.</p>

<p><i>val length</i> : <b>'a t -&gt; int</b></p>
<p>Return the number of elements in a stack. Time complexity O(1)</p>

<p><i>val iter</i> : <b>('a -&gt; unit) -&gt; 'a t -&gt; unit</b></p>

<p><b>iter f s</b> applies <b>f</b> in turn to all elements of <b>s</b> , from the element at the top of the stack to the element at the bottom of the stack. The stack itself is unchanged.</p>

<p><i>val fold</i> : <b>('acc -&gt; 'a -&gt; 'acc) -&gt; 'acc -&gt; 'a t -&gt; 'acc</b></p>

<p><b>fold f accu s</b> is <b>(f (... (f (f accu x1) x2) ...) xn)</b> where <b>x1</b> is the top of the stack, <b>x2</b> the second element, and <b>xn</b> the bottom element. The stack is unchanged.</p>

<p><b>Since</b> 4.03</p>

 <h3>Stacks and Sequences</h3>
<p><i>val to_seq</i> : <b>'a t -&gt; 'a Seq.t</b></p>
<p>Iterate on the stack, top to bottom. It is safe to modify the stack during iteration.</p>

<p><b>Since</b> 4.07</p>

<p><i>val add_seq</i> : <b>'a t -&gt; 'a Seq.t -&gt; unit</b></p>
<p>Add the elements from the sequence on the top of the stack.</p>

<p><b>Since</b> 4.07</p>

<p><i>val of_seq</i> : <b>'a Seq.t -&gt; 'a t</b></p>
<p>Create a stack from the sequence.</p>

<p><b>Since</b> 4.07</p>
