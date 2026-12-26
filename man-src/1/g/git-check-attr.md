---

title: "git-check-attr(1)"
name: "git-check-attr"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-check-attr/"
description: "git-check-attr – Display gitattributes information"
---

<p>git-check-attr – Display gitattributes information</p> <h2>SYNOPSIS</h2>
<pre><code>git check-attr [--source &lt;tree-ish&gt;] [-a | --all | &lt;attr&gt;...] [--] &lt;pathname&gt;...
git check-attr --stdin [-z] [--source &lt;tree-ish&gt;] [-a | --all | &lt;attr&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p>For every pathname, this command will list if each attribute is <i>unspecified</i>, <i>set</i>, or <i>unset</i> as a gitattribute on that pathname.</p> <h2>OPTIONS</h2>
<p>-a, --all</p>
<p>List all attributes that are associated with the specified paths. If this option is used, then <i>unspecified</i> attributes will not be included in the output.</p>
<p>--cached</p>
<p>Consider <b>.gitattributes</b> in the index only, ignoring the working tree.</p>
<p>--stdin</p>
<p>Read pathnames from the standard input, one per line, instead of from the command line.</p>
<p>-z</p>
<p>The output format is modified to be machine-parsable. If <b>--stdin</b> is also given, input paths are separated with a NUL character instead of a linefeed character.</p>
<p>--source=&lt;tree-ish&gt;</p>
<p>Check attributes against the specified tree-ish. It is common to specify the source tree by naming a commit, branch, or tag associated with it.</p>
<p>--</p>
<p>Interpret all preceding arguments as attributes and all following arguments as path names.</p>
<p>If none of <b>--stdin</b>, <b>--all</b>, or <b>--</b> is used, the first argument will be treated as an attribute and the rest of the arguments as pathnames.</p> <h2>OUTPUT</h2>
<p>The output is of the form: &lt;path&gt; COLON SP &lt;attribute&gt; COLON SP &lt;info&gt; LF</p>
<p>unless <b>-z</b> is in effect, in which case NUL is used as delimiter: &lt;path&gt; NUL &lt;attribute&gt; NUL &lt;info&gt; NUL</p>
<p>&lt;path&gt; is the path of a file being queried, &lt;attribute&gt; is an attribute being queried, and &lt;info&gt; can be either:</p>
<p><i>unspecified</i></p>
<p>when the attribute is not defined for the path.</p>
<p><i>unset</i></p>
<p>when the attribute is defined as false.</p>
<p><i>set</i></p>
<p>when the attribute is defined as true.</p>
<p>&lt;value&gt;</p>
<p>when a value has been assigned to the attribute.</p>
<p>Buffering happens as documented under the <b>GIT_FLUSH</b> option in <b><a href="/docs/linux/man/1-git/">git</a></b>(1). The caller is responsible for avoiding deadlocks caused by overfilling an input buffer or reading from an empty output buffer.</p> <h2>EXAMPLES</h2>
<p>In the examples, the following <i>.gitattributes</i> file is used:</p>
 <pre>*.java diff=java -crlf myAttr
NoMyAttr.java !myAttr
README caveat=unspecified</pre> 

<p>•Listing a single attribute:</p> <pre>$ git check-attr diff org/example/MyClass.java
org/example/MyClass.java: diff: java</pre>  
<p>•Listing multiple attributes for a file:</p> <pre>$ git check-attr crlf diff myAttr -- org/example/MyClass.java
org/example/MyClass.java: crlf: unset
org/example/MyClass.java: diff: java
org/example/MyClass.java: myAttr: set</pre>  
<p>•Listing all attributes for a file:</p> <pre>$ git check-attr --all -- org/example/MyClass.java
org/example/MyClass.java: diff: java
org/example/MyClass.java: myAttr: set</pre>  
<p>•Listing an attribute for multiple files:</p> <pre>$ git check-attr myAttr -- org/example/MyClass.java org/example/NoMyAttr.java
org/example/MyClass.java: myAttr: set
org/example/NoMyAttr.java: myAttr: unspecified</pre>  
<p>•Not all values are equally unambiguous:</p> <pre>$ git check-attr caveat README
README: caveat: unspecified</pre>  <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-gitattributes/">gitattributes</a></b>(5).</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
