---

title: "anno(1)"
name: "anno"
section: "1"
letter: "a"
url: "/docs/linux/man/1-anno/"
description: "anno – annotate nmh messages"
---

<p>anno – annotate nmh messages</p> <h2>SYNOPSIS</h2>
<pre><code>anno [-help] [-version] [+folder] [msgs] [-component field] [-inplace | -noinplace] [-date | -nodate] [-draft] [-append] [-list] [-delete] [-number [num|all]] [-preserve | -nopreserve] [-text body]</code></pre><h2>DESCRIPTION</h2>
<p><b>anno</b> manipulates header fields or <i>annotations</i> in messages. Header fields consist of a field name and an optional field body as defined by RFC 2822. The <b>-component</b> switch specifies the field name, and the <b>-text</b> switch specifies the field body.</p>
<p>The messages are either the <i>msgs</i> in the named folder, or the draft if invoked with the <b>-draft</b> switch.</p>
<p>Usually, annotation is performed by the commands <b>dist</b>, <b>forw</b>, and <b>repl</b>, if they are given the <b>-anno</b> switch. This allows you to keep track of your distribution of, forwarding of, and replies to a message.</p>
<p>By using <b>anno</b>, you can perform arbitrary annotations of your own. Each message selected will be annotated with the lines</p>
<p> <br/> field: date <br/> field: body</p>
<p>The <b>-nodate</b> switch inhibits the date annotation, leaving only the body annotation.</p>
<p>By default, <b>anno</b> prepends the annotations to the message. Annotations are instead appended if the <b>-append</b> switch is specified.</p>
<p>If a <b>-component</b> <i>field</i> is not specified when <b>anno</b> is invoked, <b>anno</b> will prompt the user for a field name.</p>
<p>The field specified must be a valid RFC 2822-style message field name, consisting only of alphanumeric characters and dashes. The body may consist of arbitrary text.</p>
<p>Normally <b>anno</b> does the annotation in place in order to preserve any links to the message. You may change this by using the <b>-noinplace</b> switch.</p>
<p>The <b>-list</b> switch produces a listing of the field bodies for header fields with names matching the specified component, one per line. The listing is numbered, starting at 1, if the <b>-number</b> switch is also used. A tab character separates the number and the field body. The field body is treated as if it is a file name, and only the final path name component is listed. The complete field body is listed if the <b>-text</b> switch is used; the argument to the <b>-text</b> switch is required but ignored.</p>
<p>The <b>-delete</b> switch removes header fields from messages. The first header field whose name matches the component is deleted if no other options are specified. If the <b>-text</b> switch is used in conjunction with the <b>-delete</b> switch, the first header field whose name matches the component and whose body matches the text is deleted. The text is treated as if it was a file name; if it begins with a slash, the entire field body must match the text, otherwise just the last path name component of the field body must match. If the <b>-number</b> switch is used in conjunction with the <b>-delete</b> switch, header field <i>num</i> whose name matches the component is deleted. The number matches that which is produced by the <b>-list</b> switch. The special value <b>all</b> can be used for the number, and causes all components that match the name to be deleted.</p>
<p>By default, <b>anno</b> changes the last-accessed and last-modified times on annotated messages to the time of the annotation. <b>anno</b> preserves the original times if the <b>-preserve</b> switch is used. A matching <b>-nopreserve</b> switch allows time preservation to be turned off, if enabled in the profile.</p> <h2>FILES</h2>
<dl> 
<dt>$HOME/.mh_profile</dt> 
<dd>The user's profile.</dd>
</dl> <h2>PROFILE COMPONENTS</h2>
<dl> 
<dt>Path:</dt> 
<dd>To determine the user's nmh directory.</dd> 
<dt>Current-Folder:</dt> 
<dd>To find the default current folder.</dd>
</dl> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-dist/">dist</a></i>(1), <i><a href="/docs/linux/man/1-forw/">forw</a></i>(1), <i><a href="/docs/linux/man/1-repl/">repl</a></i>(1)</p> <h2>DEFAULTS</h2>
<dl> 
<dt>+folder</dt> 
<dd>The current folder.</dd> 
<dt>msgs</dt> 
<dd>The current message.</dd> 
<dt>-inplace</dt> 
 
<dt>-date</dt> 

</dl> <h2>CONTEXT</h2>
<p>If a folder is given, it will become the current folder. The first message annotated will become the current message.</p>
