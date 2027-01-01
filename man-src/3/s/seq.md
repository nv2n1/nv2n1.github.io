---
title: "Seq(3)"
name: "seq"
section: "3"
letter: "s"
url: "/docs/linux/man/3-seq/"
description: "Seq – Sequences."
---

<p>Seq – Sequences.</p> <h2>Module</h2>
<p>Module Seq</p> <h2>Documentation</h2>
<p>Module <b>Seq</b> <br/> : <b>sig end</b></p>

<p>Sequences.</p>
<p>A sequence of type <b>'a Seq.t</b> can be thought of as a delayed list, that is, a list whose elements are computed only when they are demanded by a consumer. This allows sequences to be produced and transformed lazily (one element at a time) rather than eagerly (all elements at once). This also allows constructing conceptually infinite sequences.</p>
<p>The type <b>'a Seq.t</b> is defined as a synonym for <b>unit -&gt; 'a Seq.node</b> . This is a function type: therefore, it is opaque. The consumer can query a sequence in order to request the next element (if there is one), but cannot otherwise inspect the sequence in any way.</p>
<p>Because it is opaque, the type <b>'a Seq.t</b> does not reveal whether a sequence is:</p>
<p>-persistent, which means that the sequence can be used as many times as desired, producing the same elements every time, just like an immutable list; or</p>
<p>-ephemeral, which means that the sequence is not persistent. Querying an ephemeral sequence might have an observable side effect, such as incrementing a mutable counter. As a common special case, an ephemeral sequence can be affine, which means that it must be queried at most once.</p>
<p>It also does not reveal whether the elements of the sequence are:</p>

<p>-pre-computed and stored in memory, which means that querying the sequence is cheap;</p>
<p>-computed when first demanded and then stored in memory, which means that querying the sequence once can be expensive, but querying the same sequence again is cheap; or</p>
<p>-re-computed every time they are demanded, which may or may not be cheap.</p>
<p>It is up to the programmer to keep these distinctions in mind so as to understand the time and space requirements of sequences.</p>
<p>For the sake of simplicity, most of the documentation that follows is written under the implicit assumption that the sequences at hand are persistent. We normally do not point out when or how many times each function is invoked, because that would be too verbose. For instance, in the description of <b>map</b> , we write: &quot;if <b>xs</b> is the sequence <b>x0; x1; ...</b> then <b>map f xs</b> is the sequence <b>f x0; f x1; ...</b> &quot;. If we wished to be more explicit, we could point out that the transformation takes place on demand: that is, the elements of <b>map f xs</b> are computed only when they are demanded. In other words, the definition <b>let ys = map f xs</b> terminates immediately and does not invoke <b>f</b> . The function call <b>f x0</b> takes place only when the first element of <b>ys</b> is demanded, via the function call <b>ys()</b> . Furthermore, calling <b>ys()</b> twice causes <b>f x0</b> to be called twice as well. If one wishes for <b>f</b> to be applied at most once to each element of <b>xs</b> , even in scenarios where <b>ys</b> is queried more than once, then one should use <b>let ys = memoize (map f xs)</b> .</p>
<p>As a general rule, the functions that build sequences, such as <b>map</b> , <b>filter</b> , <b>scan</b> , <b>take</b> , etc., produce sequences whose elements are computed only on demand. The functions that eagerly consume sequences, such as <b>is_empty</b> , <b>find</b> , <b>length</b> , <b>iter</b> , <b>fold_left</b> , etc., are the functions that force computation to take place.</p>
<p>When possible, we recommend using sequences rather than dispensers (functions of type <b>unit -&gt; 'a option</b> that produce elements upon demand). Whereas sequences can be persistent or ephemeral, dispensers are always ephemeral, and are typically more difficult to work with than sequences. Two conversion functions, <b>Seq.to_dispenser</b> and <b>Seq.of_dispenser</b> , are provided.</p>

<p><b>Since</b> 4.07</p>

<p><i>type</i> <b>'a</b> <i>t</i> = <b>unit -&gt; 'a node</b></p>

<p>A sequence <b>xs</b> of type <b>'a t</b> is a delayed list of elements of type <b>'a</b> . Such a sequence is queried by performing a function application <b>xs()</b> . This function application returns a node, allowing the caller to determine whether the sequence is empty or nonempty, and in the latter case, to obtain its head and tail.</p>

<p><i>type</i> <b>'a</b> <i>node</i> = <br/> | Nil <br/> | Cons <b>of</b> <b>'a * 'a t</b></p>

<p>A node is either <b>Nil</b> , which means that the sequence is empty, or <b>Cons (x, xs)</b> , which means that <b>x</b> is the first element of the sequence and that <b>xs</b> is the remainder of the sequence.</p>

 <h3>Consuming sequences</h3>
<p>The functions in this section consume their argument, a sequence, either partially or completely:</p>
<p>- <b>is_empty</b> and <b>uncons</b> consume the sequence down to depth 1. That is, they demand the first argument of the sequence, if there is one.</p>
<p>- <b>iter</b> , <b>fold_left</b> , <b>length</b> , etc., consume the sequence all the way to its end. They terminate only if the sequence is finite.</p>
<p>- <b>for_all</b> , <b>exists</b> , <b>find</b> , etc. consume the sequence down to a certain depth, which is a priori unpredictable.</p>
<p>Similarly, among the functions that consume two sequences, one can distinguish two groups:</p>
<p>- <b>iter2</b> and <b>fold_left2</b> consume both sequences all the way to the end, provided the sequences have the same length.</p>
<p>- <b>for_all2</b> , <b>exists2</b> , <b>equal</b> , <b>compare</b> consume the sequences down to a certain depth, which is a priori unpredictable.</p>
<p>The functions that consume two sequences can be applied to two sequences of distinct lengths: in that case, the excess elements in the longer sequence are ignored. (It may be the case that one excess element is demanded, even though this element is not used.)</p>
<p>None of the functions in this section is lazy. These functions are consumers: they force some computation to take place.</p>
<p><i>val is_empty</i> : <b>'a t -&gt; bool</b></p>

<p><b>is_empty xs</b> determines whether the sequence <b>xs</b> is empty.</p>
<p>It is recommended that the sequence <b>xs</b> be persistent. Indeed, <b>is_empty xs</b> demands the head of the sequence <b>xs</b> , so, if <b>xs</b> is ephemeral, it may be the case that <b>xs</b> cannot be used any more after this call has taken place.</p>

<p><b>Since</b> 4.14</p>

<p><i>val uncons</i> : <b>'a t -&gt; ('a * 'a t) option</b></p>
<p>If <b>xs</b> is empty, then <b>uncons xs</b> is <b>None</b> .</p>
<p>If <b>xs</b> is nonempty, then <b>uncons xs</b> is <b>Some (x, ys)</b> where <b>x</b> is the head of the sequence and <b>ys</b> its tail.</p>

<p><b>Since</b> 4.14</p>

<p><i>val length</i> : <b>'a t -&gt; int</b></p>

<p><b>length xs</b> is the length of the sequence <b>xs</b> .</p>
<p>Does not terminate if <b>xs</b> is infinite.</p>

<p><b>Since</b> 4.14</p>

<p><i>val iter</i> : <b>('a -&gt; unit) -&gt; 'a t -&gt; unit</b></p>

<p><b>iter f xs</b> invokes <b>f x</b> successively for every element <b>x</b> of the sequence <b>xs</b> , from left to right.</p>
<p>It terminates only if the sequence <b>xs</b> is finite.</p>

<p><i>val fold_left</i> : <b>('acc -&gt; 'a -&gt; 'acc) -&gt; 'acc -&gt; 'a t -&gt; 'acc</b></p>

<p><b>fold_left f _ xs</b> invokes <b>f _ x</b> successively for every element <b>x</b> of the sequence <b>xs</b> , from left to right.</p>
<p>An accumulator of type <b>'a</b> is threaded through the calls to <b>f</b> .</p>
<p>It terminates only if the sequence <b>xs</b> is finite.</p>

<p><i>val iteri</i> : <b>(int -&gt; 'a -&gt; unit) -&gt; 'a t -&gt; unit</b></p>

<p><b>iteri f xs</b> invokes <b>f i x</b> successively for every element <b>x</b> located at index <b>i</b> in the sequence <b>xs</b> .</p>
<p>It terminates only if the sequence <b>xs</b> is finite.</p>

<p><b>iteri f xs</b> is equivalent to <b>iter (fun (i, x) -&gt; f i x) (zip (ints 0) xs)</b> .</p>

<p><b>Since</b> 4.14</p>

<p><i>val fold_lefti</i> : <b>('acc -&gt; int -&gt; 'a -&gt; 'acc) -&gt; 'acc -&gt; 'a t -&gt; 'acc</b></p>

<p><b>fold_lefti f _ xs</b> invokes <b>f _ i x</b> successively for every element <b>x</b> located at index <b>i</b> of the sequence <b>xs</b> .</p>
<p>An accumulator of type <b>'b</b> is threaded through the calls to <b>f</b> .</p>
<p>It terminates only if the sequence <b>xs</b> is finite.</p>

<p><b>fold_lefti f accu xs</b> is equivalent to <b>fold_left (fun accu (i, x) -&gt; f accu i x) accu (zip (ints 0) xs)</b> .</p>

<p><b>Since</b> 4.14</p>

<p><i>val for_all</i> : <b>('a -&gt; bool) -&gt; 'a t -&gt; bool</b></p>

<p><b>for_all p xs</b> determines whether all elements <b>x</b> of the sequence <b>xs</b> satisfy <b>p x</b> .</p>
<p>May not terminate if <b>xs</b> is infinite.</p>

<p><b>Since</b> 4.14</p>

<p><i>val exists</i> : <b>('a -&gt; bool) -&gt; 'a t -&gt; bool</b></p>

<p><b>exists p xs</b> determines whether at least one element <b>x</b> of the sequence <b>xs</b> satisfies <b>p x</b> .</p>
<p>May not terminate if <b>xs</b> is infinite.</p>

<p><b>Since</b> 4.14</p>

<p><i>val find</i> : <b>('a -&gt; bool) -&gt; 'a t -&gt; 'a option</b></p>

<p><b>find p xs</b> returns <b>Some x</b> , where <b>x</b> is the first element of the sequence <b>xs</b> that satisfies <b>p x</b> , if there is such an element.</p>
<p>It returns <b>None</b> if there is no such element.</p>
<p>May not terminate if <b>xs</b> is infinite.</p>

<p><b>Since</b> 4.14</p>

<p><i>val find_index</i> : <b>('a -&gt; bool) -&gt; 'a t -&gt; int option</b></p>

<p><b>find_index p xs</b> returns <b>Some i</b> , where <b>i</b> is the index of the first element of the sequence <b>xs</b> that satisfies <b>p x</b> , if there is such an element.</p>
<p>It returns <b>None</b> if there is no such element.</p>
<p>May not terminate if <b>xs</b> is infinite.</p>

<p><b>Since</b> 5.1</p>

<p><i>val find_map</i> : <b>('a -&gt; 'b option) -&gt; 'a t -&gt; 'b option</b></p>

<p><b>find_map f xs</b> returns <b>Some y</b> , where <b>x</b> is the first element of the sequence <b>xs</b> such that <b>f x = Some _</b> , if there is such an element, and where <b>y</b> is defined by <b>f x = Some y</b> .</p>
<p>It returns <b>None</b> if there is no such element.</p>
<p>May not terminate if <b>xs</b> is infinite.</p>

<p><b>Since</b> 4.14</p>

<p><i>val find_mapi</i> : <b>(int -&gt; 'a -&gt; 'b option) -&gt; 'a t -&gt; 'b option</b></p>
<p>Same as <b>find_map</b> , but the predicate is applied to the index of the element as first argument (counting from 0), and the element itself as second argument.</p>
<p>May not terminate if <b>xs</b> is infinite.</p>

<p><b>Since</b> 5.1</p>

<p><i>val iter2</i> : <b>('a -&gt; 'b -&gt; unit) -&gt; 'a t -&gt; 'b t -&gt; unit</b></p>

<p><b>iter2 f xs ys</b> invokes <b>f x y</b> successively for every pair <b>(x, y)</b> of elements drawn synchronously from the sequences <b>xs</b> and <b>ys</b> .</p>
<p>If the sequences <b>xs</b> and <b>ys</b> have different lengths, then iteration stops as soon as one sequence is exhausted; the excess elements in the other sequence are ignored.</p>
<p>Iteration terminates only if at least one of the sequences <b>xs</b> and <b>ys</b> is finite.</p>

<p><b>iter2 f xs ys</b> is equivalent to <b>iter (fun (x, y) -&gt; f x y) (zip xs ys)</b> .</p>

<p><b>Since</b> 4.14</p>

<p><i>val fold_left2</i> : <b>('acc -&gt; 'a -&gt; 'b -&gt; 'acc) -&gt; 'acc -&gt; 'a t -&gt; 'b t -&gt; 'acc</b></p>

<p><b>fold_left2 f _ xs ys</b> invokes <b>f _ x y</b> successively for every pair <b>(x, y)</b> of elements drawn synchronously from the sequences <b>xs</b> and <b>ys</b> .</p>
<p>An accumulator of type <b>'a</b> is threaded through the calls to <b>f</b> .</p>
<p>If the sequences <b>xs</b> and <b>ys</b> have different lengths, then iteration stops as soon as one sequence is exhausted; the excess elements in the other sequence are ignored.</p>
<p>Iteration terminates only if at least one of the sequences <b>xs</b> and <b>ys</b> is finite.</p>

<p><b>fold_left2 f accu xs ys</b> is equivalent to <b>fold_left (fun accu (x, y) -&gt; f accu x y) (zip xs ys)</b> .</p>

<p><b>Since</b> 4.14</p>

<p><i>val for_all2</i> : <b>('a -&gt; 'b -&gt; bool) -&gt; 'a t -&gt; 'b t -&gt; bool</b></p>

<p><b>for_all2 p xs ys</b> determines whether all pairs <b>(x, y)</b> of elements drawn synchronously from the sequences <b>xs</b> and <b>ys</b> satisfy <b>p x y</b> .</p>
<p>If the sequences <b>xs</b> and <b>ys</b> have different lengths, then iteration stops as soon as one sequence is exhausted; the excess elements in the other sequence are ignored. In particular, if <b>xs</b> or <b>ys</b> is empty, then <b>for_all2 p xs ys</b> is true. This is where <b>for_all2</b> and <b>equal</b> differ: <b>equal eq xs ys</b> can be true only if <b>xs</b> and <b>ys</b> have the same length.</p>
<p>May not terminate if both of the sequences <b>xs</b> and <b>ys</b> are infinite.</p>

<p><b>for_all2 p xs ys</b> is equivalent to <b>for_all (fun b -&gt; b) (map2 p xs ys)</b> .</p>

<p><b>Since</b> 4.14</p>

<p><i>val exists2</i> : <b>('a -&gt; 'b -&gt; bool) -&gt; 'a t -&gt; 'b t -&gt; bool</b></p>

<p><b>exists2 p xs ys</b> determines whether some pair <b>(x, y)</b> of elements drawn synchronously from the sequences <b>xs</b> and <b>ys</b> satisfies <b>p x y</b> .</p>
<p>If the sequences <b>xs</b> and <b>ys</b> have different lengths, then iteration must stop as soon as one sequence is exhausted; the excess elements in the other sequence are ignored.</p>
<p>May not terminate if both of the sequences <b>xs</b> and <b>ys</b> are infinite.</p>

<p><b>exists2 p xs ys</b> is equivalent to <b>exists (fun b -&gt; b) (map2 p xs ys)</b> .</p>

<p><b>Since</b> 4.14</p>

<p><i>val equal</i> : <b>('a -&gt; 'b -&gt; bool) -&gt; 'a t -&gt; 'b t -&gt; bool</b></p>
<p>Provided the function <b>eq</b> defines an equality on elements, <b>equal eq xs ys</b> determines whether the sequences <b>xs</b> and <b>ys</b> are pointwise equal.</p>
<p>May not terminate if both of the sequences <b>xs</b> and <b>ys</b> are infinite.</p>

<p><b>Since</b> 4.14</p>

<p><i>val compare</i> : <b>('a -&gt; 'b -&gt; int) -&gt; 'a t -&gt; 'b t -&gt; int</b></p>
<p>Provided the function <b>cmp</b> defines a preorder on elements, <b>compare cmp xs ys</b> compares the sequences <b>xs</b> and <b>ys</b> according to the lexicographic preorder.</p>
<p>For more details on comparison functions, see <b>Array.sort</b> .</p>
<p>May not terminate if both of the sequences <b>xs</b> and <b>ys</b> are infinite.</p>

<p><b>Since</b> 4.14</p>

 <h3>Constructing sequences</h3>
<p>The functions in this section are lazy: that is, they return sequences whose elements are computed only when demanded.</p>
<p><i>val empty</i> : <b>'a t</b></p>

<p><b>empty</b> is the empty sequence. It has no elements. Its length is 0.</p>

<p><i>val return</i> : <b>'a -&gt; 'a t</b></p>

<p><b>return x</b> is the sequence whose sole element is <b>x</b> . Its length is 1.</p>

<p><i>val cons</i> : <b>'a -&gt; 'a t -&gt; 'a t</b></p>

<p><b>cons x xs</b> is the sequence that begins with the element <b>x</b> , followed with the sequence <b>xs</b> .</p>
<p>Writing <b>cons (f()) xs</b> causes the function call <b>f()</b> to take place immediately. For this call to be delayed until the sequence is queried, one must instead write <b>(fun () -&gt; Cons(f(), xs))</b> .</p>

<p><b>Since</b> 4.11</p>

<p><i>val singleton</i> : <b>'a -&gt; 'a t</b></p>

<p><b>singleton x</b> returns the one-element sequence containing only <b>x</b> .</p>

<p><b>Since</b> 5.4</p>

<p><i>val init</i> : <b>int -&gt; (int -&gt; 'a) -&gt; 'a t</b></p>

<p><b>init n f</b> is the sequence <b>f 0; f 1; ...; f (n-1)</b> .</p>

<p><b>n</b> must be nonnegative.</p>
<p>If desired, the infinite sequence <b>f 0; f 1; ...</b> can be defined as <b>map f (ints 0)</b> .</p>

<p><b>Since</b> 4.14</p>

<p><b>Raises Invalid_argument</b> if <b>n</b> is negative.</p>

<p><i>val unfold</i> : <b>('b -&gt; ('a * 'b) option) -&gt; 'b -&gt; 'a t</b></p>

<p><b>unfold</b> constructs a sequence out of a step function and an initial state.</p>
<p>If <b>f u</b> is <b>None</b> then <b>unfold f u</b> is the empty sequence. If <b>f u</b> is <b>Some (x, u')</b> then <b>unfold f u</b> is the nonempty sequence <b>cons x (unfold f u')</b> .</p>
<p>For example, <b>unfold (function [] -&gt; None | h :: t -&gt; Some (h, t)) l</b> is equivalent to <b>List.to_seq l</b> .</p>

<p><b>Since</b> 4.11</p>

<p><i>val repeat</i> : <b>'a -&gt; 'a t</b></p>

<p><b>repeat x</b> is the infinite sequence where the element <b>x</b> is repeated indefinitely.</p>

<p><b>repeat x</b> is equivalent to <b>cycle (return x)</b> .</p>

<p><b>Since</b> 4.14</p>

<p><i>val forever</i> : <b>(unit -&gt; 'a) -&gt; 'a t</b></p>

<p><b>forever f</b> is an infinite sequence where every element is produced (on demand) by the function call <b>f()</b> .</p>
<p>For instance, <b>forever Random.bool</b> is an infinite sequence of random bits.</p>

<p><b>forever f</b> is equivalent to <b>map f (repeat ())</b> .</p>

<p><b>Since</b> 4.14</p>

<p><i>val cycle</i> : <b>'a t -&gt; 'a t</b></p>

<p><b>cycle xs</b> is the infinite sequence that consists of an infinite number of repetitions of the sequence <b>xs</b> .</p>
<p>If <b>xs</b> is an empty sequence, then <b>cycle xs</b> is empty as well.</p>
<p>Consuming (a prefix of) the sequence <b>cycle xs</b> once can cause the sequence <b>xs</b> to be consumed more than once. Therefore, <b>xs</b> must be persistent.</p>

<p><b>Since</b> 4.14</p>

<p><i>val iterate</i> : <b>('a -&gt; 'a) -&gt; 'a -&gt; 'a t</b></p>

<p><b>iterate f x</b> is the infinite sequence whose elements are <b>x</b> , <b>f x</b> , <b>f (f x)</b> , and so on.</p>
<p>In other words, it is the orbit of the function <b>f</b> , starting at <b>x</b> .</p>

<p><b>Since</b> 4.14</p>

 <h3>Transforming sequences</h3>
<p>The functions in this section are lazy: that is, they return sequences whose elements are computed only when demanded.</p>
<p><i>val map</i> : <b>('a -&gt; 'b) -&gt; 'a t -&gt; 'b t</b></p>

<p><b>map f xs</b> is the image of the sequence <b>xs</b> through the transformation <b>f</b> .</p>
<p>If <b>xs</b> is the sequence <b>x0; x1; ...</b> then <b>map f xs</b> is the sequence <b>f x0; f x1; ...</b> .</p>

<p><i>val mapi</i> : <b>(int -&gt; 'a -&gt; 'b) -&gt; 'a t -&gt; 'b t</b></p>

<p><b>mapi</b> is analogous to <b>map</b> , but applies the function <b>f</b> to an index and an element.</p>

<p><b>mapi f xs</b> is equivalent to <b>map2 f (ints 0) xs</b> .</p>

<p><b>Since</b> 4.14</p>

<p><i>val filter</i> : <b>('a -&gt; bool) -&gt; 'a t -&gt; 'a t</b></p>

<p><b>filter p xs</b> is the sequence of the elements <b>x</b> of <b>xs</b> that satisfy <b>p x</b> .</p>
<p>In other words, <b>filter p xs</b> is the sequence <b>xs</b> , deprived of the elements <b>x</b> such that <b>p x</b> is false.</p>

<p><i>val filteri</i> : <b>(int -&gt; 'a -&gt; bool) -&gt; 'a t -&gt; 'a t</b></p>
<p>Same as <b>Seq.filter</b> , but the predicate is applied to the index of the element as first argument (counting from 0), and the element itself as second argument.</p>

<p><b>Since</b> 5.4</p>

<p><i>val filter_map</i> : <b>('a -&gt; 'b option) -&gt; 'a t -&gt; 'b t</b></p>

<p><b>filter_map f xs</b> is the sequence of the elements <b>y</b> such that <b>f x = Some y</b> , where <b>x</b> ranges over <b>xs</b> .</p>

<p><b>filter_map f xs</b> is equivalent to <b>map Option.get (filter Option.is_some (map f xs))</b> .</p>

<p><i>val scan</i> : <b>('b -&gt; 'a -&gt; 'b) -&gt; 'b -&gt; 'a t -&gt; 'b t</b></p>
<p>If <b>xs</b> is a sequence <b>[x0; x1; x2; ...]</b> , then <b>scan f a0 xs</b> is a sequence of accumulators <b>[a0; a1; a2; ...]</b> where <b>a1</b> is <b>f a0 x0</b> , <b>a2</b> is <b>f a1 x1</b> , and so on.</p>
<p>Thus, <b>scan f a0 xs</b> is conceptually related to <b>fold_left f a0 xs</b> . However, instead of performing an eager iteration and immediately returning the final accumulator, it returns a sequence of accumulators.</p>
<p>For instance, <b>scan (+) 0</b> transforms a sequence of integers into the sequence of its partial sums.</p>
<p>If <b>xs</b> has length <b>n</b> then <b>scan f a0 xs</b> has length <b>n+1</b> .</p>

<p><b>Since</b> 4.14</p>

<p><i>val take</i> : <b>int -&gt; 'a t -&gt; 'a t</b></p>

<p><b>take n xs</b> is the sequence of the first <b>n</b> elements of <b>xs</b> .</p>
<p>If <b>xs</b> has fewer than <b>n</b> elements, then <b>take n xs</b> is equivalent to <b>xs</b> .</p>

<p><b>n</b> must be nonnegative.</p>

<p><b>Since</b> 4.14</p>

<p><b>Raises Invalid_argument</b> if <b>n</b> is negative.</p>

<p><i>val drop</i> : <b>int -&gt; 'a t -&gt; 'a t</b></p>

<p><b>drop n xs</b> is the sequence <b>xs</b> , deprived of its first <b>n</b> elements.</p>
<p>If <b>xs</b> has fewer than <b>n</b> elements, then <b>drop n xs</b> is empty.</p>

<p><b>n</b> must be nonnegative.</p>

<p><b>drop</b> is lazy: the first <b>n+1</b> elements of the sequence <b>xs</b> are demanded only when the first element of <b>drop n xs</b> is demanded.</p>

<p><b>Since</b> 4.14</p>

<p><b>Raises Invalid_argument</b> if <b>n</b> is negative.</p>

<p><i>val take_while</i> : <b>('a -&gt; bool) -&gt; 'a t -&gt; 'a t</b></p>

<p><b>take_while p xs</b> is the longest prefix of the sequence <b>xs</b> where every element <b>x</b> satisfies <b>p x</b> .</p>

<p><b>Since</b> 4.14</p>

<p><i>val drop_while</i> : <b>('a -&gt; bool) -&gt; 'a t -&gt; 'a t</b></p>

<p><b>drop_while p xs</b> is the sequence <b>xs</b> , deprived of the prefix <b>take_while p xs</b> .</p>

<p><b>Since</b> 4.14</p>

<p><i>val group</i> : <b>('a -&gt; 'a -&gt; bool) -&gt; 'a t -&gt; 'a t t</b></p>
<p>Provided the function <b>eq</b> defines an equality on elements, <b>group eq xs</b> is the sequence of the maximal runs of adjacent duplicate elements of the sequence <b>xs</b> .</p>
<p>Every element of <b>group eq xs</b> is a nonempty sequence of equal elements.</p>
<p>The concatenation <b>concat (group eq xs)</b> is equal to <b>xs</b> .</p>
<p>Consuming <b>group eq xs</b> , and consuming the sequences that it contains, can cause <b>xs</b> to be consumed more than once. Therefore, <b>xs</b> must be persistent.</p>

<p><b>Since</b> 4.14</p>

<p><i>val memoize</i> : <b>'a t -&gt; 'a t</b></p>
<p>The sequence <b>memoize xs</b> has the same elements as the sequence <b>xs</b> .</p>
<p>Regardless of whether <b>xs</b> is ephemeral or persistent, <b>memoize xs</b> is persistent: even if it is queried several times, <b>xs</b> is queried at most once.</p>
<p>The construction of the sequence <b>memoize xs</b> internally relies on suspensions provided by the module <b>Lazy</b> . These suspensions are not thread-safe. Therefore, the sequence <b>memoize xs</b> must not be queried by multiple threads concurrently.</p>

<p><b>Since</b> 4.14</p>

<p><i>exception Forced_twice</i></p>

<p>This exception is raised when a sequence returned by <b>Seq.once</b> (or a suffix of it) is queried more than once.</p>

<p><b>Since</b> 4.14</p>

<p><i>val once</i> : <b>'a t -&gt; 'a t</b></p>
<p>The sequence <b>once xs</b> has the same elements as the sequence <b>xs</b> .</p>
<p>Regardless of whether <b>xs</b> is ephemeral or persistent, <b>once xs</b> is an ephemeral sequence: it can be queried at most once. If it (or a suffix of it) is queried more than once, then the exception <b>Forced_twice</b> is raised. This can be useful, while debugging or testing, to ensure that a sequence is consumed at most once.</p>

<p><b>Since</b> 4.14</p>

<p><b>Raises Forced_twice</b> if <b>once xs</b> , or a suffix of it, is queried more than once.</p>

<p><i>val transpose</i> : <b>'a t t -&gt; 'a t t</b></p>
<p>If <b>xss</b> is a matrix (a sequence of rows), then <b>transpose xss</b> is the sequence of the columns of the matrix <b>xss</b> .</p>
<p>The rows of the matrix <b>xss</b> are not required to have the same length.</p>
<p>The matrix <b>xss</b> is not required to be finite (in either direction).</p>
<p>The matrix <b>xss</b> must be persistent.</p>

<p><b>Since</b> 4.14</p>

 <h3>Combining sequences</h3>
<p><i>val append</i> : <b>'a t -&gt; 'a t -&gt; 'a t</b></p>

<p><b>append xs ys</b> is the concatenation of the sequences <b>xs</b> and <b>ys</b> .</p>
<p>Its elements are the elements of <b>xs</b> , followed by the elements of <b>ys</b> .</p>

<p><b>Since</b> 4.11</p>

<p><i>val concat</i> : <b>'a t t -&gt; 'a t</b></p>
<p>If <b>xss</b> is a sequence of sequences, then <b>concat xss</b> is its concatenation.</p>
<p>If <b>xss</b> is the sequence <b>xs0; xs1; ...</b> then <b>concat xss</b> is the sequence <b>xs0 @ xs1 @ ...</b> .</p>

<p><b>Since</b> 4.13</p>

<p><i>val flat_map</i> : <b>('a -&gt; 'b t) -&gt; 'a t -&gt; 'b t</b></p>

<p><b>flat_map f xs</b> is equivalent to <b>concat (map f xs)</b> .</p>

<p><i>val concat_map</i> : <b>('a -&gt; 'b t) -&gt; 'a t -&gt; 'b t</b></p>

<p><b>concat_map f xs</b> is equivalent to <b>concat (map f xs)</b> .</p>

<p><b>concat_map</b> is an alias for <b>flat_map</b> .</p>

<p><b>Since</b> 4.13</p>

<p><i>val zip</i> : <b>'a t -&gt; 'b t -&gt; ('a * 'b) t</b></p>

<p><b>zip xs ys</b> is the sequence of pairs <b>(x, y)</b> drawn synchronously from the sequences <b>xs</b> and <b>ys</b> .</p>
<p>If the sequences <b>xs</b> and <b>ys</b> have different lengths, then the sequence ends as soon as one sequence is exhausted; the excess elements in the other sequence are ignored.</p>

<p><b>zip xs ys</b> is equivalent to <b>map2 (fun a b -&gt; (a, b)) xs ys</b> .</p>

<p><b>Since</b> 4.14</p>

<p><i>val map2</i> : <b>('a -&gt; 'b -&gt; 'c) -&gt; 'a t -&gt; 'b t -&gt; 'c t</b></p>

<p><b>map2 f xs ys</b> is the sequence of the elements <b>f x y</b> , where the pairs <b>(x, y)</b> are drawn synchronously from the sequences <b>xs</b> and <b>ys</b> .</p>
<p>If the sequences <b>xs</b> and <b>ys</b> have different lengths, then the sequence ends as soon as one sequence is exhausted; the excess elements in the other sequence are ignored.</p>

<p><b>map2 f xs ys</b> is equivalent to <b>map (fun (x, y) -&gt; f x y) (zip xs ys)</b> .</p>

<p><b>Since</b> 4.14</p>

<p><i>val interleave</i> : <b>'a t -&gt; 'a t -&gt; 'a t</b></p>

<p><b>interleave xs ys</b> is the sequence that begins with the first element of <b>xs</b> , continues with the first element of <b>ys</b> , and so on.</p>
<p>When one of the sequences <b>xs</b> and <b>ys</b> is exhausted, <b>interleave xs ys</b> continues with the rest of the other sequence.</p>

<p><b>Since</b> 4.14</p>

<p><i>val sorted_merge</i> : <b>('a -&gt; 'a -&gt; int) -&gt; 'a t -&gt; 'a t -&gt; 'a t</b></p>
<p>If the sequences <b>xs</b> and <b>ys</b> are sorted according to the total preorder <b>cmp</b> , then <b>sorted_merge cmp xs ys</b> is the sorted sequence obtained by merging the sequences <b>xs</b> and <b>ys</b> .</p>
<p>For more details on comparison functions, see <b>Array.sort</b> .</p>

<p><b>Since</b> 4.14</p>

<p><i>val product</i> : <b>'a t -&gt; 'b t -&gt; ('a * 'b) t</b></p>

<p><b>product xs ys</b> is the Cartesian product of the sequences <b>xs</b> and <b>ys</b> .</p>
<p>For every element <b>x</b> of <b>xs</b> and for every element <b>y</b> of <b>ys</b> , the pair <b>(x, y)</b> appears once as an element of <b>product xs ys</b> .</p>
<p>The order in which the pairs appear is unspecified.</p>
<p>The sequences <b>xs</b> and <b>ys</b> are not required to be finite.</p>
<p>The sequences <b>xs</b> and <b>ys</b> must be persistent.</p>

<p><b>Since</b> 4.14</p>

<p><i>val map_product</i> : <b>('a -&gt; 'b -&gt; 'c) -&gt; 'a t -&gt; 'b t -&gt; 'c t</b></p>
<p>The sequence <b>map_product f xs ys</b> is the image through <b>f</b> of the Cartesian product of the sequences <b>xs</b> and <b>ys</b> .</p>
<p>For every element <b>x</b> of <b>xs</b> and for every element <b>y</b> of <b>ys</b> , the element <b>f x y</b> appears once as an element of <b>map_product f xs ys</b> .</p>
<p>The order in which these elements appear is unspecified.</p>
<p>The sequences <b>xs</b> and <b>ys</b> are not required to be finite.</p>
<p>The sequences <b>xs</b> and <b>ys</b> must be persistent.</p>

<p><b>map_product f xs ys</b> is equivalent to <b>map (fun (x, y) -&gt; f x y) (product xs ys)</b> .</p>

<p><b>Since</b> 4.14</p>

 <h3>Splitting a sequence into two sequences</h3>
<p><i>val unzip</i> : <b>('a * 'b) t -&gt; 'a t * 'b t</b></p>

<p><b>unzip</b> transforms a sequence of pairs into a pair of sequences.</p>

<p><b>unzip xs</b> is equivalent to <b>(map fst xs, map snd xs)</b> .</p>
<p>Querying either of the sequences returned by <b>unzip xs</b> causes <b>xs</b> to be queried. Therefore, querying both of them causes <b>xs</b> to be queried twice. Thus, <b>xs</b> must be persistent and cheap. If that is not the case, use <b>unzip (memoize xs)</b> .</p>

<p><b>Since</b> 4.14</p>

<p><i>val split</i> : <b>('a * 'b) t -&gt; 'a t * 'b t</b></p>

<p><b>split</b> is an alias for <b>unzip</b> .</p>

<p><b>Since</b> 4.14</p>

<p><i>val partition_map</i> : <b>('a -&gt; ('b, 'c) Either.t) -&gt; 'a t -&gt; 'b t * 'c t</b></p>

<p><b>partition_map f xs</b> returns a pair of sequences <b>(ys, zs)</b> , where:</p>

<p>- <b>ys</b> is the sequence of the elements <b>y</b> such that <b>f x = Left y</b> , where <b>x</b> ranges over <b>xs</b> ;</p>

<p>- <b>zs</b> is the sequence of the elements <b>z</b> such that <b>f x = Right z</b> , where <b>x</b> ranges over <b>xs</b> .</p>
<p><b>partition_map f xs</b> is equivalent to a pair of <b>filter_map Either.find_left (map f xs)</b> and <b>filter_map Either.find_right (map f xs)</b> .</p>
<p>Querying either of the sequences returned by <b>partition_map f xs</b> causes <b>xs</b> to be queried. Therefore, querying both of them causes <b>xs</b> to be queried twice. Thus, <b>xs</b> must be persistent and cheap. If that is not the case, use <b>partition_map f (memoize xs)</b> .</p>

<p><b>Since</b> 4.14</p>

<p><i>val partition</i> : <b>('a -&gt; bool) -&gt; 'a t -&gt; 'a t * 'a t</b></p>

<p><b>partition p xs</b> returns a pair of the subsequence of the elements of <b>xs</b> that satisfy <b>p</b> and the subsequence of the elements of <b>xs</b> that do not satisfy <b>p</b> .</p>

<p><b>partition p xs</b> is equivalent to <b>filter p xs, filter (fun x -&gt; not (p x)) xs</b> .</p>
<p>Consuming both of the sequences returned by <b>partition p xs</b> causes <b>xs</b> to be consumed twice and causes the function <b>f</b> to be applied twice to each element of the list. Therefore, <b>f</b> should be pure and cheap. Furthermore, <b>xs</b> should be persistent and cheap. If that is not the case, use <b>partition p (memoize xs)</b> .</p>

<p><b>Since</b> 4.14</p>

 <h3>Converting between sequences and dispensers</h3>
<p>A dispenser is a representation of a sequence as a function of type <b>unit -&gt; 'a option</b> . Every time this function is invoked, it returns the next element of the sequence. When there are no more elements, it returns <b>None</b> . A dispenser has mutable internal state, therefore is ephemeral: the sequence that it represents can be consumed at most once.</p>
<p><i>val of_dispenser</i> : <b>(unit -&gt; 'a option) -&gt; 'a t</b></p>

<p><b>of_dispenser it</b> is the sequence of the elements produced by the dispenser <b>it</b> . It is an ephemeral sequence: it can be consumed at most once. If a persistent sequence is needed, use <b>memoize (of_dispenser it)</b> .</p>

<p><b>Since</b> 4.14</p>

<p><i>val to_dispenser</i> : <b>'a t -&gt; unit -&gt; 'a option</b></p>

<p><b>to_dispenser xs</b> is a fresh dispenser on the sequence <b>xs</b> .</p>
<p>This dispenser has mutable internal state, which is not protected by a lock; so, it must not be used by several threads concurrently.</p>

<p><b>Since</b> 4.14</p>

 <h3>Sequences of integers</h3>
<p><i>val ints</i> : <b>int -&gt; int t</b></p>

<p><b>ints i</b> is the infinite sequence of the integers beginning at <b>i</b> and counting up.</p>

<p><b>Since</b> 4.14</p>
