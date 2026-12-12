---

title: "antlr3-apiimplementations(3)"
name: "antlr3-apiimplementations"
section: "3"
letter: "a"
url: "/docs/linux/man/3-antlr3-apiimplementations/"
description: "API Implementation functions –"
---

<p> API Implementation functions &#8211; </p>
<p> API implementation functions are the default implementation of each of the methods in a particular typedef structure.</p>
<h3>Modules</h3>
<p> <code>pANTLR3_BASE_RECOGNIZER Base Recognizer Implementation</code> </p>
<p> <i>The base recognizer interface is implemented by all higher level recognizers such as </i><code>pANTLR3_PARSER</code> and provides methods common to all recognizers.<br/>
 <code>pANTLR3_RECOGNIZER_SHARED_STATE -- Recognizer Shared State Implementation</code> </p>
<p> <i>The recognizer shared state class does not have an implementation because it contains only data fields, documented at </i><code>ANTLR3_RECOGNIZER_SHARED_STATE</code>.<br/>
 <code>pANTLR3_BITSET -- Bitset Implementation</code> </p>
<p> <code>pANTLR3_TOKEN_FACTORY -- Token Factory Implementation</code> </p>
<p> <code>pANTLR3_COMMON_TOKEN -- Common Token Implementation</code> </p>
<p> <code>pANTLR3_EXCEPTION -- Exception Implementation</code> </p>
<p> <code>pANTLR3_HASH_BUCKET -- Hash Table Bucket Implementation</code> </p>
<p> <code>pANTLR3_HASH_ENTRY -- Hash Table Entry Implementation</code> </p>
<p> <code>pANTLR3_HASH_ENUM -- Hash Table Enumerator Implementation</code> </p>
<p> <code>pANTLR3_HASH_TABLE -- Hash Table Implementation</code> </p>
<p> <code>pANTLR3_LIST -- List Implementation</code> </p>
<p> <code>pANTLR3_VECTOR_FACTORY -- Vector Factory Implementation</code> </p>
<p> <code>pANTLR3_VECTOR -- Vector Implementation</code> </p>
<p> <code>pANTLR3_STACK -- Stack Implementation</code> </p>
<p> <code>pANTLR3_INPUT_STREAM -- Input Stream Implementation</code> </p>
<p> <code>pANTLR3_LEX_STATE -- Lexer State Implementation</code> </p>
<p> <code>pANTLR3_STRING_FACTORY -- String Factory Implementation</code> </p>
<p> <code>pANTLR3_STRING -- String Implementation</code> </p>
<p> <code>pANTLR3_TOKEN_SOURCE -- Token Source Implementation</code> </p>
<p> <code>pANTLR3_TOKEN_STREAM -- Token Stream Implementation</code> </p>
<p> <code>pANTLR3_COMMON_TOKEN_STREAM -- Common Token Implementation</code> </p>
<p> <code>pANTLR3_CYCLIC_DFA -- Cyclic DFA Implementation</code> </p>
<p> <code>pANTLR3_LEXER -- Lexer Implementation</code> </p>
<p> <code>pANTLR3_PARSER -- Parser Implementation</code> </p>
<p> <code>pANTLR3_BASE_TREE -- Base Tree Implementation</code> </p>
<p> <code>pANTLR3_COMMON_TREE -- Common Tree Implementation</code> </p>
<p> <code>pANTLR3_ARBORETUM -- Tree Factory Implementation</code> </p>
<p> <code>pANTLR3_PARSE_TREE -- Parse Tree Implementation</code> </p>
<p> <code>pANTLR3_TREE_NODE_STREAM -- Tree Node Stream Implementation</code> </p>
<p> <code>pANTLR3_COMMON_TREE_NODE_STREAM -- Common Tree Node Stream Implementation</code> </p>
<p> <code>pANTLR3_TREE_WALK_STATE -- Tree Walk State Implementation</code> </p>
<p> <code>pANTLR3_BASE_TREE_ADAPTOR -- Base Tree Adaptor Implementation</code> </p>
<p> <code>pANTLR3_COMMON_TREE_ADAPTOR -- Common Tree Adaptor Implementation</code> </p>
<p> <code>pANTLR3_TREE_PARSER -- Tree ParserImplementation</code> </p>
<p> <code>pANTLR3_INT_TRIE -- Trie Implementation</code> </p>
<p> <code>pANTLR3_REWRITE_RULE_ELEMENT_STREAM -- Token Rewrite Stream Implementation</code> </p>
<p> <code>pANTLR3_DEBUG_EVENT_LISTENER -- Debugger Implementation</code> </p>
<h2>Detailed Description</h2>
<p> API implementation functions are the default implementation of each of the methods in a particular typedef structure. </p>
<p> They are generally grouped together in the same source code file. For instance the default implementations of the methods contained by a <code>pANTLR3_BASE_RECOGNIZER</code> will be found in the file <code>antlr3baserecognizer.c</code> </p>
<p> A source file that provides the default implementations of functions will usually also supply the public (exported from the .DLL or code library) &#8216;constructor&#8217; functions that create and initialize the typedef structure that they implement. For instance, in the <code>antlr3baserecognizer.c</code> file, you will find the function <code>antlr3BaseRecognizerNew()</code></p>
<h2>Author</h2>
<p> Generated automatically by Doxygen for ANTLR3C from the source code. </p>
