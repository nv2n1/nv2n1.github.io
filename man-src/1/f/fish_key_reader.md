---

title: "fish_key_reader(1)"
name: "fish_key_reader"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fish_key_reader/"
description: "fish_key_reader – explore what characters keyboard keys send"
---

<p>fish_key_reader – explore what characters keyboard keys send</p> <h2>SYNOPSIS</h2>
<pre><code>fish_key_reader [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p><b>fish_key_reader</b> is used to explain how you would bind a certain key sequence. By default, it prints the bind &lt;&gt; command for one key sequence read interactively over standard input.</p>
<p>The following options are available:</p> <dl> 
<dt><b>-c</b> or <b>--continuous</b></dt> 
<dd>Begins a session where multiple key sequences can be inspected. By default the program exits after capturing a single key sequence.</dd> 
<dt><b>-h</b> or <b>--help</b></dt> 
<dd>Displays help about using this command.</dd> 
<dt><b>-V</b> or <b>--verbose</b></dt> 
<dd>Explain what sequence was received in addition to the decoded key.</dd> 
<dt><b>-v</b> or <b>--version</b></dt> 
<dd>Displays the current <b>fish</b> version and then exits.</dd>
</dl><h2>USAGE NOTES</h2>
<p><b>fish_key_reader</b> intentionally disables handling of many signals. To terminate <b>fish_key_reader</b> in <b>--continuous</b> mode do:</p> <ul> <li>press <b>ctrl</b>-<b>c</b> twice, or</li> <li>press <b>ctrl</b>-<b>d</b> twice, or</li> <li>type <b>exit</b>, or</li> <li>type <b>quit</b></li>
</ul><h2>EXAMPLE</h2> 
<pre>&gt; fish_key_reader
Press a key:
# press up-arrow
bind up 'do something'
</pre>
<h2>Copyright</h2>
<p>fish-shell developers</p>
