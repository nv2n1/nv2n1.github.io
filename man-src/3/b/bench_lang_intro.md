---
title: "bench_lang_intro(3)"
name: "bench_lang_intro"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bench_lang_intro/"
description: "bench_lang_intro – bench language introduction"
---

<p>bench_lang_intro – bench language introduction</p> <h2>DESCRIPTION</h2>
<p>This document is an informal introduction to version 1 of the bench language based on a multitude of examples. After reading this a benchmark writer should be ready to understand the formal <i>bench language specification</i>.</p> <h3>FUNDAMENTALS</h3>
<p>In the broadest terms possible the <i>bench language</i> is essentially Tcl, plus a number of commands to support the declaration of benchmarks. A document written in this language is a Tcl script and has the same syntax.</p> <h3>BASICS</h3>
<p>One of the most simplest benchmarks which can be written in bench is</p> <pre>bench -desc LABEL -body {
    set a b
}
</pre><p>This code declares a benchmark named <b>LABEL</b> which measures the time it takes to assign a value to a variable. The Tcl code doing this assignment is the <b>-body</b> of the benchmark.</p><h3>PRE- AND POSTPROCESSING</h3>
<p>Our next example demonstrates how to declare <i>initialization</i> and <i>cleanup</i> code, i.e. code computing information for the use of the <b>-body</b>, and for releasing such resources after the measurement is done. They are the <b>-pre</b>- and the <b>-post</b>-body, respectively.</p>
<p>In our example, directly drawn from the benchmark suite of Tcllib's <b>aes</b> package, the concrete initialization code constructs the key schedule used by the encryption command whose speed we measure, and the cleanup code releases any resources bound to that schedule.</p> <pre>bench -desc &quot;AES-${len} ECB encryption core&quot; <b>-pre</b> {
    set key [aes::Init ecb $k $i]
} -body {
    aes::Encrypt $key $p
} <b>-post</b> {
    aes::Final $key
}
</pre> <h3>ADVANCED PRE- AND POSTPROCESSING</h3>
<p>Our last example again deals with initialization and cleanup code. To see the difference to the regular initialization and cleanup discussed in the last section it is necessary to know a bit more about how bench actually measures the speed of the the <b>-body</b>.</p>
<p>Instead of running the <b>-body</b> just once the system actually executes the <b>-body</b> several hundred times and then returns the average of the found execution times. This is done to remove environmental effects like machine load from the result as much as possible, with outliers canceling each other out in the average.</p>
<p>The drawback of doing things this way is that when we measure operations which are not idempotent we will most likely not measure the time for the operation we want, but of the state(s) the system is in after the first iteration, a mixture of things we have no interest in.</p>
<p>Should we wish, for example, to measure the time it takes to include an element into a set, with the element not yet in the set, and the set having specific properties like being a shared Tcl_Obj, then the first iteration will measure the time for this. <i>However</i> all subsequent iterations will measure the time to include an element which is already in the set, and the Tcl_Obj holding the set will not be shared anymore either. In the end the timings taken for the several hundred iterations of this state will overwhelm the time taken from the first iteration, the only one which actually measured what we wanted.</p>
<p>The advanced initialization and cleanup codes, <b>-ipre</b>- and the <b>-ipost</b>-body respectively, are present to solve this very problem. While the regular initialization and cleanup codes are executed before and after the whole series of iterations the advanced codes are executed before and after each iteration of the body, without being measured themselves. This allows them to bring the system into the exact state the body wishes to measure.</p>
<p>Our example, directly drawn from the benchmark suite of Tcllib's <b>struct::set</b> package, is for exactly the example we used above to demonstrate the necessity for the advanced initialization and cleanup. Its concrete initialization code constructs a variable refering to a set with specific properties (The set has a string representation, which is shared) affecting the speed of the inclusion command, and the cleanup code releases the temporary variables created by this initialization.</p> <pre>bench -desc &quot;set include, missing &lt;SC&gt; x$times $n&quot; <b>-ipre</b> {
    set A $sx($times,$n)
    set B $A
} -body {
    struct::set include A x
} <b>-ipost</b> {
    unset A B
}
</pre> <h2>FURTHER READING</h2>
<p>Now that this document has been digested the reader, assumed to be a <i>writer</i> of benchmarks, he should be fortified enough to be able to understand the formal <i>bench language specfication</i>. It will also serve as the detailed specification and cheat sheet for all available commands and their syntax.</p> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>bench</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>SEE ALSO</h2>
<p>bench_intro, bench_lang_spec</p> <h2>KEYWORDS</h2>
<p>bench language, benchmark, examples, performance, testing</p> <h2>CATEGORY</h2>
<p>Benchmark tools</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2007 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
