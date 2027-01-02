---
title: "ConfigReader::Values(3)"
name: "configreader-values"
section: "3"
letter: "c"
url: "/docs/linux/man/3-configreader-values/"
description: "ConfigReader::Values – stores a set of configuration values"
---

<p>ConfigReader::Values – stores a set of configuration values</p> <h2>DESCRIPTION</h2>
<p>This class stores a set of configuration values that have been read from a configuration file. Methods are provided to define directives, assign and retrieve values, and to create accessor subroutines.</p>
<p>As this class will usually be subclassed to implement a reader for a specific style of configuration files, the user-oriented methods will be described first. Methods used to help implement a subclass are described later.</p> <h2>USER METHODS</h2> <h3>&quot;directive($directive, [$parser, [$default, [$whence]]])&quot;</h3>
<p>Defines a directive named $directive for the configuration file. You may optionally specify a parsing function or method for the directive, and a default value.</p>
<p>If $directive is a simple string, it will be used as both the name of the directive inside of the program and in the configuration file. You can use an array ref of the form</p>

<pre>     ['program-name', 'name1', 'name2', 'name3' ...]
</pre>
<p>to use 'program-name' inside of the program, but to recognize any of 'name1', 'name2', 'name3' as the name of directive in the configuration file.</p>
<p>A directive will be set to undef if you don't specify a default value and it is not set in the configuration file.</p>
<p>Any errors or warnings that occur while parsing the default value are normally reported as orginating in the caller's module. You can change the reported location by specifying $whence.</p> <h3>&quot;required($directive, [$parser, [$whence]])&quot;</h3>
<p>Defines a directive which must be specified in the configuration file.</p> <h3>&quot;ignore($directive, [$whence])&quot;</h3>
<p>Defines a directive which will be accepted but ignored in the configuration file.</p> <h3>directives()</h3>
<p>Returns an array of the configuration directive names.</p> <h3>&quot;value($directive, [$whence])&quot;</h3>
<p>Returns the value of the configuration directive $directive.</p> <h3>&quot;define_accessors([$package, [@names]])&quot;</h3>
<p>Creates subroutines in the caller's package to access configuration values. For example, if one of the configuration directives is named &quot;Input_File&quot;, you can do:</p>

<pre>    $config-&gt;define_accessors();
    ...
    open(IN, Input_File());
</pre>
<p>The names of the created subroutines is returned in an array. If you'd like to export the accessor subroutines, you can say:</p>

<pre>    push @EXPORT, $config-&gt;define_accessors();
</pre>
<p>You can specify the package in which to create the subroutines with the optional $package argument. You may also specify which configuration directives to create accessor subroutines for. By default, subroutines will be created for all the directives.</p> <h2>IMPLEMENTATION METHODS</h2>
<p>The following methods will probably be called by a subclass implementing a reader for a particular style of configuration files.</p> <h3>new( [$spec] )</h3>
<p>The static method <b>new()</b> creates and returns a new ConfigReader::Values object.</p>
<p>Unless the optional $spec argument is present, a new ConfigReader::Spec object will be created to store the configuration specification. The <b>directive()</b>, <b>required()</b>, <b>ignore()</b>, <b>value()</b>, and <b>directive()</b> methods described above are passed through to the spec object.</p>
<p>By setting $spec, you can use a different class (perhaps a subclass) to store the specification.</p>
<p>You can also set $spec if you want to use one specification for multiple sets of values. Files like /etc/termcap describe a configuration for multiple objects (terminals, in this case), but use the same directives to describe each object.</p> <h3>values()</h3>
<p>Returns the hash ref which actually stores the configuration directive values. The key of the hash ref is the directive name.</p> <h3>spec()</h3>
<p>Returns the internal spec object used to store the configuration specification.</p> <h3>&quot;assign($directive, $value_string, $whence)&quot;</h3>
<p>Normally called while reading the configuration file, assigns a value to the directive named $directive. The $value_string will be parsed by the directive's parsing function or method, if any. $whence should describe the line in the configuration file which contained the value string.</p> <h3>assign_defaults($whence)</h3>
<p>After the configuration file is read, the <b>assign_defaults()</b> method is called to assign the default values for directives which were not specified in the configuration file. $whence should describe the name of the configuration file.</p>
