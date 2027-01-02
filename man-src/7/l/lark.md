---
title: "lark(7)"
name: "lark"
section: "7"
letter: "l"
url: "/docs/linux/man/7-lark/"
description: "lark – Lark Documentation"
---

<p>lark – Lark Documentation</p> <h2>PHILOSOPHY</h2>
<p>Parsers are innately complicated and confusing. They're difficult to understand, difficult to write, and difficult to use. Even experts on the subject can become baffled by the nuances of these complicated state-machines.</p>
<p>Lark's mission is to make the process of writing them as simple and abstract as possible, by following these design principles:</p> <h3>Design Principles</h3> <ul> <li>Readability matters</li> <li>Keep the grammar clean and simple</li> <li>Don't force the user to decide on things that the parser can figure out on its own</li> <li>Usability is more important than performance</li> <li>Performance is still very important</li> <li>Follow the Zen of Python, whenever possible and applicable</li>
</ul><p>In accordance with these principles, I arrived at the following design choices:</p>

<p> <br/> ----</p>

 <h3>Design Choices</h3> <h3>1. Separation of code and grammar</h3>
<p>Grammars are the de-facto reference for your language, and for the structure of your parse-tree. For any non-trivial language, the conflation of code and grammar always turns out convoluted and difficult to read.</p>
<p>The grammars in Lark are EBNF-inspired, so they are especially easy to read &amp; work with.</p> <h3>2. Always build a parse-tree (unless told not to)</h3>
<p>Trees are always simpler to work with than state-machines.</p> <ul> <li>Trees allow you to see the &quot;state-machine&quot; visually</li> <li>Trees allow your computation to be aware of previous and future states</li> <li>Trees allow you to process the parse in steps, instead of forcing you to do it all at once.</li>
</ul><p>And anyway, every parse-tree can be replayed as a state-machine, so there is no loss of information.</p>
<p>See this answer in more detail here &lt;https://github.com/erezsh/lark/issues/4&gt;.</p>
<p>To improve performance, you can skip building the tree for LALR(1), by providing Lark with a transformer (see the JSON example &lt;https://github.com/erezsh/lark/blob/master/examples/json_parser.py&gt;).</p> <h3>3. Earley is the default</h3>
<p>The Earley algorithm can accept <i>any</i> context-free grammar you throw at it (i.e. any grammar you can write in EBNF, it can parse). That makes it extremely friendly to beginners, who are not aware of the strange and arbitrary restrictions that LALR(1) places on its grammars.</p>
<p>As the users grow to understand the structure of their grammar, the scope of their target language, and their performance requirements, they may choose to switch over to LALR(1) to gain a huge performance boost, possibly at the cost of some language features.</p>
<p>Both Earley and LALR(1) can use the same grammar, as long as all constraints are satisfied.</p>
<p>In short, &quot;Premature optimization is the root of all evil.&quot;</p> <h3>Other design features</h3> <ul> <li>Automatically resolve terminal collisions whenever possible</li> <li>Automatically keep track of line &amp; column numbers</li>
</ul><h2>FEATURES</h2> <h3>Main Features</h3> <dl> 
<dt>•</dt> 
<dd>Earley parser, capable of parsing any context-free grammar</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Implements SPPF, for efficient parsing and storing of ambiguous grammars.</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>LALR(1) parser, limited in power of expression, but very efficient in space and performance (O(n)).</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Implements a parse-aware lexer that provides a better power of expression than traditional LALR implementations (such as ply).</dd>
</dl>
<ul> <li>EBNF-inspired grammar, with extra features (See: Grammar Reference)</li> <li>Builds a parse-tree (AST) automagically based on the grammar</li> <li>Stand-alone parser generator - create a small independent parser to embed in your project. (read more &lt;tools.html#stand-alone-parser&gt;)</li> <li>Flexible error handling by using an interactive parser interface (LALR only)</li> <li>Automatic line &amp; column tracking (for both tokens and matched rules)</li> <li>Automatic terminal collision resolution</li> <li>Warns on regex collisions using the optional <b>interegular</b> library. (read more &lt;how_to_use.html#regex-collisions&gt;)</li> <li>Grammar composition - Import terminals and rules from other grammars (see example &lt;https://github.com/lark-parser/lark/tree/master/examples/composition&gt;).</li> <li>Standard library of terminals (strings, numbers, names, etc.)</li> <li>Unicode fully supported</li> <li>Extensive test suite</li> <li>Type annotations (MyPy support)</li> <li>Pure-Python implementation</li>
</ul><p>Read more about the parsers</p> <h3>Extra features</h3> <ul> <li>Support for external regex module (see here &lt;classes.html#using-unicode-character-classes-with-regex&gt;)</li> <li>Import grammars from Nearley.js (read more &lt;tools.html#importing-grammars-from-nearleyjs&gt;)</li> <li>CYK parser</li> <li>Visualize your parse trees as dot or png files (see_example &lt;https://github.com/lark-parser/lark/blob/master/examples/fruitflies.py&gt;)</li> <li>Automatic reconstruction of input from parse-tree (see example &lt;https://github.com/lark-parser/lark/blob/master/examples/advanced/reconstruct_json.py&gt; and another example &lt;https://github.com/lark-parser/lark/blob/master/examples/advanced/reconstruct_python.py&gt;)</li> <li>Use Lark grammars in Julia &lt;https://github.com/jamesrhester/Lerche.jl&gt; and Javascript &lt;https://github.com/lark-parser/Lark.js&gt;.</li>
</ul><h2>PARSERS</h2>
<p>Lark implements the following parsing algorithms: Earley, LALR(1), and CYK</p> <h3>Earley</h3>
<p>An Earley Parser &lt;https://www.wikiwand.com/en/Earley_parser&gt; is a chart parser capable of parsing any context-free grammar at O(n^3), and O(n^2) when the grammar is unambiguous. It can parse most LR grammars at O(n). Most programming languages are LR, and can be parsed at a linear time.</p>
<p>Lark's Earley implementation runs on top of a skipping chart parser, which allows it to use regular expressions, instead of matching characters one-by-one. This is a huge improvement to Earley that is unique to Lark. This feature is used by default, but can also be requested explicitly using <b>lexer='dynamic'</b>.</p>
<p>It's possible to bypass the dynamic lexing, and use the regular Earley parser with a basic lexer, that tokenizes as an independent first step. Doing so will provide a speed benefit, but will tokenize without using Earley's ambiguity-resolution ability. So choose this only if you know why! Activate with <b>lexer='basic'</b></p>
<p><b>SPPF &amp; Ambiguity resolution</b></p>
<p>Lark implements the Shared Packed Parse Forest data-structure for the Earley parser, in order to reduce the space and computation required to handle ambiguous grammars.</p>
<p>You can read more about SPPF here &lt;https://web.archive.org/web/20191229100607/www.bramvandersanden.com/post/2014/06/shared-packed-parse-forest&gt;</p>
<p>As a result, Lark can efficiently parse and store every ambiguity in the grammar, when using Earley.</p>
<p>Lark provides the following options to combat ambiguity:</p> <ul> <li>Lark will choose the best derivation for you (default). Users can choose between different disambiguation strategies, and can prioritize (or demote) individual rules over others, using the rule-priority syntax.</li> <li>Users may choose to receive the set of all possible parse-trees (using ambiguity='explicit'), and choose the best derivation themselves. While simple and flexible, it comes at the cost of space and performance, and so it isn't recommended for highly ambiguous grammars, or very long inputs.</li> <li>As an advanced feature, users may use specialized visitors to iterate the SPPF themselves. There is also a 3rd party utility for iterating over the SPPF &lt;https://github.com/chanicpanic/lark-ambig-tools&gt;.</li>
</ul><p><b>lexer=&quot;dynamic_complete&quot;</b></p>
<p>Earley's &quot;dynamic&quot; lexer uses regular expressions in order to tokenize the text. It tries every possible combination of terminals, but it matches each terminal exactly once, returning the longest possible match.</p>
<p>That means, for example, that when <b>lexer=&quot;dynamic&quot;</b> (which is the default), the terminal <b>/a+/</b>, when given the text <b>&quot;aa&quot;</b>, will return one result, <b>aa</b>, even though <b>a</b> would also be correct.</p>
<p>This behavior was chosen because it is much faster, and it is usually what you would expect.</p>
<p>Setting <b>lexer=&quot;dynamic_complete&quot;</b> instructs the lexer to consider every possible regexp match. This ensures that the parser will consider and resolve every ambiguity, even inside the terminals themselves. This lexer provides the same capabilities as scannerless Earley, but with different performance tradeoffs.</p>
<p>Warning: This lexer can be much slower, especially for open-ended terminals such as <b>/.*/</b></p> <h3>LALR(1)</h3>
<p>LALR(1) &lt;https://www.wikiwand.com/en/LALR_parser&gt; is a very efficient, true-and-tested parsing algorithm. It's incredibly fast and requires very little memory. It can parse most programming languages (For example: Python and Java).</p>
<p>LALR(1) stands for:</p> <ul> <li>Left-to-right parsing order</li> <li>Rightmost derivation, bottom-up</li> <li>Lookahead of 1 token</li>
</ul><p>Lark comes with an efficient implementation that outperforms every other parsing library for Python (including PLY)</p>
<p>Lark extends the traditional YACC-based architecture with a <i>contextual lexer</i>, which processes feedback from the parser, making the LALR(1) algorithm stronger than ever.</p>
<p>The contextual lexer communicates with the parser, and uses the parser's lookahead prediction to narrow its choice of terminals. So at each point, the lexer only matches the subgroup of terminals that are legal at that parser state, instead of all of the terminals. It’s surprisingly effective at resolving common terminal collisions, and allows one to parse languages that LALR(1) was previously incapable of parsing.</p>
<p>(If you're familiar with YACC, you can think of it as automatic lexer-states)</p>
<p>This is an improvement to LALR(1) that is unique to Lark.</p> <h3>Grammar constraints in LALR(1)</h3>
<p>Due to having only a lookahead of one token, LALR is limited in its ability to choose between rules, when they both match the input.</p>
<p>Tips for writing a conforming grammar:</p> <ul> <li>Try to avoid writing different rules that can match the same sequence of characters.</li> <li>For the best performance, prefer left-recursion over right-recursion.</li> <li>Consider setting terminal priority only as a last resort.</li>
</ul><p>For a better understanding of these constraints, it's recommended to learn how a SLR parser works. SLR is very similar to LALR but much simpler.</p> <h3>CYK Parser</h3>
<p>A CYK parser &lt;https://www.wikiwand.com/en/CYK_algorithm&gt; can parse any context-free grammar at O(n^3*|G|).</p>
<p>Its too slow to be practical for simple grammars, but it offers good performance for highly ambiguous grammars.</p> <h2>JSON PARSER - TUTORIAL</h2>
<p>Lark is a parser - a program that accepts a grammar and text, and produces a structured tree that represents that text. In this tutorial we will write a JSON parser in Lark, and explore Lark's various features in the process.</p>
<p>It has 5 parts.</p> <ul> <li>Writing the grammar</li> <li>Creating the parser</li> <li>Shaping the tree</li> <li>Evaluating the tree</li> <li>Optimizing</li>
</ul><p>Knowledge assumed:</p> <ul> <li>Using Python</li> <li>A basic understanding of how to use regular expressions</li>
</ul><h3>Part 1 - The Grammar</h3>
<p>Lark accepts its grammars in a format called EBNF &lt;https://www.wikiwand.com/en/Extended_Backus%E2%80%93Naur_form&gt;. It basically looks like this:</p> 
<pre>rule_name : list of rules and TERMINALS to match
          | another possible list of items
          | etc.
TERMINAL: &quot;some text to match&quot;
</pre>
<p>(<i>a terminal is a string or a regular expression</i>)</p>
<p>The parser will try to match each rule (left-part) by matching its items (right-part) sequentially, trying each alternative (In practice, the parser is predictive so we don't have to try every alternative).</p>
<p>How to structure those rules is beyond the scope of this tutorial, but often it's enough to follow one's intuition.</p>
<p>In the case of JSON, the structure is simple: A json document is either a list, or a dictionary, or a string/number/etc.</p>
<p>The dictionaries and lists are recursive, and contain other json documents (or &quot;values&quot;).</p>
<p>Let's write this structure in EBNF form:</p> 
<pre>    value: dict
         | list
         | STRING
         | NUMBER
         | &quot;true&quot; | &quot;false&quot; | &quot;null&quot;
    list : &quot;[&quot; [value (&quot;,&quot; value)*] &quot;]&quot;
    dict : &quot;{&quot; [pair (&quot;,&quot; pair)*] &quot;}&quot;
    pair : STRING &quot;:&quot; value
</pre>
<p>A quick explanation of the syntax:</p> <ul> <li>Parenthesis let us group rules together.</li> <li>rule* means <i>any amount</i>. That means, zero or more instances of that rule.</li> <li>[rule] means <i>optional</i>. That means zero or one instance of that rule.</li>
</ul><p>Lark also supports the rule+ operator, meaning one or more instances. It also supports the rule? operator which is another way to say <i>optional</i>.</p>
<p>Of course, we still haven't defined &quot;STRING&quot; and &quot;NUMBER&quot;. Luckily, both these literals are already defined in Lark's common library:</p> 
<pre>    %import common.ESCAPED_STRING   -&gt; STRING
    %import common.SIGNED_NUMBER    -&gt; NUMBER
</pre>
<p>The arrow (-&gt;) renames the terminals. But that only adds obscurity in this case, so going forward we'll just use their original names.</p>
<p>We'll also take care of the white-space, which is part of the text, by simply matching and then throwing it away.</p> 
<pre>    %import common.WS
    %ignore WS
</pre>
<p>We tell our parser to ignore whitespace. Otherwise, we'd have to fill our grammar with WS terminals.</p>
<p>By the way, if you're curious what these terminals signify, they are roughly equivalent to this:</p> 
<pre>    NUMBER : /-?\d+(\.\d+)?([eE][+-]?\d+)?/
    STRING : /&quot;.*?(?&lt;!\\)&quot;/
    %ignore /[ \t\n\f\r]+/
</pre>
<p>Lark will accept this way of writing too, if you really want to complicate your life :)</p>
<p>You can find the original definitions in common.lark &lt;https://github.com/lark-parser/lark/blob/master/lark/grammars/common.lark&gt;. They don't strictly adhere to json.org &lt;https://json.org/&gt; - but our purpose here is to accept json, not validate it.</p>
<p>Notice that terminals are written in UPPER-CASE, while rules are written in lower-case. I'll touch more on the differences between rules and terminals later.</p> <h3>Part 2 - Creating the Parser</h3>
<p>Once we have our grammar, creating the parser is very simple.</p>
<p>We simply instantiate Lark, and tell it to accept a &quot;value&quot;:</p> 
<pre>from lark import Lark
json_parser = Lark(r&quot;&quot;&quot;
    value: dict
         | list
         | ESCAPED_STRING
         | SIGNED_NUMBER
         | &quot;true&quot; | &quot;false&quot; | &quot;null&quot;
    list : &quot;[&quot; [value (&quot;,&quot; value)*] &quot;]&quot;
    dict : &quot;{&quot; [pair (&quot;,&quot; pair)*] &quot;}&quot;
    pair : ESCAPED_STRING &quot;:&quot; value
    %import common.ESCAPED_STRING
    %import common.SIGNED_NUMBER
    %import common.WS
    %ignore WS
    &quot;&quot;&quot;, start='value')
</pre>
<p>It's that simple! Let's test it out:</p> 
<pre>&gt;&gt;&gt; text = '{&quot;key&quot;: [&quot;item0&quot;, &quot;item1&quot;, 3.14]}'
&gt;&gt;&gt; json_parser.parse(text)
Tree(value, [Tree(dict, [Tree(pair, [Token(STRING, &quot;key&quot;), Tree(value, [Tree(list, [Tree(value, [Token(STRING, &quot;item0&quot;)]), Tree(value, [Token(STRING, &quot;item1&quot;)]), Tree(value, [Token(NUMBER, 3.14)])])])])])])
&gt;&gt;&gt; print( _.pretty() )
value
  dict
    pair
      &quot;key&quot;
      value
        list
          value	&quot;item0&quot;
          value	&quot;item1&quot;
          value	3.14
</pre>
<p>As promised, Lark automagically creates a tree that represents the parsed text.</p>
<p>But something is suspiciously missing from the tree. Where are the curly braces, the commas and all the other punctuation literals?</p>
<p>Lark automatically filters out literals from the tree, based on the following criteria:</p> <ul> <li>Filter out string literals without a name, or with a name that starts with an underscore.</li> <li>Keep regexps, even unnamed ones, unless their name starts with an underscore.</li>
</ul><p>Unfortunately, this means that it will also filter out literals like &quot;true&quot; and &quot;false&quot;, and we will lose that information. The next section, &quot;Shaping the tree&quot; deals with this issue, and others.</p> <h3>Part 3 - Shaping the Tree</h3>
<p>We now have a parser that can create a parse tree (or: AST), but the tree has some issues:</p> <ul> <li>&quot;true&quot;, &quot;false&quot; and &quot;null&quot; are filtered out (test it out yourself!)</li> <li>Is has useless branches, like <i>value</i>, that clutter-up our view.</li>
</ul><p>I'll present the solution, and then explain it:</p> 
<pre>    ?value: dict
          | list
          | string
          | SIGNED_NUMBER      -&gt; number
          | &quot;true&quot;             -&gt; true
          | &quot;false&quot;            -&gt; false
          | &quot;null&quot;             -&gt; null
    ...
    string : ESCAPED_STRING
</pre>
<ul> <li>Those little arrows signify <i>aliases</i>. An alias is a name for a specific part of the rule. In this case, we will name the <i>true/false/null</i> matches, and this way we won't lose the information. We also alias <i>SIGNED_NUMBER</i> to mark it for later processing.</li> <li>The question-mark prefixing <i>value</i> (&quot;?value&quot;) tells the tree-builder to inline this branch if it has only one member. In this case, <i>value</i> will always have only one member, and will always be inlined.</li> <li>We turned the <i>ESCAPED_STRING</i> terminal into a rule. This way it will appear in the tree as a branch. This is equivalent to aliasing (like we did for the number), but now <i>string</i> can also be used elsewhere in the grammar (namely, in the <i>pair</i> rule).</li>
</ul><p>Here is the new grammar:</p> 
<pre>from lark import Lark
json_parser = Lark(r&quot;&quot;&quot;
    ?value: dict
          | list
          | string
          | SIGNED_NUMBER      -&gt; number
          | &quot;true&quot;             -&gt; true
          | &quot;false&quot;            -&gt; false
          | &quot;null&quot;             -&gt; null
    list : &quot;[&quot; [value (&quot;,&quot; value)*] &quot;]&quot;
    dict : &quot;{&quot; [pair (&quot;,&quot; pair)*] &quot;}&quot;
    pair : string &quot;:&quot; value
    string : ESCAPED_STRING
    %import common.ESCAPED_STRING
    %import common.SIGNED_NUMBER
    %import common.WS
    %ignore WS
    &quot;&quot;&quot;, start='value')
</pre>
<p>And let's test it out:</p> 
<pre>&gt;&gt;&gt; text = '{&quot;key&quot;: [&quot;item0&quot;, &quot;item1&quot;, 3.14, true]}'
&gt;&gt;&gt; print( json_parser.parse(text).pretty() )
dict
  pair
    string	&quot;key&quot;
    list
      string	&quot;item0&quot;
      string	&quot;item1&quot;
      number	3.14
      true
</pre>
<p>Ah! That is much much nicer.</p> <h3>Part 4 - Evaluating the tree</h3>
<p>It's nice to have a tree, but what we really want is a JSON object.</p>
<p>The way to do it is to evaluate the tree, using a Transformer.</p>
<p>A transformer is a class with methods corresponding to branch names. For each branch, the appropriate method will be called with the children of the branch as its argument, and its return value will replace the branch in the tree.</p>
<p>So let's write a partial transformer, that handles lists and dictionaries:</p> 
<pre>from lark import Transformer
class MyTransformer(Transformer):
    def list(self, items):
        return list(items)
    def pair(self, key_value):
        k, v = key_value
        return k, v
    def dict(self, items):
        return dict(items)
</pre>
<p>And when we run it, we get this:</p> 
<pre>&gt;&gt;&gt; tree = json_parser.parse(text)
&gt;&gt;&gt; MyTransformer().transform(tree)
{Tree(string, [Token(ANONRE_1, &quot;key&quot;)]): [Tree(string, [Token(ANONRE_1, &quot;item0&quot;)]), Tree(string, [Token(ANONRE_1, &quot;item1&quot;)]), Tree(number, [Token(ANONRE_0, 3.14)]), Tree(true, [])]}
</pre>
<p>This is pretty close. Let's write a full transformer that can handle the terminals too.</p>
<p>Also, our definitions of list and dict are a bit verbose. We can do better:</p> 
<pre>from lark import Transformer
class TreeToJson(Transformer):
    def string(self, s):
        (s,) = s
        return s[1:-1]
    def number(self, n):
        (n,) = n
        return float(n)
    list = list
    pair = tuple
    dict = dict
    null = lambda self, _: None
    true = lambda self, _: True
    false = lambda self, _: False
</pre>
<p>And when we run it:</p> 
<pre>&gt;&gt;&gt; tree = json_parser.parse(text)
&gt;&gt;&gt; TreeToJson().transform(tree)
{u'key': [u'item0', u'item1', 3.14, True]}
</pre>
<p>Magic!</p> <h3>Part 5 - Optimizing</h3> <h3>Step 1 - Benchmark</h3>
<p>By now, we have a fully working JSON parser, that can accept a string of JSON, and return its Pythonic representation.</p>
<p>But how fast is it?</p>
<p>Now, of course there are JSON libraries for Python written in C, and we can never compete with them. But since this is applicable to any parser you would write in Lark, let's see how far we can take this.</p>
<p>The first step for optimizing is to have a benchmark. For this benchmark I'm going to take data from json-generator.com/ &lt;http://www.json-generator.com/&gt;. I took their default suggestion and changed it to 5000 objects. The result is a 6.6MB sparse JSON file.</p>
<p>Our first program is going to be just a concatenation of everything we've done so far:</p> 
<pre>import sys
from lark import Lark, Transformer
json_grammar = r&quot;&quot;&quot;
    ?value: dict
          | list
          | string
          | SIGNED_NUMBER      -&gt; number
          | &quot;true&quot;             -&gt; true
          | &quot;false&quot;            -&gt; false
          | &quot;null&quot;             -&gt; null
    list : &quot;[&quot; [value (&quot;,&quot; value)*] &quot;]&quot;
    dict : &quot;{&quot; [pair (&quot;,&quot; pair)*] &quot;}&quot;
    pair : string &quot;:&quot; value
    string : ESCAPED_STRING
    %import common.ESCAPED_STRING
    %import common.SIGNED_NUMBER
    %import common.WS
    %ignore WS
    &quot;&quot;&quot;
class TreeToJson(Transformer):
    def string(self, s):
        (s,) = s
        return s[1:-1]
    def number(self, n):
        (n,) = n
        return float(n)
    list = list
    pair = tuple
    dict = dict
    null = lambda self, _: None
    true = lambda self, _: True
    false = lambda self, _: False
json_parser = Lark(json_grammar, start='value', lexer='basic')
if __name__ == '__main__':
    with open(sys.argv[1]) as f:
        tree = json_parser.parse(f.read())
        print(TreeToJson().transform(tree))
</pre>
<p>We run it and get this:</p> 
<pre>$ time python tutorial_json.py json_data &gt; /dev/null
real	0m36.257s
user	0m34.735s
sys         0m1.361s
</pre>
<p>That's unsatisfactory time for a 6MB file. Maybe if we were parsing configuration or a small DSL, but we're trying to handle large amount of data here.</p>
<p>Well, turns out there's quite a bit we can do about it!</p> <h3>Step 2 - LALR(1)</h3>
<p>So far we've been using the Earley algorithm, which is the default in Lark. Earley is powerful but slow. But it just so happens that our grammar is LR-compatible, and specifically LALR(1) compatible.</p>
<p>So let's switch to LALR(1) and see what happens:</p> 
<pre>json_parser = Lark(json_grammar, start='value', parser='lalr')
</pre>

<pre>$ time python tutorial_json.py json_data &gt; /dev/null
real        0m7.554s
user        0m7.352s
sys         0m0.148s
</pre>
<p>Ah, that's much better. The resulting JSON is of course exactly the same. You can run it for yourself and see.</p>
<p>It's important to note that not all grammars are LR-compatible, and so you can't always switch to LALR(1). But there's no harm in trying! If Lark lets you build the grammar, it means you're good to go.</p> <h3>Step 3 - Tree-less LALR(1)</h3>
<p>So far, we've built a full parse tree for our JSON, and then transformed it. It's a convenient method, but it's not the most efficient in terms of speed and memory. Luckily, Lark lets us avoid building the tree when parsing with LALR(1).</p>
<p>Here's the way to do it:</p> 
<pre>json_parser = Lark(json_grammar, start='value', parser='lalr', transformer=TreeToJson())
if __name__ == '__main__':
    with open(sys.argv[1]) as f:
        print( json_parser.parse(f.read()) )
</pre>
<p>We've used the transformer we've already written, but this time we plug it straight into the parser. Now it can avoid building the parse tree, and just send the data straight into our transformer. The <i>parse()</i> method now returns the transformed JSON, instead of a tree.</p>
<p>Let's benchmark it:</p> 
<pre>real	0m4.866s
user	0m4.722s
sys 	0m0.121s
</pre>
<p>That's a measurable improvement! Also, this way is more memory efficient. Check out the benchmark table at the end to see just how much.</p>
<p>As a general practice, it's recommended to work with parse trees, and only skip the tree-builder when your transformer is already working.</p> <h3>Step 4 - PyPy</h3>
<p>PyPy is a JIT engine for running Python, and it's designed to be a drop-in replacement.</p>
<p>Lark is written purely in Python, which makes it very suitable for PyPy.</p>
<p>Let's get some free performance:</p> 
<pre>$ time pypy tutorial_json.py json_data &gt; /dev/null
real	0m1.397s
user	0m1.296s
sys 	0m0.083s
</pre>
<p>PyPy is awesome!</p> <h3>Conclusion</h3>
<p>We've brought the run-time down from 36 seconds to 1.1 seconds, in a series of small and simple steps.</p>
<p>Now let's compare the benchmarks in a nicely organized table.</p>
<p>I measured memory consumption using a little script called memusg &lt;https://gist.github.com/netj/526585&gt;</p>
<p>I added a few other parsers for comparison. PyParsing and funcparselib fair pretty well in their memory usage (they don't build a tree), but they can't compete with the run-time speed of LALR(1).</p>
<p>These benchmarks are for Lark's alpha version. I already have several optimizations planned that will significantly improve run-time speed.</p>
<p>Once again, shout-out to PyPy for being so effective.</p> <h3>Afterword</h3>
<p>This is the end of the tutorial. I hoped you liked it and learned a little about Lark.</p>
<p>To see what else you can do with Lark, check out the examples &lt;/examples&gt;.</p>
<p>Read the documentation here: https://lark-parser.readthedocs.io/en/latest/</p> <h2>HOW TO USE LARK - GUIDE</h2> <h3>Work process</h3>
<p>This is the recommended process for working with Lark:</p> <ul> <li>Collect or create input samples, that demonstrate key features or behaviors in the language you're trying to parse.</li> <li>Write a grammar. Try to aim for a structure that is intuitive, and in a way that imitates how you would explain your language to a fellow human.</li> <li>Try your grammar in Lark against each input sample. Make sure the resulting parse-trees make sense.</li> <li>Use Lark's grammar features to shape the tree: Get rid of superfluous rules by inlining them, and use aliases when specific cases need clarification. <p>You can perform steps 1-4 repeatedly, gradually growing your grammar to include more sentences.</p> </li> <li>Create a transformer to evaluate the parse-tree into a structure you'll be comfortable to work with. This may include evaluating literals, merging branches, or even converting the entire tree into your own set of AST classes.</li>
</ul><p>Of course, some specific use-cases may deviate from this process. Feel free to suggest these cases, and I'll add them to this page.</p> <h3>Getting started</h3>
<p>Browse the Examples &lt;https://github.com/lark-parser/lark/tree/master/examples&gt; to find a template that suits your purposes.</p>
<p>Read the tutorials to get a better understanding of how everything works. (links in the main page)</p>
<p>Use the Cheatsheet (PDF) &lt;https://lark-parser.readthedocs.io/en/latest/_static/lark_cheatsheet.pdf&gt; for quick reference.</p>
<p>Use the reference pages for more in-depth explanations. (links in the main page)</p> <h3>Debug</h3>
<p>Grammars may contain non-obvious bugs, usually caused by rules or terminals interfering with each other in subtle ways.</p>
<p>When trying to debug a misbehaving grammar, the following methodology is recommended:</p> <ul> <li>Create a copy of the grammar, so you can change the parser/grammar without any worries</li> <li>Find the minimal input that creates the error</li> <li>Slowly remove rules from the grammar, while making sure the error still occurs.</li>
</ul><p>Usually, by the time you get to a minimal grammar, the problem becomes clear.</p>
<p>But if it doesn't, feel free to ask us on gitter, or even open an issue. Post a reproducing code, with the minimal grammar and input, and we'll do our best to help.</p> <h3>Regex collisions</h3>
<p>A likely source of bugs occurs when two regexes in a grammar can match the same input. If both terminals have the same priority, most lexers would arbitrarily choose the first one that matches, which isn't always the desired one. (a notable exception is the <b>dynamic_complete</b> lexer, which always tries all variations. But its users pay for that with performance.)</p>
<p>These collisions can be hard to notice, and their effects can be difficult to debug, as they are subtle and sometimes hard to reproduce.</p>
<p>To help with these situations, Lark can utilize a new external library called <b>interegular</b>. If it is installed, Lark uses it to check for collisions, and warn about any conflicts that it can find:</p> 
<pre>import logging
from lark import Lark, logger
logger.setLevel(logging.WARN)
collision_grammar = '''
start: A | B
A: /a+/
B: /[ab]+/
'''
p = Lark(collision_grammar, parser='lalr')
# Output:
# Collision between Terminals B and A. The lexer will choose between them arbitrarily
# Example Collision: a
</pre>
<p>You can install interegular for Lark using <b>pip install 'lark[interegular]'</b>.</p>
<p>Note 1: Interegular currently only runs when the lexer is <b>basic</b> or <b>contextual</b>.</p>
<p>Note 2: Some advanced regex features, such as lookahead and lookbehind, may prevent interegular from detecting existing collisions.</p> <h3>Shift/Reduce collisions</h3>
<p>By default Lark automatically resolves Shift/Reduce conflicts as Shift. It produces notifications as debug messages.</p>
<p>when users pass <b>debug=True</b>, those notifications are written as warnings.</p>
<p>Either way, to get the messages printed you have to configure the <b>logger</b> beforehand. For example:</p> 
<pre>import logging
from lark import Lark, logger
logger.setLevel(logging.DEBUG)
collision_grammar = '''
start: as as
as: a*
a: &quot;a&quot;
'''
p = Lark(collision_grammar, parser='lalr', debug=True)
# Shift/Reduce conflict for terminal A: (resolving as shift)
#  * &lt;as : &gt;
# Shift/Reduce conflict for terminal A: (resolving as shift)
#  * &lt;as : __as_star_0&gt;
</pre>
<h3>Strict-Mode</h3>
<p>Lark, by default, accepts grammars with unresolved Shift/Reduce collisions (which it always resolves to shift), and regex collisions.</p>
<p>Strict-mode allows users to validate that their grammars don't contain these collisions.</p>
<p>When Lark is initialized with <b>strict=True</b>, it raises an exception on any Shift/Reduce or regex collision.</p>
<p>If <b>interegular</b> isn't installed, an exception is thrown.</p>
<p>When using strict-mode, users will be expected to resolve their collisions manually:</p> <ul> <li>To resolve Shift/Reduce collisions, adjust the priority weights of the rules involved, until there are no more collisions.</li> <li>To resolve regex collisions, change the involved regexes so that they can no longer both match the same input (Lark provides an example).</li>
</ul><p>Strict-mode only applies to LALR for now.</p> 
<pre>from lark import Lark
collision_grammar = '''
start: as as
as: a*
a: &quot;a&quot;
'''
p = Lark(collision_grammar, parser='lalr', strict=True)
# Traceback (most recent call last):
#   ...
# lark.exceptions.GrammarError: Shift/Reduce conflict for terminal A. [strict-mode]
</pre>
<h3>Tools</h3> <h3>Stand-alone parser</h3>
<p>Lark can generate a stand-alone LALR(1) parser from a grammar.</p>
<p>The resulting module provides the same interface as Lark, but with a fixed grammar, and reduced functionality.</p>
<p>Run using:</p> 
<pre>python -m lark.tools.standalone
</pre>
<p>For a play-by-play, read the tutorial &lt;http://blog.erezsh.com/create-a-stand-alone-lalr1-parser-in-python/&gt;</p> <h3>Import Nearley.js grammars</h3>
<p>It is possible to import Nearley grammars into Lark. The Javascript code is translated using Js2Py.</p>
<p>See the tools page for more information.</p> <h2>HOW TO DEVELOP LARK - GUIDE</h2>
<p>There are many ways you can help the project:</p> <ul> <li>Help solve issues</li> <li>Improve the documentation</li> <li>Write new grammars for Lark's library</li> <li>Write a blog post introducing Lark to your audience</li> <li>Port Lark to another language</li> <li>Help with code development</li>
</ul><p>If you're interested in taking one of these on, contact us on Gitter &lt;https://gitter.im/lark-parser/Lobby&gt; or Github Discussion &lt;https://github.com/lark-parser/lark/discussions&gt;, and we will provide more details and assist you in the process.</p> <h3>Code Style</h3>
<p>Lark does not follow a predefined code style. We accept any code style that makes sense, as long as it's Pythonic and easy to read.</p> <h3>Unit Tests</h3>
<p>Lark comes with an extensive set of tests. Many of the tests will run several times, once for each parser configuration.</p>
<p>To run the tests, just go to the lark project root, and run the command:</p> 
<pre>python -m tests
</pre>
<p>or</p> 
<pre>pypy -m tests
</pre>
<p>For a list of supported interpreters, you can consult the <b>tox.ini</b> file.</p>
<p>You can also run a single unittest using its class and method name, for example:</p> 
<pre>##   test_package test_class_name.test_function_name
python -m tests TestLalrBasic.test_keep_all_tokens
</pre>
<h3>tox</h3>
<p>To run all Unit Tests with tox, install tox and Python 2.7 up to the latest python interpreter supported (consult the file tox.ini). Then, run the command <b>tox</b> on the root of this project (where the main setup.py file is on).</p>
<p>And, for example, if you would like to only run the Unit Tests for Python version 2.7, you can run the command <b>tox -e py27</b></p> <h3>pytest</h3>
<p>You can also run the tests using pytest:</p> 
<pre>pytest tests
</pre>
<h3>Using setup.py</h3>
<p>Another way to run the tests is using setup.py:</p> 
<pre>python setup.py test
</pre>
<h3>Building the Documentation</h3>
<p>To build the documentation:</p> 
<pre>cd docs/
pip install -r requirements.txt
make html
</pre>
<p>To review the result, open the built HTML files under <b>_build/html/</b> in your browser.</p> <h2>RECIPES</h2>
<p>A collection of recipes to use Lark and its various features</p> <h3>Use a transformer to parse integer tokens</h3>
<p>Transformers are the common interface for processing matched rules and tokens.</p>
<p>They can be used during parsing for better performance.</p> 
<pre>from lark import Lark, Transformer
class T(Transformer):
    def INT(self, tok):
        &quot;Convert the value of `tok` from string to int, while maintaining line number &amp; column.&quot;
        return tok.update(value=int(tok))
parser = Lark(&quot;&quot;&quot;
start: INT*
%import common.INT
%ignore &quot; &quot;
&quot;&quot;&quot;, parser=&quot;lalr&quot;, transformer=T())
print(parser.parse('3 14 159'))
</pre>
<p>Prints out:</p> 
<pre>Tree(start, [Token(INT, 3), Token(INT, 14), Token(INT, 159)])
</pre>
<h3>Collect all comments with lexer_callbacks</h3>
<p><b>lexer_callbacks</b> can be used to interface with the lexer as it generates tokens.</p>
<p>It accepts a dictionary of the form</p> 
<pre>{TOKEN_TYPE: callback}
</pre>
<p>Where callback is of type <b>f(Token) -&gt; Token</b></p>
<p>It only works with the basic and contextual lexers.</p>
<p>This has the same effect of using a transformer, but can also process ignored tokens.</p> 
<pre>from lark import Lark
comments = []
parser = Lark(&quot;&quot;&quot;
    start: INT*
    COMMENT: /#.*/
    %import common (INT, WS)
    %ignore COMMENT
    %ignore WS
&quot;&quot;&quot;, parser=&quot;lalr&quot;, lexer_callbacks={'COMMENT': comments.append})
parser.parse(&quot;&quot;&quot;
1 2 3  # hello
# world
4 5 6
&quot;&quot;&quot;)
print(comments)
</pre>
<p>Prints out:</p> 
<pre>[Token(COMMENT, '# hello'), Token(COMMENT, '# world')]
</pre>
<p><i>Note: We don't have to return a token, because comments are ignored</i></p> <h3>CollapseAmbiguities</h3>
<p>Parsing ambiguous texts with earley and <b>ambiguity='explicit'</b> produces a single tree with <b>_ambig</b> nodes to mark where the ambiguity occurred.</p>
<p>However, it's sometimes more convenient instead to work with a list of all possible unambiguous trees.</p>
<p>Lark provides a utility transformer for that purpose:</p> 
<pre>from lark import Lark, Tree, Transformer
from lark.visitors import CollapseAmbiguities
grammar = &quot;&quot;&quot;
    !start: x y
    !x: &quot;a&quot; &quot;b&quot;
      | &quot;ab&quot;
      | &quot;abc&quot;
    !y: &quot;c&quot; &quot;d&quot;
      | &quot;cd&quot;
      | &quot;d&quot;
&quot;&quot;&quot;
parser = Lark(grammar, ambiguity='explicit')
t = parser.parse('abcd')
for x in CollapseAmbiguities().transform(t):
    print(x.pretty())
</pre>
<p>This prints out:</p> 
<pre>start
x
    a
    b
y
    c
    d
start
x     ab
y     cd
start
x     abc
y     d
</pre>
<p>While convenient, this should be used carefully, as highly ambiguous trees will soon create an exponential explosion of such unambiguous derivations.</p> <h3>Keeping track of parents when visiting</h3>
<p>The following visitor assigns a <b>parent</b> attribute for every node in the tree.</p>
<p>If your tree nodes aren't unique (if there is a shared Tree instance), the assert will fail.</p> 
<pre>class Parent(Visitor):
    def __default__(self, tree):
        for subtree in tree.children:
            if isinstance(subtree, Tree):
                assert not hasattr(subtree, 'parent')
                subtree.parent = proxy(tree)
</pre>
<h3>Unwinding VisitError after a transformer/visitor exception</h3>
<p>Errors that happen inside visitors and transformers get wrapped inside a <b>VisitError</b> exception.</p>
<p>This can often be inconvenient, if you wish the actual error to propagate upwards, or if you want to catch it.</p>
<p>But, it's easy to unwrap it at the point of calling the transformer, by catching it and raising the <b>VisitError.orig_exc</b> attribute.</p>
<p>For example:</p> 
<pre>from lark import Lark, Transformer
from lark.visitors import VisitError
tree = Lark('start: &quot;a&quot;').parse('a')
class T(Transformer):
    def start(self, x):
        raise KeyError(&quot;Original Exception&quot;)
t = T()
try:
    print( t.transform(tree))
except VisitError as e:
    raise e.orig_exc
</pre>
<h3>Adding a Progress Bar to Parsing with tqdm</h3>
<p>Parsing large files can take a long time, even with the <b>parser='lalr'</b> option. To make this process more user-friendly, it's useful to add a progress bar. One way to achieve this is to use the <b>InteractiveParser</b> to display each token as it is processed. In this example, we use tqdm &lt;https://github.com/tqdm/tqdm&gt;, but it should be easy to adapt to other kinds of progress bars.</p> 
<pre>from tqdm import tqdm
def parse_with_progress(parser: Lark, text: str, start=None):
    last = 0
    progress = tqdm(total=len(text))
    pi = parser.parse_interactive(text, start=start)
    for token in pi.iter_parse():
        if token.end_pos is not None:
            progress.update(token.end_pos - last)
            last = token.end_pos
    return pi.resume_parse()    # Finish up and get the result
</pre>
<p>Keep in mind that this implementation relies on the <b>InteractiveParser</b> and, therefore, only works with the <b>LALR(1)</b> parser, and not <b>Earley</b>.</p> <h3>Parsing a Language with Significant Indentation</h3>
<p>If your grammar needs to support significant indentation (e.g. Python, YAML), you will need to use the <b>Indenter</b> class. Take a look at the indented tree example &lt;examples/indented_tree.html&gt; as well as the Python grammar &lt;https://github.com/lark-parser/lark/blob/master/lark/grammars/python.lark&gt; for inspiration.</p> <h2>EXAMPLES FOR LARK</h2>
<p><b>How to run the examples</b>:</p>
<p>After cloning the repo, open the terminal into the root directory of the project, and run the following:</p> 
<pre>[lark]$ python -m examples.&lt;name_of_example&gt;
</pre>
<p>For example, the following will parse all the Python files in the standard library of your local installation:</p> 
<pre>[lark]$ python -m examples.advanced.python_parser
</pre>
<h3>Beginner Examples</h3> <h3>Parsing Indentation</h3>
<p>A demonstration of parsing indentation (“whitespace significant” language) and the usage of the <b>Indenter</b> class.</p>
<p>Since indentation is context-sensitive, a postlex stage is introduced to manufacture <b>INDENT</b>/<b>DEDENT</b> tokens.</p>
<p>It is crucial for the indenter that the <b>NL_type</b> matches the spaces (and tabs) after the newline.</p>
<p>If your whitespace-significant grammar supports comments, then <b>NL_type</b> must match those comments too. Otherwise, comments that appear in the middle of a line will confuse Lark &lt;https://github.com/lark-parser/lark/issues/863&gt;.</p> 
<pre>from lark import Lark
from lark.indenter import Indenter
tree_grammar = r&quot;&quot;&quot;
    %import common.CNAME -&gt; NAME
    %import common.WS_INLINE
    %import common.SH_COMMENT
    %ignore WS_INLINE
    %ignore SH_COMMENT
    %declare _INDENT _DEDENT
    ?start: _NL* tree
    tree: NAME _NL [_INDENT tree+ _DEDENT]
    _NL: (/\r?\n[\t ]*/ | SH_COMMENT)+
&quot;&quot;&quot;
class TreeIndenter(Indenter):
    NL_type = '_NL'
    OPEN_PAREN_types = []
    CLOSE_PAREN_types = []
    INDENT_type = '_INDENT'
    DEDENT_type = '_DEDENT'
    tab_len = 8
parser = Lark(tree_grammar, parser='lalr', postlex=TreeIndenter())
test_tree = &quot;&quot;&quot;
a
    # check this comment out
    b
    c
        d
        e
    f
        g
&quot;&quot;&quot;
def test():
    print(parser.parse(test_tree).pretty())
if __name__ == '__main__':
    test()
</pre>
<h3>Lark Grammar</h3>
<p>A reference implementation of the Lark grammar (using LALR(1))</p> 
<pre>import lark
from pathlib import Path
examples_path = Path(__file__).parent
lark_path = Path(lark.__file__).parent
parser = lark.Lark.open(lark_path / 'grammars/lark.lark', rel_to=__file__, parser=&quot;lalr&quot;)
grammar_files = [
    examples_path / 'advanced/python2.lark',
    examples_path / 'relative-imports/multiples.lark',
    examples_path / 'relative-imports/multiple2.lark',
    examples_path / 'relative-imports/multiple3.lark',
    examples_path / 'tests/no_newline_at_end.lark',
    examples_path / 'tests/negative_priority.lark',
    examples_path / 'standalone/json.lark',
    lark_path / 'grammars/common.lark',
    lark_path / 'grammars/lark.lark',
    lark_path / 'grammars/unicode.lark',
    lark_path / 'grammars/python.lark',
]
def test():
    for grammar_file in grammar_files:
        tree = parser.parse(open(grammar_file).read())
    print(&quot;All grammars parsed successfully&quot;)
if __name__ == '__main__':
    test()
</pre>
<h3>Handling Ambiguity</h3>
<p>A demonstration of ambiguity</p>
<p>This example shows how to use get explicit ambiguity from Lark's Earley parser.</p> 
<pre>import sys
from lark import Lark, tree
grammar = &quot;&quot;&quot;
    sentence: noun verb noun        -&gt; simple
            | noun verb &quot;like&quot; noun -&gt; comparative
    noun: adj? NOUN
    verb: VERB
    adj: ADJ
    NOUN: &quot;flies&quot; | &quot;bananas&quot; | &quot;fruit&quot;
    VERB: &quot;like&quot; | &quot;flies&quot;
    ADJ: &quot;fruit&quot;
    %import common.WS
    %ignore WS
&quot;&quot;&quot;
parser = Lark(grammar, start='sentence', ambiguity='explicit')
sentence = 'fruit flies like bananas'
def make_png(filename):
    tree.pydot__tree_to_png( parser.parse(sentence), filename)
def make_dot(filename):
    tree.pydot__tree_to_dot( parser.parse(sentence), filename)
if __name__ == '__main__':
    print(parser.parse(sentence).pretty())
    # make_png(sys.argv[1])
    # make_dot(sys.argv[1])
# Output:
#
# _ambig
#   comparative
#     noun  fruit
#     verb  flies
#     noun  bananas
#   simple
#     noun
#       fruit
#       flies
#     verb  like
#     noun  bananas
#
# (or view a nicer version at &quot;./fruitflies.png&quot;)
</pre>
<h3>Basic calculator</h3>
<p>A simple example of a REPL calculator</p>
<p>This example shows how to write a basic calculator with variables.</p> 
<pre>from lark import Lark, Transformer, v_args
try:
    input = raw_input   # For Python2 compatibility
except NameError:
    pass
calc_grammar = &quot;&quot;&quot;
    ?start: sum
          | NAME &quot;=&quot; sum    -&gt; assign_var
    ?sum: product
        | sum &quot;+&quot; product   -&gt; add
        | sum &quot;-&quot; product   -&gt; sub
    ?product: atom
        | product &quot;*&quot; atom  -&gt; mul
        | product &quot;/&quot; atom  -&gt; div
    ?atom: NUMBER           -&gt; number
         | &quot;-&quot; atom         -&gt; neg
         | NAME             -&gt; var
         | &quot;(&quot; sum &quot;)&quot;
    %import common.CNAME -&gt; NAME
    %import common.NUMBER
    %import common.WS_INLINE
    %ignore WS_INLINE
&quot;&quot;&quot;
@v_args(inline=True)    # Affects the signatures of the methods
class CalculateTree(Transformer):
    from operator import add, sub, mul, truediv as div, neg
    number = float
    def __init__(self):
        self.vars = {}
    def assign_var(self, name, value):
        self.vars[name] = value
        return value
    def var(self, name):
        try:
            return self.vars[name]
        except KeyError:
            raise Exception(&quot;Variable not found: %s&quot; % name)
calc_parser = Lark(calc_grammar, parser='lalr', transformer=CalculateTree())
calc = calc_parser.parse
def main():
    while True:
        try:
            s = input('&gt; ')
        except EOFError:
            break
        print(calc(s))
def test():
    print(calc(&quot;a = 1+2&quot;))
    print(calc(&quot;1+a*-3&quot;))
if __name__ == '__main__':
    # test()
    main()
</pre>
<h3>Turtle DSL</h3>
<p>Implements a LOGO-like toy language for Python’s turtle, with interpreter.</p> 
<pre>try:
    input = raw_input   # For Python2 compatibility
except NameError:
    pass
import turtle
from lark import Lark
turtle_grammar = &quot;&quot;&quot;
    start: instruction+
    instruction: MOVEMENT NUMBER            -&gt; movement
               | &quot;c&quot; COLOR [COLOR]          -&gt; change_color
               | &quot;fill&quot; code_block          -&gt; fill
               | &quot;repeat&quot; NUMBER code_block -&gt; repeat
    code_block: &quot;{&quot; instruction+ &quot;}&quot;
    MOVEMENT: &quot;f&quot;|&quot;b&quot;|&quot;l&quot;|&quot;r&quot;
    COLOR: LETTER+
    %import common.LETTER
    %import common.INT -&gt; NUMBER
    %import common.WS
    %ignore WS
&quot;&quot;&quot;
parser = Lark(turtle_grammar)
def run_instruction(t):
    if t.data == 'change_color':
        turtle.color(*t.children)   # We just pass the color names as-is
    elif t.data == 'movement':
        name, number = t.children
        { 'f': turtle.fd,
          'b': turtle.bk,
          'l': turtle.lt,
          'r': turtle.rt, }[name](int(number))
    elif t.data == 'repeat':
        count, block = t.children
        for i in range(int(count)):
            run_instruction(block)
    elif t.data == 'fill':
        turtle.begin_fill()
        run_instruction(t.children[0])
        turtle.end_fill()
    elif t.data == 'code_block':
        for cmd in t.children:
            run_instruction(cmd)
    else:
        raise SyntaxError('Unknown instruction: %s' % t.data)
def run_turtle(program):
    parse_tree = parser.parse(program)
    for inst in parse_tree.children:
        run_instruction(inst)
def main():
    while True:
        code = input('&gt; ')
        try:
            run_turtle(code)
        except Exception as e:
            print(e)
def test():
    text = &quot;&quot;&quot;
        c red yellow
        fill { repeat 36 {
            f200 l170
        }}
    &quot;&quot;&quot;
    run_turtle(text)
if __name__ == '__main__':
    # test()
    main()
</pre>
<h3>Simple JSON Parser</h3>
<p>The code is short and clear, and outperforms every other parser (that's written in Python). For an explanation, check out the JSON parser tutorial at /docs/json_tutorial.md</p> 
<pre>import sys
from lark import Lark, Transformer, v_args
json_grammar = r&quot;&quot;&quot;
    ?start: value
    ?value: object
          | array
          | string
          | SIGNED_NUMBER      -&gt; number
          | &quot;true&quot;             -&gt; true
          | &quot;false&quot;            -&gt; false
          | &quot;null&quot;             -&gt; null
    array  : &quot;[&quot; [value (&quot;,&quot; value)*] &quot;]&quot;
    object : &quot;{&quot; [pair (&quot;,&quot; pair)*] &quot;}&quot;
    pair   : string &quot;:&quot; value
    string : ESCAPED_STRING
    %import common.ESCAPED_STRING
    %import common.SIGNED_NUMBER
    %import common.WS
    %ignore WS
&quot;&quot;&quot;
class TreeToJson(Transformer):
    @v_args(inline=True)
    def string(self, s):
        return s[1:-1].replace('\\&quot;', '&quot;')
    array = list
    pair = tuple
    object = dict
    number = v_args(inline=True)(float)
    null = lambda self, _: None
    true = lambda self, _: True
    false = lambda self, _: False
### Create the JSON parser with Lark, using the Earley algorithm
# json_parser = Lark(json_grammar, parser='earley', lexer='basic')
# def parse(x):
#     return TreeToJson().transform(json_parser.parse(x))
### Create the JSON parser with Lark, using the LALR algorithm
json_parser = Lark(json_grammar, parser='lalr',
                   # Using the basic lexer isn't required, and isn't usually recommended.
                   # But, it's good enough for JSON, and it's slightly faster.
                   lexer='basic',
                   # Disabling propagate_positions and placeholders slightly improves speed
                   propagate_positions=False,
                   maybe_placeholders=False,
                   # Using an internal transformer is faster and more memory efficient
                   transformer=TreeToJson())
parse = json_parser.parse
def test():
    test_json = '''
        {
            &quot;empty_object&quot; : {},
            &quot;empty_array&quot;  : [],
            &quot;booleans&quot;     : { &quot;YES&quot; : true, &quot;NO&quot; : false },
            &quot;numbers&quot;      : [ 0, 1, -2, 3.3, 4.4e5, 6.6e-7 ],
            &quot;strings&quot;      : [ &quot;This&quot;, [ &quot;And&quot; , &quot;That&quot;, &quot;And a \\&quot;b&quot; ] ],
            &quot;nothing&quot;      : null
        }
    '''
    j = parse(test_json)
    print(j)
    import json
    assert j == json.loads(test_json)
if __name__ == '__main__':
    # test()
    with open(sys.argv[1]) as f:
        print(parse(f.read()))
</pre>
<h3>Advanced Examples</h3> <h2>GRAMMAR COMPOSITION</h2>
<p>This example shows how to do grammar composition in Lark, by creating a new file format that allows both CSV and JSON to co-exist.</p>
<p>We show how, by using namespaces, Lark grammars and their transformers can be fully reused - they don't need to care if their grammar is used directly, or being imported, or who is doing the importing.</p>
<p>See main.py &lt;https://github.com/lark-parser/lark/blob/master/examples/composition/main.py&gt; for more details.</p> <h2>EXAMPLE GRAMMARS</h2>
<p>This directory is a collection of lark grammars, taken from real world projects.</p> <dl> 
<dt>•</dt> 
<dd>Verilog &lt;https://github.com/lark-parser/lark/blob/master/examples/grammars/verilog.lark&gt; - Taken from &lt;https://github.com/circuitgraph/circuitgraph/blob/main/circuitgraph/parsing/verilog.lark&gt;</dd>
</dl><h2>STANDALONE EXAMPLE</h2>
<p>To initialize, cd to this folder, and run:</p> 
<pre>./create_standalone.sh
</pre>
<p>Or:</p> 
<pre>python -m lark.tools.standalone json.lark &gt; json_parser.py
</pre>
<p>Then run using:</p> 
<pre>python json_parser_main.py &lt;path-to.json&gt;
</pre>
<h3>Advanced Examples</h3> <h3>LALR’s contextual lexer</h3>
<p>This example demonstrates the power of LALR's contextual lexer, by parsing a toy configuration language.</p>
<p>The terminals <i>NAME</i> and <i>VALUE</i> overlap. They can match the same input. A basic lexer would arbitrarily choose one over the other, based on priority, which would lead to a (confusing) parse error. However, due to the unambiguous structure of the grammar, Lark's LALR(1) algorithm knows which one of them to expect at each point during the parse. The lexer then only matches the tokens that the parser expects. The result is a correct parse, something that is impossible with a regular lexer.</p>
<p>Another approach is to use the Earley algorithm. It will handle more cases than the contextual lexer, but at the cost of performance. See examples/conf_earley.py for an example of that approach.</p> 
<pre>from lark import Lark
parser = Lark(r&quot;&quot;&quot;
        start: _NL? section+
        section: &quot;[&quot; NAME &quot;]&quot; _NL item+
        item: NAME &quot;=&quot; VALUE? _NL
        NAME: /\w/+
        VALUE: /./+
        %import common.NEWLINE -&gt; _NL
        %import common.WS_INLINE
        %ignore WS_INLINE
    &quot;&quot;&quot;, parser=&quot;lalr&quot;)
sample_conf = &quot;&quot;&quot;
[bla]
a=Hello
this=&quot;that&quot;,4
empty=
&quot;&quot;&quot;
print(parser.parse(sample_conf).pretty())
</pre>
<h3>Templates</h3>
<p>This example shows how to use Lark's templates to achieve cleaner grammars</p> 
<pre>from lark import Lark
grammar = r&quot;&quot;&quot;
start: list | dict
list: &quot;[&quot; _seperated{atom, &quot;,&quot;} &quot;]&quot;
dict: &quot;{&quot; _seperated{key_value, &quot;,&quot;} &quot;}&quot;
key_value: atom &quot;:&quot; atom
_seperated{x, sep}: x (sep x)*  // Define a sequence of 'x sep x sep x ...'
atom: NUMBER | ESCAPED_STRING
%import common (NUMBER, ESCAPED_STRING, WS)
%ignore WS
&quot;&quot;&quot;
parser = Lark(grammar)
print(parser.parse('[1, &quot;a&quot;, 2]'))
print(parser.parse('{&quot;a&quot;: 2, &quot;b&quot;: 6}'))
</pre>
<h3>Earley’s dynamic lexer</h3>
<p>Demonstrates the power of Earley’s dynamic lexer on a toy configuration language</p>
<p>Using a lexer for configuration files is tricky, because values don't have to be surrounded by delimiters. Using a basic lexer for this just won't work.</p>
<p>In this example we use a dynamic lexer and let the Earley parser resolve the ambiguity.</p>
<p>Another approach is to use the contextual lexer with LALR. It is less powerful than Earley, but it can handle some ambiguity when lexing and it's much faster. See examples/conf_lalr.py for an example of that approach.</p> 
<pre>from lark import Lark
parser = Lark(r&quot;&quot;&quot;
        start: _NL? section+
        section: &quot;[&quot; NAME &quot;]&quot; _NL item+
        item: NAME &quot;=&quot; VALUE? _NL
        NAME: /\w/+
        VALUE: /./+
        %import common.NEWLINE -&gt; _NL
        %import common.WS_INLINE
        %ignore WS_INLINE
    &quot;&quot;&quot;, parser=&quot;earley&quot;)
def test():
    sample_conf = &quot;&quot;&quot;
[bla]
a=Hello
this=&quot;that&quot;,4
empty=
&quot;&quot;&quot;
    r = parser.parse(sample_conf)
    print (r.pretty())
if __name__ == '__main__':
    test()
</pre>
<h3>Error handling using an interactive parser</h3>
<p>This example demonstrates error handling using an interactive parser in LALR</p>
<p>When the parser encounters an UnexpectedToken exception, it creates a an interactive parser with the current parse-state, and lets you control how to proceed step-by-step. When you've achieved the correct parse-state, you can resume the run by returning True.</p> 
<pre>from lark import Token
from _json_parser import json_parser
def ignore_errors(e):
    if e.token.type == 'COMMA':
        # Skip comma
        return True
    elif e.token.type == 'SIGNED_NUMBER':
        # Try to feed a comma and retry the number
        e.interactive_parser.feed_token(Token('COMMA', ','))
        e.interactive_parser.feed_token(e.token)
        return True
    # Unhandled error. Will stop parse and raise exception
    return False
def main():
    s = &quot;[0 1, 2,, 3,,, 4, 5 6 ]&quot;
    res = json_parser.parse(s, on_error=ignore_errors)
    print(res)      # prints [0.0, 1.0, 2.0, 3.0, 4.0, 5.0, 6.0]
main()
</pre>
<h3>Reconstruct a JSON</h3>
<p>Demonstrates the experimental text-reconstruction feature</p>
<p>The Reconstructor takes a parse tree (already filtered from punctuation, of course), and reconstructs it into correct text, that can be parsed correctly. It can be useful for creating &quot;hooks&quot; to alter data before handing it to other parsers. You can also use it to generate samples from scratch.</p> 
<pre>import json
from lark import Lark
from lark.reconstruct import Reconstructor
from _json_parser import json_grammar
test_json = '''
    {
        &quot;empty_object&quot; : {},
        &quot;empty_array&quot;  : [],
        &quot;booleans&quot;     : { &quot;YES&quot; : true, &quot;NO&quot; : false },
        &quot;numbers&quot;      : [ 0, 1, -2, 3.3, 4.4e5, 6.6e-7 ],
        &quot;strings&quot;      : [ &quot;This&quot;, [ &quot;And&quot; , &quot;That&quot;, &quot;And a \\&quot;b&quot; ] ],
        &quot;nothing&quot;      : null
    }
'''
def test_earley():
    json_parser = Lark(json_grammar, maybe_placeholders=False)
    tree = json_parser.parse(test_json)
    new_json = Reconstructor(json_parser).reconstruct(tree)
    print (new_json)
    print (json.loads(new_json) == json.loads(test_json))
def test_lalr():
    json_parser = Lark(json_grammar, parser='lalr', maybe_placeholders=False)
    tree = json_parser.parse(test_json)
    new_json = Reconstructor(json_parser).reconstruct(tree)
    print (new_json)
    print (json.loads(new_json) == json.loads(test_json))
test_earley()
test_lalr()
</pre>
<h3>Custom lexer</h3>
<p>Demonstrates using a custom lexer to parse a non-textual stream of data</p>
<p>You can use a custom lexer to tokenize text when the lexers offered by Lark are too slow, or not flexible enough.</p>
<p>You can also use it (as shown in this example) to tokenize streams of objects.</p> 
<pre>from lark import Lark, Transformer, v_args
from lark.lexer import Lexer, Token
class TypeLexer(Lexer):
    def __init__(self, lexer_conf):
        pass
    def lex(self, data):
        for obj in data:
            if isinstance(obj, int):
                yield Token('INT', obj)
            elif isinstance(obj, (type(''), type(u''))):
                yield Token('STR', obj)
            else:
                raise TypeError(obj)
parser = Lark(&quot;&quot;&quot;
        start: data_item+
        data_item: STR INT*
        %declare STR INT
        &quot;&quot;&quot;, parser='lalr', lexer=TypeLexer)
class ParseToDict(Transformer):
    @v_args(inline=True)
    def data_item(self, name, *numbers):
        return name.value, [n.value for n in numbers]
    start = dict
def test():
    data = ['alice', 1, 27, 3, 'bob', 4, 'carrie', 'dan', 8, 6]
    print(data)
    tree = parser.parse(data)
    res = ParseToDict().transform(tree)
    print('--&gt;')
    print(res) # prints {'alice': [1, 27, 3], 'bob': [4], 'carrie': [], 'dan': [8, 6]}
if __name__ == '__main__':
    test()
</pre>
<h3>Transform a Forest</h3>
<p>This example demonstrates how to subclass <b>TreeForestTransformer</b> to directly transform a SPPF.</p> 
<pre>from lark import Lark
from lark.parsers.earley_forest import TreeForestTransformer, handles_ambiguity, Discard
class CustomTransformer(TreeForestTransformer):
    @handles_ambiguity
    def sentence(self, trees):
        return next(tree for tree in trees if tree.data == 'simple')
    def simple(self, children):
        children.append('.')
        return self.tree_class('simple', children)
    def adj(self, children):
        return Discard
    def __default_token__(self, token):
        return token.capitalize()
grammar = &quot;&quot;&quot;
    sentence: noun verb noun        -&gt; simple
            | noun verb &quot;like&quot; noun -&gt; comparative
    noun: adj? NOUN
    verb: VERB
    adj: ADJ
    NOUN: &quot;flies&quot; | &quot;bananas&quot; | &quot;fruit&quot;
    VERB: &quot;like&quot; | &quot;flies&quot;
    ADJ: &quot;fruit&quot;
    %import common.WS
    %ignore WS
&quot;&quot;&quot;
parser = Lark(grammar, start='sentence', ambiguity='forest')
sentence = 'fruit flies like bananas'
forest = parser.parse(sentence)
tree = CustomTransformer(resolve_ambiguity=False).transform(forest)
print(tree.pretty())
# Output:
#
# simple
#   noun  Flies
#   verb  Like
#   noun  Bananas
#   .
#
</pre>
<h3>Simple JSON Parser</h3>
<p>The code is short and clear, and outperforms every other parser (that's written in Python). For an explanation, check out the JSON parser tutorial at /docs/json_tutorial.md</p>
<p>(this is here for use by the other examples)</p> 
<pre>from lark import Lark, Transformer, v_args
json_grammar = r&quot;&quot;&quot;
    ?start: value
    ?value: object
          | array
          | string
          | SIGNED_NUMBER      -&gt; number
          | &quot;true&quot;             -&gt; true
          | &quot;false&quot;            -&gt; false
          | &quot;null&quot;             -&gt; null
    array  : &quot;[&quot; [value (&quot;,&quot; value)*] &quot;]&quot;
    object : &quot;{&quot; [pair (&quot;,&quot; pair)*] &quot;}&quot;
    pair   : string &quot;:&quot; value
    string : ESCAPED_STRING
    %import common.ESCAPED_STRING
    %import common.SIGNED_NUMBER
    %import common.WS
    %ignore WS
&quot;&quot;&quot;
class TreeToJson(Transformer):
    @v_args(inline=True)
    def string(self, s):
        return s[1:-1].replace('\\&quot;', '&quot;')
    array = list
    pair = tuple
    object = dict
    number = v_args(inline=True)(float)
    null = lambda self, _: None
    true = lambda self, _: True
    false = lambda self, _: False
### Create the JSON parser with Lark, using the LALR algorithm
json_parser = Lark(json_grammar, parser='lalr',
                   # Using the basic lexer isn't required, and isn't usually recommended.
                   # But, it's good enough for JSON, and it's slightly faster.
                   lexer='basic',
                   # Disabling propagate_positions and placeholders slightly improves speed
                   propagate_positions=False,
                   maybe_placeholders=False,
                   # Using an internal transformer is faster and more memory efficient
                   transformer=TreeToJson())
</pre>
<h3>Custom SPPF Prioritizer</h3>
<p>This example demonstrates how to subclass <b>ForestVisitor</b> to make a custom SPPF node prioritizer to be used in conjunction with <b>TreeForestTransformer</b>.</p>
<p>Our prioritizer will count the number of descendants of a node that are tokens. By negating this count, our prioritizer will prefer nodes with fewer token descendants. Thus, we choose the more specific parse.</p> 
<pre>from lark import Lark
from lark.parsers.earley_forest import ForestVisitor, TreeForestTransformer
class TokenPrioritizer(ForestVisitor):
    def visit_symbol_node_in(self, node):
        # visit the entire forest by returning node.children
        return node.children
    def visit_packed_node_in(self, node):
        return node.children
    def visit_symbol_node_out(self, node):
        priority = 0
        for child in node.children:
            # Tokens do not have a priority attribute
            # count them as -1
            priority += getattr(child, 'priority', -1)
        node.priority = priority
    def visit_packed_node_out(self, node):
        priority = 0
        for child in node.children:
            priority += getattr(child, 'priority', -1)
        node.priority = priority
    def on_cycle(self, node, path):
        raise Exception(&quot;Oops, we encountered a cycle.&quot;)
grammar = &quot;&quot;&quot;
start: hello &quot; &quot; world | hello_world
hello: &quot;Hello&quot;
world: &quot;World&quot;
hello_world: &quot;Hello World&quot;
&quot;&quot;&quot;
parser = Lark(grammar, parser='earley', ambiguity='forest')
forest = parser.parse(&quot;Hello World&quot;)
print(&quot;Default prioritizer:&quot;)
tree = TreeForestTransformer(resolve_ambiguity=True).transform(forest)
print(tree.pretty())
forest = parser.parse(&quot;Hello World&quot;)
print(&quot;Custom prioritizer:&quot;)
tree = TreeForestTransformer(resolve_ambiguity=True, prioritizer=TokenPrioritizer()).transform(forest)
print(tree.pretty())
# Output:
#
# Default prioritizer:
# start
#   hello Hello
#
#   world World
#
# Custom prioritizer:
# start
#   hello_world   Hello World
</pre>
<h3>Python 3 to Python 2 converter (tree templates)</h3>
<p>This example demonstrates how to translate between two trees using tree templates. It parses Python 3, translates it to a Python 2 AST, and then outputs the result as Python 2 code.</p>
<p>Uses reconstruct_python.py for generating the final Python 2 code.</p> 
<pre>from lark import Lark
from lark.tree_templates import TemplateConf, TemplateTranslator
from lark.indenter import PythonIndenter
from reconstruct_python import PythonReconstructor
#
# 1. Define a Python parser that also accepts template vars in the code (in the form of $var)
#
TEMPLATED_PYTHON = r&quot;&quot;&quot;
%import python (single_input, file_input, eval_input, atom, var, stmt, expr, testlist_star_expr, _NEWLINE, _INDENT, _DEDENT, COMMENT, NAME)
%extend atom: TEMPLATE_NAME -&gt; var
TEMPLATE_NAME: &quot;$&quot; NAME
?template_start: (stmt | testlist_star_expr _NEWLINE)
%ignore /[\t \f]+/          // WS
%ignore /\\[\t \f]*\r?\n/   // LINE_CONT
%ignore COMMENT
&quot;&quot;&quot;
parser = Lark(TEMPLATED_PYTHON, parser='lalr', start=['single_input', 'file_input', 'eval_input', 'template_start'], postlex=PythonIndenter(), maybe_placeholders=False)
def parse_template(s):
    return parser.parse(s + '\n', start='template_start')
def parse_code(s):
    return parser.parse(s + '\n', start='file_input')
#
# 2. Define translations using templates (each template code is parsed to a template tree)
#
pytemplate = TemplateConf(parse=parse_template)
translations_3to2 = {
    'yield from $a':
        'for _tmp in $a: yield _tmp',
    'raise $e from $x':
            'raise $e',
    '$a / $b':
        'float($a) / $b',
}
translations_3to2 = {pytemplate(k): pytemplate(v) for k, v in translations_3to2.items()}
#
# 3. Translate and reconstruct Python 3 code into valid Python 2 code
#
python_reconstruct = PythonReconstructor(parser)
def translate_py3to2(code):
    tree = parse_code(code)
    tree = TemplateTranslator(translations_3to2).translate(tree)
    return python_reconstruct.reconstruct(tree)
#
# Test Code
#
_TEST_CODE = '''
if a / 2 &gt; 1:
    yield from [1,2,3]
else:
    raise ValueError(a) from e
'''
def test():
    print(_TEST_CODE)
    print('   -----&gt;    ')
    print(translate_py3to2(_TEST_CODE))
if __name__ == '__main__':
    test()
</pre>
<h3>Grammar-complete Python Parser</h3>
<p>A fully-working Python 2 &amp; 3 parser (but not production ready yet!)</p>
<p>This example demonstrates usage of the included Python grammars</p> 
<pre>import sys
import os, os.path
from io import open
import glob, time
from lark import Lark
from lark.indenter import PythonIndenter
kwargs = dict(postlex=PythonIndenter(), start='file_input')
# Official Python grammar by Lark
python_parser3 = Lark.open_from_package('lark', 'python.lark', ['grammars'], parser='lalr', **kwargs)
# Local Python2 grammar
python_parser2 = Lark.open('python2.lark', rel_to=__file__, parser='lalr', **kwargs)
python_parser2_earley = Lark.open('python2.lark', rel_to=__file__, parser='earley', lexer='basic', **kwargs)
try:
    xrange
except NameError:
    chosen_parser = python_parser3
else:
    chosen_parser = python_parser2
def _read(fn, *args):
    kwargs = {'encoding': 'iso-8859-1'}
    with open(fn, *args, **kwargs) as f:
        return f.read()
def _get_lib_path():
    if os.name == 'nt':
        if 'PyPy' in sys.version:
            return os.path.join(sys.base_prefix, 'lib-python', sys.winver)
        else:
            return os.path.join(sys.base_prefix, 'Lib')
    else:
        return [x for x in sys.path if x.endswith('%s.%s' % sys.version_info[:2])][0]
def test_python_lib():
    path = _get_lib_path()
    start = time.time()
    files = glob.glob(path+'/*.py')
    total_kb = 0
    for f in files:
        r = _read(os.path.join(path, f))
        kb = len(r) / 1024
        print( '%s -\t%.1f kb' % (f, kb))
        chosen_parser.parse(r + '\n')
        total_kb += kb
    end = time.time()
    print( &quot;test_python_lib (%d files, %.1f kb), time: %.2f secs&quot;%(len(files), total_kb, end-start) )
def test_earley_equals_lalr():
    path = _get_lib_path()
    files = glob.glob(path+'/*.py')
    for f in files:
        print( f )
        tree1 = python_parser2.parse(_read(os.path.join(path, f)) + '\n')
        tree2 = python_parser2_earley.parse(_read(os.path.join(path, f)) + '\n')
        assert tree1 == tree2
if __name__ == '__main__':
    test_python_lib()
    # test_earley_equals_lalr()
    # python_parser3.parse(_read(sys.argv[1]) + '\n')
</pre>
<h3>Creating an AST from the parse tree</h3> <p>This example demonstrates how to transform a parse-tree into an AST using <i>lark.ast_utils</i>.</p><p>create_transformer() collects every subclass of <i>Ast</i> subclass from the module, and creates a Lark transformer that builds the AST with no extra code.</p>
<p>This example only works with Python 3.</p>

<pre>import sys
from typing import List
from dataclasses import dataclass
from lark import Lark, ast_utils, Transformer, v_args
from lark.tree import Meta
this_module = sys.modules[__name__]
#
#   Define AST
#
class _Ast(ast_utils.Ast):
    # This will be skipped by create_transformer(), because it starts with an underscore
    pass
class _Statement(_Ast):
    # This will be skipped by create_transformer(), because it starts with an underscore
    pass
@dataclass
class Value(_Ast, ast_utils.WithMeta):
    &quot;Uses WithMeta to include line-number metadata in the meta attribute&quot;
    meta: Meta
    value: object
@dataclass
class Name(_Ast):
    name: str
@dataclass
class CodeBlock(_Ast, ast_utils.AsList):
    # Corresponds to code_block in the grammar
    statements: List[_Statement]
@dataclass
class If(_Statement):
    cond: Value
    then: CodeBlock
@dataclass
class SetVar(_Statement):
    # Corresponds to set_var in the grammar
    name: str
    value: Value
@dataclass
class Print(_Statement):
    value: Value
class ToAst(Transformer):
    # Define extra transformation functions, for rules that don't correspond to an AST class.
    def STRING(self, s):
        # Remove quotation marks
        return s[1:-1]
    def DEC_NUMBER(self, n):
        return int(n)
    @v_args(inline=True)
    def start(self, x):
        return x
#
#   Define Parser
#
parser = Lark(&quot;&quot;&quot;
    start: code_block
    code_block: statement+
    ?statement: if | set_var | print
    if: &quot;if&quot; value &quot;{&quot; code_block &quot;}&quot;
    set_var: NAME &quot;=&quot; value &quot;;&quot;
    print: &quot;print&quot; value &quot;;&quot;
    value: name | STRING | DEC_NUMBER
    name: NAME
    %import python (NAME, STRING, DEC_NUMBER)
    %import common.WS
    %ignore WS
    &quot;&quot;&quot;,
    parser=&quot;lalr&quot;,
)
transformer = ast_utils.create_transformer(this_module, ToAst())
def parse(text):
    tree = parser.parse(text)
    return transformer.transform(tree)
#
#   Test
#
if __name__ == '__main__':
    print(parse(&quot;&quot;&quot;
        a = 1;
        if a {
            print &quot;a is 1&quot;;
            a = 2;
        }
    &quot;&quot;&quot;))
</pre>
<h3>Example-Driven Error Reporting</h3>
<p>A demonstration of example-driven error reporting with the Earley parser (See also: error_reporting_lalr.py)</p> 
<pre>from lark import Lark, UnexpectedInput
from _json_parser import json_grammar   # Using the grammar from the json_parser example
json_parser = Lark(json_grammar)
class JsonSyntaxError(SyntaxError):
    def __str__(self):
        context, line, column = self.args
        return '%s at line %s, column %s.\n\n%s' % (self.label, line, column, context)
class JsonMissingValue(JsonSyntaxError):
    label = 'Missing Value'
class JsonMissingOpening(JsonSyntaxError):
    label = 'Missing Opening'
class JsonMissingClosing(JsonSyntaxError):
    label = 'Missing Closing'
class JsonMissingComma(JsonSyntaxError):
    label = 'Missing Comma'
class JsonTrailingComma(JsonSyntaxError):
    label = 'Trailing Comma'
def parse(json_text):
    try:
        j = json_parser.parse(json_text)
    except UnexpectedInput as u:
        exc_class = u.match_examples(json_parser.parse, {
            JsonMissingOpening: ['{&quot;foo&quot;: ]}',
                                 '{&quot;foor&quot;: }}',
                                 '{&quot;foo&quot;: }'],
            JsonMissingClosing: ['{&quot;foo&quot;: [}',
                                 '{',
                                 '{&quot;a&quot;: 1',
                                 '[1'],
            JsonMissingComma: ['[1 2]',
                               '[false 1]',
                               '[&quot;b&quot; 1]',
                               '{&quot;a&quot;:true 1:4}',
                               '{&quot;a&quot;:1 1:4}',
                               '{&quot;a&quot;:&quot;b&quot; 1:4}'],
            JsonTrailingComma: ['[,]',
                                '[1,]',
                                '[1,2,]',
                                '{&quot;foo&quot;:1,}',
                                '{&quot;foo&quot;:false,&quot;bar&quot;:true,}']
        }, use_accepts=True)
        if not exc_class:
            raise
        raise exc_class(u.get_context(json_text), u.line, u.column)
def test():
    try:
        parse('{&quot;example1&quot;: &quot;value&quot;')
    except JsonMissingClosing as e:
        print(e)
    try:
        parse('{&quot;example2&quot;: ] ')
    except JsonMissingOpening as e:
        print(e)
if __name__ == '__main__':
    test()
</pre>
<h3>Example-Driven Error Reporting</h3>
<p>A demonstration of example-driven error reporting with the LALR parser (See also: error_reporting_earley.py)</p> 
<pre>from lark import Lark, UnexpectedInput
from _json_parser import json_grammar   # Using the grammar from the json_parser example
json_parser = Lark(json_grammar, parser='lalr')
class JsonSyntaxError(SyntaxError):
    def __str__(self):
        context, line, column = self.args
        return '%s at line %s, column %s.\n\n%s' % (self.label, line, column, context)
class JsonMissingValue(JsonSyntaxError):
    label = 'Missing Value'
class JsonMissingOpening(JsonSyntaxError):
    label = 'Missing Opening'
class JsonMissingClosing(JsonSyntaxError):
    label = 'Missing Closing'
class JsonMissingComma(JsonSyntaxError):
    label = 'Missing Comma'
class JsonTrailingComma(JsonSyntaxError):
    label = 'Trailing Comma'
def parse(json_text):
    try:
        j = json_parser.parse(json_text)
    except UnexpectedInput as u:
        exc_class = u.match_examples(json_parser.parse, {
            JsonMissingOpening: ['{&quot;foo&quot;: ]}',
                                 '{&quot;foor&quot;: }}',
                                 '{&quot;foo&quot;: }'],
            JsonMissingClosing: ['{&quot;foo&quot;: [}',
                                 '{',
                                 '{&quot;a&quot;: 1',
                                 '[1'],
            JsonMissingComma: ['[1 2]',
                               '[false 1]',
                               '[&quot;b&quot; 1]',
                               '{&quot;a&quot;:true 1:4}',
                               '{&quot;a&quot;:1 1:4}',
                               '{&quot;a&quot;:&quot;b&quot; 1:4}'],
            JsonTrailingComma: ['[,]',
                                '[1,]',
                                '[1,2,]',
                                '{&quot;foo&quot;:1,}',
                                '{&quot;foo&quot;:false,&quot;bar&quot;:true,}']
        }, use_accepts=True)
        if not exc_class:
            raise
        raise exc_class(u.get_context(json_text), u.line, u.column)
def test():
    try:
        parse('{&quot;example1&quot;: &quot;value&quot;')
    except JsonMissingClosing as e:
        print(e)
    try:
        parse('{&quot;example2&quot;: ] ')
    except JsonMissingOpening as e:
        print(e)
if __name__ == '__main__':
    test()
</pre>
<h3>Reconstruct Python</h3>
<p>Demonstrates how Lark's experimental text-reconstruction feature can recreate functional Python code from its parse-tree, using just the correct grammar and a small formatter.</p> 
<pre>from lark import Token, Lark
from lark.reconstruct import Reconstructor
from lark.indenter import PythonIndenter
# Official Python grammar by Lark
python_parser3 = Lark.open_from_package('lark', 'python.lark', ['grammars'],
                                        parser='lalr', postlex=PythonIndenter(), start='file_input',
                                        maybe_placeholders=False    # Necessary for reconstructor
                                        )
SPACE_AFTER = set(',+-*/~@&lt;&gt;=&quot;|:')
SPACE_BEFORE = (SPACE_AFTER - set(',:')) | set('\'')
def special(sym):
    return Token('SPECIAL', sym.name)
def postproc(items):
    stack = ['\n']
    actions = []
    last_was_whitespace = True
    for item in items:
        if isinstance(item, Token) and item.type == 'SPECIAL':
            actions.append(item.value)
        else:
            if actions:
                assert actions[0] == '_NEWLINE' and '_NEWLINE' not in actions[1:], actions
                for a in actions[1:]:
                    if a == '_INDENT':
                        stack.append(stack[-1] + ' ' * 4)
                    else:
                        assert a == '_DEDENT'
                        stack.pop()
                actions.clear()
                yield stack[-1]
                last_was_whitespace = True
            if not last_was_whitespace:
                if item[0] in SPACE_BEFORE:
                    yield ' '
            yield item
            last_was_whitespace = item[-1].isspace()
            if not last_was_whitespace:
                if item[-1] in SPACE_AFTER:
                    yield ' '
                    last_was_whitespace = True
    yield &quot;\n&quot;
class PythonReconstructor:
    def __init__(self, parser):
        self._recons = Reconstructor(parser, {'_NEWLINE': special, '_DEDENT': special, '_INDENT': special})
    def reconstruct(self, tree):
        return self._recons.reconstruct(tree, postproc)
def test():
    python_reconstructor = PythonReconstructor(python_parser3)
    self_contents = open(__file__).read()
    tree = python_parser3.parse(self_contents+'\n')
    output = python_reconstructor.reconstruct(tree)
    tree_new = python_parser3.parse(output)
    print(tree.pretty())
    print(tree_new.pretty())
    # assert tree.pretty() == tree_new.pretty()
    assert tree == tree_new
    print(output)
if __name__ == '__main__':
    test()
</pre>
<h3>Using lexer dynamic_complete</h3>
<p>Demonstrates how to use <b>lexer='dynamic_complete'</b> and <b>ambiguity='explicit'</b></p>
<p>Sometimes you have data that is highly ambiguous or 'broken' in some sense. When using <b>parser='earley'</b> and <b>lexer='dynamic_complete'</b>, Lark will be able parse just about anything as long as there is a valid way to generate it from the Grammar, including looking 'into' the Regexes.</p>
<p>This examples shows how to parse a json input where the quotes have been replaced by underscores: <b>{_foo_:{}, _bar_: [], _baz_: __}</b> Notice that underscores might still appear inside strings, so a potentially valid reading of the above is: <b>{&quot;foo_:{}, _bar&quot;: [], &quot;baz&quot;: &quot;&quot;}</b></p> 
<pre>from pprint import pprint
from lark import Lark, Tree, Transformer, v_args
from lark.visitors import Transformer_InPlace
GRAMMAR = r&quot;&quot;&quot;
%import common.SIGNED_NUMBER
%import common.WS_INLINE
%import common.NEWLINE
%ignore WS_INLINE
?start: value
?value: object
      | array
      | string
      | SIGNED_NUMBER      -&gt; number
      | &quot;true&quot;             -&gt; true
      | &quot;false&quot;            -&gt; false
      | &quot;null&quot;             -&gt; null
array  : &quot;[&quot; (value (&quot;,&quot; value)*)? &quot;]&quot;
object : &quot;{&quot; (pair (&quot;,&quot; pair)*)? &quot;}&quot;
pair   : string &quot;:&quot; value
string: STRING
STRING : ESCAPED_STRING
ESCAPED_STRING: QUOTE_CHAR _STRING_ESC_INNER QUOTE_CHAR
QUOTE_CHAR: &quot;_&quot;
_STRING_INNER: /.*/
_STRING_ESC_INNER: _STRING_INNER /(?&lt;!\\)(\\\\)*?/
&quot;&quot;&quot;
def score(tree: Tree):
    &quot;&quot;&quot;
    Scores an option by how many children (and grand-children, and
    grand-grand-children, ...) it has.
    This means that the option with fewer large terminals gets selected
    Between
        object
          pair
            string  _foo_
            object
          pair
            string  _bar_: [], _baz_
            string  __
    and
        object
          pair
            string  _foo_
            object
          pair
            string  _bar_
            array
          pair
            string  _baz_
            string  __
    this will give the second a higher score. (9 vs 13)
    &quot;&quot;&quot;
    return sum(len(t.children) for t in tree.iter_subtrees())
class RemoveAmbiguities(Transformer_InPlace):
    &quot;&quot;&quot;
    Selects an option to resolve an ambiguity using the score function above.
    Scores each option and selects the one with the higher score, e.g. the one
    with more nodes.
    If there is a performance problem with the Tree having to many _ambig and
    being slow and to large, this can instead be written as a ForestVisitor.
    Look at the 'Custom SPPF Prioritizer' example.
    &quot;&quot;&quot;
    def _ambig(self, options):
        return max(options, key=score)
class TreeToJson(Transformer):
    &quot;&quot;&quot;
    This is the same Transformer as the json_parser example.
    &quot;&quot;&quot;
    @v_args(inline=True)
    def string(self, s):
        return s[1:-1].replace('\\&quot;', '&quot;')
    array = list
    pair = tuple
    object = dict
    number = v_args(inline=True)(float)
    null = lambda self, _: None
    true = lambda self, _: True
    false = lambda self, _: False
parser = Lark(GRAMMAR, parser='earley', ambiguity=&quot;explicit&quot;, lexer='dynamic_complete')
EXAMPLES = [
    r'{_array_:[1,2,3]}',
    r'{_abc_: _array must be of the following format [_1_, _2_, _3_]_}',
    r'{_foo_:{}, _bar_: [], _baz_: __}',
    r'{_error_:_invalid_client_, _error_description_:_AADSTS7000215: Invalid '
    r'client secret is provided.\r\nTrace ID: '
    r'a0a0aaaa-a0a0-0a00-000a-00a00aaa0a00\r\nCorrelation ID: '
    r'aa0aaa00-0aaa-0000-00a0-00000aaaa0aa\r\nTimestamp: 1997-10-10 00:00:00Z_, '
    r'_error_codes_:[7000215], _timestamp_:_1997-10-10 00:00:00Z_, '
    r'_trace_id_:_a0a0aaaa-a0a0-0a00-000a-00a00aaa0a00_, '
    r'_correlation_id_:_aa0aaa00-0aaa-0000-00a0-00000aaaa0aa_, '
    r'_error_uri_:_https://example.com_}',
]
for example in EXAMPLES:
    tree = parser.parse(example)
    tree = RemoveAmbiguities().transform(tree)
    result = TreeToJson().transform(tree)
    pprint(result)
</pre>
<h3>Syntax Highlighting</h3>
<p>This example shows how to write a syntax-highlighted editor with Qt and Lark</p>
<p>Requirements:</p> <p>PyQt5==5.15.8 QScintilla==2.13.4</p>
<pre>import sys
import textwrap
from PyQt5.QtWidgets import QApplication
from PyQt5.QtGui import QColor, QFont, QFontMetrics
from PyQt5.Qsci import QsciScintilla
from PyQt5.Qsci import QsciLexerCustom
from lark import Lark
class LexerJson(QsciLexerCustom):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.create_parser()
        self.create_styles()
    def create_styles(self):
        deeppink = QColor(249, 38, 114)
        khaki = QColor(230, 219, 116)
        mediumpurple = QColor(174, 129, 255)
        mediumturquoise = QColor(81, 217, 205)
        yellowgreen = QColor(166, 226, 46)
        lightcyan = QColor(213, 248, 232)
        darkslategrey = QColor(39, 40, 34)
        styles = {
            0: mediumturquoise,
            1: mediumpurple,
            2: yellowgreen,
            3: deeppink,
            4: khaki,
            5: lightcyan
        }
        for style, color in styles.items():
            self.setColor(color, style)
            self.setPaper(darkslategrey, style)
            self.setFont(self.parent().font(), style)
        self.token_styles = {
            &quot;COLON&quot;: 5,
            &quot;COMMA&quot;: 5,
            &quot;LBRACE&quot;: 5,
            &quot;LSQB&quot;: 5,
            &quot;RBRACE&quot;: 5,
            &quot;RSQB&quot;: 5,
            &quot;FALSE&quot;: 0,
            &quot;NULL&quot;: 0,
            &quot;TRUE&quot;: 0,
            &quot;STRING&quot;: 4,
            &quot;NUMBER&quot;: 1,
        }
    def create_parser(self):
        grammar = '''
            anons: &quot;:&quot; &quot;{&quot; &quot;}&quot; &quot;,&quot; &quot;[&quot; &quot;]&quot;
            TRUE: &quot;true&quot;
            FALSE: &quot;false&quot;
            NULL: &quot;NULL&quot;
            %import common.ESCAPED_STRING -&gt; STRING
            %import common.SIGNED_NUMBER  -&gt; NUMBER
            %import common.WS
            %ignore WS
        '''
        self.lark = Lark(grammar, parser=None, lexer='basic')
        # All tokens: print([t.name for t in self.lark.parser.lexer.tokens])
    def defaultPaper(self, style):
        return QColor(39, 40, 34)
    def language(self):
        return &quot;Json&quot;
    def description(self, style):
        return {v: k for k, v in self.token_styles.items()}.get(style, &quot;&quot;)
    def styleText(self, start, end):
        self.startStyling(start)
        text = self.parent().text()[start:end]
        last_pos = 0
        try:
            for token in self.lark.lex(text):
                ws_len = token.start_pos - last_pos
                if ws_len:
                    self.setStyling(ws_len, 0)    # whitespace
                token_len = len(bytearray(token, &quot;utf-8&quot;))
                self.setStyling(
                    token_len, self.token_styles.get(token.type, 0))
                last_pos = token.start_pos + token_len
        except Exception as e:
            print(e)
class EditorAll(QsciScintilla):
    def __init__(self, parent=None):
        super().__init__(parent)
        # Set font defaults
        font = QFont()
        font.setFamily('Consolas')
        font.setFixedPitch(True)
        font.setPointSize(8)
        font.setBold(True)
        self.setFont(font)
        # Set margin defaults
        fontmetrics = QFontMetrics(font)
        self.setMarginsFont(font)
        self.setMarginWidth(0, fontmetrics.width(&quot;000&quot;) + 6)
        self.setMarginLineNumbers(0, True)
        self.setMarginsForegroundColor(QColor(128, 128, 128))
        self.setMarginsBackgroundColor(QColor(39, 40, 34))
        self.setMarginType(1, self.SymbolMargin)
        self.setMarginWidth(1, 12)
        # Set indentation defaults
        self.setIndentationsUseTabs(False)
        self.setIndentationWidth(4)
        self.setBackspaceUnindents(True)
        self.setIndentationGuides(True)
        # self.setFolding(QsciScintilla.CircledFoldStyle)
        # Set caret defaults
        self.setCaretForegroundColor(QColor(247, 247, 241))
        self.setCaretWidth(2)
        # Set selection color defaults
        self.setSelectionBackgroundColor(QColor(61, 61, 52))
        self.resetSelectionForegroundColor()
        # Set multiselection defaults
        self.SendScintilla(QsciScintilla.SCI_SETMULTIPLESELECTION, True)
        self.SendScintilla(QsciScintilla.SCI_SETMULTIPASTE, 1)
        self.SendScintilla(
            QsciScintilla.SCI_SETADDITIONALSELECTIONTYPING, True)
        lexer = LexerJson(self)
        self.setLexer(lexer)
EXAMPLE_TEXT = textwrap.dedent(&quot;&quot;&quot;\
        {
            &quot;_id&quot;: &quot;5b05ffcbcf8e597939b3f5ca&quot;,
            &quot;about&quot;: &quot;Excepteur consequat commodo esse voluptate aute aliquip ad sint deserunt commodo eiusmod irure. Sint aliquip sit magna duis eu est culpa aliqua excepteur ut tempor nulla. Aliqua ex pariatur id labore sit. Quis sit ex aliqua veniam exercitation laboris anim adipisicing. Lorem nisi reprehenderit ullamco labore qui sit ut aliqua tempor consequat pariatur proident.&quot;,
            &quot;address&quot;: &quot;665 Malbone Street, Thornport, Louisiana, 243&quot;,
            &quot;age&quot;: 23,
            &quot;balance&quot;: &quot;$3,216.91&quot;,
            &quot;company&quot;: &quot;BULLJUICE&quot;,
            &quot;email&quot;: &quot;elisekelley@bulljuice.com&quot;,
            &quot;eyeColor&quot;: &quot;brown&quot;,
            &quot;gender&quot;: &quot;female&quot;,
            &quot;guid&quot;: &quot;d3a6d865-0f64-4042-8a78-4f53de9b0707&quot;,
            &quot;index&quot;: 0,
            &quot;isActive&quot;: false,
            &quot;isActive2&quot;: true,
            &quot;latitude&quot;: -18.660714,
            &quot;longitude&quot;: -85.378048,
            &quot;name&quot;: &quot;Elise Kelley&quot;,
            &quot;phone&quot;: &quot;+1 (808) 543-3966&quot;,
            &quot;picture&quot;: &quot;http://placehold.it/32x32&quot;,
            &quot;registered&quot;: &quot;2017-09-30T03:47:40 -02:00&quot;,
            &quot;tags&quot;: [
                &quot;et&quot;,
                &quot;nostrud&quot;,
                &quot;in&quot;,
                &quot;fugiat&quot;,
                &quot;incididunt&quot;,
                &quot;labore&quot;,
                &quot;nostrud&quot;
            ]
        }\
    &quot;&quot;&quot;)
def main():
    app = QApplication(sys.argv)
    ex = EditorAll()
    ex.setWindowTitle(__file__)
    ex.setText(EXAMPLE_TEXT)
    ex.resize(800, 600)
    ex.show()
    sys.exit(app.exec_())
if __name__ == &quot;__main__&quot;:
    main()
</pre>
<h3>Grammar Composition</h3>
<p>This example shows how to do grammar composition in Lark, by creating a new file format that allows both CSV and JSON to co-exist.</p>
<p>We show how, by using namespaces, Lark grammars and their transformers can be fully reused - they don't need to care if their grammar is used directly, or being imported, or who is doing the importing.</p>
<p>See main.py &lt;https://github.com/lark-parser/lark/blob/master/examples/composition/main.py&gt; for more details. Transformer for evaluating json.lark</p> 
<pre>from lark import Transformer, v_args
class JsonTreeToJson(Transformer):
    @v_args(inline=True)
    def string(self, s):
        return s[1:-1].replace('\\&quot;', '&quot;')
    array = list
    pair = tuple
    object = dict
    number = v_args(inline=True)(float)
    null = lambda self, _: None
    true = lambda self, _: True
    false = lambda self, _: False
</pre>
<p><br/>
Transformer for evaluating csv.lark</p>
<pre>from lark import Transformer
class CsvTreeToPandasDict(Transformer):
    INT = int
    FLOAT = float
    SIGNED_FLOAT = float
    WORD = str
    NON_SEPARATOR_STRING = str
    def row(self, children):
        return children
    def start(self, children):
        data = {}
        header = children[0].children
        for heading in header:
            data[heading] = []
        for row in children[1:]:
            for i, element in enumerate(row):
                data[header[i]].append(element)
        return data
</pre>
<h3>Grammar Composition</h3>
<p>This example shows how to do grammar composition in Lark, by creating a new file format that allows both CSV and JSON to co-exist.</p> <dl> 
<dt>1.</dt> 
<dd>We define <b>storage.lark</b>, which imports both <b>csv.lark</b> and <b>json.lark</b>,</dd>
</dl><p>and allows them to be used one after the other.</p><p>In the generated tree, each imported rule/terminal is automatically prefixed (with <b>json__</b> or</p>
<pre>``</pre>

<pre>csv__</pre><p>), which creates an implicit namespace and allows them to coexist without collisions.</p><dl> 
<dt>2.</dt> 
<dd>We merge their respective transformers (unaware of each other) into a new base transformer. The resulting transformer can evaluate both JSON and CSV in the parse tree.</dd>
</dl><p>The methods of each transformer are renamed into their appropriate namespace, using the given prefix. This approach allows full re-use: the transformers don't need to care if their grammar is used directly, or being imported, or who is doing the importing.</p>
<pre>from pathlib import Path
from lark import Lark
from json import dumps
from lark.visitors import Transformer, merge_transformers
from eval_csv import CsvTreeToPandasDict
from eval_json import JsonTreeToJson
__dir__ = Path(__file__).parent
class Storage(Transformer):
    def start(self, children):
        return children
storage_transformer = merge_transformers(Storage(), csv=CsvTreeToPandasDict(), json=JsonTreeToJson())
parser = Lark.open(&quot;storage.lark&quot;, rel_to=__file__)
def main():
    json_tree = parser.parse(dumps({&quot;test&quot;: &quot;a&quot;, &quot;dict&quot;: { &quot;list&quot;: [1, 1.2] }}))
    res = storage_transformer.transform(json_tree)
    print(&quot;Just JSON: &quot;, res)
    csv_json_tree = parser.parse(open(__dir__ / 'combined_csv_and_json.txt').read())
    res = storage_transformer.transform(csv_json_tree)
    print(&quot;JSON + CSV: &quot;, dumps(res, indent=2))
if __name__ == &quot;__main__&quot;:
    main()
</pre>
<h3>Example Grammars</h3>
<p>This directory is a collection of lark grammars, taken from real world projects.</p> <dl> 
<dt>•</dt> 
<dd>Verilog &lt;https://github.com/lark-parser/lark/blob/master/examples/grammars/verilog.lark&gt; - Taken from &lt;https://github.com/circuitgraph/circuitgraph/blob/main/circuitgraph/parsing/verilog.lark&gt;</dd>
</dl><h3>Standalone example</h3>
<p>To initialize, cd to this folder, and run:</p> 
<pre>./create_standalone.sh
</pre>
<p>Or:</p> 
<pre>python -m lark.tools.standalone json.lark &gt; json_parser.py
</pre>
<p>Then run using:</p> 
<pre>python json_parser_main.py &lt;path-to.json&gt;
</pre>
<h3>Standalone Parser</h3> <p>This example demonstrates how to generate and use the standalone parser, using the JSON example.</p><p>See README.md for more details.</p>

<pre>import sys
from json_parser import Lark_StandAlone, Transformer, v_args
inline_args = v_args(inline=True)
class TreeToJson(Transformer):
    @inline_args
    def string(self, s):
        return s[1:-1].replace('\\&quot;', '&quot;')
    array = list
    pair = tuple
    object = dict
    number = inline_args(float)
    null = lambda self, _: None
    true = lambda self, _: True
    false = lambda self, _: False
parser = Lark_StandAlone(transformer=TreeToJson())
if __name__ == '__main__':
    with open(sys.argv[1]) as f:
        print(parser.parse(f.read()))
</pre>
<h2>GRAMMAR REFERENCE</h2> <h3>Definitions</h3>
<p>A <b>grammar</b> is a list of rules and terminals, that together define a language.</p>
<p>Terminals define the alphabet of the language, while rules define its structure.</p>
<p>In Lark, a terminal may be a string, a regular expression, or a concatenation of these and other terminals.</p>
<p>Each rule is a list of terminals and rules, whose location and nesting define the structure of the resulting parse-tree.</p>
<p>A <b>parsing algorithm</b> is an algorithm that takes a grammar definition and a sequence of symbols (members of the alphabet), and matches the entirety of the sequence by searching for a structure that is allowed by the grammar.</p> <h3>General Syntax and notes</h3>
<p>Grammars in Lark are based on EBNF &lt;https://en.wikipedia.org/wiki/Extended_Backus%E2%80%93Naur_form&gt; syntax, with several enhancements.</p>
<p>EBNF is basically a short-hand for common BNF patterns.</p>
<p>Optionals are expanded:</p> 
<pre>  a b? c    -&gt;    (a c | a b c)
</pre>
<p>Repetition is extracted into a recursion:</p> 
<pre>  a: b*    -&gt;    a: _b_tag
                 _b_tag: (_b_tag b)?
</pre>
<p>And so on.</p>
<p>Lark grammars are composed of a list of definitions and directives, each on its own line. A definition is either a named rule, or a named terminal, with the following syntax, respectively:</p> 
<pre>  rule: &lt;EBNF-EXPRESSION&gt;
      | etc.
  TERM: &lt;EBNF-EXPRESSION&gt;   // Rules aren't allowed
</pre>
<p><b>Comments</b> start with either <b>//</b> (C++ style) or <b>#</b> (Python style, since version 1.1.6) and last to the end of the line.</p>
<p>Lark begins the parse with the rule 'start', unless specified otherwise in the options.</p>
<p>Names of rules are always in lowercase, while names of terminals are always in uppercase. This distinction has practical effects, for the shape of the generated parse-tree, and the automatic construction of the lexer (aka tokenizer, or scanner).</p> <h3>Terminals</h3>
<p>Terminals are used to match text into symbols. They can be defined as a combination of literals and other terminals.</p>
<p><b>Syntax:</b></p> 
<pre>&lt;NAME&gt; [. &lt;priority&gt;] : &lt;literals-and-or-terminals&gt;
</pre>
<p>Terminal names must be uppercase.</p>
<p>Literals can be one of:</p> <ul> <li><b>&quot;string&quot;</b></li> <li><b>/regular expression+/</b></li> <li><b>&quot;case-insensitive string&quot;i</b></li> <li><b>/re with flags/imulx</b></li> <li>Literal range: <b>&quot;a&quot;..&quot;z&quot;</b>, <b>&quot;1&quot;..&quot;9&quot;</b>, etc.</li>
</ul><p>Terminals also support grammar operators, such as <b>|</b>, <b>+</b>, <b>*</b> and <b>?</b>.</p>
<p>Terminals are a linear construct, and therefore may not contain themselves (recursion isn't allowed).</p> <h3>Templates</h3>
<p>Templates are expanded when preprocessing the grammar.</p>
<p>Definition syntax:</p> 
<pre>  my_template{param1, param2, ...}: &lt;EBNF EXPRESSION&gt;
</pre>
<p>Use syntax:</p> 
<pre>some_rule: my_template{arg1, arg2, ...}
</pre>
<p>Example:</p> 
<pre>_separated{x, sep}: x (sep x)*  // Define a sequence of 'x sep x sep x ...'
num_list: &quot;[&quot; _separated{NUMBER, &quot;,&quot;} &quot;]&quot;   // Will match &quot;[1, 2, 3]&quot; etc.
</pre>
<h3>Priority</h3>
<p>Terminals can be assigned a priority to influence lexing. Terminal priorities are signed integers with a default value of 0.</p>
<p>When using a lexer, the highest priority terminals are always matched first.</p>
<p>When using Earley's dynamic lexing, terminal priorities are used to prefer certain lexings and resolve ambiguity.</p> <h3>Regexp Flags</h3>
<p>You can use flags on regexps and strings. For example:</p> 
<pre>SELECT: &quot;select&quot;i     //# Will ignore case, and match SELECT or Select, etc.
MULTILINE_TEXT: /.+/s
SIGNED_INTEGER: /
    [+-]?  # the sign
    (0|[1-9][0-9]*)  # the digits
 /x
</pre>
<p>Supported flags are one of: <b>imslux</b>. See Python's regex documentation for more details on each one.</p>
<p>Regexps/strings of different flags can only be concatenated in Python 3.6+</p> <h3>Notes for when using a lexer:</h3>
<p>When using a lexer (basic or contextual), it is the grammar-author's responsibility to make sure the literals don't collide, or that if they do, they are matched in the desired order. Literals are matched according to the following precedence:</p> <ul> <li>Highest priority first (priority is specified as: TERM.number: ...)</li> <li>Length of match (for regexps, the longest theoretical match is used)</li> <li>Length of literal / pattern definition</li> <li>Name</li>
</ul><p><b>Examples:</b></p> 
<pre>IF: &quot;if&quot;
INTEGER : /[0-9]+/
INTEGER2 : (&quot;0&quot;..&quot;9&quot;)+          //# Same as INTEGER
DECIMAL.2: INTEGER? &quot;.&quot; INTEGER  //# Will be matched before INTEGER
WHITESPACE: (&quot; &quot; | /\t/ )+
SQL_SELECT: &quot;select&quot;i
</pre>
<h3>Regular expressions &amp; Ambiguity</h3>
<p>Each terminal is eventually compiled to a regular expression. All the operators and references inside it are mapped to their respective expressions.</p>
<p>For example, in the following grammar, <b>A1</b> and <b>A2</b>, are equivalent:</p> 
<pre>A1: &quot;a&quot; | &quot;b&quot;
A2: /a|b/
</pre>
<p>This means that inside terminals, Lark cannot detect or resolve ambiguity, even when using Earley.</p>
<p>For example, for this grammar:</p> 
<pre>start           : (A | B)+
A               : &quot;a&quot; | &quot;ab&quot;
B               : &quot;b&quot;
</pre>
<p>We get only one possible derivation, instead of two:</p> 
<pre>&gt;&gt;&gt; p = Lark(g, ambiguity=&quot;explicit&quot;)
&gt;&gt;&gt; p.parse(&quot;ab&quot;)
Tree('start', [Token('A', 'ab')])
</pre>
<p>This is happening because Python's regex engine always returns the best matching option. There is no way to access the alternatives.</p>
<p>If you find yourself in this situation, the recommended solution is to either use the &quot;dynamic_complete&quot; lexer, or use rules instead.</p>
<p>Example using rules:</p> 
<pre>&gt;&gt;&gt; p = Lark(&quot;&quot;&quot;start: (a | b)+
...             !a: &quot;a&quot; | &quot;ab&quot;
...             !b: &quot;b&quot;
...             &quot;&quot;&quot;, ambiguity=&quot;explicit&quot;)
&gt;&gt;&gt; print(p.parse(&quot;ab&quot;).pretty())
_ambig
  start
    a   ab
  start
    a   a
    b   b
</pre>
<p>Example using dynamic-complete:</p> 
<pre>&gt;&gt;&gt; g = &quot;&quot;&quot;
...     start: (A | B)+
...     A    : &quot;a&quot; | &quot;ab&quot;
...     B    : &quot;b&quot;
... &quot;&quot;&quot;
&gt;&gt;&gt; p = Lark(g, ambiguity=&quot;explicit&quot;, lexer=&quot;dynamic_complete&quot;)
&gt;&gt;&gt; rich.print(p.parse(&quot;ab&quot;))
_ambig
├── start
│   └── ab
└── start
    ├── a
    └── b
</pre>
<p>(note: the dynamic-complete lexer can significantly affect the performance of the parser)</p> <h3>Rules</h3>
<p><b>Syntax:</b></p> 
<pre>&lt;name&gt; : &lt;items-to-match&gt;  [-&gt; &lt;alias&gt; ]
       | ...
</pre>
<p>Names of rules and aliases are always in lowercase.</p>
<p>Rule definitions can be extended to the next line by using the OR operator (signified by a pipe: <b>|</b> ).</p>
<p>An alias is a name for the specific rule alternative. It affects tree construction.</p>
<p>Each item is one of:</p> <ul> <li><b>rule</b></li> <li><b>TERMINAL</b></li> <li><b>&quot;string literal&quot;</b> or <b>/regexp literal/</b></li> <li><b>(item item ..)</b> - Group items</li> <li><b>[item item ..]</b> - Maybe. Same as <b>(item item ..)?</b>, but when <b>maybe_placeholders=True</b>, generates <b>None</b> if there is no match.</li> <li><b>item?</b> - Zero or one instances of item (&quot;maybe&quot;)</li> <li><b>item*</b> - Zero or more instances of item</li> <li><b>item+</b> - One or more instances of item</li> <li><b>item ~ n</b> - Exactly <i>n</i> instances of item</li> <li><b>item ~ n..m</b> - Between <i>n</i> to <i>m</i> instances of item (not recommended for wide ranges, due to performance issues)</li>
</ul><p>Note that all operators, including <b>~ n</b>, apply directly to the item on their left. For instance <b>a ~ 2 b ~ 3</b> is parsed as <b>(a ~ 2) (b ~ 3)</b>.</p>
<p><b>Examples:</b></p> 
<pre>hello_world: &quot;hello&quot; &quot;world&quot;
mul: (mul &quot;*&quot;)? number     //# Left-recursion is allowed and encouraged!
expr: expr operator expr
    | value               //# Multi-line, belongs to expr
four_words: word ~ 4
</pre>
<h3>Priority</h3>
<p>Like terminals, rules can be assigned a priority. Rule priorities are signed integers with a default value of 0.</p>
<p>When using LALR, the highest priority rules are used to resolve collision errors.</p>
<p>When using Earley, rule priorities are used to resolve ambiguity.</p>

 <h3>Directives</h3> <h3>%ignore</h3>
<p>All occurrences of the terminal will be ignored, and won't be part of the parse.</p>
<p>Using the <b>%ignore</b> directive results in a cleaner grammar.</p>
<p>It's especially important for the LALR(1) algorithm, because adding whitespace (or comments, or other extraneous elements) explicitly in the grammar, harms its predictive abilities, which are based on a lookahead of 1.</p>
<p><b>Syntax:</b></p> 
<pre>%ignore &lt;TERMINAL&gt;
</pre>
<p><b>Examples:</b></p> 
<pre>%ignore &quot; &quot;
COMMENT: &quot;#&quot; /[^\n]/*
%ignore COMMENT
</pre>
<h3>%import</h3>
<p>Allows one to import terminals and rules from lark grammars.</p>
<p>When importing rules, all their dependencies will be imported into a namespace, to avoid collisions. To override any of their dependencies (e.g. like you would override methods when inheriting a class), use the <b>%override</b> directive.</p>
<p><b>Syntax:</b></p> 
<pre>%import &lt;module&gt;.&lt;TERMINAL&gt;
%import &lt;module&gt;.&lt;rule&gt;
%import &lt;module&gt;.&lt;TERMINAL&gt; -&gt; &lt;NEWTERMINAL&gt;
%import &lt;module&gt;.&lt;rule&gt; -&gt; &lt;newrule&gt;
%import &lt;module&gt; (&lt;TERM1&gt;, &lt;TERM2&gt;, &lt;rule1&gt;, &lt;rule2&gt;)
</pre>
<p>If the module path is absolute, Lark will attempt to load it from the built-in directory (which currently contains <b>common.lark</b>, <b>lark.lark</b>, <b>python.lark</b>, and <b>unicode.lark</b>).</p>
<p>If the module path is relative, such as <b>.path.to.file</b>, Lark will attempt to load it from the current working directory. Grammars must have the <b>.lark</b> extension.</p>
<p>The rule or terminal can be imported under another name (an alias) with the <b>-&gt;</b> syntax.</p>
<p><b>Example:</b></p> 
<pre>%import common.NUMBER
%import .terminals_file (A, B, C)
%import .rules_file.rule_a -&gt; rule_b
</pre>
<p>Note that <b>%ignore</b> directives cannot be imported. Imported rules will abide by the <b>%ignore</b> directives declared in the main grammar.</p> <h3>%declare</h3>
<p>Declare a terminal without defining it. Useful for plugins.</p> <h3>%override</h3>
<p>Override a rule or terminals, affecting all references to it, even in imported grammars.</p>
<p>Useful for implementing an inheritance pattern when importing grammars.</p>
<p><b>Example:</b></p> 
<pre>%import my_grammar (start, number, NUMBER)
// Add hex support to my_grammar
%override number: NUMBER | /0x\w+/
</pre>
<h3>%extend</h3>
<p>Extend the definition of a rule or terminal, e.g. add a new option on what it can match, like when separated with <b>|</b>.</p>
<p>Useful for splitting up a definition of a complex rule with many different options over multiple files.</p>
<p>Can also be used to implement a plugin system where a core grammar is extended by others.</p>
<p><b>Example:</b></p> 
<pre>%import my_grammar (start, NUMBER)
// Add hex support to my_grammar
%extend NUMBER: /0x\w+/
</pre>
<p>For both <b>%extend</b> and <b>%override</b>, there is not requirement for a rule/terminal to come from another file, but that is probably the most common use-case.</p> <h2>TREE CONSTRUCTION REFERENCE</h2>
<p>Lark builds a tree automatically based on the structure of the grammar, where each rule that is matched becomes a branch (node) in the tree, and its children are its matches, in the order of matching.</p>
<p>For example, the rule <b>node: child1 child2</b> will create a tree node with two children. If it is matched as part of another rule (i.e. if it isn't the root), the new rule's tree node will become its parent.</p>
<p>Using <b>item+</b> or <b>item*</b> will result in a list of items, equivalent to writing <b>item item item ..</b>.</p>
<p>Using <b>item?</b> will return the item if it matched, or nothing.</p>
<p>If <b>maybe_placeholders=True</b> (the default), then using <b>[item]</b> will return the item if it matched, or the value <b>None</b>, if it didn't.</p>
<p>If <b>maybe_placeholders=False</b>, then <b>[]</b> behaves like <b>()?</b>.</p> <h3>Terminals</h3>
<p>Terminals are always values in the tree, never branches.</p>
<p>Lark filters out certain types of terminals by default, considering them punctuation:</p> <dl> 
<dt>•</dt> 
<dd>Terminals that won't appear in the tree are:</dd>
</dl> <ul> <li>Unnamed literals (like <b>&quot;keyword&quot;</b> or <b>&quot;+&quot;</b>)</li> <li>Terminals whose name starts with an underscore (like <b>_DIGIT</b>)</li>
</ul>
<dl> 
<dt>•</dt> 
<dd>Terminals that <i>will</i> appear in the tree are:</dd>
</dl> <ul> <li>Unnamed regular expressions (like <b>/[0-9]/</b>)</li> <li>Named terminals whose name starts with a letter (like <b>DIGIT</b>)</li>
</ul>
<p>Note: Terminals composed of literals and other terminals always include the entire match without filtering any part.</p>
<p><b>Example:</b></p> 
<pre>start:  PNAME pname
PNAME:  &quot;(&quot; NAME &quot;)&quot;
pname:  &quot;(&quot; NAME &quot;)&quot;
NAME:   /\w+/
%ignore /\s+/
</pre>
<p>Lark will parse &quot;(Hello) (World)&quot; as:</p> 
<pre>start
    (Hello)
    pname World
</pre>
<p>Rules prefixed with <b>!</b> will retain all their literals regardless.</p>
<p><b>Example:</b></p> 
<pre>    expr: &quot;(&quot; expr &quot;)&quot;
        | NAME+
    NAME: /\w+/
    %ignore &quot; &quot;
</pre>
<p>Lark will parse &quot;((hello world))&quot; as:</p> 
<pre>expr
    expr
        expr
            &quot;hello&quot;
            &quot;world&quot;
</pre>
<p>The brackets do not appear in the tree by design. The words appear because they are matched by a named terminal.</p> <h3>Shaping the tree</h3>
<p>Users can alter the automatic construction of the tree using a collection of grammar features.</p> <h3>Inlining rules with <b>_</b></h3>
<p>Rules whose name begins with an underscore will be inlined into their containing rule.</p>
<p><b>Example:</b></p> 
<pre>    start: &quot;(&quot; _greet &quot;)&quot;
    _greet: /\w+/ /\w+/
</pre>
<p>Lark will parse &quot;(hello world)&quot; as:</p> 
<pre>start
    &quot;hello&quot;
    &quot;world&quot;
</pre>
<h3>Conditionally inlining rules with <b>?</b></h3>
<p>Rules that receive a question mark (?) at the beginning of their definition, will be inlined if they have a single child, after filtering.</p>
<p><b>Example:</b></p> 
<pre>    start: greet greet
    ?greet: &quot;(&quot; /\w+/ &quot;)&quot;
          | /\w+/ /\w+/
</pre>
<p>Lark will parse &quot;hello world (planet)&quot; as:</p> 
<pre>start
    greet
        &quot;hello&quot;
        &quot;world&quot;
    &quot;planet&quot;
</pre>
<h3>Pinning rule terminals with <b>!</b></h3>
<p>Rules that begin with an exclamation mark will keep all their terminals (they won't get filtered).</p> 
<pre>    !expr: &quot;(&quot; expr &quot;)&quot;
         | NAME+
    NAME: /\w+/
    %ignore &quot; &quot;
</pre>
<p>Will parse &quot;((hello world))&quot; as:</p> 
<pre>expr
  (
  expr
    (
    expr
      hello
      world
    )
  )
</pre>
<p>Using the <b>!</b> prefix is usually a &quot;code smell&quot;, and may point to a flaw in your grammar design.</p> <h3>Aliasing rules</h3>
<p>Aliases - options in a rule can receive an alias. It will be then used as the branch name for the option, instead of the rule name.</p>
<p><b>Example:</b></p> 
<pre>    start: greet greet
    greet: &quot;hello&quot;
         | &quot;world&quot; -&gt; planet
</pre>
<p>Lark will parse &quot;hello world&quot; as:</p> 
<pre>start
    greet
    planet
</pre>
<h2>API REFERENCE</h2> <h3>Lark</h3> <dl> 
<dt><b>class lark.Lark(grammar: Grammar | str | IO[str], **options)</b></dt> 
<dd>Main interface for the library. <p>It's mostly a thin wrapper for the many different parsers, and for the tree constructor.</p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>grammar</b> -- a string or file-object containing the grammar spec (using Lark's ebnf syntax)</li> <li><b>options</b> -- a dictionary controlling various aspects of Lark.</li>
</ul>
<p>Example</p>

<pre>&gt;&gt;&gt; Lark(r'''start: &quot;foo&quot; ''')
Lark(...)
</pre>
<p><b>=== General Options ===</b></p> <dl> 
<dt><b>start</b></dt> 
<dd>The start symbol. Either a string, or a list of strings for multiple possible starts (Default: &quot;start&quot;)</dd> 
<dt><b>debug</b></dt> 
<dd>Display debug information and extra warnings. Use only when debugging (Default: <b>False</b>) When used with Earley, it generates a forest graph as &quot;sppf.png&quot;, if 'dot' is installed.</dd> 
<dt><b>strict</b></dt> 
<dd>Throw an exception on any potential ambiguity, including shift/reduce conflicts, and regex collisions.</dd> 
<dt><b>transformer</b></dt> 
<dd>Applies the transformer to every parse tree (equivalent to applying it after the parse, but faster)</dd> 
<dt><b>propagate_positions</b></dt> 
<dd>Propagates positional attributes into the 'meta' attribute of all tree branches. Sets attributes: (line, column, end_line, end_column, start_pos, end_pos,</dd>
</dl> <p>container_line, container_column, container_end_line, container_end_column)</p><p>Accepts <b>False</b>, <b>True</b>, or a callable, which will filter which nodes to ignore when propagating.</p>
<dl> 
<dt><b>maybe_placeholders</b></dt> 
<dd>When <b>True</b>, the <b>[]</b> operator returns <b>None</b> when not matched. When <b>False</b>, <b>[]</b> behaves like the <b>?</b> operator, and returns no value at all. (default= <b>True</b>)</dd> 
<dt><b>cache</b></dt> 
<dd>Cache the results of the Lark grammar analysis, for x2 to x3 faster loading. LALR only for now.</dd>
</dl> <ul> <li>When <b>False</b>, does nothing (default)</li> <li>When <b>True</b>, caches to a temporary file in the local directory</li> <li>When given a string, caches to the path pointed by the string</li>
</ul>
<dl> 
<dt><b>cache_grammar</b></dt> 
<dd>For use with <b>cache</b> option. When <b>True</b>, the unanalyzed grammar is also included in the cache. Useful for classes that require the <b>Lark.grammar</b> to be present (e.g. Reconstructor). (default= <b>False</b>)</dd> 
<dt><b>regex</b></dt> 
<dd>When True, uses the <b>regex</b> module instead of the stdlib <b>re</b>.</dd> 
<dt><b>g_regex_flags</b></dt> 
<dd>Flags that are applied to all terminals (both regex and strings)</dd> 
<dt><b>keep_all_tokens</b></dt> 
<dd>Prevent the tree builder from automagically removing &quot;punctuation&quot; tokens (Default: <b>False</b>)</dd> 
<dt><b>tree_class</b></dt> 
<dd>Lark will produce trees comprised of instances of this class instead of the default <b>lark.Tree</b>.</dd>
</dl>
<p><b>=== Algorithm Options ===</b></p> <dl> 
<dt><b>parser</b></dt> 
<dd>Decides which parser engine to use. Accepts &quot;earley&quot; or &quot;lalr&quot;. (Default: &quot;earley&quot;). (there is also a &quot;cyk&quot; option for legacy)</dd> 
<dt><b>lexer</b></dt> 
<dd>Decides whether or not to use a lexer stage</dd>
</dl> <ul> <li>&quot;auto&quot; (default): Choose for me based on the parser</li> <li>&quot;basic&quot;: Use a basic lexer</li> <li>&quot;contextual&quot;: Stronger lexer (only works with parser=&quot;lalr&quot;)</li> <li>&quot;dynamic&quot;: Flexible and powerful (only with parser=&quot;earley&quot;)</li> <li>&quot;dynamic_complete&quot;: Same as dynamic, but tries <i>every</i> variation of tokenizing possible.</li>
</ul>
<dl> 
<dt><b>ambiguity</b></dt> 
<dd>Decides how to handle ambiguity in the parse. Only relevant if parser=&quot;earley&quot;</dd>
</dl> <ul> <li>&quot;resolve&quot;: The parser will automatically choose the simplest derivation (it chooses consistently: greedy for tokens, non-greedy for rules)</li> <li>&quot;explicit&quot;: The parser will return all derivations wrapped in &quot;_ambig&quot; tree nodes (i.e. a forest).</li> <li>&quot;forest&quot;: The parser will return the root of the shared packed parse forest.</li>
</ul>
<p><b>=== Misc. / Domain Specific Options ===</b></p> <dl> 
<dt><b>postlex</b></dt> 
<dd>Lexer post-processing (Default: <b>None</b>) Only works with the basic and contextual lexers.</dd> 
<dt><b>priority</b></dt> 
<dd>How priorities should be evaluated - &quot;auto&quot;, <b>None</b>, &quot;normal&quot;, &quot;invert&quot; (Default: &quot;auto&quot;)</dd> 
<dt><b>lexer_callbacks</b></dt> 
<dd>Dictionary of callbacks for the lexer. May alter tokens during lexing. Use with caution.</dd> 
<dt><b>use_bytes</b></dt> 
<dd>Accept an input of type <b>bytes</b> instead of <b>str</b>.</dd> 
<dt><b>ordered_sets</b></dt> 
<dd>Should Earley use ordered-sets to achieve stable output (~10% slower than regular sets. Default: True)</dd> 
<dt><b>edit_terminals</b></dt> 
<dd>A callback for editing the terminals before parse.</dd> 
<dt><b>import_paths</b></dt> 
<dd>A List of either paths or loader functions to specify from where grammars are imported</dd> 
<dt><b>source_path</b></dt> 
<dd>Override the source of from where the grammar was loaded. Useful for relative imports and unconventional grammar loading</dd>
</dl>
<p><b>=== End of Options ===</b></p> <dl> 
<dt><b>save(f, exclude_options: Collection[str] = ()) -&gt; None</b></dt> 
<dd>Saves the instance into the given file object <p>Useful for caching and multiprocessing.</p> </dd>
</dl>

<dl> 
<dt><b>classmethod load(f) -&gt; _T</b></dt> 
<dd>Loads an instance from the given file object <p>Useful for caching and multiprocessing.</p> </dd>
</dl>

<dl> 
<dt><b>classmethod open(grammar_filename: str, rel_to: str | None = None, **options) -&gt; _T</b></dt> 
<dd>Create an instance of Lark with the grammar given by its filename <p>If <b>rel_to</b> is provided, the function will find the grammar filename in relation to it.</p> <p>Example</p>  <pre>&gt;&gt;&gt; Lark.open(&quot;grammar_file.lark&quot;, rel_to=__file__, parser=&quot;lalr&quot;)
Lark(...)
    </pre> </dd>
</dl>

<dl> 
<dt><b>classmethod open_from_package(package: str, grammar_path: str, search_paths: Sequence[str] = [''], **options) -&gt; _T</b></dt> 
<dd>Create an instance of Lark with the grammar loaded from within the package <i>package</i>. This allows grammar loading from zipapps. <p>Imports in the grammar will use the <i>package</i> and <i>search_paths</i> provided, through <i>FromPackageLoader</i></p> <p>Example</p> <p>Lark.open_from_package(__name__, &quot;example.lark&quot;, (&quot;grammars&quot;,), parser=...)</p> </dd>
</dl>

<dl> 
<dt><b>lex(text: AnyStr | TextSlice[AnyStr], dont_ignore: bool = False) -&gt; Iterator[Token]</b></dt> 
<dd>Only lex (and postlex) the text, without parsing it. Only relevant when lexer='basic' <p>When dont_ignore=True, the lexer will return all tokens, even those marked for %ignore.</p> </dd>
</dl> <dl> 
<dt><b>Raises</b></dt> 
<dd><b>UnexpectedCharacters</b> -- In case the lexer cannot find a suitable match.</dd>
</dl>

<dl> 
<dt><b>get_terminal(name: str) -&gt; TerminalDef</b></dt> 
<dd>Get information about a terminal</dd>
</dl>

<dl> 
<dt><b>parse_interactive(text: AnyStr | TextSlice | Any | None = None, start: str | None = None) -&gt; InteractiveParser</b></dt> 
<dd>Start an interactive parsing session. Only works when parser='lalr'.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>text</b> (<i>LarkInput</i><i>, </i><i>optional</i>) -- Text to be parsed. Required for <b>resume_parse()</b>.</li> <li><b>start</b> (<i>str</i><i>, </i><i>optional</i>) -- Start symbol</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>A new InteractiveParser instance.</dd>
</dl>
<p>See Also: <b>Lark.parse()</b></p>

<dl> 
<dt><b>parse(text: AnyStr | TextSlice | Any, start: str | None = None, on_error: Callable[[UnexpectedInput], bool] | None = None) -&gt; ParseTree</b></dt> 
<dd>Parse the given text, according to the options provided.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>text</b> (<i>LarkInput</i>) -- Text to be parsed, as <i>str</i> or <i>bytes</i>. TextSlice may also be used, but only when lexer='basic' or 'contextual'. If Lark was created with a custom lexer, this may be an object of any type.</li> <li><b>start</b> (<i>str</i><i>, </i><i>optional</i>) -- Required if Lark was given multiple possible start symbols (using the start option).</li> <li><b>on_error</b> (<i>function</i><i>, </i><i>optional</i>) -- if provided, will be called on UnexpectedInput error, with the exception as its argument. Return true to resume parsing, or false to raise the exception. LALR only. See examples/advanced/error_handling.py for an example of how to use on_error.</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>If a transformer is supplied to <b>__init__</b>, returns whatever is the result of the transformation. Otherwise, returns a Tree instance.</dd> 
<dt><b>Raises</b></dt> 
<dd><b>UnexpectedInput</b> -- On a parse error, one of these sub-exceptions will rise: <b>UnexpectedCharacters</b>, <b>UnexpectedToken</b>, or <b>UnexpectedEOF</b>. For convenience, these sub-exceptions also inherit from <b>ParserError</b> and <b>LexerError</b>.</dd>
</dl>
<h3>Using Unicode character classes with <b>regex</b></h3>
<p>Python's builtin <b>re</b> module has a few persistent known bugs and also won't parse advanced regex features such as character classes. With <b>pip install lark[regex]</b>, the <b>regex</b> module will be installed alongside lark and can act as a drop-in replacement to <b>re</b>.</p>
<p>Any instance of Lark instantiated with <b>regex=True</b> will use the <b>regex</b> module instead of <b>re</b>.</p>
<p>For example, we can use character classes to match PEP-3131 compliant Python identifiers:</p> 
<pre>from lark import Lark
&gt;&gt;&gt; g = Lark(r&quot;&quot;&quot;
                    ?start: NAME
                    NAME: ID_START ID_CONTINUE*
                    ID_START: /[\p{Lu}\p{Ll}\p{Lt}\p{Lm}\p{Lo}\p{Nl}_]+/
                    ID_CONTINUE: ID_START | /[\p{Mn}\p{Mc}\p{Nd}\p{Pc}·]+/
                &quot;&quot;&quot;, regex=True)
&gt;&gt;&gt; g.parse('வணக்கம்')
'வணக்கம்'
</pre>
<h3>Tree</h3> <dl> 
<dt><b>class lark.Tree(data: str, children: List[_Leaf_T | Tree[_Leaf_T]], meta: Meta | None = None)</b></dt> 
<dd>The main tree class. <p>Creates a new tree, and stores &quot;data&quot; and &quot;children&quot; in attributes of the same name. Trees can be hashed and compared.</p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>data</b> -- The name of the rule or alias</li> <li><b>children</b> -- List of matched sub-rules and terminals</li> <li><b>meta</b> -- <p>Line &amp; Column numbers (if <b>propagate_positions</b> is enabled). meta attributes: (line, column, end_line, end_column, start_pos, end_pos,</p> </li>
</ul> <p>container_line, container_column, container_end_line, container_end_column)</p><p>container_* attributes consider all symbols, including those that have been inlined in the tree. For example, in the rule 'a: _A B _C', the regular attributes will mark the start and end of B, but the container_* attributes will also include _A and _C in the range. However, rules that contain 'a' will consider it in full, including _A and _C for all attributes.</p>

<dl> 
<dt><b>pretty(indent_str: str = ' ') -&gt; str</b></dt> 
<dd>Returns an indented string representation of the tree. <p>Great for debugging.</p> </dd>
</dl>

<dl> 
<dt><b>__rich__(parent: rich.tree.Tree | None = None) -&gt; rich.tree.Tree</b></dt> 
<dd>Returns a tree widget for the 'rich' library. <p>Example</p> </dd>
</dl> <dl> 
<dt><b>::</b></dt> 
<dd>from rich import print from lark import Tree <p>tree = Tree('root', ['node1', 'node2']) print(tree)</p> </dd>
</dl>

<dl> 
<dt><b>iter_subtrees() -&gt; Iterator[Tree[_Leaf_T]]</b></dt> 
<dd>Depth-first iteration. <p>Iterates over all the subtrees, never returning to the same node twice (Lark's parse-tree is actually a DAG).</p> </dd>
</dl>

<dl> 
<dt><b>iter_subtrees_topdown()</b></dt> 
<dd>Breadth-first iteration. <p>Iterates over all the subtrees, return nodes in order like pretty() does.</p> </dd>
</dl>

<dl> 
<dt><b>find_pred(pred: Callable[[Tree[_Leaf_T]], bool]) -&gt; Iterator[Tree[_Leaf_T]]</b></dt> 
<dd>Returns all nodes of the tree that evaluate pred(node) as true.</dd>
</dl>

<dl> 
<dt><b>find_data(data: str) -&gt; Iterator[Tree[_Leaf_T]]</b></dt> 
<dd>Returns all nodes of the tree whose data equals the given data.</dd>
</dl>

<dl> 
<dt><b>scan_values(pred: Callable[[_Leaf_T | Tree[_Leaf_T]], bool]) -&gt; Iterator[_Leaf_T]</b></dt> 
<dd>Return all values in the tree that evaluate pred(value) as true. <p>This can be used to find all the tokens in the tree.</p> <p>Example</p>  <pre>&gt;&gt;&gt; all_tokens = tree.scan_values(lambda v: isinstance(v, Token))
    </pre> </dd>
</dl>
<h3>Token</h3> <dl> 
<dt><b>class lark.Token(type: str, value: Any, start_pos: int | None = None, line: int | None = None, column: int | None = None, end_line: int | None = None, end_column: int | None = None, end_pos: int | None = None)</b></dt> 
 
<dt><b>class lark.Token(type_: str, value: Any, start_pos: int | None = None, line: int | None = None, column: int | None = None, end_line: int | None = None, end_column: int | None = None, end_pos: int | None = None)</b></dt> 
<dd>A string with meta-information, that is produced by the lexer. <p>When parsing text, the resulting chunks of the input that haven't been discarded, will end up in the tree as Token instances. The Token class inherits from Python's <b>str</b>, so normal string comparisons and operations will work as expected.</p> </dd>
</dl> <dl> 
<dt><b>type</b></dt> 
<dd>Name of the token (as specified in grammar)</dd>
</dl> <dl> 
<dt><b>Type</b></dt> 
<dd>str</dd>
</dl>

<dl> 
<dt><b>value</b></dt> 
<dd>Value of the token (redundant, as <b>token.value == token</b> will always be true)</dd>
</dl> <dl> 
<dt><b>Type</b></dt> 
<dd>Any</dd>
</dl>

<dl> 
<dt><b>start_pos</b></dt> 
<dd>The index of the token in the text</dd>
</dl> <dl> 
<dt><b>Type</b></dt> 
<dd>int | None</dd>
</dl>

<dl> 
<dt><b>line</b></dt> 
<dd>The line of the token in the text (starting with 1)</dd>
</dl> <dl> 
<dt><b>Type</b></dt> 
<dd>int | None</dd>
</dl>

<dl> 
<dt><b>column</b></dt> 
<dd>The column of the token in the text (starting with 1)</dd>
</dl> <dl> 
<dt><b>Type</b></dt> 
<dd>int | None</dd>
</dl>

<dl> 
<dt><b>end_line</b></dt> 
<dd>The line where the token ends</dd>
</dl> <dl> 
<dt><b>Type</b></dt> 
<dd>int | None</dd>
</dl>

<dl> 
<dt><b>end_column</b></dt> 
<dd>The next column after the end of the token. For example, if the token is a single character with a column value of 4, end_column will be 5.</dd>
</dl> <dl> 
<dt><b>Type</b></dt> 
<dd>int | None</dd>
</dl>

<dl> 
<dt><b>end_pos</b></dt> 
<dd>the index where the token ends (basically <b>start_pos + len(token)</b>)</dd>
</dl> <dl> 
<dt><b>Type</b></dt> 
<dd>int | None</dd>
</dl>
<h3>Transformer, Visitor &amp; Interpreter</h3>
<p>See Transformers &amp; Visitors.</p> <h3>ForestVisitor, ForestTransformer, &amp; TreeForestTransformer</h3>
<p>See Working with the SPPF.</p> <h3>UnexpectedInput</h3> <dl> 
<dt><b>class lark.exceptions.UnexpectedInput</b></dt> 
<dd>UnexpectedInput Error. <p>Used as a base class for the following exceptions:</p> </dd>
</dl> <ul> <li><b>UnexpectedCharacters</b>: The lexer encountered an unexpected string</li> <li><b>UnexpectedToken</b>: The parser received an unexpected token</li> <li><b>UnexpectedEOF</b>: The parser expected a token, but the input ended</li>
</ul>
<p>After catching one of these exceptions, you may call the following helper methods to create a nicer error message.</p> <dl> 
<dt><b>get_context(text: str, span: int = 40) -&gt; str</b></dt> 
<dd>Returns a pretty string pinpointing the error in the text, with span amount of context characters around it. <p><b>Note:</b></p> </dd>
</dl> <p>The parser doesn't hold a copy of the text it has to parse, so you have to provide it again</p>
<dl> 
<dt><b>match_examples(parse_fn: Callable[[str], Tree], examples: Mapping[T, Iterable[str]] | Iterable[Tuple[T, Iterable[str]]], token_type_match_fallback: bool = False, use_accepts: bool = True) -&gt; T | None</b></dt> 
<dd>Allows you to detect what's wrong in the input text by matching against example errors. <p>Given a parser instance and a dictionary mapping some label with some malformed syntax examples, it'll return the label for the example that bests matches the current error. The function will iterate the dictionary until it finds a matching error, and return the corresponding value.</p> <p>For an example usage, see <i>examples/error_reporting_lalr.py</i></p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>parse_fn</b> -- parse function (usually <b>lark_instance.parse</b>)</li> <li><b>examples</b> -- dictionary of <b>{'example_string': value}</b>.</li> <li><b>use_accepts</b> -- Recommended to keep this as <b>use_accepts=True</b>.</li>
</ul>
<dl> 
<dt><b>class lark.exceptions.UnexpectedToken(token, expected, considered_rules=None, state=None, interactive_parser=None, terminals_by_name=None, token_history=None)</b></dt> 
<dd>An exception that is raised by the parser, when the token it received doesn't match any valid step forward.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>token</b> -- The mismatched token</li> <li><b>expected</b> -- The set of expected tokens</li> <li><b>considered_rules</b> -- Which rules were considered, to deduce the expected tokens</li> <li><b>state</b> -- A value representing the parser state. Do not rely on its value or type.</li> <li><b>interactive_parser</b> -- An instance of <b>InteractiveParser</b>, that is initialized to the point of failure, and can be used for debugging and error handling.</li>
</ul>
<p>Note: These parameters are available as attributes of the instance.</p><dl> 
<dt><b>class lark.exceptions.UnexpectedCharacters(seq, lex_pos, line, column, allowed=None, considered_tokens=None, state=None, token_history=None, terminals_by_name=None, considered_rules=None)</b></dt> 
<dd>An exception that is raised by the lexer, when it cannot match the next string of characters to any of its terminals.</dd>
</dl><dl> 
<dt><b>class lark.exceptions.UnexpectedEOF(expected, state=None, terminals_by_name=None)</b></dt> 
<dd>An exception that is raised by the parser, when the input ends while it still expects a token.</dd>
</dl><h3>InteractiveParser</h3> <dl> 
<dt><b>class lark.parsers.lalr_interactive_parser.InteractiveParser(parser, parser_state: ParserState, lexer_thread: LexerThread)</b></dt> 
<dd>InteractiveParser gives you advanced control over parsing and error handling when parsing with LALR. <p>For a simpler interface, see the <b>on_error</b> argument to <b>Lark.parse()</b>.</p> </dd>
</dl> <dl> 
<dt><b>feed_token(token: Token)</b></dt> 
<dd>Feed the parser with a token, and advance it to the next state, as if it received it from the lexer. <p>Note that <b>token</b> has to be an instance of <b>Token</b>.</p> </dd>
</dl>

<dl> 
<dt><b>exhaust_lexer() -&gt; List[Token]</b></dt> 
<dd>Try to feed the rest of the lexer state into the interactive parser. <p>Note that this modifies the instance in place and does not feed an '$END' Token</p> </dd>
</dl>

<dl> 
<dt><b>as_immutable()</b></dt> 
<dd>Convert to an <b>ImmutableInteractiveParser</b>.</dd>
</dl>

<dl> 
<dt><b>pretty()</b></dt> 
<dd>Print the output of <b>choices()</b> in a way that's easier to read.</dd>
</dl>

<dl> 
<dt><b>choices()</b></dt> 
<dd>Returns a dictionary of token types, matched to their action in the parser. <p>Only returns token types that are accepted by the current state.</p> <p>Updated by <b>feed_token()</b>.</p> </dd>
</dl>

<dl> 
<dt><b>accepts()</b></dt> 
<dd>Returns the set of possible tokens that will advance the parser into a new valid state.</dd>
</dl>

<dl> 
<dt><b>resume_parse()</b></dt> 
<dd>Resume automated parsing from the current state.</dd>
</dl>
<dl> 
<dt><b>class lark.parsers.lalr_interactive_parser.ImmutableInteractiveParser(parser, parser_state: ParserState, lexer_thread: LexerThread)</b></dt> 
<dd>Same as <b>InteractiveParser</b>, but operations create a new instance instead of changing it in-place.</dd>
</dl> <dl> 
<dt><b>feed_token(token)</b></dt> 
<dd>Feed the parser with a token, and advance it to the next state, as if it received it from the lexer. <p>Note that <b>token</b> has to be an instance of <b>Token</b>.</p> </dd>
</dl>

<dl> 
<dt><b>exhaust_lexer()</b></dt> 
<dd>Try to feed the rest of the lexer state into the parser. <p>Note that this returns a new ImmutableInteractiveParser and does not feed an '$END' Token</p> </dd>
</dl>

<dl> 
<dt><b>as_mutable()</b></dt> 
<dd>Convert to an <b>InteractiveParser</b>.</dd>
</dl>

<dl> 
<dt><b>accepts()</b></dt> 
<dd>Returns the set of possible tokens that will advance the parser into a new valid state.</dd>
</dl>

<dl> 
<dt><b>choices()</b></dt> 
<dd>Returns a dictionary of token types, matched to their action in the parser. <p>Only returns token types that are accepted by the current state.</p> <p>Updated by <b>feed_token()</b>.</p> </dd>
</dl>

<dl> 
<dt><b>pretty()</b></dt> 
<dd>Print the output of <b>choices()</b> in a way that's easier to read.</dd>
</dl>

<dl> 
<dt><b>resume_parse()</b></dt> 
<dd>Resume automated parsing from the current state.</dd>
</dl>
<h3>ast_utils</h3>
<p>For an example of using <b>ast_utils</b>, see /examples/advanced/create_ast.py &lt;examples/advanced/create_ast.html&gt;</p> <dl> 
<dt><b>class lark.ast_utils.Ast</b></dt> 
<dd>Abstract class <p>Subclasses will be collected by <i>create_transformer()</i></p> </dd>
</dl><dl> 
<dt><b>class lark.ast_utils.AsList</b></dt> 
<dd>Abstract class <p>Subclasses will be instantiated with the parse results as a single list, instead of as arguments.</p> </dd>
</dl><dl> 
<dt><b>lark.ast_utils.create_transformer(ast_module: ModuleType, transformer: Transformer | None = None, decorator_factory: Callable = &lt;function v_args&gt;) -&gt; Transformer</b></dt> 
<dd>Collects <i>Ast</i> subclasses from the given module, and creates a Lark transformer that builds the AST. <p>For each class, we create a corresponding rule in the transformer, with a matching name. CamelCase names will be converted into snake_case. Example: &quot;CodeBlock&quot; -&gt; &quot;code_block&quot;.</p> <p>Classes starting with an underscore (<i>_</i>) will be skipped.</p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>ast_module</b> -- A Python module containing all the subclasses of <b>ast_utils.Ast</b></li> <li><b>transformer</b> (<i>Optional</i><i>[</i><i>Transformer</i><i>]</i>) -- An initial transformer. Its attributes may be overwritten.</li> <li><b>decorator_factory</b> (<i>Callable</i>) -- An optional callable accepting two booleans, inline, and meta, and returning a decorator for the methods of <b>transformer</b>. (default: <b>v_args</b>).</li>
</ul>
<h3>Indenter</h3> <dl> 
<dt><b>class lark.indenter.Indenter</b></dt> 
<dd>This is a postlexer that &quot;injects&quot; indent/dedent tokens based on indentation. <p>It keeps track of the current indentation, as well as the current level of parentheses. Inside parentheses, the indentation is ignored, and no indent/dedent tokens get generated.</p> </dd>
</dl> <dl> 
<dt><b>Note: This is an abstract class. To use it, inherit and implement all its abstract methods:</b></dt> 

</dl> <ul> <li>tab_len</li> <li>NL_type</li> <li>OPEN_PAREN_types, CLOSE_PAREN_types</li> <li>INDENT_type, DEDENT_type</li>
</ul>
<p>See also: the <b>postlex</b> option in <i>Lark</i>.</p><dl> 
<dt><b>class lark.indenter.PythonIndenter</b></dt> 
<dd>A postlexer that &quot;injects&quot; _INDENT/_DEDENT tokens based on indentation, according to the Python syntax. <p>See also: the <b>postlex</b> option in <i>Lark</i>.</p> </dd>
</dl><h3>TextSlice</h3> <dl> 
<dt><b>class lark.utils.TextSlice(text: AnyStr, start: int, end: int)</b></dt> 
<dd>A view of a string or bytes object, between the start and end indices. <p>Never creates a copy.</p> <p>Lark accepts instances of TextSlice as input (instead of a string), when the lexer is 'basic' or 'contextual'.</p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>text</b> (<i>str</i><i> or </i><i>bytes</i>) -- The text to slice.</li> <li><b>start</b> (<i>int</i>) -- The start index. Negative indices are supported.</li> <li><b>end</b> (<i>int</i>) -- The end index. Negative indices are supported.</li>
</ul>
<dl> 
<dt><b>Raises</b></dt> 

</dl> <ul> <li><b>TypeError</b> -- If <i>text</i> is not a <i>str</i> or <i>bytes</i>.</li> <li><b>AssertionError</b> -- If <i>start</i> or <i>end</i> are out of bounds.</li>
</ul>
<p>Examples</p>

<pre>&gt;&gt;&gt; TextSlice(&quot;Hello, World!&quot;, 7, -1)
TextSlice(text='Hello, World!', start=7, end=12)
</pre>

<pre>&gt;&gt;&gt; TextSlice(&quot;Hello, World!&quot;, 7, None).count(&quot;o&quot;)
1
</pre><h2>TRANSFORMERS &amp; VISITORS</h2>
<p>Transformers &amp; Visitors provide a convenient interface to process the parse-trees that Lark returns.</p>
<p>They are used by inheriting from the correct class (visitor or transformer), and implementing methods corresponding to the rule you wish to process. Each method accepts the children as an argument. That can be modified using the <b>v_args</b> decorator, which allows one to inline the arguments (akin to <b>*args</b>), or add the tree <b>meta</b> property as an argument.</p>
<p>See: visitors.py &lt;https://github.com/lark-parser/lark/blob/master/lark/visitors.py&gt;</p> <h3>Visitor</h3>
<p>Visitors visit each node of the tree, and run the appropriate method on it according to the node's data.</p>
<p>They work bottom-up, starting with the leaves and ending at the root of the tree.</p>
<p>There are two classes that implement the visitor interface:</p> <ul> <li><b>Visitor</b>: Visit every node (without recursion)</li> <li><b>Visitor_Recursive</b>: Visit every node using recursion. Slightly faster.</li>
</ul><dl> 
<dt><b>Example:</b></dt> 

</dl> 
<pre>class IncreaseAllNumbers(Visitor):
    def number(self, tree):
        assert tree.data == &quot;number&quot;
        tree.children[0] += 1
IncreaseAllNumbers().visit(parse_tree)
</pre>
<dl> 
<dt><b>class lark.visitors.Visitor</b></dt> 
<dd>Tree visitor, non-recursive (can handle huge trees). <p>Visiting a node calls its methods (provided by the user via inheritance) according to <b>tree.data</b></p> </dd>
</dl> <dl> 
<dt><b>visit(tree: Tree[_Leaf_T]) -&gt; Tree[_Leaf_T]</b></dt> 
<dd>Visits the tree, starting with the leaves and finally the root (bottom-up)</dd>
</dl>

<dl> 
<dt><b>visit_topdown(tree: Tree[_Leaf_T]) -&gt; Tree[_Leaf_T]</b></dt> 
<dd>Visit the tree, starting at the root, and ending at the leaves (top-down)</dd>
</dl>

<dl> 
<dt><b>__default__(tree)</b></dt> 
<dd>Default function that is called if there is no attribute matching <b>tree.data</b> <p>Can be overridden. Defaults to doing nothing.</p> </dd>
</dl>
<dl> 
<dt><b>class lark.visitors.Visitor_Recursive</b></dt> 
<dd>Bottom-up visitor, recursive. <p>Visiting a node calls its methods (provided by the user via inheritance) according to <b>tree.data</b></p> <p>Slightly faster than the non-recursive version.</p> </dd>
</dl> <dl> 
<dt><b>visit(tree: Tree[_Leaf_T]) -&gt; Tree[_Leaf_T]</b></dt> 
<dd>Visits the tree, starting with the leaves and finally the root (bottom-up)</dd>
</dl>

<dl> 
<dt><b>visit_topdown(tree: Tree[_Leaf_T]) -&gt; Tree[_Leaf_T]</b></dt> 
<dd>Visit the tree, starting at the root, and ending at the leaves (top-down)</dd>
</dl>

<dl> 
<dt><b>__default__(tree)</b></dt> 
<dd>Default function that is called if there is no attribute matching <b>tree.data</b> <p>Can be overridden. Defaults to doing nothing.</p> </dd>
</dl>
<h3>Interpreter</h3> <dl> 
<dt><b>class lark.visitors.Interpreter</b></dt> 
<dd>Interpreter walks the tree starting at the root. <p>Visits the tree, starting with the root and finally the leaves (top-down)</p> <p>For each tree node, it calls its methods (provided by user via inheritance) according to <b>tree.data</b>.</p> <p>Unlike <b>Transformer</b> and <b>Visitor</b>, the Interpreter doesn't automatically visit its sub-branches. The user has to explicitly call <b>visit</b>, <b>visit_children</b>, or use the <b>@visit_children_decor</b>. This allows the user to implement branching and loops.</p> </dd>
</dl><dl> 
<dt><b>Example:</b></dt> 

</dl> 
<pre>class IncreaseSomeOfTheNumbers(Interpreter):
    def number(self, tree):
        tree.children[0] += 1
    def skip(self, tree):
        # skip this subtree. don't change any number node inside it.
        pass
    IncreaseSomeOfTheNumbers().visit(parse_tree)
</pre>
<h3>Transformer</h3> <dl> 
<dt><b>class lark.visitors.Transformer(visit_tokens: bool = True)</b></dt> 
<dd>Transformers work bottom-up (or depth-first), starting with visiting the leaves and working their way up until ending at the root of the tree. <p>For each node visited, the transformer will call the appropriate method (callbacks), according to the node's <b>data</b>, and use the returned value to replace the node, thereby creating a new tree structure.</p> <p>Transformers can be used to implement map &amp; reduce patterns. Because nodes are reduced from leaf to root, at any point the callbacks may assume the children have already been transformed (if applicable).</p> <p>If the transformer cannot find a method with the right name, it will instead call <b>__default__</b>, which by default creates a copy of the node.</p> <p>To discard a node, return Discard (<b>lark.visitors.Discard</b>).</p> <p><b>Transformer</b> can do anything <b>Visitor</b> can do, but because it reconstructs the tree, it is slightly less efficient.</p> <p>A transformer without methods essentially performs a non-memoized partial deepcopy.</p> <p>All these classes implement the transformer interface:</p> </dd>
</dl> <ul> <li><b>Transformer</b> - Recursively transforms the tree. This is the one you probably want.</li> <li><b>Transformer_InPlace</b> - Non-recursive. Changes the tree in-place instead of returning new instances</li> <li><b>Transformer_InPlaceRecursive</b> - Recursive. Changes the tree in-place instead of returning new instances</li>
</ul>

<dl> 
<dt><b>Parameters</b></dt> 
<dd><b>visit_tokens</b> (<i>bool</i><i>, </i><i>optional</i>) -- Should the transformer visit tokens in addition to rules. Setting this to <b>False</b> is slightly faster. Defaults to <b>True</b>. (For processing ignored tokens, use the <b>lexer_callbacks</b> options)</dd>
</dl>

<dl> 
<dt><b>transform(tree: Tree[_Leaf_T]) -&gt; _Return_T</b></dt> 
<dd>Transform the given tree, and return the final result</dd>
</dl>

<dl> 
<dt><b>__mul__(other: Transformer | TransformerChain[_Leaf_U, _Return_V]) -&gt; TransformerChain[_Leaf_T, _Return_V]</b></dt> 
<dd>Chain two transformers together, returning a new transformer.</dd>
</dl>

<dl> 
<dt><b>__default__(data, children, meta)</b></dt> 
<dd>Default function that is called if there is no attribute matching <b>data</b> <p>Can be overridden. Defaults to creating a new copy of the tree node (i.e. <b>return Tree(data, children, meta)</b>)</p> </dd>
</dl>

<dl> 
<dt><b>__default_token__(token)</b></dt> 
<dd>Default function that is called if there is no attribute matching <b>token.type</b> <p>Can be overridden. Defaults to returning the token as-is.</p> </dd>
</dl>
<dl> 
<dt><b>Example:</b></dt> 

</dl> 
<pre>from lark import Tree, Transformer
class EvalExpressions(Transformer):
    def expr(self, args):
            return eval(args[0])
t = Tree('a', [Tree('expr', ['1+2'])])
print(EvalExpressions().transform( t ))
# Prints: Tree(a, [3])
</pre>
<dl> 
<dt><b>Example:</b></dt> 

</dl> 
<pre>class T(Transformer):
    INT = int
    NUMBER = float
    def NAME(self, name):
        return lookup_dict.get(name, name)
T(visit_tokens=True).transform(tree)
</pre>
<dl> 
<dt><b>class lark.visitors.Transformer_NonRecursive(visit_tokens: bool = True)</b></dt> 
<dd>Same as Transformer but non-recursive. <p>Like Transformer, it doesn't change the original tree.</p> <p>Useful for huge trees.</p> </dd>
</dl><dl> 
<dt><b>class lark.visitors.Transformer_InPlace(visit_tokens: bool = True)</b></dt> 
<dd>Same as Transformer, but non-recursive, and changes the tree in-place instead of returning new instances <p>Useful for huge trees. Conservative in memory.</p> </dd>
</dl><dl> 
<dt><b>class lark.visitors.Transformer_InPlaceRecursive(visit_tokens: bool = True)</b></dt> 
<dd>Same as Transformer, recursive, but changes the tree in-place instead of returning new instances</dd>
</dl><h3>v_args</h3> <dl> 
<dt><b>lark.visitors.v_args(inline: bool = False, meta: bool = False, tree: bool = False, wrapper: Callable | None = None) -&gt; Callable[[Callable[[...], _Return_T] | type], Callable[[...], _Return_T] | type]</b></dt> 
<dd>A convenience decorator factory for modifying the behavior of user-supplied callback methods of <b>Transformer</b> classes. <p>By default, transformer callback methods accept one argument - a list of the node's children.</p> <p><b>v_args</b> can modify this behavior. When used on a <b>Transformer</b> class definition, it applies to all the callback methods inside it.</p> <p><b>v_args</b> can be applied to a single method, or to an entire class. When applied to both, the options given to the method take precedence.</p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>inline</b> (<i>bool</i><i>, </i><i>optional</i>) -- Children are provided as <b>*args</b> instead of a list argument (not recommended for very long lists).</li> <li><b>meta</b> (<i>bool</i><i>, </i><i>optional</i>) -- Provides two arguments: <b>meta</b> and <b>children</b> (instead of just the latter); <b>meta</b> isn't available for transformers supplied to Lark using the <b>transformer</b> parameter (aka internal transformers).</li> <li><b>tree</b> (<i>bool</i><i>, </i><i>optional</i>) -- Provides the entire tree as the argument, instead of the children.</li> <li><b>wrapper</b> (<i>function</i><i>, </i><i>optional</i>) -- Provide a function to decorate all methods.</li>
</ul>
<p>Example</p> 
<pre>@v_args(inline=True)
class SolveArith(Transformer):
    def add(self, left, right):
        return left + right
    @v_args(meta=True)
    def mul(self, meta, children):
        logger.info(f'mul at line {meta.line}')
        left, right = children
        return left * right
class ReverseNotation(Transformer_InPlace):
    @v_args(tree=True)
    def tree_node(self, tree):
        tree.children = tree.children[::-1]
</pre>
<h3>merge_transformers</h3> <dl> 
<dt><b>lark.visitors.merge_transformers(base_transformer=None, **transformers_to_merge)</b></dt> 
<dd>Merge a collection of transformers into the base_transformer, each into its own 'namespace'. <p>When called, it will collect the methods from each transformer, and assign them to base_transformer, with their name prefixed with the given keyword, as <b>prefix__methodname</b>.</p> <p>This function is especially useful for processing grammars that import other grammars, thereby creating some of their rules in a 'namespace'. (i.e with a consistent name prefix). In this case, the key for the transformer should match the name of the imported grammar.</p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>base_transformer</b> (<i>Transformer</i><i>, </i><i>optional</i>) -- The transformer that all other transformers will be added to.</li> <li><b>**transformers_to_merge</b> -- Keyword arguments, in the form of <b>name_prefix = transformer</b>.</li>
</ul>
<dl> 
<dt><b>Raises</b></dt> 
<dd><b>AttributeError</b> -- In case of a name collision in the merged methods</dd>
</dl>
<p>Example</p> 
<pre>class TBase(Transformer):
    def start(self, children):
        return children[0] + 'bar'
class TImportedGrammar(Transformer):
    def foo(self, children):
        return &quot;foo&quot;
composed_transformer = merge_transformers(TBase(), imported=TImportedGrammar())
t = Tree('start', [ Tree('imported__foo', []) ])
assert composed_transformer.transform(t) == 'foobar'
</pre>
<h3>Discard</h3>
<p><b>Discard</b> is the singleton instance of <b>_DiscardType</b>.</p> <dl> 
<dt><b>class lark.visitors._DiscardType</b></dt> 
<dd>When the Discard value is returned from a transformer callback, that node is discarded and won't appear in the parent. <p><b>Note:</b></p> </dd>
</dl> <p>This feature is disabled when the transformer is provided to Lark using the <b>transformer</b> keyword (aka Tree-less LALR mode).</p><p>Example</p> 
<pre>class T(Transformer):
    def ignore_tree(self, children):
        return Discard
    def IGNORE_TOKEN(self, token):
        return Discard
</pre>
<h3>VisitError</h3> <dl> 
<dt><b>class lark.exceptions.VisitError(rule, obj, orig_exc)</b></dt> 
<dd>VisitError is raised when visitors are interrupted by an exception <p>It provides the following attributes for inspection:</p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>rule</b> -- the name of the visit rule that failed</li> <li><b>obj</b> -- the tree-node or token that was being processed</li> <li><b>orig_exc</b> -- the exception that cause it to fail</li>
</ul>
<p>Note: These parameters are available as attributes</p><h2>WORKING WITH THE SPPF</h2>
<p>When parsing with Earley, Lark provides the <b>ambiguity='forest'</b> option to obtain the shared packed parse forest (SPPF) produced by the parser as an alternative to it being automatically converted to a tree.</p>
<p>Lark provides a few tools to facilitate working with the SPPF. Here are some things to consider when deciding whether or not to use the SPPF.</p>
<p><b>Pros</b></p> <ul> <li>Efficient storage of highly ambiguous parses</li> <li>Precise handling of ambiguities</li> <li>Custom rule prioritizers</li> <li>Ability to handle infinite ambiguities</li> <li>Directly transform forest -&gt; object instead of forest -&gt; tree -&gt; object</li>
</ul><p><b>Cons</b></p> <ul> <li>More complex than working with a tree</li> <li>SPPF may contain nodes corresponding to rules generated internally</li> <li>Loss of Lark grammar features:</li>
</ul> <ul> <li>Rules starting with '_' are not inlined in the SPPF</li> <li>Rules starting with '?' are never inlined in the SPPF</li> <li>All tokens will appear in the SPPF</li>
</ul>
<h3>SymbolNode</h3> <dl> 
<dt><b>class lark.parsers.earley_forest.SymbolNode(s, start, end)</b></dt> 
<dd>A Symbol Node represents a symbol (or Intermediate LR0). <p>Symbol nodes are keyed by the symbol (s). For intermediate nodes s will be an LR0, stored as a tuple of (rule, ptr). For completed symbol nodes, s will be a string representing the non-terminal origin (i.e. the left hand side of the rule).</p> <p>The children of a Symbol or Intermediate Node will always be Packed Nodes; with each Packed Node child representing a single derivation of a production.</p> <p>Hence a Symbol Node with a single child is unambiguous.</p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>s</b> -- A Symbol, or a tuple of (rule, ptr) for an intermediate node.</li> <li><b>start</b> -- For dynamic lexers, the index of the start of the substring matched by this symbol (inclusive).</li> <li><b>end</b> -- For dynamic lexers, the index of the end of the substring matched by this symbol (exclusive).</li>
</ul>

<dl> 
<dt><b>Properties:</b></dt> 
<dd>is_intermediate: True if this node is an intermediate node. priority: The priority of the node's symbol.</dd>
</dl>

<dl> 
<dt><b>property is_ambiguous</b></dt> 
<dd>Returns True if this node is ambiguous.</dd>
</dl>

<dl> 
<dt><b>property children</b></dt> 
<dd>Returns a list of this node's children sorted from greatest to least priority.</dd>
</dl>
<h3>PackedNode</h3> <dl> 
<dt><b>class lark.parsers.earley_forest.PackedNode(parent, s, rule, start, left, right)</b></dt> 
<dd>A Packed Node represents a single derivation in a symbol node.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>rule</b> -- The rule associated with this node.</li> <li><b>parent</b> -- The parent of this node.</li> <li><b>left</b> -- The left child of this node. <b>None</b> if one does not exist.</li> <li><b>right</b> -- The right child of this node. <b>None</b> if one does not exist.</li> <li><b>priority</b> -- The priority of this node.</li>
</ul>

<dl> 
<dt><b>property children</b></dt> 
<dd>Returns a list of this node's children.</dd>
</dl>
<h3>ForestVisitor</h3> <dl> 
<dt><b>class lark.parsers.earley_forest.ForestVisitor(single_visit=False)</b></dt> 
<dd>An abstract base class for building forest visitors. <p>This class performs a controllable depth-first walk of an SPPF. The visitor will not enter cycles and will backtrack if one is encountered. Subclasses are notified of cycles through the <b>on_cycle</b> method.</p> <p>Behavior for visit events is defined by overriding the <b>visit*node*</b> functions.</p> <p>The walk is controlled by the return values of the <b>visit*node_in</b> methods. Returning a node(s) will schedule them to be visited. The visitor will begin to backtrack if no nodes are returned.</p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>single_visit</b> -- If <b>True</b>, non-Token nodes will only be visited once.</dd>
</dl>

<dl> 
<dt><b>visit_token_node(node)</b></dt> 
<dd>Called when a <b>Token</b> is visited. <b>Token</b> nodes are always leaves.</dd>
</dl>

<dl> 
<dt><b>visit_symbol_node_in(node)</b></dt> 
<dd>Called when a symbol node is visited. Nodes that are returned will be scheduled to be visited. If <b>visit_intermediate_node_in</b> is not implemented, this function will be called for intermediate nodes as well.</dd>
</dl>

<dl> 
<dt><b>visit_symbol_node_out(node)</b></dt> 
<dd>Called after all nodes returned from a corresponding <b>visit_symbol_node_in</b> call have been visited. If <b>visit_intermediate_node_out</b> is not implemented, this function will be called for intermediate nodes as well.</dd>
</dl>

<dl> 
<dt><b>visit_packed_node_in(node)</b></dt> 
<dd>Called when a packed node is visited. Nodes that are returned will be scheduled to be visited.</dd>
</dl>

<dl> 
<dt><b>visit_packed_node_out(node)</b></dt> 
<dd>Called after all nodes returned from a corresponding <b>visit_packed_node_in</b> call have been visited.</dd>
</dl>

<dl> 
<dt><b>on_cycle(node, path)</b></dt> 
<dd>Called when a cycle is encountered.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>node</b> -- The node that causes a cycle.</li> <li><b>path</b> -- The list of nodes being visited: nodes that have been entered but not exited. The first element is the root in a forest visit, and the last element is the node visited most recently. <b>path</b> should be treated as read-only.</li>
</ul>

<dl> 
<dt><b>get_cycle_in_path(node, path)</b></dt> 
<dd>A utility function for use in <b>on_cycle</b> to obtain a slice of <b>path</b> that only contains the nodes that make up the cycle.</dd>
</dl>
<h3>ForestTransformer</h3> <dl> 
<dt><b>class lark.parsers.earley_forest.ForestTransformer</b></dt> 
<dd>The base class for a bottom-up forest transformation. Most users will want to use <b>TreeForestTransformer</b> instead as it has a friendlier interface and covers most use cases. <p>Transformations are applied via inheritance and overriding of the <b>transform*node</b> methods.</p> <p><b>transform_token_node</b> receives a <b>Token</b> as an argument. All other methods receive the node that is being transformed and a list of the results of the transformations of that node's children. The return value of these methods are the resulting transformations.</p> <p>If <b>Discard</b> is raised in a node's transformation, no data from that node will be passed to its parent's transformation.</p> </dd>
</dl> <dl> 
<dt><b>transform(root)</b></dt> 
<dd>Perform a transformation on an SPPF.</dd>
</dl>

<dl> 
<dt><b>transform_symbol_node(node, data)</b></dt> 
<dd>Transform a symbol node.</dd>
</dl>

<dl> 
<dt><b>transform_intermediate_node(node, data)</b></dt> 
<dd>Transform an intermediate node.</dd>
</dl>

<dl> 
<dt><b>transform_packed_node(node, data)</b></dt> 
<dd>Transform a packed node.</dd>
</dl>

<dl> 
<dt><b>transform_token_node(node)</b></dt> 
<dd>Transform a <b>Token</b>.</dd>
</dl>
<h3>TreeForestTransformer</h3> <dl> 
<dt><b>class lark.parsers.earley_forest.TreeForestTransformer(tree_class=&lt;class 'lark.tree.Tree'&gt;, prioritizer=&lt;lark.parsers.earley_forest.ForestSumVisitor object&gt;, resolve_ambiguity=True, use_cache=False)</b></dt> 
<dd>A <b>ForestTransformer</b> with a tree <b>Transformer</b>-like interface. By default, it will construct a tree. <p>Methods provided via inheritance are called based on the rule/symbol names of nodes in the forest.</p> <p>Methods that act on rules will receive a list of the results of the transformations of the rule's children. By default, trees and tokens.</p> <p>Methods that act on tokens will receive a token.</p> <p>Alternatively, methods that act on rules may be annotated with <b>handles_ambiguity</b>. In this case, the function will receive a list of all the transformations of all the derivations of the rule. By default, a list of trees where each tree.data is equal to the rule name or one of its aliases.</p> <p>Non-tree transformations are made possible by override of <b>__default__</b>, <b>__default_token__</b>, and <b>__default_ambig__</b>.</p> <p><b>Note:</b></p> </dd>
</dl> <p>Tree shaping features such as inlined rules and token filtering are not built into the transformation. Positions are also not propagated.</p>
<dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>tree_class</b> -- The tree class to use for construction</li> <li><b>prioritizer</b> -- A <b>ForestVisitor</b> that manipulates the priorities of nodes in the SPPF.</li> <li><b>resolve_ambiguity</b> -- If True, ambiguities will be resolved based on priorities.</li> <li><b>use_cache</b> (<i>bool</i>) -- If True, caches the results of some transformations, potentially improving performance when <b>resolve_ambiguity==False</b>. Only use if you know what you are doing: i.e. All transformation functions are pure and referentially transparent.</li>
</ul>

<dl> 
<dt><b>__default__(name, data)</b></dt> 
<dd>Default operation on tree (for override). <p>Returns a tree with name with data as children.</p> </dd>
</dl>

<dl> 
<dt><b>__default_ambig__(name, data)</b></dt> 
<dd>Default operation on ambiguous rule (for override). <p>Wraps data in an '_ambig_' node if it contains more than one element.</p> </dd>
</dl>

<dl> 
<dt><b>__default_token__(node)</b></dt> 
<dd>Default operation on <b>Token</b> (for override). <p>Returns <b>node</b>.</p> </dd>
</dl>
<h3>handles_ambiguity</h3> <dl> 
<dt><b>lark.parsers.earley_forest.handles_ambiguity(func)</b></dt> 
<dd>Decorator for methods of subclasses of <b>TreeForestTransformer</b>. Denotes that the method should receive a list of transformed derivations.</dd>
</dl><h2>TOOLS (STAND-ALONE, NEARLEY)</h2> <h3>Stand-alone parser</h3>
<p>Lark can generate a stand-alone LALR(1) parser from a grammar.</p>
<p>The resulting module provides the same interface as Lark, but with a fixed grammar, and reduced functionality.</p>
<p>Run using:</p> 
<pre>python -m lark.tools.standalone
</pre>
<p>For a play-by-play, read the tutorial &lt;http://blog.erezsh.com/create-a-stand-alone-lalr1-parser-in-python/&gt;</p> <h3>Importing grammars from Nearley.js</h3>
<p>Lark comes with a tool to convert grammars from Nearley &lt;https://github.com/Hardmath123/nearley&gt;, a popular Earley library for Javascript. It uses Js2Py &lt;https://github.com/PiotrDabkowski/Js2Py&gt; to convert and run the Javascript postprocessing code segments.</p> <h3>Requirements</h3> <dl> 
<dt>•</dt> 
<dd>Install Lark with the <b>nearley</b> component:</dd>
</dl>
<pre>pip install lark[nearley]
</pre>
<dl> 
<dt>•</dt> 
<dd>Acquire a copy of the Nearley codebase. This can be done using:</dd>
</dl>
<pre>git clone https://github.com/Hardmath123/nearley
</pre>
<h3>Usage</h3>
<p>The tool can be run using:</p> 
<pre>python -m lark.tools.nearley &lt;grammar.ne&gt; &lt;start_rule&gt; &lt;path_to_nearley_repo&gt;
</pre>
<p>Here's an example of how to import nearley's calculator example into Lark:</p> 
<pre>git clone https://github.com/Hardmath123/nearley
python -m lark.tools.nearley nearley/examples/calculator/arithmetic.ne main ./nearley &gt; ncalc.py
</pre>
<p>You can use the output as a regular python module:</p> 
<pre>&gt;&gt;&gt; import ncalc
&gt;&gt;&gt; ncalc.parse('sin(pi/4) ^ e')
0.38981434460254655
</pre>
<p>The Nearley converter also supports an experimental converter for newer JavaScript (ES6+), using the <b>--es6</b> flag:</p> 
<pre>git clone https://github.com/Hardmath123/nearley
python -m lark.tools.nearley nearley/examples/calculator/arithmetic.ne main nearley --es6 &gt; ncalc.py
</pre>
<h3>Notes</h3> <ul> <li>Lark currently cannot import templates from Nearley</li> <li>Lark currently cannot export grammars to Nearley</li>
</ul><p>These might get added in the future, if enough users ask for them.</p>
<p>Lark is a modern parsing library for Python. Lark can parse any context-free grammar.</p>
<p>Lark provides:</p> <ul> <li>Advanced grammar language, based on EBNF</li> <li>Three parsing algorithms to choose from: Earley, LALR(1) and CYK</li> <li>Automatic tree construction, inferred from your grammar</li> <li>Fast unicode lexer with regexp support, and automatic line-counting</li>
</ul><h2>INSTALL LARK</h2> 
<pre>$ pip install lark
</pre>
<h2>SYNTAX HIGHLIGHTING</h2> <ul> <li>Sublime Text &amp; TextMate &lt;https://github.com/lark-parser/lark_syntax&gt;</li> <li>Visual Studio Code &lt;https://github.com/lark-parser/vscode-lark&gt; (Or install through the vscode plugin system)</li> <li>Intellij &amp; PyCharm &lt;https://github.com/lark-parser/intellij-syntax-highlighting&gt;</li> <li>Vim &lt;https://github.com/lark-parser/vim-lark-syntax&gt;</li> <li>Atom &lt;https://github.com/Alhadis/language-grammars&gt;</li>
</ul><h2>RESOURCES</h2> <ul> <li>Philosophy</li> <li>Features</li> <li>Examples &lt;https://github.com/lark-parser/lark/tree/master/examples&gt;</li> <li>Third-party examples &lt;https://github.com/ligurio/lark-grammars&gt;</li> <li>Online IDE &lt;https://lark-parser.org/ide&gt;</li> <li>Tutorials</li>
</ul> <ul> <li>How to write a DSL &lt;https://eshsoft.com/blog/write-dsl-in-python-with-lark&gt; - Implements a toy LOGO-like language with an interpreter</li> <li>JSON parser - Tutorial - Teaches you how to use Lark</li> <li>Unofficial</li>
</ul> <ul> <li>Program Synthesis is Possible &lt;https://www.cs.cornell.edu/~asampson/blog/minisynth.html&gt; - Creates a DSL for Z3</li> <li>Using Lark to Parse Text - Robin Reynolds-Haertle (PyCascades 2023) &lt;https://www.youtube.com/watch?v=CeOtqlh0UuQ&gt; (video presentation)</li>
</ul>
<dl> 
<dt>•</dt> 
<dd>Guides</dd>
</dl> <ul> <li>How To Use Lark - Guide</li> <li>How to develop Lark - Guide</li>
</ul>
<dl> 
<dt>•</dt> 
<dd>Reference</dd>
</dl> <ul> <li>Grammar Reference</li> <li>Tree Construction Reference</li> <li>Transformers &amp; Visitors</li> <li>Working with the SPPF</li> <li>API Reference</li> <li>Tools (Stand-alone, Nearley)</li> <li>Cheatsheet (PDF) &lt;_static/lark_cheatsheet.pdf&gt;</li>
</ul>
<dl> 
<dt>•</dt> 
<dd>Discussion</dd>
</dl> <ul> <li>Gitter &lt;https://gitter.im/lark-parser/Lobby&gt;</li> <li>Forum (Google Groups) &lt;https://groups.google.com/forum/#!forum/lark-parser&gt;</li>
</ul>
<h2>Author</h2>
<p>Erez Shinan</p> <h2>Copyright</h2>
<p>2020, Erez Shinan</p>
