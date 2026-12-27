---
title: "split(3)"
name: "split"
section: "3"
letter: "s"
url: "/docs/linux/man/3-split/"
description: "split – Split a string into a proper Tcl list"
---

<p>split – Split a string into a proper Tcl list</p> <h2>SYNOPSIS</h2>
<p>split string ?splitChars?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>Returns a list created by splitting <i>string</i> at each character that is in the <i>splitChars</i> argument. Each element of the result list will consist of the characters from <i>string</i> that lie between instances of the characters in <i>splitChars</i>. Empty list elements will be generated if <i>string</i> contains adjacent characters in <i>splitChars</i>, or if the first or last character of <i>string</i> is in <i>splitChars</i>. If <i>splitChars</i> is an empty string then each character of <i>string</i> becomes a separate element of the result list. <i>SplitChars</i> defaults to the standard white-space characters.</p> <h2>EXAMPLES</h2>
<p>Divide up a USENET group name into its hierarchical components:</p>
 <pre><b>split</b> &quot;comp.lang.tcl&quot; .
      <i>→ comp lang tcl</i></pre> <p>See how the <b>split</b> command splits on <i>every</i> character in <i>splitChars</i>, which can result in information loss if you are not careful:</p>
 <pre><b>split</b> &quot;alpha beta gamma&quot; &quot;temp&quot;
      <i>→ al {ha b} {} {a ga} {} a</i></pre> <p>Extract the list words from a string that is not a well-formed list:</p>
 <pre><b>split</b> &quot;Example with {unbalanced brace character&quot;
      <i>→ Example with \{unbalanced brace character</i></pre> <p>Split a string into its constituent characters</p>
 <pre><b>split</b> &quot;Hello world&quot; {}
      <i>→ H e l l o { } w o r l d</i></pre> <h3>PARSING RECORD-ORIENTED FILES</h3>
<p>Parse a Unix /etc/passwd file, which consists of one entry per line, with each line consisting of a colon-separated list of fields:</p>
 <pre>## Read the file
set fid [open /etc/passwd]
set content [read $fid]
close $fid
## Split into records on newlines
set records [<b>split</b> $content &quot;\n&quot;]
## Iterate over the records
foreach rec $records {
    ## Split into fields on colons
    set fields [<b>split</b> $rec &quot;:&quot;]
    ## Assign fields to variables and print some out...
    lassign $fields \
            userName password uid grp longName homeDir shell
    puts &quot;$longName uses [file tail $shell] for a login shell&quot;
}</pre> <h2>SEE ALSO</h2>
<p>join(3tcl), list(3tcl), string(3tcl)</p> <h2>KEYWORDS</h2>
<p>list, split, string</p>
