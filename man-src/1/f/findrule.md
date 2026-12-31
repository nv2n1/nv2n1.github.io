---

title: "findrule(1)"
name: "findrule"
section: "1"
letter: "f"
url: "/docs/linux/man/1-findrule/"
description: "findrule – command line wrapper to File::Find::Rule"
---

<p>findrule – command line wrapper to File::Find::Rule</p> <h2>USAGE</h2>
<pre>  findrule [path...] [expression]
</pre> <h2>DESCRIPTION</h2>
<p>&quot;findrule&quot; mostly borrows the interface from GNU <b><a href="/docs/linux/man/1-find/">find</a></b>(1) to provide a command-line interface onto the File::Find::Rule heirarchy of modules.</p>
<p>The syntax for expressions is the rule name, preceded by a dash, followed by an optional argument. If the argument is an opening parenthesis it is taken as a list of arguments, terminated by a closing parenthesis.</p>
<p>Some examples:</p>

<pre> find -file -name ( foo bar )
</pre>
<p>files named &quot;foo&quot; or &quot;bar&quot;, below the current directory.</p>

<pre> find -file -name foo -bar
</pre>
<p>files named &quot;foo&quot;, that have pubs (for this is what our ficticious &quot;bar&quot; clause specifies), below the current directory.</p>

<pre> find -file -name ( -bar )
</pre>
<p>files named &quot;-bar&quot;, below the current directory. In this case if we'd have omitted the parenthesis it would have parsed as a call to name with no arguments, followed by a call to -bar.</p> <h3>Supported switches</h3>
<p>I'm very slack. Please consult the File::Find::Rule manpage for now, and prepend - to the commands that you want.</p> <h3>Extra bonus switches</h3>
<p>findrule automatically loads all of your installed File::Find::Rule::* extension modules, so check the documentation to see what those would be.</p> <h2>AUTHOR</h2>
<p>Richard Clamp &lt;richardc@unixbeard.net&gt; from a suggestion by Tatsuhiko Miyagawa</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2002 Richard Clamp. All Rights Reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>File::Find::Rule</p>
