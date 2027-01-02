---
title: "haredoc(5)"
name: "haredoc"
section: "5"
letter: "h"
url: "/docs/linux/man/5-haredoc/"
description: "haredoc – Hare documentation format"
---

<p>haredoc – Hare documentation format</p> <h2>DESCRIPTION</h2>
<p>Hare documentation is written in a simple markup language. By default, <b>haredoc</b>(1) will display the documentation literally, without any additional formatting. Other tools may format Hare documentation into other formats.</p>
<p>Text may be written normally, broken into several lines to conform to the 80-column limit. To begin a new paragraph, insert an empty line.</p>
<p>References to other declarations and modules may be written in brackets, like this: [[os::stdout]]. References to modules should include a trailing :: in the identifier: [[os::exec::]].</p>
<p>A bulleted list can be started by opening a line with &quot;-&quot;, optionally preceded by a space. Each line opened like this begins a new list item. To complete the list, insert an empty line.</p>
<p>Code samples may be used by starting a line with a single tab, optionally preceded by a space.</p>
<p>This markup language is extracted from Hare comments preceding exported symbols in your source code, and from a file named &quot;README&quot; in your module directory, if present.</p> <h2>README</h2>
<p>A file named &quot;README&quot; at the root directory of a Hare module is used as a summary of the entire module. It should start with a brief one-line summary of the module using the module's name (the last item in its identifier), a colon, a space, and a summary, as follows:</p>
 <pre>memio: memory-backed I/O functions</pre> <p>This may be followed by an empty line, then a long-form summary of the module using the documentation format described abovce.</p> <h2>EXAMPLE</h2> <pre>// Foos the bars. See also [[foobar]].
//
// If you instead want to bar the foos, use one of the functions in
// [[bar::foo::]].
//
// - First, the bars are obtained.
// - They are then fooed.
// - Finally, the result is returned.
//
//      let x = example();
//      assert(x == 0);
export fn example() int = 0;</pre> <h2>NOTES</h2>
<p>It's expected that tools which parse documentation for the purpose of converting it into another format will perform additional processing to decouple the content from its original textual representation:</p>

<ul> <li>Line breaks within a paragraph or list item should be ignored.</li> <li>Repeated whitespace outside of a code sample should be collapsed.</li> <li>Multiple code samples separated by empty lines should be collapsed into one code sample, so the empty lines are moved into the code sample itself.</li>
</ul>
<p><b>hare::parse::doc::</b> in the standard library handles all of this processing for you.</p>
<p>Parsers are permitted (and encouraged) to error out on invalid input, such as a malformed or unterminated [[reference]].</p> <h2>SEE ALSO</h2>
<p><b>haredoc</b>(1)</p>
