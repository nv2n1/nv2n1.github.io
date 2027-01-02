---
title: "fennel-tutorial(7)"
name: "fennel-tutorial"
section: "7"
letter: "f"
url: "/docs/linux/man/7-fennel-tutorial/"
description: "fennel-tutorial – Getting Started with Fennel"
---

<p>fennel-tutorial – Getting Started with Fennel</p> <h2>DESCRIPTION</h2>
<p>A programming language is made up of <b>syntax</b> and <b>semantics</b>. The semantics of Fennel vary only in small ways from Lua (all noted below). The syntax of Fennel comes from the lisp family of languages. Lisps have syntax which is very uniform and predictable, which makes it easier to <a href="https://stopa.io/post/265">write code that operates on code</a> as well as <a href="http://danmidwood.com/content/2014/11/21/animated-paredit.html">structured editing</a>.</p>
<p>If you know Lua and a lisp already, you'll feel right at home in Fennel. Even if not, Lua is one of the simplest programming languages in existence, so if you've programmed before you should be able to pick it up without too much trouble, especially if you've used another dynamically-typed imperative language with closures. The <a href="https://www.lua.org/manual/5.4/">Lua reference manual</a> is a fine place to look for details, but Fennel's own <a href="https://fennel-lang.org/lua-primer">Lua Primer</a> is shorter and covers the highlights.</p>
<p>If you've already got some Lua example code and you just want to see how it would look in Fennel, you can learn a lot from putting it in <a href="https://fennel-lang.org/see">antifennel</a>.</p> <h2>OK, SO HOW DO YOU DO THINGS?</h2> <h3>Functions and lambdas</h3>
<p>Use fn to make functions. If you provide an optional name, the function will be bound to that name in local scope; otherwise it is simply an anonymous value.</p> <p>A brief note on naming: identifiers are typically lowercase separated by dashes (aka &quot;kebab-case&quot;). They may contain digits too, as long as they're not at the start. You can also use the question mark (typically for functions that return a true or false, ex., at-max-velocity?). Underscores (_) are often used to name a variable that we don't plan on using.</p> <p>The argument list is provided in square brackets. The final value in the body is returned.</p>
<p>(If you've never used a lisp before, the main thing to note is that the function or macro being called goes <i>inside</i> the parens, not outside.)</p>
<dl> 
 
<dd> <pre>(fn print-and-add [a b c]
  (print a)
  (+ b c))
    </pre> </dd>
</dl>
<p>Functions can take an optional docstring in the form of a string that immediately follows the argument list. Under normal compilation, this is removed from the emitted Lua, but during development in the REPL the docstring and function usage can be viewed with the ,doc command:</p>
<dl> 
 
<dd> <pre>(fn print-sep [sep ...]
  &quot;Prints args as a string, delimited by sep&quot;
  (print (table.concat [...] sep)))
,doc print-sep ; -&gt; outputs:
;; (print-sep sep ...)
;;   Prints args as a string, delimited by sep
    </pre> </dd>
</dl>
<p>Like other lisps, Fennel uses semicolons for comments.</p>
<p>Functions defined with fn are fast; they have no runtime overhead compared to Lua. However, they also have no arity checking. (That is, calling a function with the wrong number of arguments does not cause an error.) For safer code you can use lambda which ensures you will get at least as many arguments as you define, unless you signify that one may be omitted by beginning its name with a ?:</p>
<dl> 
 
<dd> <pre>(lambda print-calculation [x ?y z]
  (print (- x (* (or ?y 1) z))))
(print-calculation 5) ; -&gt; error: Missing argument z
    </pre> </dd>
</dl>
<p>Note that the second argument ?y is allowed to be nil, but z is not:</p>
<dl> 
 
<dd> <pre>(print-calculation 5 nil 3) ; -&gt; 2
    </pre> </dd>
</dl>
<p>Like fn, lambdas accept an optional docstring after the argument list.</p> <h3>Locals and variables</h3>
<p>Locals are introduced using let with the names and values wrapped in a single set of square brackets:</p>
<dl> 
 
<dd> <pre>(let [x (+ 89 5.2)
      f (fn [abc] (print (* 2 abc)))]
  (f x))
    </pre> </dd>
</dl>
<p>Here x is bound to the result of adding 89 and 5.2, while f is bound to a function that prints twice its argument. These bindings are only valid inside the body of the let call. All values are dynamically typed.</p>
<p>You can also introduce locals with local, which is nice when they'll be used across the whole file, but in general let is preferred inside functions because it's clearer at a glance where the value can be used:</p>
<dl> 
 
<dd> <pre>(local tau-approx 6.28318)
    </pre> </dd>
</dl>
<p>Locals set this way cannot be given new values, but you <i>can</i> introduce new locals that shadow the outer names:</p>
<dl> 
 
<dd> <pre>(let [x 19]
  ;; (set x 88) &lt;- not allowed!
  (let [x 88]
    (print (+ x 2))) ; -&gt; 90
  (print x)) ; -&gt; 19
    </pre> </dd>
</dl>
<p>If you need to change the value of a local, you can use var which works like local except it allows set to work on it. There is no nested let-like equivalent of var.</p>
<dl> 
 
<dd> <pre>(var x 19)
(set x (+ x 8))
(print x) ; -&gt; 27
    </pre> </dd>
</dl>
<p>Note that introducing a table with local or let does not prevent its <i>fields</i> from being changed using set.</p> <h3>Numbers and strings</h3>
<p>Of course, all our standard arithmetic operators like +, -, *, and / work here in prefix form. Note that numbers are double-precision floats in all Lua versions prior to 5.3, which introduced integers. On 5.3 and up, integer division uses // and bitwise operations use lshift, rshift, bor, band, bnot and xor. Bitwise operators and integer division will not work if the host Lua environment is older than version 5.3.</p>
<p>You may also use underscores to separate sections of long numbers. The underscores have no effect on the value.</p>
<dl> 
 
<dd> <pre>(let [x (+ 1 99)
      y (- x 12)
      z 100_000]
  (+ z (/ y 10)))
    </pre> </dd>
</dl>
<p>Strings are essentially immutable byte arrays. UTF-8 support is provided in the utf8 table in <a href="https://www.lua.org/manual/5.3/manual.html#6.5">Lua 5.3+</a> or from a <a href="https://github.com/Stepets/utf8.lua">3rd-party library</a> in earlier versions. Strings are concatenated with ..:</p>
<dl> 
 
<dd> <pre>(.. &quot;hello&quot; &quot; world&quot;)
    </pre> </dd>
</dl> <h3>Tables</h3>
<p>In Lua (and thus in Fennel), tables are the only data structure. The main syntax for tables uses curly braces with key/value pairs in them:</p>
<dl> 
 
<dd> <pre>{&quot;key&quot; value
 &quot;number&quot; 531
 &quot;f&quot; (fn [x] (+ x 2))}
    </pre> </dd>
</dl>
<p>You can use . to get data out of tables:</p>
<dl> 
 
<dd> <pre>(let [tbl (function-which-returns-a-table)
      key &quot;a certain key&quot;]
  (. tbl key))
    </pre> </dd>
</dl>
<p>And tset to put them in:</p>
<dl> 
 
<dd> <pre>(let [tbl {}
      key1 &quot;a long string&quot;
      key2 12]
  (tset tbl key1 &quot;the first value&quot;)
  (tset tbl key2 &quot;the second one&quot;)
  tbl) ; -&gt; {&quot;a long string&quot; &quot;the first value&quot; 12 &quot;the second one&quot;}
    </pre> </dd>
</dl> <h3>Sequential Tables</h3>
<p>Some tables are used to store data that's used sequentially; the keys in this case are just numbers starting with 1 and going up. Fennel provides alternate syntax for these tables with square brackets:</p>
<dl> 
 
<dd> <pre>[&quot;abc&quot; &quot;def&quot; &quot;xyz&quot;] ; equivalent to {1 &quot;abc&quot; 2 &quot;def&quot; 3 &quot;xyz&quot;}
    </pre> </dd>
</dl>
<p>Lua's built-in table.insert function is meant to be used with sequential tables; all elements after the inserted value are shifted up by one index: If you don't provide an index to table.insert it will append to the end of the table.</p>
<p>The table.remove function works similarly; it takes a table and an index (which defaults to the end of the table) and removes the value at that index, returning it.</p>
<dl> 
 
<dd> <pre>(local ltrs [&quot;a&quot; &quot;b&quot; &quot;c&quot; &quot;d&quot;])
(table.remove ltrs)       ; Removes &quot;d&quot;
(table.remove ltrs 1)     ; Removes &quot;a&quot;
(table.insert ltrs &quot;d&quot;)   ; Appends &quot;d&quot;
(table.insert ltrs 1 &quot;a&quot;) ; Prepends &quot;a&quot;
(. ltrs 2)                ; -&gt; &quot;b&quot;
;; ltrs is back to its original value [&quot;a&quot; &quot;b&quot; &quot;c&quot; &quot;d&quot;]
    </pre> </dd>
</dl>
<p>The length form returns the length of sequential tables and strings:</p>
<dl> 
 
<dd> <pre>(let [tbl [&quot;abc&quot; &quot;def&quot; &quot;xyz&quot;]]
  (+ (length tbl)
     (length (. tbl 1)))) ; -&gt; 6
    </pre> </dd>
</dl>
<p>Note that the length of a table with gaps in it is undefined; it can return a number corresponding to any of the table's &quot;boundary&quot; positions between nil and non-nil values.</p>
<p>Lua's standard library is very small, and thus several functions you might expect to be included, such map, reduce, and filter are absent. In Fennel macros are used for this instead; see icollect, collect, and accumulate.</p> <h3>Iteration</h3>
<p>Looping over table elements is done with each and an iterator like pairs (used for general tables) or ipairs (for sequential tables):</p>
<dl> 
 
<dd> <pre>(each [key value (pairs {&quot;key1&quot; 52 &quot;key2&quot; 99})]
  (print key value))
(each [index value (ipairs [&quot;abc&quot; &quot;def&quot; &quot;xyz&quot;])]
  (print index value))
    </pre> </dd>
</dl>
<p>Note that whether a table is sequential or not is not an inherent property of the table but depends on which iterator is used with it. You can call ipairs on any table, and it will only iterate over numeric keys starting with 1 until it hits a nil.</p>
<p>You can use any <a href="https://www.lua.org/pil/7.1.html">Lua iterator</a> with each, but these are the most common. Here's an example that walks through <a href="https://www.lua.org/manual/5.4/manual.html#pdf-string.gmatch">matches in a string</a>:</p>
<dl> 
 
<dd> <pre>(var sum 0)
(each [digits (string.gmatch &quot;244 127 163&quot; &quot;%d+&quot;)]
  (set sum (+ sum (tonumber digits))))
    </pre> </dd>
</dl>
<p>If you want to get a table back, try icollect to get a sequential table or collect to get a key/value one. A body which returns nil will cause that to be omitted from the resulting table.</p>
<dl> 
 
<dd> <pre>(icollect [_ s (ipairs [:greetings :my :darling])]
  (if (not= :my s)
      (s:upper)))
;; -&gt; [&quot;GREETINGS&quot; &quot;DARLING&quot;]
(collect [_ s (ipairs [:greetings :my :darling])]
  s (length s))
;; -&gt; {:darling 7 :greetings 9 :my 2}
    </pre> </dd>
</dl>
<p>A lower-level iteration construct is for which iterates numerically from the provided start value to the inclusive finish value:</p>
<dl> 
 
<dd> <pre>(for [i 1 10]
  (print i))
    </pre> </dd>
</dl>
<p>You can specify an optional step value; this loop will only print odd numbers under ten:</p>
<dl> 
 
<dd> <pre>(for [i 1 10 2]
  (print i))
    </pre> </dd>
</dl> <h3>Looping</h3>
<p>If you need to loop but don't know how many times, you can use while:</p>
<dl> 
 
<dd> <pre>(while (keep-looping?)
  (do-something))
    </pre> </dd>
</dl> <h3>Conditionals</h3>
<p>Finally we have conditionals. The if form in Fennel can be used the same way as in other lisp languages, but it can also be used as cond for multiple conditions compiling into elseif branches:</p>
<dl> 
 
<dd> <pre>(let [x (math.random 64)]
  (if (= 0 (% x 2))
      &quot;even&quot;
      (= 0 (% x 9))
      &quot;multiple of nine&quot;
      &quot;I dunno, something else&quot;))
    </pre> </dd>
</dl>
<p>With an odd number of arguments, the final clause is interpreted as &quot;else&quot;.</p>
<p>Being a lisp, Fennel has no statements, so if returns a value as an expression. Lua programmers will be glad to know there is no need to construct precarious chains of and/or just to get a value!</p>
<p>The other conditional is when, which is used for an arbitrary number of side-effects and has no else clause:</p>
<dl> 
 
<dd> <pre>(when (currently-raining?)
  (wear &quot;boots&quot;)
  (deploy-umbrella))
    </pre> </dd>
</dl> <h2>BACK TO TABLES JUST FOR A BIT</h2>
<p>Strings that don't have spaces or reserved characters in them can use the :shorthand syntax instead, which is often used for table keys:</p>
<dl> 
 
<dd> <pre>{:key value :number 531}
    </pre> </dd>
</dl>
<p>If a table has string keys like this, you can pull fields out of it easily with a dot if the keys are known up front:</p>
<dl> 
 
<dd> <pre>(let [tbl {:x 52 :y 91}]
  (+ tbl.x tbl.y)) ; -&gt; 143
    </pre> </dd>
</dl>
<p>You can also use this syntax with set:</p>
<dl> 
 
<dd> <pre>(let [tbl {}]
  (set tbl.one 1)
  (set tbl.two 2)
  tbl) ; -&gt; {:one 1 :two 2}
    </pre> </dd>
</dl>
<p>If a table key has the same name as the variable you're binding it to, you can omit the key name and use : instead:</p>
<dl> 
 
<dd> <pre>(let [one 1 two 2
      tbl {: one : two}]
  tbl) ; -&gt; {:one 1 :two 2}
    </pre> </dd>
</dl>
<p>Finally, let can destructure a table into multiple locals.</p>
<p>There is positional destructuring:</p>
<dl> 
 
<dd> <pre>(let [data [1 2 3]
      [fst snd thrd] data]
  (print fst snd thrd)) ; -&gt; 1       2       3
    </pre> </dd>
</dl>
<p>And destructuring of tables via key:</p>
<dl> 
 
<dd> <pre>(let [pos {:x 23 :y 42}
      {:x x-pos :y y-pos} pos]
  (print x-pos y-pos)) ; -&gt; 23      42
    </pre> </dd>
</dl>
<p>As above, if a table key has the same name as the variable you're destructuring it to, you can omit the key name and use : instead:</p>
<dl> 
 
<dd> <pre>(let [pos {:x 23 :y 42}
      {: x : y} pos]
  (print x y)) ; -&gt; 23      42
    </pre> </dd>
</dl>
<p>This can nest and mix and match:</p>
<dl> 
 
<dd> <pre>(let [f (fn [] [&quot;abc&quot; &quot;def&quot; {:x &quot;xyz&quot; :y &quot;abc&quot;}])
      [a d {:x x : y}] (f)]
  (print a d)
  (print x y))
    </pre> </dd>
</dl>
<p>If the size of the table doesn't match the number of binding locals, missing values are filled with nil and extra values are discarded. Note that unlike many languages, nil in Lua actually represents the absence of a value, and thus tables cannot contain nil. It is an error to try to use nil as a key, and using nil as a value removes whatever entry was at that key before.</p> <h2>ERROR HANDLING</h2>
<p>Errors in Lua have two forms they can take. Functions in Lua can return any number of values, and most functions which can fail will indicate failure by using two return values: nil followed by a failure message string. You can interact with this style of function in Fennel by placing the function call into a table and pattern matching against the table:</p>
<dl> 
 
<dd> <pre>(case [(io.open &quot;file&quot;)]
  ;; when io.open succeeds, it will return a file, but if it fails
  ;; it will return nil and an err-msg string describing why
  [f] (do (use-file-contents (f:read :*all))
          (f:close))
  [nil err-msg] (report-error &quot;Could not open file:&quot; err-msg))
    </pre> </dd>
</dl>
<p>You can write your own function which returns multiple values by calling values.</p>
<dl> 
 
<dd> <pre>(fn use-file [filename]
  (if (valid-file-name? filename)
      (open-file filename)
      (values nil (.. &quot;Invalid filename: &quot; filename))))
    </pre> </dd>
</dl>
<p><b>Note</b>: while errors are the most common reason to return multiple values from a function, it can be used in other cases as well. This is the most complicated feature of Lua, and a full discussion is out of scope for this tutorial, but it's https://benaiah.me/posts/everything-you-didnt-want-to-know-about-lua-multivals/ covered well elsewhere.</p>
<p>The problem with this type of error is that it does not compose well; the error status must be propagated all the way along the call chain from inner to outer. To address this, you can use error. This will terminate the whole process unless it's within a protected call, similar to the way in other languages where throwing an exception will stop the program unless it is within a try/catch. You can make a protected call with pcall:</p>
<dl> 
 
<dd> <pre>(let [(ok? val-or-msg) (pcall potentially-disastrous-call filename)]
  (if ok?
      (print &quot;Got value&quot; val-or-msg)
      (print &quot;Could not get value:&quot; val-or-msg)))
    </pre> </dd>
</dl>
<p>The pcall invocation there means you are running (potentially-disastrous-call filename) in protected mode. pcall takes an arbitrary number of arguments which are passed on to the function. You can see that pcall returns a boolean (ok? here) to let you know if the call succeeded or not, and a second value (val-or-msg) which is the actual value if it succeeded or an error message if it didn't.</p>
<p>The assert function takes a value and an error message; it calls error if the value is nil and returns it otherwise. This can be used to turn multiple-value failures into errors (kind of the inverse of pcall which turns errors into multiple-value failures):</p>
<dl> 
 
<dd> <pre>(let [f (assert (io.open filename))
      contents (f.read f &quot;*all&quot;)]
  (f.close f)
  contents)
    </pre> </dd>
</dl>
<p>In this example because io.open returns nil and an error message upon failure, a failure will trigger an error and halt execution.</p> <h2>VARIADIC FUNCTIONS</h2>
<p>Fennel supports variadic functions (in other words, functions which take any number of arguments) like many languages. The syntax for taking a variable number of arguments to a function is the ... symbol, which must be the last parameter to a function. This syntax is inherited from Lua rather than Lisp.</p>
<p>The ... form is not a list or first class value, it expands to multiple values inline. To access individual elements of the vararg, you can destructure with parentheses, or first wrap it in a table literal ([...]) and index like a normal table, or use the select function from Lua's core library. Often, the vararg can be passed directly to another function such as print without needing to bind it.</p>
<dl> 
 
<dd> <pre>(fn print-each [...]
  (each [i v (ipairs [...])]
    (print (.. &quot;Argument &quot; i &quot; is &quot; v))))
(print-each :a :b :c)
    </pre> </dd> 
 
<dd> <pre>(fn myprint [prefix ...]
  (io.write prefix)
  (io.write (.. (select &quot;#&quot; ...) &quot; arguments given: &quot;))
  (print ...))
(myprint &quot;:D &quot; :d :e :f)
    </pre> </dd>
</dl>
<p>Varargs are scoped differently than other variables as well - they are only accessible to the function in which they are created. Unlike normal values, functions cannot close over them. This means that the following code will NOT work, as the varargs in the inner function are out of scope.</p>
<dl> 
 
<dd> <pre>(fn badcode [...]
  (fn []
    (print ...)))
    </pre> </dd>
</dl> <h2>STRICT GLOBAL CHECKING</h2>
<p>If you get an error that says unknown global in strict mode it means that you're trying compile code that uses a global which the Fennel compiler doesn't know about. Most of the time, this is due to a coding mistake. However, in some cases you may get this error with a legitimate global reference. If this happens, it may be due to an inherent limitation of Fennel's strategy. You can use _G.myglobal to refer to it in a way that works around this check and calls attention to the fact that this is in fact a global.</p>
<p>Another possible cause for this error is a modified <a href="https://www.lua.org/pil/14.3.html">function environment</a>. The solution depends on how you're using Fennel:</p>
<dl> 
<dt>•</dt> 
<dd>Embedded Fennel can have its searcher modified to ignore certain (or all) globals via the allowedGlobals parameter. See the <a href="https://fennel-lang.org/api">Lua API</a> page for instructions.</dd> 
<dt>•</dt> 
<dd>Fennel's CLI has the --globals parameter, which accepts a comma-separated list of globals to ignore. For example, to disable strict mode for globals x, y, and z:</dd>
<dd> <pre>fennel --globals x,y,z yourfennelscript.fnl
    </pre> </dd></dl> <h2>GOTCHAS</h2>
<p>There are a few surprises that might bite seasoned lispers. Most of these result necessarily from Fennel's insistence upon imposing zero runtime overhead over Lua.</p>
<dl> 
<dt>•</dt> 
<dd>The arithmetic, comparison, and boolean operators are not first-class functions. They can behave in surprising ways with multiple-return-valued functions, because the number of arguments to them must be known at compile-time.</dd> 
<dt>•</dt> 
<dd>There is no apply function; instead use table.unpack or unpack depending on your Lua version: (f 1 3 (table.unpack [4 9])) does what (apply f 1 3 [4 9]) would do in other lisps.</dd> 
<dt>•</dt> 
<dd>Tables are compared for equality by identity, not based on the value of their contents, as per <a href="https://p.hagelb.org/equal-rights-for-functional-objects.html">Baker</a>.</dd> 
<dt>•</dt> 
<dd>Return values in the repl will get pretty-printed, but calling (print tbl) will emit output like table: 0x55a3a8749ef0. If you don't already have one, it's recommended for debugging to define a printer function which calls fennel.view on its argument before printing it: (local fennel (require :fennel)) (fn _G.pp [x] (print (fennel.view x))). If you add this definition to your ~/.fennelrc file it will be available in the standard repl.</dd> 
<dt>•</dt> 
<dd>Lua programmers should note Fennel functions cannot do early returns.</dd>
</dl> <h2>OTHER STUFF JUST WORKS</h2>
<p>Note that built-in functions in <a href="https://www.lua.org/manual/5.4/manual.html#6">Lua's standard library</a> like math.random above can be called with no fuss and no overhead.</p>
<p>This includes features like coroutines, which are often implemented using special syntax in other languages. Coroutines <a href="https://leafo.net/posts/itchio-and-coroutines.html">let you express non-blocking operations without callbacks</a>.</p>
<p>Tables in Lua may seem a bit limited, but <a href="https://www.lua.org/pil/13.html">metatables</a> allow a great deal more flexibility. All the features of metatables are accessible from Fennel code just the same as they would be from Lua.</p> <h2>MODULES AND MULTIPLE FILES</h2>
<p>You can use the require function to load code from other files.</p>
<dl> 
 
<dd> <pre>(let [lume (require :lume)
      tbl [52 99 412 654]
      plus (fn [x y] (+ x y))]
  (lume.map tbl (partial plus 2))) ; -&gt; [54 101 414 656]
    </pre> </dd>
</dl>
<p>Modules in Fennel and Lua are simply tables which contain functions and other values. The last value in a Fennel file will be used as the value of the whole module. Technically this can be any value, not just a table, but using a table is most common for good reason.</p>
<p>To require a module that's in a subdirectory, take the file name, replace the slashes with dots, and remove the extension, then pass that to require. For instance, a file called lib/ui/menu.lua would be read when loading the module lib.ui.menu.</p>
<p>When you run your program with the fennel command, you can call require to load Fennel or Lua modules. But in other contexts (such as compiling to Lua and then using the lua command, or in programs that embed Lua) it will not know about Fennel modules. You need to install the searcher that knows how to find .fnl files:</p>
<dl> 
 
<dd> <pre>require(&quot;fennel&quot;).install()
local mylib = require(&quot;mylib&quot;) -- will compile and load code in mylib.fnl
    </pre> </dd>
</dl>
<p>Once you add this, require will work on Fennel files just like it does with Lua; for instance (require :mylib.parser) will look in &quot;mylib/parser.fnl&quot; on Fennel's search path (stored in fennel.path which is distinct from package.path used to find Lua modules). The path usually includes an entry to let you load things relative to the current directory by default.</p> <h2>RELATIVE REQUIRE</h2>
<p>There are several ways to write a library which uses modules. One of these is to rely on something like LuaRocks, to manage library installation and availability of it and its modules. Another way is to use the relative require style for loading nested modules. With relative require, libraries don't depend on the root directory name or its location when resolving inner module paths.</p>
<p>For example, here's a small example library, which contains an init.fnl file, and a module at the root directory:</p>
<dl> 
 
<dd> <pre>;; file example/init.fnl:
(local a (require :example.module-a))
{:hello-a a.hello}
    </pre> </dd>
</dl>
<p>Here, the main module requires additional example.module-a module, which holds the implementation:</p>
<dl> 
 
<dd> <pre>;; file example/module-a.fnl
(fn hello [] (print &quot;hello from a&quot;))
{:hello hello}
    </pre> </dd>
</dl>
<p>The main issue here is that the path to the library must be exactly example, e.g. library must be required as (require :example) for it to work, which can't be enforced on the library user. For example, if the library were moved into libs directory of the project to avoid cluttering, and required as (require :libs.example), there will be a runtime error. This happens because library itself will try to require :example.module-a and not :libs.example.module-a, which is now the correct module path:</p>
<dl> 
 
<dd> <pre>runtime error: module 'example.module-a' not found:
        no field package.preload['example.module-a']
        ...
        no file './example/module-a.lua'
        ...
stack traceback:
  [C]: in function 'require'
  ./libs/example/init.fnl:2: in main chunk
    </pre> </dd>
</dl>
<p>LuaRocks addresses this problem by enforcing both the directory name and installation path, populating the LUA_PATH environment variable to make the library available. This, of course, can be done manually by setting LUA_PATH per project in the build pipeline, pointing it to the right directory. But this is not very transparent, and when requiring a project local library it's better to see the full path, that directly maps to the project's file structure, rather than looking up where the LUA_PATH is modified.</p>
<p>In the Fennel ecosystem we encourage a simpler way of managing project dependencies. Simply dropping a library into your project's tree or using git submodule is usually enough, and the require paths should be handled by the library itself.</p>
<p>Here's how a relative require path can be specified in the libs/example/init.fnl to make it name/path agnostic, assuming that we've moved our example library there:</p>
<dl> 
 
<dd> <pre>;; file libs/example/init.fnl:
(local a (require (.. ... :.module-a)))
{:hello-a a.hello}
    </pre> </dd>
</dl>
<p>Now, it doesn't matter how library is named or where we put it - we can require it from anywhere. It works because when requiring the library with (require :lib.example), the first value in ... will hold the &quot;lib.example&quot; string. This string is then concatenated with the &quot;.module-a&quot;, and require will properly find and load the nested module at runtime under the &quot;lib.example.module-a&quot; path. It's a Lua feature, and not something Fennel specific, and it will work the same when the library is AOT compiled to Lua.</p> <h3>Compile-time relative include</h3>
<p>Since Fennel v0.10.0 this also works at compile-time, when using the include special or the --require-as-include flag, with the constraint that the expression can be computed at compile time. This means that the expression must be self-contained, i.e. doesn't refer to locals or globals, but embeds all values directly. In other words, the following code will only work at runtime, but not with include or --require-as-include because current-module is not known at compile time:</p>
<dl> 
 
<dd> <pre>(local current-module ...)
(require (.. current-module :.other-module))
    </pre> </dd>
</dl>
<p>This, on the other hand, will work both at runtime and at compile time:</p>
<dl> 
 
<dd> <pre>(require (.. ... :.other-module))
    </pre> </dd>
</dl>
<p>The ... module args are propagated during compilation, so when the application which uses this library is compiled, all library code is correctly included into the self-contained Lua file.</p>
<p>Compiling a project that uses this example library with --require-as-include will include the following section in the resulting Lua code:</p>
<dl> 
 
<dd> <pre>package.preload[&quot;libs.example.module-a&quot;] = package.preload[&quot;libs.example.module-a&quot;] or function(...)
  local function hello()
    return print(&quot;hello from a&quot;)
  end
  return {hello = hello}
end
    </pre> </dd>
</dl>
<p>Note that the package.preload entry contains a fully qualified path &quot;libs.example.module-a&quot;, which was resolved at compile time.</p> <h3>Requiring modules from modules other than init.fnl</h3>
<p>To require a module from a module other than init module, we must keep the path up to the current module, but remove the module name. For example, let's add a greet module in libs/example/utils/greet.fnl, and require it from libs/example/module-a.fnl:</p>
<dl> 
 
<dd> <pre>;; file libs/example/utils/greet.fnl:
(fn greet [who] (print (.. &quot;hello &quot; who)))
    </pre> </dd>
</dl>
<p>This module can be required as follows:</p>
<dl> 
 
<dd> <pre>;; file libs/example/module-a.fnl
(local greet (require (.. (: ... :match &quot;(.+)%.[^.]+&quot;) :.utils.greet)))
(fn hello [] (print &quot;hello from a&quot;))
{:hello hello :greet greet}
    </pre> </dd>
</dl>
<p>The parent module name is determined via calling the match method on the current module name string (...).</p> <h2>AUTHORS</h2>
<p>Fennel Maintainers.</p>
