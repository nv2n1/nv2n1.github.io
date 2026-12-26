---

title: "git-cat-file(1)"
name: "git-cat-file"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-cat-file/"
description: "git-cat-file – Provide contents or details of repository objects"
---

<p>git-cat-file – Provide contents or details of repository objects</p> <h2>SYNOPSIS</h2>
<pre><code>git cat-file &lt;type&gt; &lt;object&gt;
git cat-file (-e | -p | -t | -s) &lt;object&gt;
git cat-file (--textconv | --filters)
             [&lt;rev&gt;:&lt;path|tree-ish&gt; | --path=&lt;path|tree-ish&gt; &lt;rev&gt;]
git cat-file (--batch | --batch-check | --batch-command) [--batch-all-objects]
             [--buffer] [--follow-symlinks] [--unordered]
             [--textconv | --filters] [-Z]</code></pre><h2>DESCRIPTION</h2>
<p>Output the contents or other properties such as size, type or delta information of one or more objects.</p>
<p>This command can operate in two modes, depending on whether an option from the <b>--batch</b> family is specified.</p>
<p>In non-batch mode, the command provides information on an object named on the command line.</p>
<p>In batch mode, arguments are read from standard input.</p> <h2>OPTIONS</h2>
<p>&lt;object&gt;</p>
<p>The name of the object to show. For a more complete list of ways to spell object names, see the &quot;SPECIFYING REVISIONS&quot; section in <b><a href="/docs/linux/man/7-gitrevisions/">gitrevisions</a></b>(7).</p>
<p>-t</p>
<p>Instead of the content, show the object type identified by <i>&lt;object&gt;</i>.</p>
<p>-s</p>
<p>Instead of the content, show the object size identified by <i>&lt;object&gt;</i>. If used with <b>--use-mailmap</b> option, will show the size of updated object after replacing idents using the mailmap mechanism.</p>
<p>-e</p>
<p>Exit with zero status if <i>&lt;object&gt;</i> exists and is a valid object. If <i>&lt;object&gt;</i> is of an invalid format, exit with non-zero status and emit an error on stderr.</p>
<p>-p</p>
<p>Pretty-print the contents of <i>&lt;object&gt;</i> based on its type.</p>
<p>&lt;type&gt;</p>
<p>Typically this matches the real type of <i>&lt;object&gt;</i> but asking for a type that can trivially be dereferenced from the given <i>&lt;object&gt;</i> is also permitted. An example is to ask for a &quot;tree&quot; with <i>&lt;object&gt;</i> being a commit object that contains it, or to ask for a &quot;blob&quot; with <i>&lt;object&gt;</i> being a tag object that points at it.</p>
<p>--mailmap, --no-mailmap, --use-mailmap, --no-use-mailmap</p>
<p>Use mailmap file to map author, committer and tagger names and email addresses to canonical real names and email addresses. See <b><a href="/docs/linux/man/1-git-shortlog/">git-shortlog</a></b>(1).</p>
<p>--textconv</p>
<p>Show the content as transformed by a textconv filter. In this case, <i>&lt;object&gt;</i> has to be of the form <i>&lt;tree-ish&gt;</i><b>:</b><i>&lt;path&gt;</i>, or <b>:</b><i>&lt;path&gt;</i> in order to apply the filter to the content recorded in the index at <i>&lt;path&gt;</i>.</p>
<p>--filters</p>
<p>Show the content as converted by the filters configured in the current working tree for the given <i>&lt;path&gt;</i> (i.e. smudge filters, end-of-line conversion, etc). In this case, <i>&lt;object&gt;</i> has to be of the form <i>&lt;tree-ish&gt;</i><b>:</b><i>&lt;path&gt;</i>, or <b>:</b><i>&lt;path&gt;</i>.</p>
<p>--filter=&lt;filter-spec&gt;, --no-filter</p>
<p>Omit objects from the list of printed objects. This can only be used in combination with one of the batched modes. Excluded objects that have been explicitly requested via any of the batch modes that read objects via standard input (<b>--batch</b>, <b>--batch-check</b>) will be reported as &quot;filtered&quot;. Excluded objects in <b>--batch-all-objects</b> mode will not be printed at all. The <i>&lt;filter-spec&gt;</i> may be one of the following:</p><p>The form <i>--filter=blob:none</i> omits all blobs.</p>
<p>The form <i>--filter=blob:limit=&lt;n&gt;[kmg]</i> omits blobs of size at least n bytes or units. n may be zero. The suffixes k, m, and g can be used to name units in KiB, MiB, or GiB. For example, <i>blob:limit=1k</i> is the same as <i>blob:limit=1024</i>.</p>
<p>The form <i>--filter=object:type=(tag|commit|tree|blob)</i> omits all objects which are not of the requested type.</p> <p>--path=&lt;path&gt;</p>
<p>For use with <b>--textconv</b> or <b>--filters</b>, to allow specifying an object name and a path separately, e.g. when it is difficult to figure out the revision from which the blob came.</p>
<p>--batch, --batch=&lt;format&gt;</p>
<p>Print object information and contents for each object provided on stdin. May not be combined with any other options or arguments except <b>--textconv</b>, <b>--filters</b>, or <b>--use-mailmap</b>.</p>
<p>•When used with <b>--textconv</b> or <b>--filters</b>, the input lines must specify the path, separated by whitespace. See the section <b>BATCH</b> <b>OUTPUT</b> below for details.</p>

<p>•When used with <b>--use-mailmap</b>, for commit and tag objects, the contents part of the output shows the identities replaced using the mailmap mechanism, while the information part of the output shows the size of the object as if it actually recorded the replacement identities.</p> <p>--batch-check, --batch-check=&lt;format&gt;</p>
<p>Print object information for each object provided on stdin. May not be combined with any other options or arguments except <b>--textconv</b>, <b>--filters</b> or <b>--use-mailmap</b>.</p>
<p>•When used with <b>--textconv</b> or <b>--filters</b>, the input lines must specify the path, separated by whitespace. See the section <b>BATCH</b> <b>OUTPUT</b> below for details.</p>

<p>•When used with <b>--use-mailmap</b>, for commit and tag objects, the printed object information shows the size of the object as if the identities recorded in it were replaced by the mailmap mechanism.</p> <p>--batch-command, --batch-command=&lt;format&gt;</p>
<p>Enter a command mode that reads commands and arguments from stdin. May only be combined with <b>--buffer</b>, <b>--textconv</b>, <b>--use-mailmap</b> or <b>--filters</b>.</p>
<p>•When used with <b>--textconv</b> or <b>--filters</b>, the input lines must specify the path, separated by whitespace. See the section <b>BATCH</b> <b>OUTPUT</b> below for details.</p>

<p>•When used with <b>--use-mailmap</b>, for commit and tag objects, the <b>contents</b> command shows the identities replaced using the mailmap mechanism, while the <b>info</b> command shows the size of the object as if it actually recorded the replacement identities.</p>
<p><b>--batch-command</b> recognizes the following commands:</p>
<p>contents &lt;object&gt;</p>
<p>Print object contents for object reference <i>&lt;object&gt;</i>. This corresponds to the output of <b>--batch</b>.</p>
<p>info &lt;object&gt;</p>
<p>Print object info for object reference <i>&lt;object&gt;</i>. This corresponds to the output of <b>--batch-check</b>.</p>
<p>flush</p>
<p>Used with <b>--buffer</b> to execute all preceding commands that were issued since the beginning or since the last flush was issued. When <b>--buffer</b> is used, no output will come until a <b>flush</b> is issued. When <b>--buffer</b> is not used, commands are flushed each time without issuing <b>flush</b>.</p>
<p><b>mailmap</b> (<i>&lt;bool&gt;</i>)</p>
<p>Enable or disable mailmap for subsequent commands. The <i>&lt;bool&gt;</i> argument accepts the same boolean values as <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1). The mailmap data is read upon the first use and only once.</p> <p>--batch-all-objects</p>
<p>Instead of reading a list of objects on stdin, perform the requested batch operation on all objects in the repository and any alternate object stores (not just reachable objects). Requires <b>--batch</b> or <b>--batch-check</b> be specified. By default, the objects are visited in order sorted by their hashes; see also <b>--unordered</b> below. Objects are presented as-is, without respecting the &quot;replace&quot; mechanism of <b><a href="/docs/linux/man/1-git-replace/">git-replace</a></b>(1).</p>
<p>--buffer</p>
<p>Normally batch output is flushed after each object is output, so that a process can interactively read and write from <b>cat-file</b>. With this option, the output uses normal stdio buffering; this is much more efficient when invoking <b>--batch-check</b> or <b>--batch-command</b> on a large number of objects.</p>
<p>--unordered</p>
<p>When <b>--batch-all-objects</b> is in use, visit objects in an order which may be more efficient for accessing the object contents than hash order. The exact details of the order are unspecified, but if you do not require a specific order, this should generally result in faster output, especially with <b>--batch</b>. Note that <b>cat-file</b> will still show each object only once, even if it is stored multiple times in the repository.</p>
<p>--follow-symlinks</p>
<p>With <b>--batch</b> or <b>--batch-check</b>, follow symlinks inside the repository when requesting objects with extended SHA-1 expressions of the form tree-ish:path-in-tree. Instead of providing output about the link itself, provide output about the linked-to object. If a symlink points outside the tree-ish (e.g. a link to <b>/foo</b> or a root-level link to <b>..</b><b>/foo</b>), the portion of the link which is outside the tree will be printed.</p><p>This option does not (currently) work correctly when an object in the index is specified (e.g. <b>:link</b> instead of <b>HEAD:link</b>) rather than one in the tree.</p>
<p>This option cannot (currently) be used unless <b>--batch</b> or <b>--batch-check</b> is used.</p>
<p>For example, consider a git repository containing:</p>
 <pre>f: a file containing &quot;hello\n&quot;
link: a symlink to f
dir/link: a symlink to ../f
plink: a symlink to ../f
alink: a symlink to /etc/passwd</pre> <p>For a regular file <b>f</b>, <b>echo</b> <b>HEAD:f</b> | <b>git</b> <b>cat-file</b> <b>--batch</b> would print</p>
 <pre>ce013625030ba8dba906f756967f9e9ca394464a blob 6</pre> <p>And <b>echo</b> <b>HEAD:link</b> | <b>git</b> <b>cat-file</b> <b>--batch</b> <b>--follow-symlinks</b> would print the same thing, as would <b>HEAD:dir/link</b>, as they both point at <b>HEAD:f</b>.</p>
<p>Without <b>--follow-symlinks</b>, these would print data about the symlink itself. In the case of <b>HEAD:link</b>, you would see</p>
 <pre>4d1ae35ba2c8ec712fa2a379db44ad639ca277bd blob 1</pre> <p>Both <b>plink</b> and <b>alink</b> point outside the tree, so they would respectively print:</p>
 <pre>symlink 4
../f</pre>  <pre>symlink 11
/etc/passwd</pre> <p>-Z</p>
<p>Only meaningful with <b>--batch</b>, <b>--batch-check</b>, or <b>--batch-command</b>; input and output is NUL-delimited instead of newline-delimited.</p>
<p>-z</p>
<p>Only meaningful with <b>--batch</b>, <b>--batch-check</b>, or <b>--batch-command</b>; input is NUL-delimited instead of newline-delimited. This option is deprecated in favor of <b>-Z</b> as the output can otherwise be ambiguous.</p> <h2>OUTPUT</h2>
<p>If <b>-t</b> is specified, one of the <i>&lt;type&gt;</i>.</p>
<p>If <b>-s</b> is specified, the size of the <i>&lt;object&gt;</i> in bytes.</p>
<p>If <b>-e</b> is specified, no output, unless the <i>&lt;object&gt;</i> is malformed.</p>
<p>If <b>-p</b> is specified, the contents of <i>&lt;object&gt;</i> are pretty-printed.</p>
<p>If <i>&lt;type&gt;</i> is specified, the raw (though uncompressed) contents of the <i>&lt;object&gt;</i> will be returned.</p> <h2>BATCH OUTPUT</h2>
<p>If <b>--batch</b> or <b>--batch-check</b> is given, <b>cat-file</b> will read objects from stdin, one per line, and print information about them in the same order as they have been read. By default, the whole line is considered as an object, as if it were fed to <b><a href="/docs/linux/man/1-git-rev-parse/">git-rev-parse</a></b>(1).</p>
<p>When <b>--batch-command</b> is given, <b>cat-file</b> will read commands from stdin, one per line, and print information based on the command given. With <b>--batch-command</b>, the <b>info</b> command followed by an object will print information about the object the same way <b>--batch-check</b> would, and the <b>contents</b> command followed by an object prints contents in the same way <b>--batch</b> would.</p>
<p>You can specify the information shown for each object by using a custom <i>&lt;format&gt;</i>. The <i>&lt;format&gt;</i> is copied literally to stdout for each object, with placeholders of the form <b>%</b>(<b>atom</b>) expanded, followed by a newline. The available atoms are:</p>
<p><b>objectname</b></p>
<p>The full hex representation of the object name.</p>
<p><b>objecttype</b></p>
<p>The type of the object (the same as <b>cat-file</b> <b>-t</b> reports).</p>
<p><b>objectmode</b></p>
<p>If the specified object has mode information (such as a tree or index entry), the mode expressed as an octal integer. Otherwise, empty string.</p>
<p><b>objectsize</b></p>
<p>The size, in bytes, of the object (the same as <b>cat-file</b> <b>-s</b> reports).</p>
<p><b>objectsize:disk</b></p>
<p>The size, in bytes, that the object takes up on disk. See the note about on-disk sizes in the <b>CAVEATS</b> section below.</p>
<p><b>deltabase</b></p>
<p>If the object is stored as a delta on-disk, this expands to the full hex representation of the delta base object name. Otherwise, expands to the null OID (all zeroes). See <b>CAVEATS</b> below.</p>
<p><b>rest</b></p>
<p>If this atom is used in the output string, input lines are split at the first whitespace boundary. All characters before that whitespace are considered to be the object name; characters after that first run of whitespace (i.e., the &quot;rest&quot; of the line) are output in place of the <b>%</b>(<b>rest</b>) atom.</p>
<p>If no format is specified, the default format is <b>%</b>(<b>objectname</b>) <b>%</b>(<b>objecttype</b>) <b>%</b>(<b>objectsize</b>).</p>
<p>If <b>--batch</b> is specified, or if <b>--batch-command</b> is used with the <b>contents</b> command, the object information is followed by the object contents (consisting of <b>%</b>(<b>objectsize</b>) bytes), followed by a newline.</p>
<p>For example, <b>--batch</b> without a custom format would produce:</p>
 <pre>&lt;oid&gt; SP &lt;type&gt; SP &lt;size&gt; LF
&lt;contents&gt; LF</pre> 
<p>Whereas <b>--batch-check=</b>'%(<b>objectname</b>) <b>%</b>(<b>objecttype</b>)' would produce:</p>
 <pre>&lt;oid&gt; SP &lt;type&gt; LF</pre> 
<p>If a name is specified on stdin that cannot be resolved to an object in the repository, then <b>cat-file</b> will ignore any custom format and print:</p>
 <pre>&lt;object&gt; SP missing LF</pre> 
<p>If a name is specified on stdin that is filtered out via <b>--filter=</b>, then <b>cat-file</b> will ignore any custom format and print:</p>
 <pre>&lt;object&gt; SP excluded LF</pre> 
<p>If a name is specified that might refer to more than one object (an ambiguous short sha), then <b>cat-file</b> will ignore any custom format and print:</p>
 <pre>&lt;object&gt; SP ambiguous LF</pre> 
<p>If a name is specified that refers to a submodule entry in a tree and the target object does not exist in the repository, then <b>cat-file</b> will ignore any custom format and print (with the object ID of the submodule):</p>
 <pre>&lt;oid&gt; SP submodule LF</pre> 
<p>If <b>--follow-symlinks</b> is used, and a symlink in the repository points outside the repository, then <b>cat-file</b> will ignore any custom format and print:</p>
 <pre>symlink SP &lt;size&gt; LF
&lt;symlink&gt; LF</pre> 
<p>The symlink will either be absolute (beginning with a <b>/</b>), or relative to the tree root. For instance, if dir/link points to <b>..</b><b>/</b><b>..</b><b>/foo</b>, then <i>&lt;symlink&gt;</i> will be <b>..</b><b>/foo</b>. <i>&lt;size&gt;</i> is the size of the symlink in bytes.</p>
<p>If <b>--follow-symlinks</b> is used, the following error messages will be displayed:</p>
 <pre>&lt;object&gt; SP missing LF</pre> 
<p>is printed when the initial symlink requested does not exist.</p>
 <pre>dangling SP &lt;size&gt; LF
&lt;object&gt; LF</pre> 
<p>is printed when the initial symlink exists, but something that it (transitive-of) points to does not.</p>
 <pre>loop SP &lt;size&gt; LF
&lt;object&gt; LF</pre> 
<p>is printed for symlink loops (or any symlinks that require more than 40 link resolutions to resolve).</p>
 <pre>notdir SP &lt;size&gt; LF
&lt;object&gt; LF</pre> 
<p>is printed when, during symlink resolution, a file is used as a directory name.</p>
<p>Alternatively, when <b>-Z</b> is passed, the line feeds in any of the above examples are replaced with NUL terminators. This ensures that output will be parsable if the output itself would contain a linefeed and is thus recommended for scripting purposes.</p> <h2>CAVEATS</h2>
<p>Note that the sizes of objects on disk are reported accurately, but care should be taken in drawing conclusions about which refs or objects are responsible for disk usage. The size of a packed non-delta object may be much larger than the size of objects which delta against it, but the choice of which object is the base and which is the delta is arbitrary and is subject to change during a repack.</p>
<p>Note also that multiple copies of an object may be present in the object database; in this case, it is undefined which copy’s size or delta base will be reported.</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
