---
title: "ConfigReader(3)"
name: "configreader"
section: "3"
letter: "c"
url: "/docs/linux/man/3-configreader/"
description: "ConfigReader – Read directives from a configuration file."
---

<p>ConfigReader – Read directives from a configuration file.</p> <h2>DESCRIPTION</h2>
<p>The ConfigReader library is a set of classes which reads directives from a configuration file. The library is completely object oriented, and it is envisioned that parsers for new styles of configuration files can be easily added.</p>
<p>ConfigReader::Spec encapsulates a specification for configuration directives. You can specify which directives can be in the configuration file, aliases for the directive, whether the directive is required or has a default value, and how to parse the directive value.</p>
<p>Here's an example of how one directive might be specified:</p>

<pre>     required $spec 'HomePage', 'new URI::URL';
</pre>
<p>This defines a required directive called 'HomePage'. To parse the value from the configuration file, the <b>URI::URL::new()</b> method will be called with the string value as its argument.</p>
<p>If the directive name is a simple string, it will be used both to refer to the directive in the Perl program, and as the name in the configuration file. You can also specify an alias by using an array ref. For example, suppose you wanted to use &quot;index&quot; as the name of the directive in the configuration file, but to avoid confusion with Perl's <b>index()</b> function you wanted to refer to the directive inside the program as the &quot;file_index&quot;. This will do the trick:</p>

<pre>    ['file_index', 'index']
</pre>
<p>You can specify any number of aliases for the directive:</p>

<pre>    ['file_index', 'index', 'file_index', 'contents', ...]
</pre>
<p>The parsing function or method is called to translate the value string from the configuration file into the value used by the program. It can be specified in several different ways:</p>
<p>code ref static method object method undefined</p>
<p>You can also specify a default value to be used if a directive is not specified in the configuration file.</p>
<p>string value code ref undefined</p>
<p>ConfigReader::Values stores a set of directive values that have been read from a configuration file. It stores a reference to an associated Spec as a member variable. Separating the specification from the values makes it possible to use a single specification for multiple sets of values.</p>
<p>ConfigReader::DirectiveStyle implements a reader for a common style of configuration file. It is a subclass of ConfigReader::Values. Directive names are followed by their value, one per line:</p>

<pre>    HomePage   http://www.w3.org/
    Services   /etc/services
</pre>
