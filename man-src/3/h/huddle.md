---
title: "huddle(3)"
name: "huddle"
section: "3"
letter: "h"
url: "/docs/linux/man/3-huddle/"
description: "huddle – Create and manipulate huddle object"
---

<p>huddle – Create and manipulate huddle object</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require huddle ?0.5?</p><p>huddle create key value ?key value ...?</p><p>huddle list ?value value ...?</p><p>huddle number number</p><p>huddle string string</p><p>huddle boolean expression to evaluate as true or false</p><p>huddle true</p><p>huddle false</p><p>huddle null</p><p>huddle get object key ?key ...?</p><p>huddle gets object key ?key ...?</p><p>huddle set objectVar key ?key ...? value</p><p>huddle remove object key ?key ...?</p><p>huddle combine object1 object2 ?object3 ...?</p><p>huddle equal object1 object2</p><p>huddle append objectVar key value ?key value ...?</p><p>huddle append objectVar value ?value ...?</p><p>huddle keys object</p><p>huddle llength object</p><p>huddle type object ?key key...?</p><p>huddle strip object</p><p>huddle jsondump object ?offset? ?newline? ?begin_offset?</p><p>huddle compile spec data</p><p>huddle isHuddle object</p><p>huddle checkHuddle object</p><p>huddle to_node object ?tag?</p><p>huddle wrap tag src</p><p>huddle call tag command args</p><p>huddle addType callback</p><p>callback command ?args?</p><p>setting</p><p>get_sub src key</p><p>strip src</p><p>set src key value</p><p>remove src key value</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>Huddle provides a generic Tcl-based serialization/intermediary format. Currently, each node is wrapped in a tag with simple type information.</p>
<p>When converting huddle-notation to other serialization formats like JSON or YAML this type information is used to select the proper notation. And when going from JSON/YAML/... to huddle their notation can be used to select the proper huddle type.</p>
<p>In that manner huddle can serve as a common intermediary format.</p> <pre>huddle-format: &gt;
  {HUDDLE {huddle-node}}
huddle-node: &gt;
  {tag content}
each content of tag means:
  s: (content is a) string
  L: list, each sub node is a huddle-node
  D: dict, each sub node is a huddle-node
confirmed:
  - JSON
  - YAML(generally, but cannot discribe YAML-tags)
limitation:
  - cannot discribe aliases from a node to other node.
</pre> <p>The <b>huddle</b> package returns data as a Tcl <b>dict</b>. Either the <b>dict</b> package or Tcl 8.5 is required for use.</p> <h2>COMMANDS</h2>
<dl> 
<dt><b>huddle create</b> <i>key</i> <i>value</i> ?<i>key value ...</i>?</dt> 
<dd>Create a huddle object as a dict. It can contain other huddle objects.</dd> 
<dt><b>huddle list</b> ?<i>value value ...</i>?</dt> 
<dd>Create a huddle object as a list. It can contain other huddle objects.</dd> 
<dt><b>huddle number</b> <i>number</i></dt> 
<dd>Create a huddle object as a number.</dd> 
<dt><b>huddle string</b> <i>string</i></dt> 
<dd>Create a huddle object as a string.</dd> 
<dt><b>huddle boolean</b> <i>expression to evaluate as true or false</i></dt> 
<dd>Create a huddle object as a boolean evaluating an expression as true or false-</dd> 
<dt><b>huddle true</b></dt> 
<dd>Create a huddle object as a boolean true.</dd> 
<dt><b>huddle false</b></dt> 
<dd>Create a huddle object as a boolean false.</dd> 
<dt><b>huddle null</b></dt> 
<dd>Create a huddle object as a null.</dd> 
<dt><b>huddle get</b> <i>object</i> <i>key</i> ?<i>key ...</i>?</dt> 
<dd>Almost the same as <b>dict get</b>. Get a sub-object from the huddle object. <i>key</i> can be used to huddle-list's index.</dd> 
<dt><b>huddle gets</b> <i>object</i> <i>key</i> ?<i>key ...</i>?</dt> 
<dd>Get a sub-object from the huddle object, stripped.</dd> 
<dt><b>huddle set</b> <i>objectVar</i> <i>key</i> ?<i>key ...</i>? <i>value</i></dt> 
<dd>Almost the same as <b>dict set</b>. Set a sub-object from the huddle object. <i>key</i> can be used to huddle-list's index.</dd> 
<dt><b>huddle remove</b> <i>object</i> <i>key</i> ?<i>key ...</i>?</dt> 
<dd>Almost the same as <b>dict remove</b>. Remove a sub-object from the huddle object. <i>key</i> can be used to huddle-list's index.</dd> 
<dt><b>huddle combine</b> <i>object1</i> <i>object2</i> ?<i>object3 ...</i>?</dt> 
<dd>Merging huddle objects given.</dd>
</dl> <pre>% set aa [huddle create a b c d]
HUDDLE {D {a {s b} c {s d}}}
% set bb [huddle create a k l m]
HUDDLE {D {a {s k} l {s m}}}
% huddle combine $aa $bb
HUDDLE {D {a {s k} c {s d} l {s m}}}
</pre> <dl> 
<dt><b>huddle equal</b> <i>object1</i> <i>object2</i></dt> 
<dd>Comparing two huddle objects recursively. When to equal, returns 1, otherwise 0.</dd>
</dl> <pre>% set aa [huddle create a b c d]
HUDDLE {D {a {s b} c {s d}}}
% set bb [huddle create c d a b]
HUDDLE {D {c {s d} a {s b}}}
% huddle equal $aa $bb
1
</pre> <dl> 
<dt><b>huddle append</b> <i>objectVar</i> <i>key</i> <i>value</i> ?<i>key value ...</i>?</dt> 
 
<dt><b>huddle append</b> <i>objectVar</i> <i>value</i> ?<i>value ...</i>?</dt> 
<dd>Appending child elements. When for dicts, giving key/value. When for lists, giving values.</dd>
</dl> <pre>% set aa [huddle create a b c d]
HUDDLE {D {a {s b} c {s d}}}
% huddle append aa a k l m
HUDDLE {D {a {s k} c {s d} l {s m}}}
% set bb [huddle list i j k l]
HUDDLE {L {{s i} {s j} {s k} {s l}}}
% huddle append bb g h i
HUDDLE {L {{s i} {s j} {s k} {s l} {s g} {s h} {s i}}}
</pre> <dl> 
<dt><b>huddle keys</b> <i>object</i></dt> 
<dd>The same as <b>dict keys</b>.</dd> 
<dt><b>huddle llength</b> <i>object</i></dt> 
<dd>The same as <b>llength</b>.</dd> 
<dt><b>huddle type</b> <i>object</i> ?<i>key key...</i>?</dt> 
<dd>Return the element type of specified by keys. if ?key? is not given, returns the type of root node.  </dd>
</dl> <dl> 
<dt><b></b><b>string</b></dt> 
<dd>the node is a tcl's string.</dd> 
<dt><b></b><b>dict</b></dt> 
<dd>the node is a dict.</dd> 
<dt><b></b><b>list</b></dt> 
<dd>the node is a list.</dd> 
<dt><b></b><b>number</b></dt> 
<dd>the node is a number.</dd> 
<dt><b></b><b>boolean</b></dt> 
<dd>the node is a boolean.</dd> 
<dt><b></b><b>null</b></dt> 
<dd>the node is a null.</dd>
</dl> <pre>% huddle type {HUDDLE {s str}}
string
% huddle type {HUDDLE {L {{s a} {s b} {s c}}}}
list
% huddle type {HUDDLE {D {aa {s b} cc {s d}}}} cc
string
</pre> <dl> 
<dt><b>huddle strip</b> <i>object</i></dt> 
<dd>Stripped all tags. Converted to normal Tcl's list/dict.</dd> 
<dt><b>huddle jsondump</b> <i>object</i> ?<i>offset</i>? ?<i>newline</i>? ?<i>begin_offset</i>?</dt> 
<dd>dump a json-stream from the huddle-object.  </dd>
</dl> <dl> 
<dt><b></b><b>offset</b> &quot;&quot;</dt> 
<dd>begin offset as spaces &quot; &quot;.</dd>
</dl> <pre># normal output has some indents. some strings are escaped.
% huddle jsondump {HUDDLE {L {{L {{s i} {s baa} {s \\k} {L {{s 1.0} {s true} {s /g} {s h}}} {L {{s g}}}}} {s t}}}}
[
  [
    &quot;i&quot;,
    &quot;baa&quot;,
    &quot;\\k&quot;,
    [
      1.0,
      true,
      &quot;\/g&quot;,
      &quot;h&quot;
    ],
    [&quot;g&quot;]
  ],
  &quot;t&quot;
]
# stripped output
% huddle jsondump {HUDDLE {D {dd {D {bb {D {a {s baa} c {s {d
a}}}} cc {D {g {s h}}}}} ee {D {i {s j} k {s 1} j {s { m\a}}}}}}} &quot;&quot; &quot;&quot;
{&quot;dd&quot;: {&quot;bb&quot;: {&quot;a&quot;: &quot;baa&quot;,&quot;c&quot;: &quot;d\na&quot;},&quot;cc&quot;: {&quot;g&quot;: &quot;h&quot;}},&quot;ee&quot;: {&quot;i&quot;: &quot;j&quot;,&quot;k&quot;: 1,&quot;j&quot;: &quot; m\\a&quot;}}
</pre> <dl> 
<dt><b>huddle compile</b> <i>spec</i> <i>data</i></dt> 
<dd>construct a huddle object from plain old tcl values. <i>spec</i> is defined as follows:</dd>
</dl> <dl> 
<dt><b>string</b></dt> 
<dd>data is simply a string</dd> 
<dt><b>list</b></dt> 
<dd>data is a tcl list of strings</dd> 
<dt><b>dict</b></dt> 
<dd>data is a tcl dict of strings</dd> 
<dt>list list</dt> 
<dd>data is a tcl list of lists</dd> 
<dt>list dict</dt> 
<dd>data is a tcl list of dicts</dd> 
<dt>dict xx list</dt> 
<dd>data is a tcl dict where the value of key xx is a tcl list</dd> 
<dt>dict * list</dt> 
<dd>data is a tcl dict of lists <i>data</i> is plain old tcl values</dd>
</dl> <pre>% huddle compile {dict * list} {a {1 2 3} b {4 5}}
HUDDLE {D {a {L {{s 1} {s 2} {s 3}}} b {L {{s 4} {s 5}}}}}
% huddle compile {dict * {list {dict d list}}} {a {{c 1} {d {2 2 2} e 3}} b {{f 4 g 5}}}
HUDDLE {D {a {L {{D {c {s 1}}} {D {d {L {{s 2} {s 2} {s 2}}} e {s 3}}}}} b {L {{D {f {s 4} g {s 5}}}}}}}
</pre> <dl> 
<dt><b>huddle isHuddle</b> <i>object</i></dt> 
<dd>if <i>object</i> is a huddle, returns 1. the other, returns 0.</dd> 
<dt><b>huddle checkHuddle</b> <i>object</i></dt> 
<dd>if <i>object</i> is not a huddle, rises an error.</dd> 
<dt><b>huddle to_node</b> <i>object</i> ?<i>tag</i>?</dt> 
<dd>for type-callbacks. <p>if <i>object</i> is a huddle, returns root-node. the other, returns <b>[list s $object]</b>.</p> </dd>
</dl> <pre>% huddle to_node str
s str
% huddle to_node str !!str
!!str str
% huddle to_node {HUDDLE {s str}}
s str
% huddle to_node {HUDDLE {l {a b c}}}
l {a b c}
</pre> <dl> 
<dt><b>huddle wrap</b> <i>tag</i> <i>src</i></dt> 
<dd>for type-callbacks. <p>Create a huddle object from <i>src</i> with specified <i>tag</i>.</p> </dd>
</dl> <pre>% huddle wrap &quot;&quot; str
HUDDLE str
% huddle wrap s str
HUDDLE {s str}
</pre> <dl> 
<dt><b>huddle call</b> <i>tag</i> <i>command</i> <i>args</i></dt> 
<dd>for type-callbacks. <p>devolving <i>command</i> to default <i>tag</i>-callback</p> </dd> 
<dt><b>huddle addType</b> <i>callback</i></dt> 
<dd>add a user-specified-type/tag to the huddle library. To see &quot;Additional Type&quot;.  </dd>
</dl> <dl> 
<dt><b>callback</b></dt> 
<dd>callback function name for additional type.</dd>
</dl> <h2>TYPE CALLBACK</h2>
<p>The definition of callback for user-type.</p>
<dl> 
<dt><b>callback</b> <i>command</i> ?<i>args</i>?</dt> 

</dl> <dl> 
<dt><b>command</b></dt> 
<dd>huddle subcomand which is needed to reply by the callback.</dd> 
<dt><b>args</b></dt> 
<dd>arguments of subcommand. The number of list of arguments is different for each subcommand.</dd>
</dl> <p>The callback procedure shuould reply the following subcommands.</p>
<dl> 
<dt><b>setting</b></dt> 
<dd>only returns a fixed dict of the type infomation for setting the user-tag.</dd>
</dl> <dl> 
<dt><b>type</b> typename</dt> 
<dd>typename of the type</dd> 
<dt><b>method</b> {method1 method2 method3 ...}</dt> 
<dd>method list as huddle subcommand. Then, you can call <b>[huddle method1 ...]</b></dd> 
<dt><b>tag</b> {tag1 child/parent tag2 child/parent ...}</dt> 
<dd>tag list for huddle-node as a dict. if the type has child-nodes, use &quot;parent&quot;, otherwise use &quot;child&quot;.</dd>
</dl> <dl> 
<dt><b>get_sub</b> <i>src</i> <i>key</i></dt> 
<dd>returns a sub node specified by <i>key</i>.</dd>
</dl> <dl> 
<dt><b>src</b></dt> 
<dd>a node content in huddle object.</dd>
</dl> <dl> 
<dt><b>strip</b> <i>src</i></dt> 
<dd>returns stripped node contents. if the type has child nodes, every node must be stripped.</dd> 
<dt><b>set</b> <i>src</i> <i>key</i> <i>value</i></dt> 
<dd>sets a sub-node from the tagged-content, and returns self.</dd> 
<dt><b>remove</b> <i>src</i> <i>key</i> <i>value</i></dt> 
<dd>removes a sub-node from the tagged-content, and returns self.</dd>
</dl>
<p><b>strip</b> must be defined at all types. <b>get_sub</b> must be defined at container types. <b>set/remove</b> shuould be defined, if you call them.</p> <pre># callback sample for my-dict
proc my_dict_setting {command args} {
    switch -- $command {
        setting { ; # type definition
            return {
                type dict
                method {create keys}
                tag {d child D parent}
                constructor create
                str s
            }
            # type:   the type-name
            # method: add methods to huddle's subcommand.
            #          &quot;get_sub/strip/set/remove/equal/append&quot; called by huddle module.
            #          &quot;strip&quot; must be defined at all types.
            #          &quot;get_sub&quot; must be defined at container types.
            #          &quot;set/remove/equal/append&quot; shuould be defined, if you call them.
            # tag:    tag definition(&quot;child/parent&quot; word is maybe obsoleted)
        }
        get_sub { ; # get a sub-node specified by &quot;key&quot; from the tagged-content
            foreach {src key} $args break
            return [dict get $src $key]
        }
        strip { ; # strip from the tagged-content
            foreach {src nop} $args break
            foreach {key val} $src {
                lappend result $key [huddle strip $val]
            }
            return $result
        }
        set { ; # set a sub-node from the tagged-content
            foreach {src key value} $args break
            dict set src $key $value
            return $src
        }
        remove { ; # remove a sub-node from the tagged-content
            foreach {src key value} $args break
            return [dict remove $src $key]
        }
        equal { ; # check equal for each node
            foreach {src1 src2} $args break
            if {[llength $src1] != [llength $src2]} {return 0}
            foreach {key1 val1} $src1 {
                if {![dict exists $src2 $key1]} {return 0}
                if {![huddle _equal_subs $val1 [dict get $src2 $key1]]} {return 0}
            }
            return 1
        }
        append { ; # append nodes
            foreach {str src list} $args break
            if {[llength $list] % 2} {error {wrong # args: should be &quot;huddle append objvar ?key value ...?&quot;}}
            set resultL $src
            foreach {key value} $list {
                if {$str ne &quot;&quot;} {
                    lappend resultL $key [huddle to_node $value $str]
                } else {
                    lappend resultL $key $value
                }
            }
            return [eval dict create $resultL]
        }
        create { ; # $args: all arguments after &quot;huddle create&quot;
            if {[llength $args] % 2} {error {wrong # args: should be &quot;huddle create ?key value ...?&quot;}}
            set resultL {}
            foreach {key value} $args {
                lappend resultL $key [huddle to_node $value]
            }
            return [huddle wrap D $resultL]
        }
        keys {
            foreach {src nop} $args break
            return [dict keys [lindex [lindex $src 1] 1]]
        }
        default {
            error &quot;$command is not callback for dict&quot;
        }
    }
}
</pre> <pre># inheritance sample from default dict-callback
proc ::yaml::_huddle_mapping {command args} {
    switch -- $command {
        setting { ; # type definition
            return {
                type dict
                method {mapping}
                tag {!!map parent}
                constructor mapping
                str !!str
            }
        }
        mapping { ; # $args: all arguments after &quot;huddle mapping&quot;
            if {[llength $args] % 2} {error {wrong # args: should be &quot;huddle mapping ?key value ...?&quot;}}
            set resultL {}
            foreach {key value} $args {
                lappend resultL $key [huddle to_node $value !!str]
            }
            return [huddle wrap !!map $resultL]
        }
        default { ; # devolving to default dict-callback
            return [huddle call D $command $args]
        }
    }
}
</pre> <h2>HOW TO ADD TYPE</h2>
<p>You can add huddle-node types e.g. ::struct::tree. To do so, first, define a callback-procedure for additional tagged-type. The proc get argments as <i>command</i> and ?<i>args</i>?. It has some switch-sections.</p>
<p>And, addType subcommand will called.</p> <pre>huddle addType my_dict_setting
</pre> <h2>WORKING SAMPLE</h2> <pre># create as a dict
% set bb [huddle create a b c d]
HUDDLE {D {a {s b} c {s d}}}
# create as a list
% set cc [huddle list e f g h]
HUDDLE {L {{s e} {s f} {s g} {s h}}}
% set bbcc [huddle create bb $bb cc $cc]
HUDDLE {D {bb {D {a {s b} c {s d}}} cc {L {{s e} {s f} {s g} {s h}}}}}
% set folding [huddle list $bbcc p [huddle list q r] s]
HUDDLE {L {{D {bb {D {a {s b} c {s d}}} cc {L {{s e} {s f} {s g} {s h}}}}} {s p} {L {{s q} {s r}}} {s s}}}
# normal Tcl's notation
% huddle strip $folding
{bb {a b c d} cc {e f g h}} p {q r} s
# get a sub node
% huddle get $folding 0 bb
HUDDLE {D {a {s b} c {s d}}}
% huddle gets $folding 0 bb
a b c d
# overwrite a node
% huddle set folding 0 bb c kkk
HUDDLE {L {{D {bb {D {a {s b} c {s kkk}}} cc {L {{s e} {s f} {s g} {s h}}}}} {s p} {L {{s q} {s r}}} {s s}}}
# remove a node
% huddle remove $folding 2 1
HUDDLE {L {{D {bb {D {a {s b} c {s kkk}}} cc {L {{s e} {s f} {s g} {s h}}}}} {s p} {L {{s q}}} {s s}}}
% huddle strip $folding
{bb {a b c kkk} cc {e f g h}} p {q r} s
# dump as a JSON stream
% huddle jsondump $folding
[
  {
    &quot;bb&quot;: {
      &quot;a&quot;: &quot;b&quot;,
      &quot;c&quot;: &quot;kkk&quot;
    },
    &quot;cc&quot;: [
      &quot;e&quot;,
      &quot;f&quot;,
      &quot;g&quot;,
      &quot;h&quot;
    ]
  },
  &quot;p&quot;,
  [
    &quot;q&quot;,
    &quot;r&quot;
  ],
  &quot;s&quot;
]
</pre> <h2>LIMITATIONS</h2>
<p>now printing.</p> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>huddle</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>SEE ALSO</h2>
<p>yaml</p> <h2>KEYWORDS</h2>
<p>data exchange, exchange format, huddle, json, parsing, text processing, yaml</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2008-2011 KATO Kanryu &lt;kanryu6@users.sourceforge.net&gt;
Copyright (c) 2015 Miguel Martínez López &lt;aplicacionamedida@gmail.com&gt;
</pre>
