---
title: "Template::Alloy::Velocity(3)"
name: "template-alloy-velocity"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-alloy-velocity/"
description: "Template::Alloy::Velocity – Velocity (VTL) role"
---

<p>Template::Alloy::Velocity – Velocity (VTL) role</p> <h2>DESCRIPTION</h2>
<p>The Template::Alloy::Velocity role provides the syntax and the interface for the Velocity Templating Language (VTL). It also brings many of the features from the various templating systems.</p>
<p>See the Template::Alloy documentation for configuration and other parameters.</p>
<p>The following documents have more information about the velocity language.</p>

<pre>    http://velocity.apache.org/engine/devel/vtl-reference-guide.html
    http://www.javaworld.com/javaworld/jw-12-2001/jw-1228-velocity.html?page=4
</pre> <h2>TODO</h2>
<p>Add language usage and samples.</p> <h2>ROLE METHODS</h2>
<dl> 
<dt>&quot;parse_tree_velocity&quot;</dt> 
<dd>Used bh the parse_tree method when SYNTAX is set to 'velocity'.</dd> 
<dt>&quot;merge&quot;</dt> 
<dd>Similar to process_simple, but with syntax set to velocity.</dd>
</dl> <h2>UNSUPPORTED VELOCITY SPEC</h2>
<ul> <li>The magic Java Velocity property lookups don't exist. You must use the actual method name, Alloy will not try to guess it for you. Java Velocity allows you to type $object.Attribute and Java Velocity will look for the Attribute, getAttribute, getattribute, isAttribute methods. In Perl Alloy, you can call $object.can('Attribute') to introspect the object.</li> <li>Escaping of variables is consistent. The Java Velocity spec is not. The velocity spec says that &quot;\\$email&quot; will return &quot;\\$email&quot; if email is not defined and it will return &quot;\foo&quot; if email is equal to &quot;foo&quot;. The slash behavior magically changes according to the spec. In Alloy the &quot;\\$email&quot; would be &quot;\$email&quot; if email is not defined.</li> <li>You can set items to null (undefined) in Alloy. According to the Java Velocity reference-guide you have to configure Velocity to do this. To get the other behavior, you would need to do &quot;#if($questionable)#set($foo=$questionable)#end&quot;. The default Velocity spec way provides no way for checking null return values.</li> <li>There currently isn't a &quot;literal&quot; directive. The VTL reference-guide doesn't mention #literal, but the user-guide does. In Alloy you can use the following:  <pre>    #get('#foreach($a in [1..3]) $a #end')
    </pre> <p>We will probably add the literal support - but it will still have to parse the document, so unless you are using compile_perl, you will parse literal sections multiple times.</p> </li> <li>There is no &quot;$velocityCount&quot; . Use &quot;$loop.count&quot; .</li> <li>In Alloy, excess whitespace outside of the directive matters. In the VTL user-guide it mentions that all excess whitespace is gobbled up. Alloy supports the TT chomp operators. These operators are placed just inside the open and close parenthesis of directives as in the following:  <pre>     #set(~ $a = 1 ~)
    </pre> </li> <li>In Alloy, division using &quot;/&quot; is always floating point. If you want integer division, use &quot;div&quot;. In Java Velocity, &quot;/&quot; division is integer only if both numbers are integers.</li> <li>Perl doesn't support negative ranges. However, arrays do have the reverse method.  <pre>     #foreach( $bar in [-2 .. 2].reverse ) $bar #end
    </pre> </li> <li>In Alloy arguments to macros are passed by value, not by name. This is easy to achieve with alloy - simply encase your arguments in single quotes and then eval the argument inside the macro. The velocity people claim this feature as a jealously guarded feature. My first template system &quot;WrapEx&quot; had the same feature. It happened as an accident. It represents lazy software architecture and is difficult to optimize.</li>
</ul> <h2>AUTHOR</h2>
<p>Paul Seamons &lt;paul@seamons.com&gt;</p> <h2>LICENSE</h2>
<p>This module may be distributed under the same terms as Perl itself.</p>
