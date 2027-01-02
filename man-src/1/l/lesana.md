---
title: "lesana(1)"
name: "lesana"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lesana/"
description: "lesana – manages collection inventories"
---

<p>lesana – manages collection inventories</p> <h2>SYNOPSIS</h2>
<pre><code>lesana [–help] &lt;command&gt;</code></pre><h2>DESCRIPTION</h2>
<p>lesana is a tool to organize collections of various kinds. It is designed to have a data storage / serialization format that is friendly to git and other VCSs, but decent performances.</p>
<p>To reach this aim it uses yaml &lt;http://yaml.org/&gt; as its serialization format, which is easy to store in a VCS, share between people and synchronize between different computers, but it also keeps an index of this data in a local xapian &lt;https://xapian.org/&gt; database in order to allow for fast searches.</p>
<p>lesana supports collections of any kind, as long as their entries can be described with a mostly flat dictionary of fields of the types described in the documentation file <b>field_types</b>.</p>
<p>Some example collection schemas are provided, but one big strength of lesana is the ability to customize your collection with custom fields either by simply writing a personalized <b>settings.yaml</b>.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-h<b>,</b><b> --help</b></b></dt> 
<dd>Prints an help message and exits.</dd>
</dl><h2>COMMANDS</h2> <dl> 
<dt><b><a href="/docs/linux/man/1-new/">new</a>(1)</b></dt> 
<dd>Creates a new entry.</dd> 
<dt><b><a href="/docs/linux/man/1-edit/">edit</a>(1)</b></dt> 
<dd>Edits an existing entry.</dd> 
<dt><b><a href="/docs/linux/man/1-show/">show</a>(1)</b></dt> 
<dd>Shows an existing entry.</dd> 
<dt><b><a href="/docs/linux/man/1-index/">index</a>(1)</b></dt> 
<dd>Index some entries in the xapian cache.</dd> 
<dt><b>search(1)</b></dt> 
<dd>Searches for entries in the xapian cache.</dd> 
<dt><b><a href="/docs/linux/man/1-export/">export</a>(1)</b></dt> 
<dd>Exports entries from one lesana collection to another</dd> 
<dt><b><a href="/docs/linux/man/1-init/">init</a>(1)</b></dt> 
<dd>Initialize a new lesana collection</dd> 
<dt><b><a href="/docs/linux/man/1-rm/">rm</a>(1)</b></dt> 
<dd>Removes an entry.</dd>
</dl><h2>TEXT EDITOR</h2>
<p>Many lesana subcommands will try to open files in a text editor chosen as follows:</p> <ul> <li>first, the value of $EDITOR is tried</li> <li>then the command <b>sensible-editor</b>, as available under e.g. Debian and its derivatives</li> <li>lastly, it will try to fallback to <b>vi</b>, which should be available under any posix system.</li>
</ul><h2>Author</h2>
<p>valhalla@trueelena.org</p> <h2>Copyright</h2>
<p>2020-2021, Elena Grandi</p>
