---

title: "hypothesis(1)"
name: "hypothesis"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hypothesis/"
description: "hypothesis – helper tool for property-based testing"
---

<p>hypothesis – helper tool for property-based testing</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>hypothesis</code></td> <td><b>codemod</b> <i>PATH</i></td> </tr>
</table><table> <tr> <td><code>hypothesis</code></td> <td><b>write</b> [<i>OPTIONS</i>] <i>FUNCTION</i> [<i>FUNCTION</i> <i>...</i>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>hypothesis</b> helps you write and maintain property-based tests in your Python project.</p>
<p><b>hypothesis codemod</b> refactors deprecated or inefficient code, rewriting files in place. It has no additional options.</p>
<p><b>hypothesis write</b> writes property-based tests for you. Type annotations are helpful but not required. The following options are recognized:</p>
<dl> 
<dt><b>--roundtrip</b></dt> 
<dd>write roundtrip tests for write/read or encode/decode functions.</dd>
<dd>Example: <b>hypothesis write --roundtrip json.dumps json.loads</b></dd></dl>
<dl> 
<dt><b>--equivalent</b></dt> 
<dd>write tests whether two functions behave identically.</dd>
<dd>Example: <b>hypothesis write --equivalent ast.literal_eval eval</b></dd></dl>
<dl> 
<dt><b>--errors-equivalent</b></dt> 
<dd>like <b>--equivalent</b>, but also allows consistent errors.</dd> 
<dt><b>--idempotent</b></dt> 
<dd>write tests whether a function is idempotent.</dd> 
<dt><b>--binary-op</b></dt> 
<dd>write tests for associativity, commutativity and identitiy element.</dd>
<dd>Example: <b>hypothesis write --binary-op operator.add</b></dd></dl>
<dl> 
<dt><b>--except</b> <b><i>CLASS</i></b></dt> 
<dd>dotted name of exception to ignore. can be specified multiple times.</dd> 
<dt><b>--annotate</b>, <b>--no-annotate</b></dt> 
<dd>force tests to be type-annotated (or not).</dd> 
<dt><b>--style=</b><i>STYLE</i></dt> 
<dd>write tests as <b>pytest</b> functions or <b>unittest</b> methods.</dd>
</dl> <h2>AUTHORS</h2>
<p><b>hypothesis</b> has been conceived by David R. McIver and written with the help of many contributors.</p>
<p>This manual page has been written by <a href="mailto:roehling@debian.org">Timo Röhling</a> for Debian and may be reused without restriction.</p>
