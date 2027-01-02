---
title: "fennel-reference(5)"
name: "fennel-reference"
section: "5"
letter: "f"
url: "/docs/linux/man/5-fennel-reference/"
description: "fennel-reference – Fennel Reference"
---

<p>fennel-reference – Fennel Reference</p> <h2>DESCRIPTION</h2>
<p>This document covers the syntax, built-in macros, and special forms recognized by the Fennel compiler. It does not include built-in Lua functions; see the <a href="https://www.lua.org/manual/5.1/">Lua reference manual</a> or the <a href="https://fennel-lang.org/lua-primer">Lua primer</a> for that. This is not an introductory text; see the <a href="https://fennel-lang.org/tutorial">tutorial</a> for that. If you already have a piece of Lua code you just want to see translated to Fennel, use <a href="https://fennel-lang.org/see">antifennel</a>.</p>
<p>A macro is a function which runs at compile time and transforms some Fennel code into different Fennel. A special form (or special) is a primitive construct which emits Lua code directly. When you are coding, you don't need to care about the difference between built-in macros and special forms; it is an implementation detail.</p>
<p>Remember that Fennel relies completely on Lua for its runtime. Everything Fennel does happens at compile-time, so you will need to familiarize yourself with Lua's standard library functions. Thankfully it's much smaller than almost any other language.</p>
<p>The one exception to this compile-time rule is the fennel.view function which returns a string representation of any Fennel data suitable for printing. But this is not part of the language itself; it is a library function which can be used from Lua just as easily.</p>
<p>Fennel source code should be UTF-8-encoded text.</p> <h2>SYNTAX</h2>
<p>(parentheses): used to delimit lists, which are primarily used to denote calls to functions, macros, and specials. Lists are a compile-time construct; they are not used at runtime. For example: (print &quot;hello world&quot;)</p>
<p>{curly brackets}: used to denote key/value table literals, also known as dictionaries. For example: {:a 1 :b 2} In a table if you have a string key followed by a symbol of the same name as the string, you can use : as the key and it will be expanded to a string containing the name of the following symbol.</p>
<dl> 
 
<dd> <pre>{: this} ; is shorthand for {:this this}
    </pre> </dd>
</dl>
<p>[square brackets]: used to denote sequential tables, which can be used for literal data structures and also in specials and macros to delimit where new identifiers are introduced, such as argument lists or let bindings. For example: [1 2 3]</p>
<p>The syntax for numbers is the <a href="https://www.lua.org/manual/5.4/manual.html#3.1">same as Lua's</a>, except that underscores may be used to separate digits for readability. Non-ASCII digits are not yet supported. Infinity and negative infinity are represented as .inf and -.inf. NaN and negative Nan are .nan and -.nan.</p>
<p>The syntax for strings uses double-quotes &quot; around the string's contents. Double quotes inside a string must be escaped with backslashes. The syntax for these is <a href="https://www.lua.org/manual/5.4/manual.html#3.1">the same as Lua's</a>, except that strings may contain newline characters. Single-quoted or long bracket strings are not supported.</p>
<p>Fennel has a lot fewer restrictions on identifiers than Lua. Identifiers are represented by symbols, but identifiers are not exactly the same as symbols; some symbols are used by macros for things other than identifiers. Symbols may not begin with digits or a colon, but may have digits anywhere else. Beyond that, any unicode characters are accepted as long as they are not unprintable or whitespace, one of the delimiter characters mentioned above, one of the a prefix characters listed below, or one of these reserved characters:</p>
<dl> 
<dt>•</dt> 
<dd>single quote: '</dd> 
<dt>•</dt> 
<dd>tilde: ~</dd> 
<dt>•</dt> 
<dd>semicolon: ;</dd> 
<dt>•</dt> 
<dd>at: @</dd>
</dl>
<p>Underscores are allowed in identifier names, but dashes are preferred as word separators. By convention, identifiers starting with underscores are used to indicate that a local is bound but not meant to be used.</p>
<p>The ampersand character &amp; is allowed in symbols but not in identifiers. This allows it to be reserved for macros, like the behavior of &amp;as in destructuring.</p>
<p>Symbols that contain a dot . or colon : are considered &quot;multi symbols&quot;. The part of the symbol before the first dot or colon is used as an identifier, and the part after the dot or colon is a field looked up on the local identified. A colon is only allowed before the final segment of a multi symbol, so x.y:z is valid but a:b.c is not. Colon multi symbols can only be used for method calls.</p>
<p>Fennel also supports certain kinds of strings that begin with a colon as long as they don't contain any characters which wouldn't be allowed in a symbol, for example :fennel-lang.org is another way of writing the string &quot;fennel-lang.org&quot;.</p>
<p>Spaces, tabs, newlines, vertical tabs, form feeds, and carriage returns are counted as whitespace. Non-ASCII whitespace characters are not yet supported.</p>
<p>Certain prefixes are expanded by the parser into longhand equivalents:</p>
<dl> 
<dt>•</dt> 
<dd>#foo expands to (hashfn foo)</dd> 
<dt>•</dt> 
<dd>`foo expands to (quote foo)</dd> 
<dt>•</dt> 
<dd>,foo expands to (unquote foo)</dd>
</dl>
<p>A semicolon and everything following it up to the end of the line is a comment.</p> <h2>FUNCTIONS</h2> <h3>fn function</h3>
<p>Creates a function which binds the arguments given inside the square brackets. Will accept any number of arguments; ones in excess of the declared ones are ignored, and if not enough arguments are supplied to cover the declared ones, the remaining ones are given values of nil.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre>(fn pxy [x y]
  (print (+ x y)))
    </pre> </dd>
</dl>
<p>Giving it a name is optional; if one is provided it will be bound to it as a local. The following mean exactly the same thing; the first is preferred mostly for indentation reasons, but also because it allows recursion:</p>
<dl> 
 
<dd> <pre>(fn pxy [x y]
  (print (+ x y)))
(local pxy (fn [x y]
             (print (+ x y))))
    </pre> </dd>
</dl>
<p>Providing a name that's a table field will cause it to be inserted in a table instead of bound as a local:</p>
<dl> 
 
<dd> <pre>(local functions {})
(fn functions.p [x y z]
  (print (* x (+ y z))))
;; equivalent to:
(set functions.p (fn [x y z]
                   (print (* x (+ y z)))))
    </pre> </dd>
</dl>
<p>Like Lua, functions in Fennel support tail-call optimization, allowing (among other things) functions to recurse indefinitely without overflowing the stack, provided the call is in a tail position.</p>
<p>The final form in this and all other function forms is used as the return value.</p> <h3>lambda/λ nil-checked function</h3>
<p>Creates a function like fn does, but throws an error at runtime if any of the listed arguments are nil, unless its identifier begins with ?.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre>(lambda [x ?y z]
  (print (- x (* (or ?y 1) z))))
    </pre> </dd>
</dl>
<p>Note that the Lua runtime will fill in missing arguments with nil when they are not provided by the caller, so an explicit nil argument is usually no different than omitting an argument.</p>
<p>Programmers coming from other languages in which it is an error to call a function with a different number of arguments than it is defined with often get tripped up by the behavior of fn. This is where lambda is most useful.</p>
<p>The lambda, case, case-try, match and match-try forms are the only place where the ?foo notation is used by the compiler to indicate that a nil value is allowed, but it is a useful notation elsewhere to communicate intent anywhere a new local is introduced.</p>
<p>The λ form is an alias for lambda and behaves identically.</p> <h3>Docstrings and metadata</h3>
<p>The fn, lambda, λ and macro forms accept an optional docstring.</p>
<dl> 
 
<dd> <pre>(fn pxy [x y]
  &quot;Print the sum of x and y&quot;
  (print (+ x y)))
(λ pxyz [x ?y z]
  &quot;Print the sum of x, y, and z. If y is not provided, defaults to 0.&quot;
  (print (+ x (or ?y 0) z)))
    </pre> </dd>
</dl>
<p>These are ignored by default outside of the REPL, unless metadata is enabled from the CLI (---metadata) or compiler options {useMetadata=true}, in which case they are stored in a metadata table along with the arglist, enabling viewing function docs via the doc macro.</p>
<dl> 
 
<dd> <pre>;; this only works in the repl
&gt;&gt; ,doc pxy
(pxy x y)
  Print the sum of x and y
    </pre> </dd>
</dl>
<p>Docstrings and other metadata can also be accessed via functions on the fennel API with fennel.doc and fennel.metadata.</p>
<p><i>(Since 1.1.0)</i></p>
<p>All forms that accept a docstring will also accept a metadata table in the same place:</p>
<dl> 
 
<dd> <pre>(fn add [...]
  {:fnl/docstring &quot;Add arbitrary amount of numbers.&quot;
   :fnl/arglist [a b &amp; more]}
  (match (values (select :# ...) ...)
    (0) 0
    (1 a) a
    (2 a b) (+ a b)
    (_ a b) (add (+ a b) (select 3 ...))))
    </pre> </dd>
</dl>
<p>Here the arglist is overridden by that in the metadata table (note that the contents of the table are implicitly quoted). Calling ,doc command in the REPL prints specified argument list of the next form:</p>
<dl> 
 
<dd> <pre>&gt;&gt; ,doc add
(add a b &amp; more)
  Add arbitrary amount of numbers.
    </pre> </dd>
</dl>
<p><i>(Since 1.3.0)</i></p>
<p>Arbitrary metadata keys are allowed in the metadata table syntax:</p>
<dl> 
 
<dd> <pre>(fn foo []
  {:deprecated &quot;v1.9.0&quot;
   :fnl/docstring &quot;*DEPRECATED* use foo2&quot;}
  ;; old way to do stuff
  )
(fn foo2 [x]
  {:added &quot;v2.0.0&quot;
   :fnl/docstring &quot;Incompatible but better version of foo!&quot;}
  ;; do stuff better, now with x!
  x)
    </pre> </dd>
</dl>
<p>In this example, the deprecated and added keys are used to store a version of a hypothetical library on which the functions were deprecated or added. External tooling then can leverage this information by using Fennel's metadata API:</p>
<dl> 
 
<dd> <pre>&gt;&gt; (local {: metadata} (require :fennel))
&gt;&gt; (metadata:get foo :deprecated)
&quot;v1.9.0&quot;
&gt;&gt; (metadata:get foo2 :added)
&quot;v2.0.0&quot;
    </pre> </dd>
</dl>
<p>Such metadata can be any data literal, including tables, with the only restriction that there are no side effects. Fennel's lists are disallowed as metadata values.</p>
<p><i>(Since 1.3.1)</i></p>
<p>For editing convenience, the metadata table literals are allowed after docstrings:</p>
<dl> 
 
<dd> <pre>(fn some-function [x ...]
  &quot;Docstring for some-function.&quot;
  {:fnl/arglist [x &amp; xs]
   :other :metadata}
  (let [xs [...]]
    ;; ...
    ))
    </pre> </dd>
</dl>
<p>In this case, the documentation string is automatically inserted to the metadata table by the compiler.</p>
<p>The whole metadata table can be obtained by calling metadata:get without the key argument:</p>
<dl> 
 
<dd> <pre>&gt;&gt; (local {: metadata} (require :fennel))
&gt;&gt; (metadata:get some-function)
{:fnl/arglist [&quot;x&quot; &quot;&amp;&quot; &quot;xs&quot;]
 :fnl/docstring &quot;Docstring for some-function.&quot;
 :other &quot;metadata&quot;}
    </pre> </dd>
</dl>
<p>Fennel itself only uses the fnl/docstring and fnl/arglist metadata keys but third-party code can make use of arbitrary keys.</p> <h3>Hash function literal shorthand</h3>
<p>It's pretty easy to create function literals, but Fennel provides an even shorter form of functions. Hash functions are anonymous functions of one form, with implicitly named arguments. All of the below functions are functionally equivalent:</p>
<dl> 
 
<dd> <pre>(fn [a b] (+ a b))
    </pre> </dd> 
 
<dd> <pre>(hashfn (+ $1 $2)) ; implementation detail; don't use directly
    </pre> </dd> 
 
<dd> <pre>#(+ $1 $2)
    </pre> </dd>
</dl>
<p>This style of anonymous function is useful as a parameter to higher order functions. It's recommended only for simple one-line functions that get passed as arguments to other functions.</p>
<p>The current implementation only allows for hash functions to use up to 9 arguments, each named $1 through $9, or those with varargs, delineated by $... instead of the usual .... A lone $ in a hash function is treated as an alias for $1.</p>
<p>Hash functions are defined with the hashfn macro or special character #, which wraps its single argument in a function literal. For example,</p>
<dl> 
 
<dd> <pre>#$3               ; same as (fn [x y z] z)
#[$1 $2 $3]       ; same as (fn [a b c] [a b c])
#{:a $1 :b $2}    ; same as (fn [a b] {:a a :b b})
#$                ; same as (fn [x] x) (aka the identity function)
#val              ; same as (fn [] val)
#[:one :two $...] ; same as (fn [...] [&quot;one&quot; &quot;two&quot; ...])
    </pre> </dd>
</dl>
<p>Hash arguments can also be used as parts of multisyms. For instance, #$.foo is a function which will return the value of the &quot;foo&quot; key in its first argument.</p>
<p>Unlike regular functions, there is no implicit do in a hash function, and thus it cannot contain multiple forms without an explicit do. The body itself is directly used as the return value rather than the last element in the body.</p> <h3>partial partial application</h3>
<p>Returns a new function which works like its first argument, but fills the first few arguments in place with the given ones. This is related to currying but different because calling it will call the underlying function instead of waiting till it has the &quot;correct&quot; number of args.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre>(fn add-print [x y] (print (+ x y)))
(partial add-print 2)
    </pre> </dd>
</dl>
<p>This example returns a function which will print a number that is 2 greater than the argument it is passed.</p> <h2>BINDING</h2> <h3>let scoped locals</h3>
<p>Introduces a new scope in which a given set of local bindings are used.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre>(let [x 89
      y 198]
  (print (+ x y 12))) ; =&gt; 299
    </pre> </dd>
</dl>
<p>These locals cannot be changed with set but they can be shadowed by an inner let or local. Outside the body of the let, the bindings it introduces are no longer visible. The last form in the body is used as the return value.</p>
<p>Any time you bind a local, you can destructure it if the value is a table:</p>
<p>Example:</p>
<dl> 
 
<dd> <pre>(let [[a b c] [1 2 3]]
  (+ a b c)) ; =&gt; 6
    </pre> </dd>
</dl>
<p><i>(Since 1.5.0)</i>: If the left-hand side and the right-hand side are both table literals, the actual table allocation will be optimized away, and a will be bound directly to 1 without any allocation.</p>
<p>If a table key is a string with the same name as the local you want to bind to, you can use shorthand of just : for the key name followed by the local name. This works for both creating tables and destructuring them.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre>(let [{:msg message : val} {:msg &quot;hello there&quot; :val 19}]
  (print message)
  val) ; prints &quot;hello there&quot; and returns 19
    </pre> </dd>
</dl>
<p>When destructuring a sequential table, you can capture all the remainder of the table in a local by using &amp;:</p>
<p>Example:</p>
<dl> 
 
<dd> <pre>(let [[a b &amp; c] [1 2 3 4 5 6]]
  (table.concat c &quot;,&quot;)) ; =&gt; &quot;3,4,5,6&quot;
    </pre> </dd>
</dl>
<p><i>(Since 1.3.0)</i>: This also works with function argument lists, but it has a small performance cost, so it's recommended to use ... instead in cases that are sensitive to overhead.</p>
<p>When destructuring a non-sequential table, you can capture the original table along with the destructuring by using &amp;as:</p>
<p>Example:</p>
<dl> 
 
<dd> <pre>(let [{:a a :b b &amp;as all} {:a 1 :b 2 :c 3 :d 4}]
  (+ a b all.c all.d)) ; =&gt; 10
    </pre> </dd>
</dl>
<p>For backwards-compatibility, you can also bind multiple values with parentheses in any context that supports destructuring. This is not necessary in current versions of Fennel, but older versions before 1.5.0 did not optimize away tables in destructuring, so this was required for efficient binding.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre>(let [(x y z) (table.unpack [10 9 8])]
  (+ x y z)) ; =&gt; 27
    </pre> </dd>
</dl> <h3>local declare local</h3>
<p>Introduces a new local inside an existing scope. Similar to let but without a body argument. Recommended for use at the top-level of a file for locals which will be used throughout the file.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre>(local tau-approx 6.28318)
    </pre> </dd>
</dl>
<p>Supports destructuring.</p> <h3>case pattern matching</h3>
<p><i>(Since 1.3.0)</i></p>
<p>Evaluates its first argument, then searches thru the subsequent pattern/body clauses to find one where the pattern matches the value, and evaluates the corresponding body. Pattern matching can be thought of as a combination of destructuring and conditionals.</p>
<p><b>Note</b>: Lua also has &quot;patterns&quot; which are matched against strings similar to how regular expressions work in other languages; these are two distinct concepts with similar names.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre>(case mytable
  59      :will-never-match-hopefully
  [9 q 5] (print :q q)
  [1 a b] (+ a b))
    </pre> </dd>
</dl>
<p>In the example above, we have a mytable value followed by three pattern/body clauses.</p>
<p>The first clause will only match if mytable is 59.</p>
<p>The second clause will match if mytable is a table with 9 as its first element, any non-nil value as its second value and 5 as its third element; if it matches, then it evaluates (print :q q) with q bound to the second element of mytable.</p>
<p>The final clause will only match if mytable has 1 as its first element and two non-nil values after it; if so then it will add up the second and third elements.</p>
<p>If no clause matches, the form evaluates to nil.</p>
<p>Patterns can be tables, literal values, or symbols. Any symbol that doesn't start with _ or ? is implicitly checked to be not nil. Symbols can be repeated in an expression to check for the same value.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre>(case mytable
  ;; the first and second values of mytable are not nil and are the same value
  [a a] (* a 2)
  ;; the first and second values are not nil and are not the same value
  [a b] (+ a b))
    </pre> </dd>
</dl>
<p>It's important to note that expressions are checked <i>in</i> <i>order!</i> In the above example, since [a a] is checked first, we can be confident that when [a b] is checked, the two values must be different. Had the order been reversed, [a b] would always match as long as they're not nil - even if they have the same value!</p>
<p>You may allow a symbol to optionally be nil by prefixing it with ?.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre>(case mytable
  ;; not-nil, maybe-nil
  [a ?b] :maybe-one-maybe-two-values
  ;; maybe-nil == maybe-nil, both are nil or both are the same value
  [?a ?a] :maybe-none-maybe-two-same-values
  ;; maybe-nil, maybe-nil
  [?a ?b] :maybe-none-maybe-one-maybe-two-values)
    </pre> </dd>
</dl>
<p>Symbols prefixed by an _ are ignored and may stand in as positional placeholders or markers for &quot;any&quot; value - including a nil value. A single _ is also often used at the end of a case expression to define an &quot;else&quot; style fall-through value to indicate that local needs to be non-nil but its value is not used other than that.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre>(case mytable
  ;; not-nil, anything
  [a _b] :maybe-one-maybe-two-values
  ;; anything, anything (different to the previous ?a example!)
  ;; note this is effectively the same as []
  [_a _a] :maybe-none-maybe-one-maybe-two-values
  ;; anything, anything
  ;; this is identical to [_a _a] and in this example would never actually match.
  [_a _b] :maybe-none-maybe-one-maybe-two-values
  ;; when no other clause matched, in this case any non-table value
  _ :no-match)
    </pre> </dd>
</dl>
<p>Tables can be nested, and they may be either sequential ([] style) or key/value ({} style) tables. Sequential tables will match if they have at least as many elements as the pattern. (To allow an element to be nil, see ? and _ as above.) Tables will <i>never</i> fail to match due to having too many elements - this means [] matches <i>any</i> table, not an <i>empty</i> table. You can use &amp; to capture all the remaining elements of a sequential table, just like let.</p>
<dl> 
 
<dd> <pre>(case mytable
  {:subtable [a b ?c] :depth depth} (* b depth)
  _ :unknown)
    </pre> </dd>
</dl>
<p>You can also match against multiple return values using parentheses. (These cannot be nested, but they can contain tables.) This can be useful for error checking.</p>
<dl> 
 
<dd> <pre>(case (io.open &quot;/some/file&quot;)
  (nil msg) (report-error msg)
  f (read-file f))
    </pre> </dd>
</dl> <h3>Guard Clauses</h3>
<p>Sometimes you need to match on something more general than a structure or specific value. In these cases you can use guard clauses:</p>
<dl> 
 
<dd> <pre>(case [91 12 53]
  (where [a b c] (= 5 a)) :will-not-match
  (where [a b c] (= 0 (math.fmod (+ a b c) 2)) (= 91 a)) c) ; -&gt; 53
    </pre> </dd>
</dl>
<p>In this case the pattern should be wrapped in parentheses but the first thing in the parentheses is the where symbol. Each form after the pattern is a condition; all the conditions must evaluate to true for that pattern to match.</p>
<p>If several patterns share the same body and guards, such patterns can be combined with or special in the where clause:</p>
<dl> 
 
<dd> <pre>(case [5 1 2]
  (where (or [a 3 9] [a 1 2]) (= 5 a)) &quot;Either [5 3 9] or [5 1 2]&quot;
  _ &quot;anything else&quot;)
    </pre> </dd>
</dl>
<p>This is essentially equivalent to:</p>
<dl> 
 
<dd> <pre>(case [5 1 2]
  (where [a 3 9] (= 5 a)) &quot;Either [5 3 9] or [5 1 2]&quot;
  (where [a 1 2] (= 5 a)) &quot;Either [5 3 9] or [5 1 2]&quot;
  _ &quot;anything else&quot;)
    </pre> </dd>
</dl>
<p>However, patterns which bind variables should not be combined with or if different variables are bound in different patterns or some variables are missing:</p>
<dl> 
 
<dd> <pre>;; bad
(case [1 2 3]
  ;; Will throw an error because `b' is nil for the first
  ;; pattern but the guard still uses it.
  (where (or [a 1 2] [a b 3]) (&lt; a 0) (&lt; b 1))
  :body)
;; ok
(case [1 2 3]
  (where (or [a b 2] [a b 3]) (&lt; a 0) (&lt;= b 1))
  :body)
    </pre> </dd>
</dl> <h3>Binding Pinning</h3>
<p>Symbols bound inside a case pattern are independent from any existing symbols in the current scope, that is - names may be re-used without consequence.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre>(let [x 1]
  (case [:hello]
    ;; `x` is simply bound to the first value of [:hello]
    [x] x)) ; -&gt; :hello
    </pre> </dd>
</dl>
<p>Sometimes it may be desirable to match against an existing value in the outer scope. To do this we can &quot;pin&quot; a binding inside the pattern with an existing outer binding with the unary (= binding-name) form. The unary (= binding-name) form is <i>only</i> valid in a case pattern and <i>must</i> be inside a (where) guard.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre>(let [x 1]
  (case [:hello]
    ;; 1 != :hello
    (where [(= x)]) x
    _ :no-match)) ; -&gt; no-match
(let [x 1]
  (case [1]
    ;; 1 == 1
    (where [(= x)]) x
    _ :no-match)) ; -&gt; 1
(let [pass :hunter2]
  (case (user-input)
    (where (= pass)) :login
    _ :try-again!))
    </pre> </dd>
</dl>
<p>Pinning is only required inside the pattern. Outer bindings are automatically available inside guards and bodies as long as the name has not been rebound in the pattern.</p>
<p><b>Note:</b> The case macro can be used in place of the if-let macro from Clojure. The reason Fennel doesn't have if-let is that case makes it redundant.</p> <h3>match pattern matching</h3>
<p>match is conceptually equivalent to case, except symbols in the patterns are always pinned with outer-scope symbols if they exist.</p>
<p>It supports all the same syntax as described in case except the pin ((= binding-name)) expression, as it is always performed.</p> <p>Be careful when using match that your symbols are not accidentally the same as any existing symbols! If you know you don't intend to pin any existing symbols you should use the case expression.</p> <dl> 
 
<dd> <pre>(let [x 95]
 (match [52 85 95]
   [b a a] :no ; because a=85 and a=95
   [x y z] :no ; because x=95 and x=52
   [a b x] :yes)) ; a and b are fresh values while x=95 and x=95
    </pre> </dd>
</dl>
<p>Unlike in case, if an existing binding has the value nil, the ? prefix is not necessary - it would instead create a new un-pinned binding!</p>
<p>Example:</p>
<dl> 
 
<dd> <pre>(let [name nil
      get-input (fn [] &quot;Dave&quot;)]
  (match (get-input)
    ;; name already exists as nil, &quot;Dave&quot; != nil so this *wont* match
    name (.. &quot;Hello &quot; name)
    ?no-input (.. &quot;Hello anonymous&quot;))) ; -&gt; &quot;Hello anonymous&quot;
    </pre> </dd>
</dl>
<p><b>Note:</b> Prior to Fennel 0.9.0 the match macro used infix ? operator to test patterns against the guards. While this syntax is still supported, where should be preferred instead:</p>
<dl> 
 
<dd> <pre>(match [1 2 3]
  (where [a 2 3] (&lt; 0 a)) &quot;new guard syntax&quot;
  ([a 2 3] ? (&lt; 0 a)) &quot;obsolete guard syntax&quot;)
    </pre> </dd>
</dl> <h3>case-try for matching multiple steps</h3>
<p>Evaluates a series of pattern matching steps. The value from the first expression is matched against the first pattern. If it matches, the first body is evaluated and its value is matched against the second pattern, etc.</p>
<p>If there is a (catch pat1 body1 pat2 body2 ...) form at the end, any mismatch from the steps will be tried against these patterns in sequence as a fallback just like a normal case. If no catch pattern matches, nil is returned.</p>
<p>If there is no catch, the mismatched value will be returned as the value of the entire expression.</p>
<dl> 
 
<dd> <pre>(fn handle [conn token]
  (case-try (conn:receive :*l)
    input (parse input)
    (where (command-name params (= token))) (commands.get command-name)
    command (pcall command (table.unpack params))
    (catch
     (_ :timeout) nil
     (_ :closed) (pcall disconnect conn &quot;connection closed&quot;)
     (_ msg) (print &quot;Error handling input&quot; msg))))
    </pre> </dd>
</dl>
<p>This is useful when you want to perform a series of steps, any of which could fail. The catch clause lets you keep all your error handling in one place. Note that there are two ways to indicate failure in Fennel and Lua: using the assert/error functions or returning nil followed by some data representing the failure. This form only works on the latter, but you can use pcall to transform error calls into values.</p> <h3>match-try for matching multiple steps</h3>
<p>Equivalent to case-try but uses match internally. See case and match for details on the differences between these two forms.</p>
<p>Unlike case-try, match-try will pin values in a given catch block with those in the original steps.</p>
<dl> 
 
<dd> <pre>(fn handle [conn token]
  (match-try (conn:receive :*l)
    input (parse input)
    (command-name params token) (commands.get command-name)
    command (pcall command (table.unpack params))
    (catch
      (_ :timeout) nil
      (_ :closed) (pcall disconnect conn &quot;connection closed&quot;)
      (_ msg) (print &quot;Error handling input&quot; msg))))
    </pre> </dd>
</dl> <h3>var declare local variable</h3>
<p>Introduces a new local inside an existing scope which may have its value changed. Identical to local apart from allowing set to work on it.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre>(var x 83)
    </pre> </dd>
</dl>
<p>Supports destructuring.</p> <h3>set set local variable or table field</h3>
<p>Changes the value of a variable introduced with var. Will not work on globals or let/local-bound locals. Can also be used to change a field of a table, even if the table is bound with let or local. If the table field name is static, use tbl.field; if the field name is dynamic, use (. tbl field).</p>
<p>Examples:</p>
<dl> 
 
<dd> <pre>(set x (+ x 91)) ; var
(let [t {:a 4 :b 8}] ; static table field
  (set t.a 2) t) ; =&gt; {:a 2 :b 8}
(let [t {:supported-chars {:x true}}
      field1 :supported-chars
      field2 :y] ; dynamic table field
  (set (. t field1 field2) true) t) ; =&gt; {:supported-chars {:x true :y true}}
    </pre> </dd>
</dl>
<p>This supports destructuring too.</p> <h3>tset set table field</h3>
<p>Sets the field of a given table to a new value.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre>(let [tbl {:d 32} field :d]
  (tset tbl field 19) tbl) ; =&gt; {:d 19}
    </pre> </dd>
</dl>
<p>You can provide multiple successive field names to perform nested sets. For example:</p>
<dl> 
 
<dd> <pre>(let [tbl {:a {:b {}}} field :c]
  (tset tbl :a :b field &quot;d&quot;) tbl) ; =&gt; {:a {:b {:c &quot;d&quot;}}}
    </pre> </dd>
</dl>
<p>Since 1.5.0, tset is mostly redundant because set can be used for table fields. The main exception is that tset works with doto and set does not.</p> <h3>with-open bind and auto-close file handles</h3>
<p>While Lua will automatically close an open file handle when it's garbage collected, GC may not run right away; with-open ensures handles are closed immediately, error or no, without boilerplate.</p>
<p>The usage is similar to let, except:</p>
<dl> 
<dt>•</dt> 
<dd>destructuring is disallowed (symbols only on the left-hand side)</dd> 
<dt>•</dt> 
<dd>every binding should be a file handle or other value with a :close method.</dd>
</dl>
<p>After executing the body, or upon encountering an error, with-open will invoke (value:close) on every bound variable before returning the results.</p>
<p>Normally the body is implicitly wrapped in a function and run with xpcall so that all bound handles are closed before it re-raises the error. However you can use --to-be-closed to make it use the native functionality in Lua 5.4+ which will do the same thing without xpcall interfering with stack traces.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre>;; Basic usage
(with-open [fout (io.open :output.txt :w) fin (io.open :input.txt)]
  (fout:write &quot;Here is some text!\n&quot;)
  ((fin:lines))) ; =&gt; first line of input.txt
;; This demonstrates that the file will also be closed upon error.
(var fh nil)
(local [ok err]
  [(pcall #(with-open [file (io.open :test.txt :w)]
             (set fh file) ; you would normally never do this
             (error :whoops!)))])
(io.type fh) ; =&gt; &quot;closed file&quot;
[ok err]     ; =&gt; [false &quot;&lt;error message and stacktrace&gt;&quot;]
    </pre> </dd>
</dl> <h3>pick-values emit exactly n values</h3>
<p>Discards all values after the first n when dealing with multi-values (...) and multiple returns. Useful for composing functions that return multiple values with variadic functions. Expands to a let expression that binds and re-emits exactly n values, e.g.</p>
<dl> 
 
<dd> <pre>(pick-values 2 (func))
    </pre> </dd>
</dl>
<p>expands to</p>
<dl> 
 
<dd> <pre>(let [[_0_ _1_] [(func)]] (values _0_ _1_))
    </pre> </dd>
</dl>
<p>Example:</p>
<dl> 
 
<dd> <pre>(pick-values 0 :a :b :c :d :e) ; =&gt; nil
[(pick-values 2 (table.unpack [:a :b :c]))] ;-&gt; [&quot;a&quot; &quot;b&quot;]
(fn add [x y ...]
  (let [sum (+ (or x 0) (or y 0))]
    (if (= ... nil)
      sum
      (add sum ...))))
(add (pick-values 2 10 10 10 10)) ; =&gt; 20
(-&gt;&gt; [1 2 3 4 5] (table.unpack) (pick-values 3) (add)) ; =&gt; 6
    </pre> </dd>
</dl>
<p><b>Note:</b> If n is greater than the number of values supplied, n values will still be emitted. This is reflected when using (select &quot;#&quot; ...) to count varargs, but tables [...] ignore trailing nils:</p>
<dl> 
 
<dd> <pre>(select :# (pick-values 5 &quot;one&quot; &quot;two&quot;)) ; =&gt; 5
[(pick-values 5 &quot;one&quot; &quot;two&quot;)]           ; =&gt; [&quot;one&quot; &quot;two&quot;]
    </pre> </dd>
</dl> <h2>FLOW CONTROL</h2> <h3>if conditional</h3>
<p>Checks a condition and evaluates a corresponding body. Accepts any number of condition/body pairs; if an odd number of arguments is given, the last value is treated as a catch-all &quot;else&quot;. Similar to cond in other lisps.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre>(let [x (math.random 64)]
  (if (= 0 (% x 10))
      &quot;multiple of ten&quot;
      (= 0 (% x 2))
      &quot;even&quot;
      &quot;I dunno, something else&quot;))
    </pre> </dd>
</dl>
<p>All values other than nil or false are treated as true.</p> <h3>when single side-effecting conditional</h3>
<p>Takes a single condition and evaluates the rest as a body if it's not nil or false. This is intended for side-effects. The last form in the body is used as the return value.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre>(when launch-missiles?
  (power-on)
  (open-doors)
  (fire))
    </pre> </dd>
</dl> <h3>each general iteration</h3>
<p>Runs the body once for each value provided by the iterator. Commonly used with ipairs (for sequential tables) or pairs (for any table in undefined order) but can be used with any iterator. Returns nil.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre>(each [key value (pairs mytbl)]
  (print &quot;executing key&quot;)
  (print (f value)))
    </pre> </dd>
</dl>
<p>Any loop can be terminated early by placing an &amp;until clause at the end of the bindings:</p>
<dl> 
 
<dd> <pre>(local out [])
(each [_ value (pairs tbl) &amp;until (&lt; max-len (length out))]
  (table.insert out value))
    </pre> </dd>
</dl>
<p><b>Note:</b> prior to fennel version 1.2.0, :until was used instead of &amp;until; the old syntax is still supported for backwards compatibility.</p>
<p>Most iterators return two values, but each will bind any number. See <a href="https://www.lua.org/pil/7.1.html">Programming in Lua</a> for details about how iterators work.</p> <h3>for numeric loop</h3>
<p>Counts a number from a start to stop point (inclusive), evaluating the body once for each value. Accepts an optional step. Returns nil.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre>(for [i 1 10 2]
  (log-number i)
  (print i))
    </pre> </dd>
</dl>
<p>This example will print all odd numbers under ten.</p>
<p>Like each, loops using for can also be terminated early with an &amp;until clause. The clause is checked before each iteration of the body; if it is true at the beginning then the body will not run at all.</p>
<dl> 
 
<dd> <pre>(var x 0)
(for [i 1 128 &amp;until (maxed-out? x)]
  (set x (+ x i)))
    </pre> </dd>
</dl> <h3>while good old while loop</h3>
<p>Loops over a body until a condition is met. Uses a native Lua while loop. Returns nil.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre>(var done? false)
(while (not done?)
  (print :not-done)
  (when (&lt; 0.95 (math.random))
    (set done? true)))
    </pre> </dd>
</dl> <h3>do evaluate multiple forms returning last value</h3>
<p>Accepts any number of forms and evaluates all of them in order, returning the last value. This is used for inserting side-effects into a form which accepts only a single value, such as in a body of an if when multiple clauses make it so you can't use when. Some lisps call this begin or progn.</p>
<dl> 
 
<dd> <pre>(if launch-missiles?
    (do
      (power-on)
      (open-doors)
      (fire))
    false-alarm?
    (promote lt-petrov))
    </pre> </dd>
</dl>
<p>Some other forms like fn and let have an implicit do.</p> <h2>DATA</h2> <h3>operators</h3>
<dl> 
<dt>•</dt> 
<dd>and, or, not: boolean</dd> 
<dt>•</dt> 
<dd>+, -, *, /, //, %, ^: arithmetic</dd> 
<dt>•</dt> 
<dd>&gt;, &lt;, &gt;=, &lt;=, =, not=: comparison</dd> 
<dt>•</dt> 
<dd>lshift, rshift, band, bor, bxor, bnot: bitwise operations</dd>
</dl>
<p>These all work as you would expect, with a few caveats. The bitwise operators are only available in Lua 5.3+, unless you use the --use-bit-lib flag or the useBitLib flag in the options table, which lets them be used in LuaJIT. The integer division operator (//) is only available in Lua 5.3+.</p>
<p>They all take any number of arguments, as long as that number is fixed at compile-time. For instance, (= 2 2 (table.unpack [2 5])) will evaluate to true because the compile-time number of values being compared is 3. Multiple values at runtime will not be taken into account.</p>
<p>Note that these are all special forms which cannot be used as higher-order functions.</p> <h3>.. string concatenation</h3>
<p>Concatenates its arguments into one string. Will coerce numbers into strings, but not other types.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre>(.. &quot;Hello&quot; &quot; &quot; &quot;world&quot; 7 &quot;!!!&quot;) ; =&gt; &quot;Hello world7!!!&quot;
    </pre> </dd>
</dl>
<p>String concatenation is subject to the same compile-time limit as the operators above; it is not aware of multiple values at runtime.</p> <h3>length string or table length</h3>
<p><i>(Changed in 0.3.0: it was called </i><i>#</i><i> before.)</i></p>
<p>Returns the length of a string or table. Note that the length of a table with gaps (nils) in it is undefined; it can return a number corresponding to any of the table's &quot;boundary&quot; positions between nil and non-nil values. If a table has nils and you want to know the last consecutive numeric index starting at 1, you must calculate it yourself with ipairs; if you want to know the maximum numeric key in a table with nils, you can use table.maxn on Lua &lt;= 5.2.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre>(+ (length [1 2 3 nil 8]) (length &quot;abc&quot;)) ; =&gt; 6 or 8
    </pre> </dd>
</dl> <h3>. table lookup</h3>
<p>Looks up a given key in a table. Multiple arguments will perform nested lookup.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre>(. mytbl myfield)
    </pre> </dd>
</dl>
<p>Example:</p>
<dl> 
 
<dd> <pre>(let [t {:a [2 3 4]}] (. t :a 2)) ; =&gt; 3
    </pre> </dd>
</dl>
<p>Note that if the field name is a string known at compile time, you don't need this and can just use mytbl.field.</p> <h3>Nil-safe ?. table lookup</h3>
<p>Looks up a given key in a table. Multiple arguments will perform nested lookup. If any of subsequent keys is not present, will short-circuit to nil.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre>(?. mytbl myfield)
    </pre> </dd>
</dl>
<p>Example:</p>
<dl> 
 
<dd> <pre>(let [t {:a [2 3 4]}] (?. t :a 4 :b)) ; =&gt; nil
(let [t {:a [2 3 4 {:b 42}]}] (?. t :a 4 :b)) ; =&gt; 42
    </pre> </dd>
</dl> <h3>icollect, collect table comprehension macros</h3>
<p><i>(Since 0.8.0)</i></p>
<p>The icollect macro takes a &quot;iterator binding table&quot; in the format that each takes, and returns a sequential table containing all the values produced by each iteration of the macro's body. This is similar to how map works in several other languages, but it is a macro, not a function.</p>
<p>If the value is nil, it is omitted from the return table. This is analogous to filter in other languages.</p>
<dl> 
 
<dd> <pre>(icollect [_ v (ipairs [1 2 3 4 5 6])]
  (if (&lt; 2 v) (* v v)))
;; -&gt; [9 16 25 36]
;; equivalent to:
(let [tbl []]
  (each [_ v (ipairs [1 2 3 4 5 6])]
    (tset tbl (+ (length tbl) 1) (if (&lt; 2 v) (* v v))))
  tbl)
    </pre> </dd>
</dl>
<p>The collect macro is almost identical, except that the body should return two things: a key and a value.</p>
<dl> 
 
<dd> <pre>(collect [k v (pairs {:apple &quot;red&quot; :orange &quot;orange&quot; :lemon &quot;yellow&quot;})]
  (if (not= v &quot;yellow&quot;)
      (values (.. &quot;color-&quot; v) k)))
;; -&gt; {:color-orange &quot;orange&quot; :color-red &quot;apple&quot;}
;; equivalent to:
(let [tbl {}]
  (each [k v (pairs {:apple &quot;red&quot; :orange &quot;orange&quot;})]
    (if (not= v &quot;yellow&quot;)
      (match [(.. &quot;color-&quot; v) k]
        [key value] (tset tbl key value))))
  tbl)
    </pre> </dd>
</dl>
<p>If the key and value are given directly in the body of collect and not nested in an outer form, then the values can be omitted for brevity:</p>
<dl> 
 
<dd> <pre>(collect [k v (pairs {:a 85 :b 52 :c 621 :d 44})]
  k (* v 5))
    </pre> </dd>
</dl>
<p>Like each and for, the table comprehensions support an &amp;until clause for early termination.</p>
<p>Both icollect and collect take an &amp;into clause which allows you put your results into an existing table instead of starting with an empty one:</p>
<dl> 
 
<dd> <pre>(icollect [_ x (ipairs [2 3]) &amp;into [9]]
  (* x 11))
;; -&gt; [9 22 33]
    </pre> </dd>
</dl>
<p><b>Note:</b> Prior to fennel version 1.2.0, :into was used instead of &amp;into; the old syntax is still supported for backwards compatibility.</p> <h3>accumulate iterator accumulation</h3>
<p><i>(Since 0.10.0)</i></p>
<p>Runs through an iterator and performs accumulation, similar to fold and reduce commonly used in functional programming languages. Like collect and icollect, it takes an iterator binding table and an expression as its arguments. The difference is that in accumulate, the first two items in the binding table are used as an &quot;accumulator&quot; variable and its initial value. For each iteration step, it evaluates the given expression and its value becomes the next accumulator variable. accumulate returns the final value of the accumulator variable.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre>(accumulate [sum 0
             i n (ipairs [10 20 30 40])]
    (+ sum n)) ; -&gt; 100
    </pre> </dd>
</dl>
<p>The &amp;until clause is also supported here for early termination.</p> <h3>faccumulate range accumulation</h3>
<p><i>(Since 1.3.0)</i></p>
<p>Identical to accumulate, but instead of taking an iterator and the same bindings as each, it accepts the same bindings as for and will iterate the numerical range. Accepts &amp;until just like for and accumulate.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre>(faccumulate [n 0 i 1 5] (+ n i)) ; =&gt; 15
    </pre> </dd>
</dl> <h3>fcollect range comprehension macro</h3>
<p><i>(Since 1.1.1)</i></p>
<p>Similarly to icollect, fcollect provides a way of building a sequential table. Unlike icollect, instead of an iterator it traverses a range, as accepted by the for special. The &amp;into and &amp;until clauses work the same as in icollect.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre>(fcollect [i 0 10 2]
  (if (&gt; i 2) (* i i)))
;; -&gt; [16 36 64 100]
;; equivalent to:
(let [tbl {}]
  (for [i 0 10 2]
    (if (&gt; i 2)
        (table.insert tbl (* i i))))
  tbl)
    </pre> </dd>
</dl> <h3>values multi-valued return</h3>
<p>Returns multiple values from a function. Usually used to signal failure by returning nil followed by a message.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre>(fn [filename]
  (if (valid-file-name? filename)
      (open-file filename)
      (values nil (.. &quot;Invalid filename: &quot; filename))))
    </pre> </dd>
</dl> <h2>OTHER</h2> <h3>: method call</h3>
<p>Looks up a function in a table and calls it with the table as its first argument. This is a common idiom in many Lua APIs, including some built-in ones.</p>
<p>Just like Lua, you can perform a method call by calling a function name where : separates the table variable and method name.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre>(let [f (assert (io.open &quot;hello&quot; &quot;w&quot;))]
  (f:write &quot;world&quot;)
  (f:close))
    </pre> </dd>
</dl>
<p>In the example above, f:write is a single multisym. If the name of the method or the table containing it isn't fixed, you can use : followed by the table and then the method's name to allow it to be a dynamic string instead:</p>
<p>Example:</p>
<dl> 
 
<dd> <pre>(let [f (assert (io.open &quot;hello&quot; &quot;w&quot;))
      method1 :write
      method2 :close]
  (: f method1 &quot;world&quot;)
  (: f method2))
    </pre> </dd>
</dl>
<p>Both of these examples are equivalent to the following:</p>
<dl> 
 
<dd> <pre>(let [f (assert (io.open &quot;hello&quot; &quot;w&quot;))]
  (f.write f &quot;world&quot;)
  (f.close f))
    </pre> </dd>
</dl>
<p>Unlike Lua, there's nothing special about defining functions that get called this way; typically it is given an extra argument called self but this is just a convention; you can name it anything.</p>
<dl> 
 
<dd> <pre>(local t {})
(fn t.enable [self]
  (set self.enabled? true))
(t:enable)
    </pre> </dd>
</dl> <h3>-&gt;, -&gt;&gt;, -?&gt; and -?&gt;&gt; threading macros</h3>
<p>The -&gt; macro takes its first value and splices it into the second form as the first argument. The result of evaluating the second form gets spliced into the first argument of the third form, and so on.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre>(-&gt; 52
    (+ 91 2) ; (+ 52 91 2)
    (- 8)    ; (- (+ 52 91 2) 8)
    (print &quot;is the answer&quot;)) ; (print (- (+ 52 91 2) 8) &quot;is the answer&quot;)
    </pre> </dd>
</dl>
<p>The -&gt;&gt; macro works the same, except it splices it into the last position of each form instead of the first.</p>
<p>-?&gt; and -?&gt;&gt;, the thread maybe macros, are similar to -&gt; &amp; -&gt;&gt; but they also do checking after the evaluation of each threaded form. If the result is false or nil then the threading stops and the result is returned. -?&gt; splices the threaded value as the first argument, like -&gt;, and -?&gt;&gt; splices it into the last position, like -&gt;&gt;.</p>
<p>This example shows how to use them to avoid accidentally indexing a nil value:</p>
<dl> 
 
<dd> <pre>(-?&gt; {:a {:b {:c 42}}}
     (. :a)
     (. :missing)
     (. :c)) ; -&gt; nil
(-?&gt;&gt; :a
      (. {:a :b})
      (. {:b :missing})
      (. {:c 42})) ; -&gt; nil
    </pre> </dd>
</dl>
<p>While -&gt; and -&gt;&gt; pass multiple values thru without any trouble, the checks in -?&gt; and -?&gt;&gt; prevent the same from happening there without performance overhead, so these pipelines are limited to a single value.</p> <p>Note that these have nothing to do with &quot;threads&quot; used for concurrency; they are named after the thread which is used in sewing. This is similar to the way that |&gt; works in OCaml and Elixir.</p> <h3>doto</h3>
<p>Similarly, the doto macro splices the first value into subsequent forms. However, it keeps the same value and continually splices the same thing in rather than using the value from the previous form for the next form.</p>
<dl> 
 
<dd> <pre>(doto (io.open &quot;/tmp/err.log&quot;)
  (: :write contents)
  (: :close))
;; equivalent to:
(let [x (io.open &quot;/tmp/err.log&quot;)]
  (: x :write contents)
  (: x :close)
  x)
    </pre> </dd>
</dl>
<p>The first form becomes the return value for the whole expression, and subsequent forms are evaluated solely for side-effects.</p> <h3>tail!</h3>
<p>Tail calls will be optimized automatically. However, the tail! form asserts that its argument is called in a tail position. You can use this when the code depends on tail call optimization; that way if the code is changed so that the recursive call is no longer in the tail position, it will cause a compile error instead of overflowing the stack later on large data sets.</p>
<dl> 
 
<dd> <pre>(fn process-all [data i]
  (case (process (. data i))
    :done (print &quot;Process completed.&quot;)
    :next (process-all data (+ i 1))
    :skip (do (tail! (process-all data (+ i 2)))
;;             ^^^^^ Compile error: Must be in tail position
              (print &quot;Skipped&quot; (+ i 1)))))
    </pre> </dd>
</dl> <h3>include</h3>
<dl> 
 
<dd> <pre>(include :my.embedded.module)
    </pre> </dd>
</dl>
<p>Loads Fennel/Lua module code at compile time and embeds it in the compiled output. The module name must resolve to a string literal during compilation. The bundled code will be wrapped in a function invocation in the emitted Lua and set on package.preload[modulename]; a normal require is then emitted where include was used to load it on demand as a normal module.</p>
<p>In most cases it's better to use require in your code and use the requireAsInclude option in the API documentation and the --require-as-include CLI flag (fennel --help) to accomplish this.</p>
<p>The require function is not part of Fennel; it comes from Lua. However, it works to load Fennel code. See the Modules and multiple files section in the tutorial and <a href="https://www.lua.org/pil/8.1.html">Programming in Lua</a> for details about require.</p>
<p>Starting from version 0.10.0 include and hence --require-as-include support semi-dynamic compile-time resolution of module paths similarly to import-macros. See the relative require section in the tutorial for more information.</p> <h3>assert-repl</h3>
<p><i>(Since 1.4.0)</i></p>
<p>Sometimes it's helpful for debugging purposes to drop a repl right into the middle of your code to see what's really going on. You can use the assert-repl macro to do this:</p>
<dl> 
 
<dd> <pre>(let [input (get-input)
      value []]
  (fn helper [x]
    (table.insert value (calculate x)))
  (assert-repl (transform helper value) &quot;could not transform&quot;))
    </pre> </dd>
</dl>
<p>This works as a drop-in replacement for the built-in assert function, but when the condition is false or nil, instead of an error, it drops into a repl which has access to all the locals that are in scope (input, value, and helper in the example above).</p>
<p>Note that this is meant for use in development and will not work with ahead-of-time compilation unless your build also includes Fennel as a library.</p>
<p>If you use the --assert-as-repl flag when running Fennel, calls to assert will be replaced with assert-repl automatically.</p>
<p><b>Note:</b> In Fennel 1.4.0, assert-repl accepted an options table for fennel.repl as an optional third argument. This was removed as a bug in 1.4.1, as it broke compatibility with assert.</p>
<p>The REPL spawned by assert-repl applies the same default options as fennel.repl, which as of Fennel 1.4.1 can be configured from the API. See the Fennel API reference for details.</p> <h3>Recovering from failed assertions</h3>
<p>You can ,return EXPRESSION from the repl to replace the original failing condition with a different arbitrary value. Returning false or nil will trigger a regular assert failure.</p>
<p><b>Note:</b> Currently, only a single value can be returned from the REPL this way. While ,return can be used to make a failed assertion recover, if the calling code expects multiple return values, it may cause unexpected behavior.</p> <h2>MACROS</h2>
<p>All forms which introduce macros do so inside the current scope. This is usually the top level for a given file, but you can introduce macros into nested scopes as well. Note that macros are a compile-time construct; they do not exist at runtime. As such macros cannot be exported at the bottom of a module like functions and other values.</p> <h3>import-macros load macros from a separate module</h3>
<p>Loads a module at compile-time and binds its functions as local macros.</p>
<p>A macro module exports any number of functions which take code forms as arguments at compile time and emit lists which are fed back into the compiler as code. Macro modules are searched for in filenames ending in .fnl <i>or</i> .fnlm. The module calling import-macros gets whatever functions have been exported to use as macros. For instance, here is a macro module which implements when2 in terms of if and do:</p>
<dl> 
 
<dd> <pre>(fn when2 [condition body1 &amp; rest-body]
  (assert body1 &quot;expected body&quot;)
  `(if ,condition
     (do ,body1 ,(unpack rest-body))))
{:when2 when2}
    </pre> </dd>
</dl>
<p>For a full explanation of how this works see the macro guide. All forms in Fennel are normal tables you can use table.insert, ipairs, destructuring, etc on. The backtick on the third line creates a template list for the code emitted by the macro, and the comma serves as &quot;unquote&quot; which splices values into the template.</p>
<p>Assuming the code above is in the file &quot;my-macros.fnl&quot; then it turns this input:</p>
<dl> 
 
<dd> <pre>(import-macros {: when2} :my-macros)
(when2 (= 3 (+ 2 a))
  (print &quot;yes&quot;)
  (finish-calculation))
    </pre> </dd>
</dl>
<p>and transforms it into this code at compile time by splicing the arguments into the backtick template:</p>
<dl> 
 
<dd> <pre>(if (= 3 (+ 2 a))
  (do
    (print &quot;yes&quot;)
    (finish-calculation)))
    </pre> </dd>
</dl>
<p>The import-macros macro can take any number of binding/module-name pairs. It can also bind the entire macro module to a single name rather than destructuring it. In this case you can use a dot to call the individual macros inside the module:</p>
<dl> 
 
<dd> <pre>(import-macros mine :my-macros)
(mine.when2 (= 3 (+ 2 a))
  (print &quot;yes&quot;)
  (finish-calculation))
    </pre> </dd>
</dl>
<p>Note that all macro code runs at compile time, which happens before runtime. Locals which are in scope at runtime are not visible during compile-time. So this code will not work:</p>
<dl> 
 
<dd> <pre>(local (module-name file-name) ...)
(import-macros mymacros (.. module-name &quot;.macros&quot;))
    </pre> </dd>
</dl>
<p>However, this code will work, provided the module in question exists:</p>
<dl> 
 
<dd> <pre>(import-macros mymacros (.. ... &quot;.macros&quot;))
    </pre> </dd>
</dl>
<p>See &quot;Compiler API&quot; below for details about additional functions visible inside compiler scope which macros run in.</p> <h3>Macro module searching</h3>
<p>By default, Fennel will search for macro modules similarly to how it searches for normal runtime modules: by walking thru entries on fennel.macro-path and checking the filesystem for matches. However, in some cases this might not be suitable, for instance if your Fennel program is packaged in some kind of archive file and the modules do not exist as distinct files on disk.</p>
<p>To support this case you can add your own searcher function to the fennel.macro-searchers table. For example, assuming find-in-archive is a function which can look up strings from the archive given a path:</p>
<dl> 
 
<dd> <pre>(local fennel (require :fennel))
(fn my-searcher [module-name]
  (let [filename (.. &quot;src/&quot; module-name &quot;.fnl&quot;)]
    (match (find-in-archive filename)
      code (values (partial fennel.eval code {:env :_COMPILER})
                   filename))))
(table.insert fennel.macro-searchers my-searcher)
    </pre> </dd>
</dl>
<p>The searcher function should take a module name as a string and return two values if it can find the macro module: a loader function which will return the macro table when called, and an optional filename. The loader function will receive the module name and the filename as arguments.</p> <h3>macros define several macros</h3>
<p>Defines a table of macros. Note that inside the macro definitions, you cannot access variables and bindings from the surrounding code. The macros are essentially compiled in their own compiler environment. Again, see the &quot;Compiler API&quot; section for more details about the functions available here.</p>
<dl> 
 
<dd> <pre>(macros {:my-max (fn [x y]
                   `(let [x# ,x y# ,y]
                      (if (&lt; x# y#) y# x#)))})
(print (my-max 10 20))
(print (my-max 20 10))
(print (my-max 20 20))
    </pre> </dd>
</dl> <h3>macro define a single macro</h3>
<dl> 
 
<dd> <pre>(macro my-max [x y]
  `(let [x# ,x y# ,y]
     (if (&lt; x# y#) y# x#)))
    </pre> </dd>
</dl>
<p>If you are only defining a single macro, this is equivalent to the previous example. The syntax mimics fn.</p> <h3>macrodebug print the expansion of a macro</h3>
<dl> 
 
<dd> <pre>(macrodebug (-&gt; abc
                (+ 99)
                (&lt; 0)
                (when (os.exit))))
; -&gt; (if (&lt; (+ abc 99) 0) (do (os.exit)))
    </pre> </dd>
</dl>
<p>Call the macrodebug macro with a form and it will repeatedly expand top-level macros in that form and print out the resulting form. Note that the resulting form will usually not be sensibly indented, so you might need to copy it and reformat it into something more readable.</p>
<p>Note that this prints at compile-time since macrodebug is a macro.</p> <h3>Macro gotchas</h3>
<p>It's easy to make macros which accidentally evaluate their arguments more than once. This is fine if they are passed literal values, but if they are passed a form which has side-effects, the result will be unexpected:</p>
<dl> 
 
<dd> <pre>(var v 1)
(macros {:my-max (fn [x y]
                   `(if (&lt; ,x ,y) ,y ,x))})
(fn f [] (set v (+ v 1)) v)
(print (my-max (f) 2)) ; -&gt; 3 since (f) is called twice in the macro body above
    </pre> </dd>
</dl>
<p>In order to prevent <a href="https://gist.github.com/nimaai/2f98cc421c9a51930e16#variable-capture">accidental symbol capture</a>, you may not bind a bare symbol inside a backtick as an identifier. Appending a # on the end of the identifier name as above invokes &quot;auto gensym&quot; which guarantees the local name is unique.</p>
<dl> 
 
<dd> <pre>(macros {:my-max (fn [x y]
                   `(let [x2 ,x y2 ,y]
                      (if (&lt; x2 y2) y2 x2)))})
(print (my-max 10 20))
; Compile error in 'x2' unknown:?: macro tried to bind x2 without gensym; try x2# instead
    </pre> </dd>
</dl>
<p>macros is useful for one-off, quick macros, or even some more complicated macros, but be careful. It may be tempting to try and use some function you have previously defined, but if you need such functionality, you should probably use import-macros.</p>
<p>For example, this will not compile in strict mode! Even when it does allow the macro to be called, it will fail trying to call a global my-fn when the code is run:</p>
<dl> 
 
<dd> <pre>(fn my-fn [] (print &quot;hi!&quot;))
(macros {:my-max (fn [x y]
                   (my-fn)
                   `(let [x# ,x y# ,y]
                      (if (&lt; x# y#) y# x#)))})
; Compile error in 'my-max': attempt to call global '__fnl_global__my_2dfn' (a nil value)
    </pre> </dd>
</dl>
<p>See the <a href="https://fennel-lang.org/macros">macro guide</a> for more details about writing macros.</p> <h3>eval-compiler</h3>
<p>Evaluate a block of code during compile-time with access to compiler scope. This gives you a superset of the features you can get with macros, but you should use macros if you can.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre>(eval-compiler
  (each [name (pairs _G)]
    (print name)))
    </pre> </dd>
</dl>
<p>This prints all the functions available in compiler scope.</p> <h3>Compiler Environment</h3>
<p>Inside eval-compiler, macros, or macro blocks, as well as import-macros modules, the functions listed below are visible to your code.</p>
<dl> 
<dt>•</dt> 
<dd>list - return a list, which is a special kind of table used for code.</dd> 
<dt>•</dt> 
<dd>sym - turn a string into a symbol.</dd> 
<dt>•</dt> 
<dd>gensym - generates a unique symbol for use in macros, accepts an optional prefix string.</dd> 
<dt>•</dt> 
<dd>list? - is the argument a list? Returns the argument or false.</dd> 
<dt>•</dt> 
<dd>sym? - is the argument a symbol? Returns the argument or false.</dd> 
<dt>•</dt> 
<dd>table? - is the argument a non-list table? Returns the argument or false.</dd> 
<dt>•</dt> 
<dd>sequence? - is the argument a non-list <i>sequential</i> table (created with [], as opposed to {})? Returns the argument or false.</dd> 
<dt>•</dt> 
<dd>varg? - is this a ... symbol which indicates var args? Returns a special table describing the type or false.</dd> 
<dt>•</dt> 
<dd>multi-sym? - a multi-sym is a dotted symbol which refers to a table's field. Returns a table containing each separate symbol, or false.</dd> 
<dt>•</dt> 
<dd>comment? - is the argument a comment? Comments are only included when opts.comments is truthy.</dd> 
<dt>•</dt> 
<dd>view - fennel.view table serializer.</dd> 
<dt>•</dt> 
<dd>get-scope - return the scope table for the current macro call site.</dd> 
<dt>•</dt> 
<dd>assert-compile - works like assert but takes a list/symbol as its third argument in order to provide pinpointed error messages.</dd>
</dl>
<p>The following functions standardize Lua globals that change between 5.1-5.4. To limit common Lua-compatibility boilerplate such as (local unpack (or _G.unpack table.unpack)) from macro code, the following helpers are present in the macro environment:</p>
<dl> 
<dt>•</dt> 
<dd>unpack - _G.unpack in Lua 5.1/LuaJit, table.unpack in Lua &gt;= 5.2</dd> 
<dt>•</dt> 
<dd>pack - Equivalent to table.pack available in Lua 5.2 and up. (pack :a nil :c nil nil) -&gt; {1 :a 3 :c :n 5}. Useful for reliably storing and correctly reproducing multi-values that contain nil.</dd>
</dl>
<p>These functions can be used from within macros only, not from any eval-compiler call:</p>
<dl> 
<dt>•</dt> 
<dd>in-scope? - does the symbol refer to an in-scope local? Returns the symbol or nil.</dd> 
<dt>•</dt> 
<dd>macroexpand - performs macroexpansion on its argument form; returns an AST.</dd>
</dl> <h3>Note: Compile-time List implementation</h3>
<p>Note that lists are compile-time concepts that don't exist at runtime; they are implemented as tables which have a special metatable to distinguish them from regular tables defined with square or curly brackets. Similarly symbols are tables with a string entry for their name and a marker metatable. You can use tostring to get the name of a symbol.</p> <h3>Sandboxing</h3>
<p>Inside macros or eval-compiler, by default there are only two ways that code can interact with &quot;the outside world&quot;; you can call print in order to debug, and you can call io.open in <i>read</i> mode on files inside the current directory or its subdirectories. The rest of the io table and the entire os table is not accessible.</p>
<p>You can loosen these restrictions by passing {:compiler-env _G} in the options table when using the compiler API or setting --no-compiler-sandbox on the command line to get full access.</p>
<p>Please note that the sandbox is not suitable to be used as a robust security mechanism. It has not been audited and should not be relied upon to protect you from running untrusted code.</p>
<p>Note that other internals of the compiler exposed in compiler scope but not listed above are subject to change.</p> <h2>lua ESCAPE HATCH</h2>
<p>There are some cases when you need to emit Lua output from Fennel in ways that don't match Fennel's semantics. For instance, if you are porting an algorithm from Lua that uses early returns, you may want to do the port as literally as possible first, and then come back to it later to make it idiomatic. You can use the lua special form to accomplish this:</p>
<dl> 
 
<dd> <pre>(fn find [tbl pred]
  (each [key val (pairs tbl)]
    (when (pred val)
      (lua &quot;return key&quot;))))
    </pre> </dd>
</dl>
<p>Lua code inside the string can refer to locals which are in scope; however note that it must refer to the names after mangling has been done, because the identifiers must be valid Lua. The Fennel compiler will change foo-bar to foo_bar in the Lua output in order for it to be valid, as well as other transformations. When in doubt, inspect the compiler output to see what it looks like. For example the following Fennel code:</p>
<dl> 
 
<dd> <pre>(local foo-bar 3)
(let [foo-bar :hello]
  (lua &quot;print(foo_bar0 .. \&quot; world\&quot;)&quot;))
    </pre> </dd>
</dl>
<p>will produce this Lua code:</p>
<dl> 
 
<dd> <pre>local foo_bar = 3
local foo_bar0 = &quot;hello&quot;
print(foo_bar0 .. &quot; world&quot;)
return nil
    </pre> </dd>
</dl>
<p>Normally in these cases you would want to emit a statement, in which case you would pass a string of Lua code as the first argument. But you can also use it to emit an expression if you pass in a string as the second argument.</p>
<p>Note that this should only be used in exceptional or temporary circumstances, and if you are able to avoid it, you should.</p> <h2>DEPRECATED FORMS</h2>
<p>The # form is a deprecated alias for length, and ~= is a deprecated alias for not=, kept for backwards compatibility.</p> <h3>require-macros load macros with less flexibility</h3>
<p><i>(Deprecated in 0.4.0)</i></p>
<p>The require-macros form is like import-macros, except it imports all macros without making it clear what new identifiers are brought into scope. It is strongly recommended to use import-macros instead.</p> <h3>pick-args create a function of fixed arity</h3>
<p><i>(Deprecated 0.10.0)</i></p>
<p>Like pick-values, but takes an integer n and a function/operator f, and creates a new function that applies exactly n arguments to f.</p> <h3>global set global variable</h3>
<p><i>(Deprecated in 1.1.0)</i></p>
<p>Sets a global variable to a new value. Note that there is no distinction between introducing a new global and changing the value of an existing one. This supports destructuring.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre>(global prettyprint (fn [x] (print (fennel.view x))))
    </pre> </dd>
</dl>
<p>Using global adds the identifier in question to the list of allowed globals so that referring to it later on will not cause a compiler error. However, globals are also available in the _G table, and accessing them that way instead is recommended for clarity.</p> <h3>Rest destructuring metamethod</h3>
<p><i>(Deprecated in 1.4.1, will be removed in future versions)</i></p>
<p>If a table implements __fennelrest metamethod it is used to capture the remainder of the table. It can be used with custom data structures implemented in terms of tables, which wish to provide custom rest destructuring. The metamethod receives the table as the first argument, and the amount of values it needs to drop from the beginning of the table, much like table.unpack</p>
<p>Example:</p>
<dl> 
 
<dd> <pre>(local t [1 2 3 4 5 6])
(setmetatable
 t
 {:__fennelrest (fn [t k]
                  (let [res {}]
                    (for [i k (length t)]
                      (tset res (tostring (. t i)) (. t i)))
                  res))})
(let [[a b &amp; c] t]
  c) ;; =&gt; {:3 3 :4 4 :5 5 :6 6}
    </pre> </dd>
</dl> <h2>AUTHORS</h2>
<p>Fennel Maintainers.</p>
