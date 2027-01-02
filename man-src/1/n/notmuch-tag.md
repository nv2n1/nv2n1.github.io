---
title: "notmuch-tag(1)"
name: "notmuch-tag"
section: "1"
letter: "n"
url: "/docs/linux/man/1-notmuch-tag/"
description: "notmuch-tag – add/remove tags for all messages matching the search terms"
---

<p>notmuch-tag – add/remove tags for all messages matching the search terms</p> <h2>SYNOPSIS</h2>
<p>notmuch tag [options ...] +&lt;tag&gt;|-&lt;tag&gt; [--] &lt;search-term&gt; ...</p><p>notmuch tag --batch [--input=&lt;filename&gt;]</p><h2>DESCRIPTION</h2>
<p>Add/remove tags for all messages matching the search terms.</p>
<p>See notmuch-search-terms for details of the supported syntax for &lt;<i>search-term</i>&gt;.</p>
<p>Tags prefixed by '+' are added while those prefixed by '-' are removed. For each message, tag changes are applied in the order they appear on the command line.</p>
<p>The beginning of the search terms is recognized by the first argument that begins with neither '+' nor '-'. Support for an initial search term beginning with '+' or '-' is provided by allowing the user to specify a &quot;--&quot; argument to separate the tags from the search terms.</p>
<p><b>notmuch tag</b> updates the maildir flags according to tag changes if the <b>maildir.synchronize_flags</b> configuration option is enabled. See notmuch-config for details.</p>
<p>Supported options for <b>tag</b> include</p> <dl> 
<dt><b>--remove-all</b></dt> 
<dd>Remove all tags from each message matching the search terms before applying the tag changes appearing on the command line. This means setting the tags of each message to the tags to be added. If there are no tags to be added, the messages will have no tags.</dd>
</dl><dl> 
<dt><b>--batch</b></dt> 
<dd>Read batch tagging operations from a file (stdin by default). This is more efficient than repeated <b>notmuch tag</b> invocations. See TAG FILE FORMAT below for the input format. This option is not compatible with specifying tagging on the command line.</dd>
</dl><dl> 
<dt><b>--input=&lt;filename&gt;</b></dt> 
<dd>Read input from given file, instead of from stdin. Implies <b>--batch</b>.</dd>
</dl><h2>TAG FILE FORMAT</h2>
<p>The input must consist of lines of the format:</p>
<p>+&lt;<i>tag</i>&gt;|-&lt;<i>tag</i>&gt; [...] [--] &lt;<i>query</i>&gt;</p>
<p>Each line is interpreted similarly to <b>notmuch tag</b> command line arguments. The delimiter is one or more spaces ' '. Any characters in &lt;<i>tag</i>&gt; <b>may</b> be hex-encoded with %NN where NN is the hexadecimal value of the character. To hex-encode a character with a multi-byte UTF-8 encoding, hex-encode each byte. Any spaces in &lt;tag&gt; <b>must</b> be hex-encoded as %20. Any characters that are not part of &lt;<i>tag</i>&gt; <b>must</b> <b>not</b> be hex-encoded.</p>
<p>In the future tag:&quot;tag with spaces&quot; style quoting may be supported for &lt;<i>tag</i>&gt; as well; for this reason all double quote characters in &lt;<i>tag</i>&gt; <b>should</b> be hex-encoded.</p>
<p>The &lt;<i>query</i>&gt; should be quoted using Xapian boolean term quoting rules: if a term contains whitespace or a close paren or starts with a double quote, it must be enclosed in double quotes (not including any prefix) and double quotes inside the term must be doubled (see below for examples).</p>
<p>Leading and trailing space ' ' is ignored. Empty lines and lines beginning with '#' are ignored.</p> <h3>EXAMPLE</h3>
<p>The following shows a valid input to batch tagging. Note that only the isolated '*' acts as a wildcard. Also note the two different quotings of the tag <b>space in tags</b></p> 
<pre>+winner *
+foo::bar%25 -- (One and Two) or (One and tag:winner)
+found::it -- tag:foo::bar%
# ignore this line and the next
+space%20in%20tags -- Two
# add tag '(tags)', among other stunts.
+crazy{ +(tags) +&amp;are +#possible\ -- tag:&quot;space in tags&quot;
+match*crazy -- tag:crazy{
+some_tag -- id:&quot;this is &quot;&quot;nauty)&quot;&quot;&quot;
</pre>
<h2>SEE ALSO</h2>
<p>notmuch, notmuch-config, notmuch-count, notmuch-dump, notmuch-hooks, notmuch-insert, notmuch-new, notmuch-reply, notmuch-restore, notmuch-search, notmuch-search-terms, notmuch-show,</p> <h2>Author</h2>
<p>Carl Worth and many others</p> <h2>Copyright</h2>
<p>2009-2026, Carl Worth and many others</p>
