---
title: "generator(3)"
name: "generator"
section: "3"
letter: "g"
url: "/docs/linux/man/3-generator/"
description: "generator – Procedures for creating and using generators."
---

<p>generator – Procedures for creating and using generators.</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.6 9</p><p>package require generator ?0.3?</p><p>generator define name params body</p><p>generator yield arg ?args..?</p><p>generator foreach varList generator varList generator ?...? body</p><p>generator next generator ?varName..?</p><p>generator exists generator</p><p>generator names</p><p>generator destroy ?generator..?</p><p>generator finally cmd ?arg..?</p><p>generator from format value</p><p>generator to format generator</p><p>generator map function generator</p><p>generator filter predicate generator</p><p>generator reduce function zero generator</p><p>generator foldl function zero generator</p><p>generator foldr function zero generator</p><p>generator all predicate generator</p><p>generator and generator</p><p>generator any generator</p><p>generator concat generator ?generator..?</p><p>generator concatMap function generator</p><p>generator drop n generator</p><p>generator dropWhile predicate generator</p><p>generator contains element generator</p><p>generator foldl1 function generator</p><p>generator foldli function zero generator</p><p>generator foldri function zero generator</p><p>generator head generator</p><p>generator tail generator</p><p>generator init generator</p><p>generator takeList n generator</p><p>generator take n generator</p><p>generator iterate function init</p><p>generator last generator</p><p>generator length generator</p><p>generator or predicate generator</p><p>generator product generator</p><p>generator repeat n value..</p><p>generator sum generator</p><p>generator takeWhile predicate generator</p><p>generator splitWhen predicate generator</p><p>generator scanl function zero generator</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>generator</b> package provides commands to define and iterate over generator expressions. A <i>generator</i> is a command that returns a sequence of values. However, unlike an ordinary command that returns a list, a generator <i>yields</i> each value and then suspends, allowing subsequent values to be fetched on-demand. As such, generators can be used to efficiently iterate over a set of values, without having to generate all answers in-memory. Generators can be used to iterate over elements of a data structure, or rows in the result set of a database query, or to decouple producer/consumer software designs such as parsers and tokenizers, or to implement sophisticated custom control strategies such as backtracking search. Generators reduce the need to implement custom control structures, as many such structures can be recast as generators, leading to both a simpler implementation and a more standardised interface. The generator mechanism is built on top of the Tcl 8.6 coroutine mechanism.</p>
<p>The package exports a single ensemble command, <b>generator</b>. All functionality is provided as subcommands of this command. The core subcommands of the package are <b>define</b>, <b>yield</b>, and <b>foreach</b>. The <b>define</b> command works like Tcl's <b>proc</b> command, but creates a generator procedure; that is, a procedure that returns a generator when called. The generator itself is a command that can be called multiple times: each time it returns the next value in the generated series. When the series has been exhausted, the generator command returns an empty list and then destroys itself. Rather than manually call a generator, however, the package also provides a flexible <b>foreach</b> command that loops through the values of one or more generators. This loop construct mimicks the functionality of the built-in Tcl <b>foreach</b> command, including handling multiple return values and looping over multiple generators at once. Writing a generator is also a simple task, much like writing a normal procedure: simply use the <b>define</b> command to define the generator, and then call <b>yield</b> instead of <b>return</b>. For example, we can define a generator for looping through the integers in a particular range:</p>
 <pre>    generator define range {n m} {
        for {set i $n} {$i &lt;= $m} {incr i} { generator yield $i }
    }
    generator foreach x [range 1 10] {
        puts &quot;x = $x&quot;
    }
</pre> <p>The above example will print the numbers from 1 to 10 in sequence, as you would expect. The difference from a normal loop over a list is that the numbers are only generated as they are needed. If we insert a break into the loop then any remaining numbers in the sequence would never be generated. To illustrate, we can define a generator that produces the sequence of natural numbers: an infinite series. A normal procedure would never return trying to produce this series as a list. By using a generator we only have to generate those values which are actually used:</p>
 <pre>    generator define nats {} {
        while 1 { generator yield [incr nat] }
    }
    generator foreach n [nats] {
        if {$n &gt; 100} { break }
    }
</pre> <h2>COMMANDS</h2>
<dl> 
<dt><b>generator</b> <b>define</b> <i>name</i> <i>params</i> <i>body</i></dt> 
<dd>Creates a new generator procedure. The arguments to the command are identical to those for <b>proc</b>: a <i>name</i>, a list of parameters, and a body. The parameter list format is identical to a procedure. In particular, default values and the ?args? syntax can be used as usual. Each time the resulting generator procedure is called it creates a new generator command (coroutine) that will yield a list of values on each call. Each result from a generator is guaranteed to be a non-empty list of values. When a generator is exhausted it returns an empty list and then destroys itself to free up resources. It is an error to attempt to call an exhausted generator as the command no longer exists.</dd> 
<dt><b>generator</b> <b>yield</b> <i>arg</i> ?<i>args..</i>?</dt> 
<dd>Used in the definition of a generator, this command returns the next set of values to the consumer. Once the <b>yield</b> command has been called the generator will suspend to allow the consumer to process that value. When the next value is requested, the generator will resume as if the yield command had just returned, and can continue processing to yield the next result. The <b>yield</b> command must be called with at least one argument, but can be called with multiple arguments, in which case this is equivalent to calling <b>yield</b> once for each argument.</dd> 
<dt><b>generator</b> <b>foreach</b> <i>varList</i> <i>generator</i> <i>varList</i> <i>generator</i> ?...? <i>body</i></dt> 
<dd>Loops through one or more generators, assigning the next values to variables and then executing the loop body. Works much like the built-in <b>foreach</b> command, but working with generators rather than lists. Multiple generators can be iterated over in parallel, and multiple results can be retrieved from a single generator at once. Like the built-in <b>foreach</b>, the loop will continue until all of the generators have been exhausted: variables for generators that are exhausted early will be set to the empty string. <p>The <b>foreach</b> command will automatically clean-up all of the generators at the end of the loop, regardless of whether the loop terminated early or not. This behaviour is provided as a convenience to avoid having to explicitly clean up a generator in the usual cases. Generators can however be destroyed before the end of the loop, in which case the loop will continue as normal until all the other generators have been destroyed or exhausted.</p> <p>The <b>foreach</b> command does not take a snapshot of the generator. Any changes in the state of the generator made inside the loop or by other code will affect the state of the loop. In particular, if the code in the loop invokes the generator to manually retrieve the next element, this element will then be excluded from the loop, and the next iteration will continue from the element after that one. Care should be taken to avoid concurrent updates to generators unless this behaviour is required (e.g., in argument processing).</p> </dd> 
<dt><b>generator</b> <b>next</b> <i>generator</i> ?<i>varName..</i>?</dt> 
<dd>Manually retrieves the next values from a generator. One value is retrieved for each variable supplied and assigned to the corresponding variable. If the generator becomes exhausted at any time then any remaining variables are set to the empty string.</dd> 
<dt><b>generator</b> <b>exists</b> <i>generator</i></dt> 
<dd>Returns 1 if the generator (still) exists, or 0 otherwise.</dd> 
<dt><b>generator</b> <b>names</b></dt> 
<dd>Returns a list of all currently existing generator commands.</dd> 
<dt><b>generator</b> <b>destroy</b> ?<i>generator..</i>?</dt> 
<dd>Destroys one or more generators, freeing any associated resources.</dd> 
<dt><b>generator</b> <b>finally</b> <i>cmd</i> ?<i>arg..</i>?</dt> 
<dd>Used in the definition of a generator procedure, this command arranges for a resource to be cleaned up whenever the generator is destroyed, either explicitly or implicitly when the generator is exhausted. This command can be used like a <b>finally</b> block in the <b>try</b> command, except that it is tied to the life-cycle of the generator rather than to a particular scope. For example, if we create a generator to iterate over the lines in a text file, we can use <b>finally</b> to ensure that the file is closed whenever the generator is destroyed:  </dd>
</dl> <pre>    generator define lines file {
        set in [open $file]
        # Ensure file is always closed
        generator finally close $in
        while {[gets $in line] &gt;= 0} {
            generator yield $line
        }
    }
    generator foreach line [lines /etc/passwd] {
        puts &quot;[incr count]: $line&quot;
        if {$count &gt; 10} { break }
    }
    # File will be closed even on early exit
</pre> <p>If you create a generator that consumes another generator (such as the standard <b>map</b> and <b>filter</b> generators defined later), then you should use a <b>finally</b> command to ensure that this generator is destroyed when its parent is. For example, the <b>map</b> generator is defined as follows:</p>
 <pre>    generator define map {f xs} {
        generator finally generator destroy $xs
        generator foreach x $xs { generator yield [{*}$f $x] }
    }
</pre> <dl> 
<dt><b>generator</b> <b>from</b> <i>format</i> <i>value</i></dt> 
<dd>Creates a generator from a data structure. Currently, supported formats are <b>list</b>, <b>dict</b>, or <b>string</b>. The list format yields each element in turn. For dictionaries, each key and value are yielded separately. Finally, strings are yielded a character at a time.</dd> 
<dt><b>generator</b> <b>to</b> <i>format</i> <i>generator</i></dt> 
<dd>Converts a generator into a data structure. This is the reverse operation of the <b>from</b> command, and supports the same data structures. The two operations obey the following identity laws (where <b>=</b> is interpreted appropriately):  </dd>
</dl> <pre>    [generator to $fmt [generator from $fmt $value]] = $value
    [generator from $fmt [generator to $fmt $gen]]   = $gen
</pre> <h2>PRELUDE</h2>
<p>The following commands are provided as a standard library of generator combinators and functions that perform convenience operations on generators. The functions in this section are loosely modelled on the equivalent functions from the Haskell Prelude. <i>Warning:</i> most of the functions in this prelude destroy any generator arguments they are passed as a side-effect. If you want to have persistent generators, see the streams library.</p>
<dl> 
<dt><b>generator</b> <b>map</b> <i>function</i> <i>generator</i></dt> 
<dd>Apply a function to every element of a generator, returning a new generator of the results. This is the classic map function from functional programming, applied to generators. For example, we can generate all the square numbers using the following code (where <b>nats</b> is defined as earlier):  </dd>
</dl> <pre>    proc square x { expr {$x * $x} }
    generator foreach n [generator map square [nats]] {
        puts &quot;n = $n&quot;
        if {$n &gt; 1000} { break }
    }
</pre> <dl> 
<dt><b>generator</b> <b>filter</b> <i>predicate</i> <i>generator</i></dt> 
<dd>Another classic functional programming gem. This command returns a generator that yields only those items from the argument generator that satisfy the predicate (boolean function). For example, if we had a generator <b>employees</b> that returned a stream of dictionaries representing people, we could filter all those whose salaries are above 100,000 dollars (or whichever currency you prefer) using a simple filter:  </dd>
</dl> <pre>    proc salary&gt; {amount person} { expr {[dict get $person salary] &gt; $amount} }
    set fat-cats [generator filter {salary&gt; 100000} $employees]
</pre> <dl> 
<dt><b>generator</b> <b>reduce</b> <i>function</i> <i>zero</i> <i>generator</i></dt> 
<dd>This is the classic left-fold operation. This command takes a function, an initial value, and a generator of values. For each element in the generator it applies the function to the current accumulator value (the <i>zero</i> argument initially) and that element, and then uses the result as the new accumulator value. This process is repeated through the entire generator (eagerly) and the final accumulator value is then returned. If we consider the function to be a binary operator, and the zero argument to be the left identity element of that operation, then we can consider the <b>reduce</b> command as <i>folding</i> the operator between each successive pair of values in the generator in a left-associative fashion. For example, the sum of a sequence of numbers can be calculated by folding a <b>+</b> operator between them, with 0 as the identity:  </dd>
</dl> <pre>    # sum xs          = reduce + 0 xs
    # sum [range 1 5] = reduce + 0 [range 1 5]
    #                 = reduce + [+ 0 1] [range 2 5]
    #                 = reduce + [+ 1 2] [range 3 5]
    #                 = ...
    #                 = reduce + [+ 10 5] &lt;empty&gt;
    #                 = ((((0+1)+2)+3)+4)+5
    #                 = 15
    proc + {a b} { expr {$a + $b} }
    proc sum gen { generator reduce + 0 $gen }
    puts [sum [range 1 10]]
</pre> <p>The <b>reduce</b> operation is an extremely useful one, and a great variety of different operations can be defined using it. For example, we can define a factorial function as the product of a range using generators. This definition is both very clear and also quite efficient (in both memory and running time):</p>
 <pre>    proc * {x y} { expr {$x * $y} }
    proc prod gen { generator reduce * 0 $gen }
    proc fac n { prod [range 1 $n] }
</pre> <p>However, while the <b>reduce</b> operation is efficient for finite generators, care should be taken not to apply it to an infinite generator, as this will result in an infinite loop:</p>
 <pre>    sum [nats]; # Never returns
</pre> <dl> 
<dt><b>generator</b> <b>foldl</b> <i>function</i> <i>zero</i> <i>generator</i></dt> 
<dd>This is an alias for the <b>reduce</b> command.</dd> 
<dt><b>generator</b> <b>foldr</b> <i>function</i> <i>zero</i> <i>generator</i></dt> 
<dd>This is the right-associative version of <b>reduce</b>. This operation is generally inefficient, as the entire generator needs to be evaluated into memory (as a list) before the reduction can commence. In an eagerly evaluated language like Tcl, this operation has limited use, and should be avoided if possible.</dd> 
<dt><b>generator</b> <b>all</b> <i>predicate</i> <i>generator</i></dt> 
<dd>Returns true if all elements of the generator satisfy the given predicate.</dd> 
<dt><b>generator</b> <b>and</b> <i>generator</i></dt> 
<dd>Returns true if all elements of the generator are true (i.e., takes the logical conjunction of the elements).</dd> 
<dt><b>generator</b> <b>any</b> <i>generator</i></dt> 
<dd>Returns true if any of the elements of the generator are true (i.e., logical disjunction).</dd> 
<dt><b>generator</b> <b>concat</b> <i>generator</i> ?<i>generator..</i>?</dt> 
<dd>Returns a generator which is the concatenation of each of the argument generators.</dd> 
<dt><b>generator</b> <b>concatMap</b> <i>function</i> <i>generator</i></dt> 
<dd>Given a function which maps a value to a series of values, and a generator of values of that type, returns a generator of all of the results in one flat series. Equivalent to <b>concat</b> applied to the result of <b>map</b>.</dd> 
<dt><b>generator</b> <b>drop</b> <i>n</i> <i>generator</i></dt> 
<dd>Removes the given number of elements from the front of the generator and returns the resulting generator with those elements removed.</dd> 
<dt><b>generator</b> <b>dropWhile</b> <i>predicate</i> <i>generator</i></dt> 
<dd>Removes all elements from the front of the generator that satisfy the predicate.</dd> 
<dt><b>generator</b> <b>contains</b> <i>element</i> <i>generator</i></dt> 
<dd>Returns true if the generator contains the given element. Note that this will destroy the generator!</dd> 
<dt><b>generator</b> <b>foldl1</b> <i>function</i> <i>generator</i></dt> 
<dd>A version of <b>foldl</b> that takes the <i>zero</i> argument from the first element of the generator. Therefore this function is only valid on non-empty generators.</dd> 
<dt><b>generator</b> <b>foldli</b> <i>function</i> <i>zero</i> <i>generator</i></dt> 
<dd>A version of <b>foldl</b> that supplies the integer index of each element as the first argument to the function. The first element in the generator at this point is given index 0.</dd> 
<dt><b>generator</b> <b>foldri</b> <i>function</i> <i>zero</i> <i>generator</i></dt> 
<dd>Right-associative version of <b>foldli</b>.</dd> 
<dt><b>generator</b> <b>head</b> <i>generator</i></dt> 
<dd>Returns the first element of the generator.</dd> 
<dt><b>generator</b> <b>tail</b> <i>generator</i></dt> 
<dd>Removes the first element of the generator, returning the rest.</dd> 
<dt><b>generator</b> <b>init</b> <i>generator</i></dt> 
<dd>Returns a new generator consisting of all elements except the last of the argument generator.</dd> 
<dt><b>generator</b> <b>takeList</b> <i>n</i> <i>generator</i></dt> 
<dd>Returns the next <i>n</i> elements of the generator as a list. If not enough elements are left in the generator, then just the remaining elements are returned.</dd> 
<dt><b>generator</b> <b>take</b> <i>n</i> <i>generator</i></dt> 
<dd>Returns the next <i>n</i> elements of the generator as a new generator. The old generator is destroyed.</dd> 
<dt><b>generator</b> <b>iterate</b> <i>function</i> <i>init</i></dt> 
<dd>Returns an infinite generator formed by repeatedly applying the function to the initial argument. For example, the Fibonacci numbers can be defined as follows:  </dd>
</dl> <pre>    proc fst pair { lindex $pair 0 }
    proc snd pair { lindex $pair 1 }
    proc nextFib ab { list [snd $ab] [expr {[fst $ab] + [snd $ab]}] }
    proc fibs {} { generator map fst [generator iterate nextFib {0 1}] }
</pre> <dl> 
<dt><b>generator</b> <b>last</b> <i>generator</i></dt> 
<dd>Returns the last element of the generator (if it exists).</dd> 
<dt><b>generator</b> <b>length</b> <i>generator</i></dt> 
<dd>Returns the length of the generator, destroying it in the process.</dd> 
<dt><b>generator</b> <b>or</b> <i>predicate</i> <i>generator</i></dt> 
<dd>Returns 1 if any of the elements of the generator satisfy the predicate.</dd> 
<dt><b>generator</b> <b>product</b> <i>generator</i></dt> 
<dd>Returns the product of the numbers in a generator.</dd> 
<dt><b>generator</b> <b>repeat</b> <i>n</i> <i>value..</i></dt> 
<dd>Returns a generator that consists of <i>n</i> copies of the given elements. The special value <i>Inf</i> can be used to generate an infinite sequence.</dd> 
<dt><b>generator</b> <b>sum</b> <i>generator</i></dt> 
<dd>Returns the sum of the values in the generator.</dd> 
<dt><b>generator</b> <b>takeWhile</b> <i>predicate</i> <i>generator</i></dt> 
<dd>Returns a generator of the first elements in the argument generator that satisfy the predicate.</dd> 
<dt><b>generator</b> <b>splitWhen</b> <i>predicate</i> <i>generator</i></dt> 
<dd>Splits the generator into lists of elements using the predicate to identify delimiters. The resulting lists are returned as a generator. Elements matching the delimiter predicate are discarded. For example, to split up a generator using the string &quot;|&quot; as a delimiter:  </dd>
</dl> <pre>    set xs [generator from list {a | b | c}]
    generator split {string equal &quot;|&quot;} $xs ;# returns a then b then c
</pre> <dl> 
<dt><b>generator</b> <b>scanl</b> <i>function</i> <i>zero</i> <i>generator</i></dt> 
<dd>Similar to <b>foldl</b>, but returns a generator of all of the intermediate values for the accumulator argument. The final element of this generator is equivalent to <b>foldl</b> called on the same arguments.</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>Please report any errors in this document, or in the package it describes, to <i>Neil Madden</i> [mailto:nem@cs.nott.ac.uk].</p> <h2>KEYWORDS</h2>
<p>control structure, coroutine, filter, foldl, foldr, foreach, generator, iterator, map, reduce, scanl</p>
