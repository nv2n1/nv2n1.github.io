---
title: "wlogout(5)"
name: "wlogout"
section: "5"
letter: "w"
url: "/docs/linux/man/5-wlogout/"
description: "wlogout – layout file and options"
---

<p>wlogout – layout file and options</p> <h2>LAYOUT</h2>
<p>wlogout's buttons can consist of up to six values</p>
<ul> <li>label</li> <li>action</li> <li>text</li> <li>keybind</li> <li>height *</li> <li>width *</li> <li>circular *</li>
</ul>
<p>* Optional values</p>
<p>Label is the css selector by which the buttons may be referred to in a <b>style.css</b> file, action is the shell command to be executed when the button is clicked, text is the description displayed on the button, keybind is the key mapped to the button (note escape is reserved for exiting the application), height and width are values between 0.0 and 1.0 that control the location of where <b>text</b> is displayed the default width 0.5, height 0.9, and circular is a boolean value that makes a button round.</p> <h2>FILE</h2>
<p>The buttons values are specified in a JSON formatted file, wherein the values are used as keys and one button corresponds to one JSON object for example:</p> <pre>{
    &quot;label&quot; : &quot;foo&quot;,
    &quot;action&quot; : &quot;echo 'hello world'&quot;,
    &quot;text&quot; : &quot;bar&quot;,
    &quot;keybind&quot; : &quot;f&quot;,
    &quot;height&quot; : 1,
    &quot;width&quot; : 1,
    &quot;circular&quot; : true
}</pre><p>Would create a round button that has a css label of <b>foo</b>, prints &quot;hello world&quot; upon being clicked, displays &quot;bar&quot; on the button, be bound to the key 'f', and &quot;bar&quot; would be shown at the bottom right corner. To create multiple buttons simply create another JSON object.</p><h2>AUTHORS</h2>
<p>Maintained by Haden Collins &lt;collinshaden@gmail.com&gt; for more information about wlogout, see &lt;https://github.com/ArtsyMacaw/wlogout&gt;.</p> <h2>SEE ALSO</h2>
<p><b>wlogout</b>(1)</p>
