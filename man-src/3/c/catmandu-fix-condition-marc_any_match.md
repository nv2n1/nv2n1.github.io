---
title: "Catmandu::Fix::Condition::marc_any_match(3)"
name: "catmandu-fix-condition-marc_any_match"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-condition-marc_any_match/"
description: "Catmandu::Fix::Condition::marc_any_match – Test if a MARC (sub)field matches a value"
---

<p>Catmandu::Fix::Condition::marc_any_match – Test if a MARC (sub)field matches a value</p> <h2>SYNOPSIS</h2>
<pre><code>   # marc_any_match(MARC_PATH,REGEX)
   # Match when 245 contains the value "My funny title"
   if marc_any_match('245','My funny title')
        add_field('my.funny.title','true')
   end
   # Match when 245a contains the value "My funny title"
   if marc_any_match('245a','My funny title')
        add_field('my.funny.title','true')
   end
   # Match when at least one 650 field contains digits
   if marc_any_match('650','[0-9]')
     add_field('has_digits','true')
   end</code></pre><h2>DESCRIPTION</h2>
<p>Evaluate the enclosing fixes only if the MARC (sub)field matches a regular expression. When the MARC field is a repeated fiels, then at least one MARC fields should match the regular expression.</p> <h2>METHODS</h2> <h3>marc_any_match(MARC_PATH, REGEX)</h3>
<p>Evaluates to true when at least one MARC_PATH values matches the REGEX, false otherwise.</p> <h2>SEE ALSO</h2>
<p>Catmandu::Fix::Condition::marc_all_match</p>
