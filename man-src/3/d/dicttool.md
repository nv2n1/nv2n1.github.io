---
title: "dicttool(3)"
name: "dicttool"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dicttool/"
description: "dicttool – Dictionary Tools"
---

<p>dicttool – Dictionary Tools</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require dicttool ?1.2?</p><p>ladd varname args</p><p>ldelete varname args</p><p>dict getnull args</p><p>dict print dict</p><p>dict is_dict value</p><p>rmerge args</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>dicttool</b> package enhances the standard <i>dict</i> command with several new commands. In addition, the package also defines several &quot;creature comfort&quot; list commands as well. Each command checks to see if a command already exists of the same name before adding itself, just in case any of these slip into the core.</p>
<dl> 
<dt><b>ladd</b> <i>varname</i> <i>args</i></dt> 
<dd>This command will add a new instance of each element in <i>args</i> to <i>varname</i>, but only if that element is not already present.</dd> 
<dt><b>ldelete</b> <i>varname</i> <i>args</i></dt> 
<dd>This command will delete all instances of each element in <i>args</i> from <i>varname</i>.</dd> 
<dt><b>dict getnull</b> <i>args</i></dt> 
<dd>Operates like <b>dict get</b>, however if the key <i>args</i> does not exist, it returns an empty list instead of throwing an error.</dd> 
<dt><b>dict print</b> <i>dict</i></dt> 
<dd>This command will produce a string representation of <i>dict</i>, with each nested branch on a newline, and indented with two spaces for every level.</dd> 
<dt><b>dict is_dict</b> <i>value</i></dt> 
<dd>This command will return true if <i>value</i> can be interpreted as a dict. The command operates in such a way as to not force an existing dict representation to shimmer into another internal rep.</dd> 
<dt><b>rmerge</b> <i>args</i></dt> 
<dd>Return a dict which is the product of a recursive merge of all of the arguments. Unlike <b>dict merge</b>, this command descends into all of the levels of a dict. Dict keys which end in a : indicate a leaf, which will be interpreted as a literal value, and not descended into further.</dd>
</dl> <pre>set items [dict merge {
  option {color {default: green}}
} {
  option {fruit {default: mango}}
} {
  option {color {default: blue} fruit {widget: select values: {mango apple cherry grape}}}
}]
puts [dict print $items]
</pre> <dl> 
 
<dd>Prints the following result:</dd>
</dl> <pre>option {
  color {
    default: blue
  }
  fruit {
    widget: select
    values: {mango apple cherry grape}
  }
}
</pre> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>dict</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>dict</p> <h2>CATEGORY</h2>
<p>Utilities</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2017 Sean Woods &lt;yoda@etoyoc.com&gt;
</pre>
