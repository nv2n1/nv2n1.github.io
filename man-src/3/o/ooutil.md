---
title: "ooutil(3)"
name: "ooutil"
section: "3"
letter: "o"
url: "/docs/linux/man/3-ooutil/"
description: "oo::util – Utility commands for TclOO"
---

<p>oo::util – Utility commands for TclOO</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require TclOO</p><p>package require oo::util ?1.2.3?</p><p>mymethod method ?arg...?</p><p>classmethod name arguments body</p><p>classvariable ?arg...?</p><p>link method...</p><p>link {alias method}...</p><p>ooutil::singleton ?arg...?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides a convenience command for the easy specification of instance methods as callback commands, like timers, file events, Tk bindings, etc.</p> <h2>COMMANDS</h2>
<dl> 
<dt><b>mymethod</b> <i>method</i> ?<i>arg</i>...?</dt> 
<dd>This command is available within instance methods. It takes a method name and, possibly, arguments for the method and returns a command prefix which, when executed, will invoke the named method of the object we are in, with the provided arguments, and any others supplied at the time of actual invokation. <p>Note: The command is equivalent to and named after the command provided by the OO package <b>snit</b> for the same purpose.</p> </dd> 
<dt><b>classmethod</b> <i>name</i> <i>arguments</i> <i>body</i></dt> 
<dd>This command is available within class definitions. It takes a method name and, possibly, arguments for the method and creates a method on the class, available to a user of the class and of derived classes. <p>Note: The command is equivalent to the command <b>typemethod</b> provided by the OO package <b>snit</b> for the same purpose.</p> <p>Example</p> </dd>
</dl> <pre>oo::class create ActiveRecord {
    classmethod find args { puts &quot;[self] called with arguments: $args&quot; }
}
oo::class create Table {
    superclass ActiveRecord
}
puts [Table find foo bar]
# ======
# which will write
# ======
# ::Table called with arguments: foo bar
</pre> <dl> 
<dt><b>classvariable</b> ?<i>arg</i>...?</dt> 
<dd>This command is available within instance methods. It takes a series of variable names and makes them available in the method's scope. The originating scope for the variables is the class (instance) the object instance belongs to. In other words, the referenced variables are shared between all instances of their class. <p>Note: The command is roughly equivalent to the command <b>typevariable</b> provided by the OO package <b>snit</b> for the same purpose. The difference is that it cannot be used in the class definition itself.</p> <p>Example:</p> </dd>
</dl> <pre>% oo::class create Foo {
    method bar {z} {
        classvariable x y
        return [incr x $z],[incr y]
    }
}
::Foo
% Foo create a
::a
% Foo create b
::b
% a bar 2
2,1
% a bar 3
5,2
% b bar 7
12,3
% b bar -1
11,4
% a bar 0
11,5
</pre> <dl> 
<dt><b>link</b> <i>method</i>...</dt> 
 
<dt><b>link</b> {<i>alias</i> <i>method</i>}...</dt> 
<dd>This command is available within instance methods. It takes a list of method names and/or pairs of alias- and method-name and makes the named methods available to all instance methods without requiring the <b>my</b> command. <p>The alias name under which the method becomes available defaults to the method name, except where explicitly specified through an alias/method pair.</p> <p>Examples:</p> </dd>
</dl> <pre>    link foo
    # The method foo is now directly accessible as foo instead of my foo.
    link {bar foo}
    # The method foo is now directly accessible as bar.
    link a b c
    # The methods a, b, and c all become directly acessible under their
    # own names.
</pre> <dl> 
 
<dd>The main use of this command is expected to be in instance constructors, for convenience, or to set up some methods for use in a mini DSL.</dd>
</dl>
<dl> 
<dt><b>ooutil::singleton</b> ?<i>arg</i>...?</dt> 
<dd>This command is a meta-class, i.e. a variant of the builtin <b>oo::class</b> which ensures that it creates only a single instance of the classes defined with it. <p>Syntax and results are like for <b>oo::class</b>.</p> <p>Example:</p> </dd>
</dl> <pre>% oo::class create example {
   self mixin singleton
   method foo {} {self}
}
::example
% [example new] foo
::oo::Obj22
% [example new] foo
::oo::Obj22
</pre> <h2>AUTHORS</h2>
<p>Donal Fellows, Andreas Kupries</p> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>oo::util</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>SEE ALSO</h2>
<p>snit(3tcl)</p> <h2>KEYWORDS</h2>
<p>TclOO, callback, class methods, class variables, command prefix, currying, method reference, my method, singleton</p> <h2>CATEGORY</h2>
<p>Utility</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2011-2015 Andreas Kupries, BSD licensed
</pre>
