---
title: "fai-deps(8)"
name: "fai-deps"
section: "8"
letter: "f"
url: "/docs/linux/man/8-fai-deps/"
description: "fai-deps uses files $FAI/class/*.deps to sort the classes in $LOGDIR/FAI_CLASSES and define additional ones."
---

<pre>  fai-deps - class dependencies for FAI
</pre> <h2>SYNOPSIS</h2>
<pre><code>  fai-deps [-h] [--man] [-d]</code></pre><h2>ABSTRACT</h2>
<pre>  implements dependencies between fai classes.
</pre> <h2>DESCRIPTION</h2>
<p>fai-deps uses files $FAI/class/*.deps to sort the classes in $LOGDIR/FAI_CLASSES and define additional ones. While doing so, it retains the original order as much as possible.</p>
<p>*.deps files may contain class names, separated by whitespace. Comments ( after # or ; ) are ignored</p>
<p>e.g. you have a class WORDPRESS that depends on the classes VHOST and POSTGRES . VHOST again may depend on WEBSERVER. So if you want to install the blogging software wordpress, you add a file</p>

<pre>  $FAI/class/WORDPRESS.deps
</pre>
<p>that contains the words <br/> VHOST <br/> POSTGRES</p>
<p>and a file <br/> $FAI/class/VHOST.deps</p>
<p>that contains the word <br/> WEBSERVER</p>
<p>The order often is important, so this script is taking care of it. The order of the example above would be: <br/> WEBSERVER VHOST POSTGRES WORDPRESS</p>
<p>That way, in $FAI/scripts/ first the webserver would be configured, then the vhosts, ...</p>
<p>It removes double entries from FAI_CLASSES and handles circular dependencies[1].</p>
<p>I do not recommend using circular dependencies, but if you accidentally define them, they will not break your neck. But you'll get a warning ...</p> <h2>ENVIROMENT</h2>
<p>One non-standard perl module is required: <br/> Graph::Directed; On debian install libgraph-perl</p>
<p>The following environment variables are used:</p>

<pre> $LOGDIR  : path to fai temporary files
 $FAI     : path to fai config space
</pre> <h2>SEE ALSO</h2>
<pre> https://fai-project.org
</pre> <h2>AUTHOR</h2>
<pre> Copyright 2008 by Ingo Wichmann &lt;iw@linuxhotel.de&gt;
 This software ist free software; you can redistribute it and/or modify
 it unter the same terms as Perl itself.
</pre>
